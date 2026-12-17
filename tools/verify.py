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
  4. sweeps EVERY route exactly (2^30, via per-link-group DP) and reports
     which pure strategies and how many routes meet both win conditions,
  5. checks printed page numbers and day-page cross-references.

Exit code is 0 only if every check passes.
"""
import importlib.util
import re
import sys
from collections import defaultdict
from itertools import product
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[1]
MINUS = '\u2212'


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
            self.etsy = ROOT / 'CEO/Etsy/If-You-Were-the-CEO.pdf'
            self._step = lambda n, b, x: m.value(n, b, x)
            self._sim = lambda r: m.sim(''.join(map(str, r)))
            self.bill = lambda n: 1000 if n % 5 == 0 else 0
            self.reserve = lambda r: 0
            # Board: "Finish with more cash than you started with and earn
            # at least 40 trust points."  (prose only, CEO p.2)
            self.win = lambda cash, pts: cash > 10000 and pts >= 40
            self.win_text = 'cash > $10,000 and trust >= 40'
            self.money_fmt = lambda v: f'${v:,}'
        else:
            m = load_module(name, 'model.py')
            self.mod, self.D = m, m.D
            self.links = dict(m.links)
            self.points_name = 'impact' if m.M else 'voice'
            self.pdf = ROOT / name / 'KDP/Interior.pdf'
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
                self.reserve = lambda r: 400 if r[0] == 0 else 300
                self.win_text = 'cash + reserve >= {} units and impact >= {}'
            else:
                self.start = 240
                self.bill = lambda n: 0
                self.reserve = lambda r: 0
                self.win_text = 'credits >= {} and voice >= {}'
            # Win targets live in the model (since P1).
            T = m.TARGET
            self.win = lambda cash, pts: cash >= T[0] and pts >= T[1]
            self.win_text = self.win_text.format(*T)
            self.money_fmt = lambda v: f'{v:,}'
        assert len(self.D) == 30, f'{name}: expected 30 days, got {len(self.D)}'

    def step(self, n, b, x):
        return self._step(n, b, x)

    def run(self, route):
        """Harness's own simulation: list of (spendable, points) per day."""
        x, cash, pts, out = {}, self.start, 0, []
        for n, b in enumerate(route, 1):
            x[n] = b
            v, s = self.step(n, b, x)
            cash += v - self.bill(n)
            pts += s
            out.append((cash, pts))
        return out

    def final(self, route):
        cash, pts = self.run(route)[-1]
        return cash + self.reserve(route), pts

    # Groups of days whose outcomes interact: each link pair, plus singles.
    def groups(self):
        later = set(self.links.values())
        gs = []
        for n in range(1, 31):
            if n in later:
                continue
            gs.append((n, self.links[n]) if n in self.links else (n,))
        return gs

    def group_options(self, g):
        """[(choices, cash contribution to FINAL total, points)]"""
        opts = []
        for combo in product((0, 1), repeat=len(g)):
            x, cash, pts = {}, 0, 0
            for day, b in zip(g, combo):
                x[day] = b
                v, s = self.step(day, b, x)
                cash += v
                pts += s
            if 1 in g and self.reserve([0]) != self.reserve([1]):
                cash += self.reserve([combo[g.index(1)]])
            opts.append((dict(zip(g, combo)), cash, pts))
        return opts


# ------------------------------------------------------------- sweeps
def sweep(book, fixed=None):
    """Exact distribution of (final total, points) over all 2^30 routes."""
    fixed = fixed or {}
    bills = sum(book.bill(n) for n in range(1, 31))
    dist = {(book.start - bills, 0): 1}
    for g in book.groups():
        opts = [o for o in book.group_options(g)
                if all(o[0].get(d, v) == v for d, v in fixed.items())]
        nd = defaultdict(int)
        for (c, p), k in dist.items():
            for _, dc, dp in opts:
                nd[(c + dc, p + dp)] += k
        dist = nd
    return dist


def min_spendable(book):
    """Exact worst-case spendable balance at the end of each day."""
    worst = []
    for n in range(1, 31):
        total = book.start - sum(book.bill(i) for i in range(1, n + 1))
        for g in book.groups():
            g_in = tuple(d for d in g if d <= n)
            if not g_in:
                continue
            vals = []
            for combo in product((0, 1), repeat=len(g_in)):
                x, c = {}, 0
                for d, b in zip(g_in, combo):
                    x[d] = b
                    c += book.step(d, b, x)[0]
                vals.append(c)
            total += min(vals)
        worst.append(total)
    return worst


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


def parse_outcomes(doc, book):
    """{(day, 'A'|'B'): (cash change as signed int, points, starred)}"""
    out = {}
    for printed in range(41, 51):
        lines = page_text(doc, printed).splitlines()
        day = None
        for ln in lines:
            m = re.match(r'DAY (\d\d)\s', ln)
            if m:
                day = int(m.group(1))
                continue
            m = re.match(r'([AB])\s+([+' + MINUS + r'])\$?([\d,]+)\s+/\s+\+(\d+) \w+( \*)?$', ln)
            if m and day:
                sign = -1 if m.group(2) == MINUS else 1
                out[(day, m.group(1))] = (sign * int(m.group(3).replace(',', '')),
                                          int(m.group(4)), bool(m.group(5)))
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
    R.head(f'{book.name}: outcome guide (printed pp. 41-50) vs source data')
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
    R.check(not bad_star, 'stars (*) appear exactly on options the model adjusts' +
            (': ' + '; '.join(bad_star) if bad_star else ''))

    # 2. Route table vs model -------------------------------------------
    R.head(f'{book.name}: route table (printed p. 51) vs model')
    text = page_text(doc, 51)
    cells = re.findall(r'^\$?([\d,]+)\s+/\s+(\d+)$', text, re.M)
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
                and f'= {book.run([0]*30)[4][1]}.' in flat,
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
    worst = min_spendable(book)
    R.info(f'worst-case spendable balance over all routes: {book.money_fmt(min(worst))} '
           f'(day {worst.index(min(worst)) + 1})')
    if book.name == 'Millionaire':
        a, b = sweep(book, {1: 0}), sweep(book, {1: 1})
        R.check(set(a) != set(b),
                'Day-1 reserve choice changes reachable final outcomes '
                f'({"identical" if set(a) == set(b) else "different"} outcome sets)')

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
        m = re.search(r'(?:RESULTS|GUIDE)\s+/\s+p\. (\d+)', t)
        if not m or f'DAY {n:02d}' not in page_text(doc, int(m.group(1))):
            bad.append(f'Day {n} -> p.{m and m.group(1)}')
        m = re.search(r'Ledger p\. (\d+)', t)
        lp = page_text(doc, int(m.group(1))) if m else ''
        rng = re.search(r'Days (\d+)\D(\d+)', lp)
        if not rng or not int(rng.group(1)) <= n <= int(rng.group(2)):
            bad.append(f'Day {n} ledger -> p.{m and m.group(1)}')
    R.check(not bad, 'each day page\'s guide and ledger reference lands on the right page'
            + (': ' + ', '.join(bad) if bad else ''))
    etsy = pymupdf.open(book.etsy)
    R.check(etsy.page_count == doc.page_count,
            f'Etsy edition PDF page index = printed page (Etsy {etsy.page_count} pages, '
            f'interior {doc.page_count}; cover adds {etsy.page_count - doc.page_count})')
    refs = sum(len(re.findall(r'\bp(?:age|ages|\.)\s*\d+', d.get_text())) for d in doc)
    R.info(f'{refs} internal page references in the interior (full resolution is P6)')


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
