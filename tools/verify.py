#!/usr/bin/env python3
"""Verification harness for the "If You Were..." series (P0).

Checks only: it never modifies book content. Run from the repo root:

    python3 tools/verify.py            # all books
    python3 tools/verify.py CEO        # one book

Each book's own model (CEO/Source/check.py, <Book>/Source/model.py) is
imported and treated as the source of truth. The harness then:

  1. recomputes the route table and compares it with the shipped PDF,
  2. checks the outcome guide against the per-day data (values and stars),
  3. checks hand-written narrative numbers that depend on the data,
  4. sweeps EVERY route exactly (2^30, via state-merging DP) and reports
     which pure strategies and how many routes meet both win conditions,
  5. checks printed page numbers and day-page cross-references.

Exit code is 0 only if every check passes.
"""
import importlib.util
import re
import subprocess
import sys
from collections import defaultdict
from itertools import product
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[1]
MINUS = '\u2212'
AGE_BAND = ('9', '13')
STYLE_BASE = '4b8767d'  # last commit before the human-style rewrite of the notes


# ----------------------------------------------------------------- loading
def load_module(book, filename):
    path = ROOT / book / 'Source' / filename
    spec = importlib.util.spec_from_file_location(f'{book}_{path.stem}', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class Book:
    """Uniform view over the three books' models.

    step(n, b, x) -> (change to spendable cash, points) for day n, choice b
    (0 = A, 1 = B), with x = {day: choice} of earlier days. Bills are
    applied separately by bill(n).
    """

    def __init__(self, name):
        self.name = name
        if name == 'CEO':
            m = load_module('CEO', 'check.py')
            self.mod, self.D = m, m.D
            self.links = dict(m.pairs)
            self.start = 10000
            self.points_name = 'trust'
            self.pdf = ROOT / 'CEO/Amazon-KDP/Interior.pdf'
            self.src = ROOT / 'CEO/Source/decisions.txt'
            self.etsy = ROOT / 'CEO/Etsy/If-You-Were-the-CEO.pdf'
            self._step = lambda n, b, x: m.value(n, b, x)
            self._sim = lambda r: m.sim(''.join(map(str, r)))
            self.bill = lambda n: 1000 if n % 5 == 0 else 0
            # Targets and trust gates live in check.py (since P4).
            T = m.TARGET
            self.gates = dict(m.GATES)
            self.win = lambda cash, pts: cash >= T[0] and pts >= T[1]
            self.win_text = f'cash >= ${T[0]:,} and trust >= {T[1]}'
            self.money_fmt = lambda v: f'${v:,}'
        else:
            m = load_module(name, 'model.py')
            self.mod, self.D = m, m.D
            self.links = dict(m.links)
            self.points_name = 'impact' if m.M else 'voice'
            self.pdf = ROOT / name / 'KDP/Interior.pdf'
            self.src = ROOT / name / 'Source/story.txt'
            self.etsy = ROOT / name / 'Etsy' / (
                'If-You-Were-a-Millionaire.pdf' if m.M else 'If-You-Were-the-President.pdf')
            self._step = lambda n, b, x: (lambda v, s: (-v, s))(*m.delta(n, b, x))
            self._sim = lambda r: m.run(list(r))
            if m.M:
                self.start = 1000
                self.bill = lambda n: 10 if n % 5 == 0 else 0
                # Day 1 moves 400 (A) or 300 (B) into the reserve; the
                # final total adds it back (p.38 "Add Day 30 spendable cash
                # and the Day 1 reserve").
                # Locked savings, deposit and break rule (P2); constants
                # come from the model, the logic below is re-implemented.
                self.savings = (m.RESERVE, m.RETURN, m.FEE, m.DEPOSIT,
                                m.DEPOSIT_DAY, m.REFUND_DAY)
                self.win_text = 'cash + reserve + return >= {} units and impact >= {}'
            else:
                self.start = 240
                self.bill = lambda n: 0
                self.win_text = 'credits >= {} and voice >= {}'
            # Win targets live in the model (since P1).
            T = m.TARGET
            self.win = lambda cash, pts: cash >= T[0] and pts >= T[1]
            self.win_text = self.win_text.format(*T)
            self.money_fmt = lambda v: f'{v:,}'
        self.savings = getattr(self, 'savings', None)
        self.gates = getattr(self, 'gates', {})
        assert len(self.D) == 30, f'{name}: expected 30 days, got {len(self.D)}'

    def step(self, n, b, x):
        return self._step(n, b, x)

    def advance(self, n, b, x, st):
        """One day: st = (spendable, points, reserve, savings broken)."""
        cash, pts, res, broke = st
        v, s = self.step(n, b, x)
        cash += v - self.bill(n)
        pts += s
        if n in self.gates and pts >= self.gates[n][0]:
            cash += self.gates[n][1]
        if self.savings:
            R, _, fee, dep, dday, rday = self.savings
            if n == 1:
                res = R[b]
            if n == dday:
                cash -= dep
            if n == rday:
                cash += dep
            if cash < 0 and not broke:
                cash, res, broke = cash + res - fee, 0, True
        return cash, pts, res, broke

    def final_of(self, st):
        cash, pts, res, broke = st
        ret = 0 if broke or not self.savings else res * self.savings[1] // 100
        return cash + res + ret, pts

    def play(self, route):
        """Harness's own simulation: full state after each day."""
        x, st, out = {}, (self.start, 0, 0, False), []
        for n, b in enumerate(route, 1):
            x[n] = b
            st = self.advance(n, b, x, st)
            out.append(st)
        return out

    def run(self, route):
        return [st[:2] for st in self.play(route)]

    def final(self, route):
        return self.final_of(self.play(route)[-1])


# ------------------------------------------------------------- sweeps
def explore(book, fixed=None):
    """Exact walk over all 2^30 routes, merging identical states.

    A state is (spendable, points, reserve, broken, open link choices,
    Day-1 choice). Handles path-dependent rules (the Millionaire deposit and
    savings break) as well as linked days. Returns (final states with counts,
    lowest spendable balance after each day).
    """
    fixed = fixed or {}
    states = {(book.start, 0, 0, False, (), None): 1}
    lows = []
    for n in range(1, 31):
        nxt = defaultdict(int)
        for (c, p, res, br, xs, d1), k in states.items():
            x = dict(xs)
            for b in (0, 1):
                if fixed.get(n, b) != b:
                    continue
                x2 = {**x, n: b}
                c2, p2, res2, br2 = book.advance(n, b, x2, (c, p, res, br))
                open_ = tuple(sorted((d, v) for d, v in x2.items()
                                     if d in book.links and book.links[d] > n))
                nxt[(c2, p2, res2, br2, open_, b if n == 1 else d1)] += k
        states = nxt
        lows.append(min(st[0] for st in states))
    return states, lows


def sweep(book, fixed=None):
    """Exact distribution of (final total, points) over all routes."""
    states, _ = explore(book, fixed)
    dist = defaultdict(int)
    for st, k in states.items():
        dist[book.final_of(st[:4])] += k
    return dist


def greedy(book, key):
    route, x = [], {}
    for n in range(1, 31):
        b = max((0, 1), key=lambda b: key(book.step(n, b, {**x, n: b})))
        x[n] = b
        route.append(b)
    return route


def strategies(book):
    return {
        'Always A': [0] * 30,
        'Always B': [1] * 30,
        'Alternating (A first)': [0, 1] * 15,
        'Alternating (B first)': [1, 0] * 15,
        'Always cheapest': greedy(book, lambda vs: (vs[0], vs[1])),
        'Always generous': greedy(book, lambda vs: (vs[1], vs[0])),
    }


# ------------------------------------------------------------- PDF helpers
def page_text(doc, printed):
    return doc[printed - 1].get_text()  # interior: PDF index = printed - 1


def footer_number(page):
    words = page.get_text('words')
    nums = [w[4] for w in words if w[1] > 730 and w[0] > 500 and w[4].isdigit()]
    return int(nums[0]) if nums else None


def pages_with(doc, label):
    """Printed page numbers whose running head (second text line) is `label`."""
    out = []
    for i in range(doc.page_count):
        L = doc[i].get_text().splitlines()
        if len(L) > 1 and L[1].strip().startswith(label):
            out.append(i + 1)
    return out


def parse_outcomes(doc, book):
    """Read the worded outcome boxes (P9 layout: 'If you chose A, <amount>.'
    then '<points>.' with an optional ' Read the note.').
    {(day, 'A'|'B'): (cash change as signed int, points, linked)}"""
    out = {}
    for printed in pages_with(doc, 'Outcome guide'):
        lines = [ln.strip() for ln in page_text(doc, printed).splitlines()]
        day = None
        for i, ln in enumerate(lines):
            m = re.match(r'Day (\d+): ', ln)
            if m:
                day = int(m.group(1))
                continue
            m = re.match(r'If you chose ([AB]), (.*)$', ln)
            if not (m and day) or i + 1 >= len(lines):
                continue
            amt, pts = m.group(2), lines[i + 1]
            linked = pts.endswith('Read the note.')
            a = re.match(r'you (spend|take in|lock) \$?([\d,]+)', amt)
            if a:
                v = int(a.group(2).replace(',', ''))
                v = v if a.group(1) == 'take in' else -v
            elif amt.endswith('stays the same.'):
                v = 0
            else:
                continue
            q = re.match(r'You gain (\d+) ', pts)
            if q:
                pv = int(q.group(1))
            elif re.search(r'stays the same\.', pts):
                pv = 0
            else:
                continue
            out[(day, m.group(1))] = (v, pv, linked)
    return out


# P6: every internal page reference, classified by the words around it.
# Each rule: (pattern, allowed running heads). Rules are tried on the clause
# holding the reference, then the words after it, then the whole sentence.
REF_RULES = [
    (r'answers', ('Outcome guide', 'Check your route', 'Route check')),
    (r'[Ll]edgers?\b|last row|writing space', ('Daily ledger', 'Ledger')),
    (r'outcome guide|[Ff]ind the day|Result on', ('Outcome guide',)),
    (r'days are on|[Ee]ach day on|decisions', ('Day ',)),
    (r'both routes|two routes', ('Two routes',)),
    (r'compare your route|[Ss]ample routes', ('Check your route', 'Route check')),
    (r'words|terms', ('Reference',)),
    (r'report|pitch|separate until', ('Board report', 'Speaking challenge', 'Final challenge')),
    (r'practice', ('Practice',)),
    (r'goals on', ('The story',)),
]
FRONT = ('The story', 'How to play', 'Rules', 'Practice')
REF_PAT = re.compile(r'pages? (\d+)(?:\s*(?:to|\u2013|-)\s*(\d+))?'
                     r'((?:(?:,? and|, or page) \d+(?:\s*(?:to|\u2013|-)\s*\d+)?)*)')


def head_of(doc, printed):
    L = doc[printed - 1].get_text().splitlines()
    return L[1].strip() if printed > 1 and len(L) > 1 else 'Title page'


def resolve_refs(text, doc):
    """[(snippet, problem or None)] for every page reference in text."""
    flat = ' '.join(text.split())
    out, prev = [], 0
    for m in REF_PAT.finditer(flat):
        dot = flat.rfind('. ', 0, m.start())
        sent = max(dot + 2 if dot >= 0 else 0, prev)
        pre, post = flat[sent:m.start()], flat[m.end():m.end() + 45]
        prev = m.end()
        ranges = [(int(m.group(1)), int(m.group(2) or m.group(1)))]
        ranges += [(int(a), int(b or a)) for a, b in
                   re.findall(r'(\d+)(?:\s*(?:to|\u2013|-)\s*(\d+))?', m.group(3) or '')]
        snippet = (pre[-40:] + m.group(0)).strip()
        if ranges[0][0] == 1:
            allowed = ('Title page',) + FRONT
        else:
            # nearest clause first, then the rest of the sentence after the
            # reference, then the whole sentence before it
            clause = pre[pre.rfind(', ') + 2:] if ', ' in pre else pre
            post = post.split('. ')[0]
            allowed = next((h for ctx in (clause, post, pre) for pat, h in REF_RULES
                            if re.search(pat, ctx)), None)
        if not allowed:
            out.append((snippet, 'cannot tell what this reference points to'))
            continue
        bad = [f'p.{n} is "{head_of(doc, n) if 1 <= n <= doc.page_count else "missing"}"'
               for a, b in ranges for n in range(a, b + 1)
               if not (1 <= n <= doc.page_count and head_of(doc, n).startswith(allowed))]
        out.append((snippet, ', '.join(bad) or None))
    return out


# ------------------------------------------------------------- checks
class Report:
    def __init__(self):
        self.fails, self.lines = 0, []

    def check(self, ok, msg):
        self.lines.append(('PASS ' if ok else 'FAIL ') + msg)
        self.fails += not ok
        return ok

    def info(self, msg):
        self.lines.append('     ' + msg)

    def head(self, msg):
        self.lines.append('\n## ' + msg)


def verify(book, R):
    doc = pymupdf.open(book.pdf)
    R.head(f'{book.name}: data and model')
    R.check(all(len(d) == len(book.D[0]) for d in book.D),
            f'30 days, {len(book.D[0])} fields each')
    if book.name != 'CEO':
        same = all((ROOT / 'Millionaire/Source' / f).read_bytes() ==
                   (ROOT / 'President/Source' / f).read_bytes() for f in ('model.py', 'produce.py'))
        R.check(same, 'Millionaire and President share byte-identical model.py and produce.py')
        r0 = [0, 1] * 15
        R.check(book.final(r0) == book.mod.final_total(r0), 'harness final total matches model.final_total()')
    for label, r in [('Always A', [0] * 30), ('Always B', [1] * 30), ('Alternating', [0, 1] * 15)]:
        R.check(book.run(r) == book._sim(r),
                f'harness simulation matches the book\'s own model ({label})')

    # 1. Outcome guide vs data ------------------------------------------
    R.head(f'{book.name}: outcome guide vs source data')
    shown = parse_outcomes(doc, book)
    R.check(len(shown) == 60, f'parsed {len(shown)}/60 outcome entries')
    bad_val, bad_star = [], []
    for n in range(1, 31):
        for b, L in enumerate('AB'):
            base = book.step(n, b, defaultdict(int))  # earlier choices = A, i.e. base
            # the guide prints the raw data value, before link adjustment
            raw = book.D[n - 1][6 + b] if book.name == 'CEO' else book.D[n - 1][7 + b]
            rv, rs = map(int, raw.replace(MINUS, '-').split(','))
            rv = rv if book.name == 'CEO' else -rv
            varies = len({book.step(n, b, {k: v for k in range(1, 31)})[0] for v in (0, 1)}) > 1
            got = shown.get((n, L))
            if not got or got[:2] != (rv, rs):
                bad_val.append(f'Day {n}{L}: guide {got and got[:2]} vs data {(rv, rs)}')
            if got and got[2] != varies:
                bad_star.append(f'Day {n}{L}: star={got[2]} but linked={varies}')
    R.check(not bad_val, 'every printed A/B value equals the source data' +
            (': ' + '; '.join(bad_val) if bad_val else ''))
    R.check(not bad_star, '"check the note" appears exactly on options the model adjusts' +
            (': ' + '; '.join(bad_star) if bad_star else ''))

    # 2. Route table vs model -------------------------------------------
    R.head(f'{book.name}: route table vs model')
    rp = pages_with(doc, 'Route check') + pages_with(doc, 'Check your route')
    text = page_text(doc, rp[0]) if rp else ''
    cells = re.findall(r'^\$?([\d,]+), (\d+) \w+$', text, re.M)
    cells = [(int(a.replace(',', '')), int(b)) for a, b in cells]
    want = []
    for r in ([0] * 30, [1] * 30, [0, 1] * 15):
        rr = book.run(r)
        want += [rr[d - 1] for d in (5, 10, 15, 20, 25, 30)]
    R.check(cells == want, f'all 18 route-table cells match the model ({len(cells)} parsed)')

    # 3. Narrative numbers on p.51 ---------------------------------------
    R.head(f'{book.name}: hand-written narrative that depends on the data')
    finals = {k: book.final(r) for k, r in
              [('Always A', [0] * 30), ('Always B', [1] * 30), ('Alternating', [0, 1] * 15)]}
    winners = {k for k, (c, p) in finals.items() if book.win(c, p)}
    flat = ' '.join(text.split())
    claimed = set(re.findall(r'(Always A|Always B|Alternating) (?:clears|meets|hits) both', flat))
    if book.name == 'CEO':
        R.info('CEO p.51 has no "which route wins" sentence.')
        a5 = [book.step(n, 0, {})[0] for n in range(1, 6)]
        R.check(f'pays ${-a5[0]:,}, ${-a5[1]:,}, ${-a5[2]:,}, ${-a5[3]:,} and ${-a5[4]:,}' in flat
                and f'leaves ${book.run([0]*30)[4][0]:,}' in flat
                and f'to {book.run([0]*30)[4][1]}.' in flat,
                'worked all-A example (Days 1-5) matches data')
    else:
        R.check(claimed == winners,
                f'"which route meets both" sentence: text says {sorted(claimed)}, '
                f'model says {sorted(winners)}')
        for k, (c, p) in finals.items():
            ok = (str(c) in flat.replace(',', '') or f'{c:,}' in flat or f'${c},000' in flat
                  or f'${c:,},000' in flat or f'{c // 1000:,},{c % 1000:03d},000' in flat)
            R.check(ok and str(p) in flat or (book.mod.M and ok),
                    f'{k} final ({c}, {p}) appears in the narrative')
    # Teaching-guide worked examples that use model numbers
    if book.name == 'CEO':
        tA, tB = book.step(15, 0, {})[0], book.step(15, 1, {})[0]
        sA = book.step(23, 0, {15: 0})[0]
        sA_after_B = book.step(23, 0, {15: 1})[0]
        hB = book.step(23, 1, {15: 0})[0]
        R.info(f'Guide example Days 15/23 (model): train {tA}, helper {tB}, '
               f'rush after A {sA}, after B {sA_after_B}, pickup {hB}')
        g = pymupdf.open(ROOT / 'CEO/Etsy/Teaching-Guide-and-Replay-Sheets.pdf')[1].get_text()
        g = ' '.join(g.split())
        R.check(f'training costs ${-tA}' in g and f'helper costs ${-tB}' in g,
                'teaching guide Days 15/23 costs match data (hand-written text)')

    # 4. Strategy analysis (P1/P4 target state) -------------------------
    R.head(f'{book.name}: strategy analysis ({book.win_text})')
    for k, r in strategies(book).items():
        c, p = book.final(r)
        R.info(f'{k:24s} final {book.money_fmt(c):>9s} / {p:3d} {book.points_name}'
               f'   wins both: {"YES" if book.win(c, p) else "no"}')
    pure_winners = [k for k, r in strategies(book).items() if book.win(*book.final(r))]
    R.check(not pure_winners, 'no pure rule satisfies both win conditions'
            + (f' (winners: {", ".join(pure_winners)})' if pure_winners else ''))
    dist = sweep(book)
    total = sum(dist.values())
    R.check(total == 2 ** 30, f'exact sweep covers {total:,} routes')
    win_routes = sum(k for (c, p), k in dist.items() if book.win(c, p))
    R.check(win_routes > 0, f'some route meets both: {win_routes:,} routes '
            f'({100 * win_routes / total:.2f}%)')
    cmax = max(dist, key=lambda cp: (cp[0], cp[1]))
    pmax = max(dist, key=lambda cp: (cp[1], cp[0]))
    R.check(not book.win(*cmax),
            f'cash-max route misses the points target: best cash {book.money_fmt(cmax[0])} '
            f'with {cmax[1]} {book.points_name}')
    R.check(not book.win(*pmax),
            f'points-max route misses the money target: best {book.points_name} {pmax[1]} '
            f'with {book.money_fmt(pmax[0])}')
    if book.gates:
        gates, book.gates = book.gates, {}
        nogate = sweep(book)
        book.gates = gates
        best = max((c for (c, p), k in nogate.items() if p >= book.mod.TARGET[1]), default=None)
        R.check(best is not None and not book.win(best, book.mod.TARGET[1]),
                f'trust gates decide the game: without them the best route with enough '
                f'trust reaches only {book.money_fmt(best)}, so every winner needs a bonus')
        R.info('gates: ' + ', '.join(f'Day {d} needs {t} trust for +${b:,}'
                                     for d, (t, b) in sorted(gates.items())))
    states, lows = explore(book)
    R.check(min(lows) >= 0, f'spendable cash never stays below zero: lowest '
            f'{book.money_fmt(min(lows))} (day {lows.index(min(lows)) + 1})')
    if book.savings:
        n = defaultdict(int)
        for st, k in states.items():
            n[(st[5], st[3])] += k
        half = 2 ** 29
        a_br, b_br = n[(0, True)], n[(1, True)]
        R.info(f'savings broken: {100 * a_br / half:.1f}% of Day-1 A routes, '
               f'{100 * b_br / half:.1f}% of Day-1 B routes')
        # For the same Days 2-30, A beats B unless A's savings break (B with
        # 100 more spendable breaks only on a subset of those routes).
        R.check(0 < a_br - b_br < half,
                f'Day-1 choice is a real trade-off: A ends ahead on '
                f'{100 * (half - a_br) / half:.1f}% of routes, B ahead on '
                f'{100 * (a_br - b_br) / half:.1f}%')
        wa = sum(k for st, k in states.items() if st[5] == 0 and book.win(*book.final_of(st[:4])))
        wb = sum(k for st, k in states.items() if st[5] == 1 and book.win(*book.final_of(st[:4])))
        R.check(wa > 0 and wb > 0, f'both Day-1 choices can still win: A {100 * wa / half:.1f}% '
                f'of its routes, B {100 * wb / half:.1f}%')

    # 5. Page numbers and cross-references ------------------------------
    R.head(f'{book.name}: page numbers and cross-references')
    bad = [(i + 1, footer_number(doc[i])) for i in range(1, doc.page_count)
           if footer_number(doc[i]) not in (i + 1, None)]
    R.check(not bad, 'every printed footer number equals its page position'
            + (f': {len(bad)} wrong, e.g. ' + ', '.join(f'page {a} prints {b}' for a, b in bad[:4])
               if bad else ''))
    bad = []
    for n in range(1, 31):
        t = page_text(doc, n + 4)
        m = re.search(r'Result on page (\d+)', t)
        if not m or f'Day {n}: ' not in page_text(doc, int(m.group(1))):
            bad.append(f'Day {n} -> p.{m and m.group(1)}')
        m = re.search(r'Ledger on page (\d+), or page (\d+) on a second try', ' '.join(t.split()))
        for g in (1, 2):
            lp = page_text(doc, int(m.group(g))) if m else ''
            rng = re.search(r'Days (\d+) to (\d+)', lp)
            if not rng or not int(rng.group(1)) <= n <= int(rng.group(2)) or 'ledger' not in lp.lower():
                bad.append(f'Day {n} ledger {g} -> p.{m and m.group(g)}')
    R.check(not bad, 'each day page\'s guide and ledger reference lands on the right page'
            + (': ' + ', '.join(bad) if bad else ''))
    # P9: guide reflow and second ledger ------------------------------
    R.head(f'{book.name}: outcome guide reflow and second ledger (P9)')
    gp = pages_with(doc, 'Outcome guide')
    per = [len(re.findall(r'^Day \d+: ', page_text(doc, g), re.M)) for g in gp]
    R.check(len(gp) == 6 and all(5 <= k <= 6 for k in per),
            f'outcome guide on {len(gp)} pages ({gp[0] if gp else "?"} to {gp[-1] if gp else "?"}), days per page {per}')
    led = pages_with(doc, 'Daily ledger') + pages_with(doc, 'Ledger')
    sets = {}
    for lp in sorted(set(led)):
        head = doc[lp - 1].get_text().splitlines()[1]
        rng = re.search(r'Days (\d+) to (\d+)', page_text(doc, lp))
        sets.setdefault(head, []).append((int(rng.group(1)), int(rng.group(2))))
    full = [h for h, r in sets.items() if sorted(r) == [(1, 10), (11, 20), (21, 30)]]
    R.check(len(full) == 2, f'two complete ledger sets for Days 1 to 30: {sorted(sets)}')
    R.check(bool(pages_with(doc, 'Two routes')), 'a page compares the two routes')
    R.check(doc.page_count == 52, f'page count unchanged for spine and pricing: {doc.page_count}')
    # P6: every page reference in the book, its teacher guide and its package text
    folder = book.pdf.parent.parent
    sources = {'interior p.%d' % (i + 1): doc[i].get_text() for i in range(doc.page_count)}
    guide = next(folder.glob('Etsy/Teach*.pdf'))
    g = pymupdf.open(guide)
    sources.update({f'{guide.name} p.{i + 1}': g[i].get_text() for i in range(2)})
    sources.update({p.relative_to(folder).as_posix(): p.read_text(encoding='utf-8')
                    for p in folder.rglob('*.txt') if 'Source' not in p.parts})
    total, wrong = 0, []
    for where, txt in sources.items():
        for snip, prob in resolve_refs(txt, doc):
            total += 1
            if prob:
                wrong.append(f'{where}: "{snip}" -> {prob}')
    R.check(total > 60 and not wrong, f'all {total} page references resolve to the right content'
            + (': ' + ' | '.join(wrong[:6]) if wrong else ''))
    etsy = pymupdf.open(book.etsy)
    same = etsy.page_count == doc.page_count and all(
        etsy[i].get_text() == doc[i].get_text() for i in range(doc.page_count))
    R.check(same, f'Etsy edition PDF page index = printed page (Etsy {etsy.page_count} pages, '
            f'interior {doc.page_count}, same text on every page)')
    cover = book.etsy.with_name(book.etsy.stem + '-Cover.pdf')
    R.check(cover.exists() and pymupdf.open(cover).page_count == 1,
            f'the color cover ships as its own one-page file ({cover.name})')
    # P10: final-gate checks ------------------------------------------
    R.head(f'{book.name}: final gate (P10)')
    k = 8 if book.name == 'CEO' else 9
    notes = {n: ' '.join(book.D[n - 1][k].split()) for n in range(1, 31)}

    def money(v):  # how the book writes an amount of v model units
        v = abs(v)
        if book.name == 'CEO':
            return [f'${v:,}']
        if book.mod.M:
            return [f'${v * 1000:,}', f'{v} units']
        return [str(v)]

    def says(note, v):
        return any(re.search(re.escape(t) + r'(?![\d,])', note) for t in money(v))

    # every linked option's note states the adjustment or the adjusted amount
    bad = []
    for early, late in book.links.items():
        for b in (0, 1):
            vals = {x: book.step(late, b, {early: x})[0] for x in (0, 1)}
            if vals[0] == vals[1]:
                continue
            diff = vals[1] - vals[0]
            if not (says(notes[late], diff) or all(says(notes[late], v) for v in vals.values())):
                bad.append(f'Day {late}{"AB"[b]} (after Day {early}: {vals[0]} or {vals[1]})')
    R.check(not bad, 'every linked note states the model adjustment on every day it applies'
            + (': ' + ', '.join(bad) if bad else ''))
    # day-to-day references in the notes are exactly the model links
    pairs = {frozenset(p) for p in book.links.items()}
    bad = []
    for n, note in notes.items():
        for x in {int(x) for x in re.findall(r'Days? (\d+)', note)} - {n}:
            if frozenset((n, x)) not in pairs:
                bad.append(f'Day {n} note names Day {x}')
    for n in {d for p in pairs for d in p}:
        partner = next(d for p in pairs if n in p for d in p if d != n)
        if f'Day {partner}' not in notes[n]:
            bad.append(f'Day {n} note never names its linked Day {partner}')
    R.check(not bad, f'day references in the notes match the {len(pairs)} linked pairs both ways'
            + (': ' + ', '.join(bad) if bad else ''))
    # sentences elsewhere that tie two days together must name a linked pair
    other = [page_text(doc, i) for i in range(1, doc.page_count + 1)
             if not head_of(doc, i).startswith(('Outcome guide', 'Day '))]
    other += [g[i].get_text() for i in range(2)]
    bad, seen = [], 0
    for txt in other:
        for sent in re.split(r'(?<=[.?!])\s', ' '.join(txt.split())):
            ds = [int(x) for x in re.findall(r'\b(\d+)\b', ' '.join(re.findall(r'Days? \d+(?:(?:,| and| or) \d+)*', sent)))]
            if len(set(ds)) == 2 and re.search(r'[Rr]ecalculat|[Cc]onnect|together|changes?|linked', sent):
                seen += 1
                if frozenset(ds) not in pairs:
                    bad.append(sent[:70])
    R.check(not bad, f'{seen} sentences outside the guide that link two days name a real linked pair'
            + (': ' + ' | '.join(bad) if bad else ''))
    if book.gates:
        bad = [f'Day {d}' for d, (th, bonus) in book.gates.items()
               if not (re.search(rf'\b{th}\b', notes[d]) and f'${bonus:,}' in notes[d])]
        R.check(not bad, 'each trust gate\'s threshold and bonus are stated on its day '
                + ', '.join(f'(Day {d}: {th} trust, ${b:,})' for d, (th, b) in sorted(book.gates.items()))
                + (': missing on ' + ', '.join(bad) if bad else ''))
    # glossary terms are used in the book outside the glossary page
    wp = pages_with(doc, 'Reference')[0]
    heads = [sp['text'] for bl in doc[wp - 1].get_text('dict')['blocks'] for ln in bl.get('lines', [])
             for sp in ln['spans'] if 17 < sp['size'] < 20]
    rest = ' '.join(page_text(doc, i) for i in range(1, doc.page_count + 1) if i != wp).lower()
    rest = ' '.join(rest.split())
    terms = [t.strip() for h in heads for t in re.split(r',| and ', h) if t.strip()]
    unused = [t for t in terms if t.lower().rstrip('s') not in rest]  # 'variable costs' matches 'variable cost'
    R.check(len(terms) >= 5 and not unused, f'every glossary term ({len(terms)}) is used outside the glossary'
            + (': unused ' + ', '.join(unused) if unused else ''))
    # mechanics the game uses are explained on the rules page
    mech = {'CEO': ['trust', 'bill', 'ledger', 'outcome guide', 'Days 20 and 29'],
            'Millionaire': ['savings', 'impact', 'bill', 'deposit', 'break your savings', 'fee', 'units'],
            'President': ['credits', 'voice', 'ledger', 'guide']}[book.name if book.name == 'CEO' else
                                                                ('Millionaire' if book.mod.M else 'President')]
    rules = ' '.join(page_text(doc, 3).split())
    R.check(all(m in rules for m in mech), f'rules page explains every mechanic: {", ".join(mech)}'
            + (': missing ' + ', '.join(m for m in mech if m not in rules) if not all(m in rules for m in mech) else ''))
    # AI-content disclosure present and current in both store packages
    kdp = next(folder.glob('*/Submission.txt')).read_text(encoding='utf-8')
    etsy_txt = (folder / 'Etsy/Listing.txt').read_text(encoding='utf-8')
    R.check(re.search(r'AI|generated', kdp) and 'Kling' in kdp and 'cover' in kdp,
            'KDP disclosure covers AI text and images and names the cover redraw')
    R.check(bool(re.search(r'[Gg]enerative AI', etsy_txt)), 'Etsy listing carries the AI disclosure')
    R.check(all(f.exists() for f in (book.etsy, book.etsy.with_name(book.etsy.stem + '-Cover.pdf'), guide,
                                     book.pdf, folder / ('Amazon-KDP' if book.name == 'CEO' else 'KDP') / 'Wrap.pdf')),
            'every deliverable PDF exists (KDP interior and wrap, Etsy book, cover and teacher pack)')
    # Human-style pass ---------------------------------------------------
    R.head(f'{book.name}: human style')
    marks = {'spaced slash': r'\s/\s', 'checkbox': r'\[\s*\]', 'minus sign': MINUS,
             'star marker': r'\*', 'times sign': '\u00d7', 'equals sign': '=', 'en dash': '\u2013',
             'em dash': '\u2014', 'semicolon': ';'}
    hits = []
    for i in range(doc.page_count):
        txt = doc[i].get_text().replace('Ages 9\u201313', '')  # the age band keeps its en dash
        for k, pat in marks.items():
            if re.search(pat, txt):
                hits.append(f'p.{i + 1} {k}')
    R.check(not hits, 'no machine-style symbols left in the interior'
            + (': ' + ', '.join(hits[:8]) if hits else ''))
    caps = [i + 1 for i in range(doc.page_count)
            if any(len(ln) > 12 and ln.isupper() and ' ' in ln for ln in doc[i].get_text().splitlines()[:3])]
    R.check(not caps or caps == [1], f'running heads are in sentence or title case (all-caps on pages {caps})')
    rel = book.src.relative_to(ROOT).as_posix()
    old = subprocess.run(['git', '-C', str(ROOT), 'show', f'{STYLE_BASE}:{rel}'],
                         capture_output=True, text=True).stdout.splitlines()
    nf = 8 if book.name == 'CEO' else 9
    num = re.compile(r'\d+(?:,\d{3})*(?:\.\d+)?')
    new_nums = []
    for n, (o, d) in enumerate(zip(old, book.D), 1):
        allowed = {x.replace(',', '') for x in num.findall(o)}
        extra = [x for x in num.findall(d[nf]) if x.replace(',', '') not in allowed]
        if extra:
            new_nums.append(f'Day {n}: {extra}')
    R.check(len(old) == 30 and not new_nums,
            f'rewritten notes add no number absent from the pre-rewrite day ({STYLE_BASE})'
            + (': ' + '; '.join(new_nums) if new_nums else ''))
    # Age band (P7) ------------------------------------------------------
    folder = book.pdf.parent.parent
    texts = {p.relative_to(ROOT).as_posix(): p.read_text(encoding='utf-8')
             for p in folder.rglob('*.txt') if 'Source' not in p.parts}
    texts['Etsy PDF and cover'] = ''.join(pg.get_text() for f in (book.etsy, book.etsy.with_name(book.etsy.stem + '-Cover.pdf')) for pg in pymupdf.open(f))
    texts['KDP wrap'] = ''.join(pg.get_text() for pg in pymupdf.open(
        folder / ('Amazon-KDP' if book.name == 'CEO' else 'KDP') / 'Wrap.pdf'))
    found, wrong = 0, []
    for k, txt in texts.items():
        flat = ' '.join(txt.split())
        for m in re.finditer(r'\b[Aa]ges?\s+(\d+)\s*(?:\u2013|-|to)\s*(\d+)', flat):
            found += 1
            if (m.group(1), m.group(2)) != AGE_BAND:
                wrong.append(f'{k}: {m.group(0)}')
        if re.search(r'\bteens?\b|young adult', flat, re.I):
            wrong.append(f'{k}: teen or young-adult wording')
    R.check(found > 0 and not wrong, f'age band is {AGE_BAND[0]} to {AGE_BAND[1]} everywhere '
            f'({found} mentions across book, cover and package text)'
            + (': ' + '; '.join(wrong[:6]) if wrong else ''))


def main(argv):
    names = argv or ['CEO', 'Millionaire', 'President']
    R = Report()
    for name in names:
        verify(Book(name), R)
    print('\n'.join(R.lines))
    print(f'\n{R.fails} check(s) failed.')
    return 1 if R.fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
