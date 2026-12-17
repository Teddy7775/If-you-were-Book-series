from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
import fitz
for n,f in [('B','barlow-condensed/BarlowCondensed_700Bold'),('R','inter/Inter_400Regular'),('S','inter/Inter_700Bold')]:pm.registerFont(TTFont(n,'/usr/share/fonts/truetype/artifacts/'+f+'.ttf'))
N='#131313';W='#FFFFFF';G='#EEEEEE';Y='#FFDA40';V='#242054'
def begin(f,w=612,h=792):
 global c
 c=canvas.Canvas(f+'.pdf',pagesize=(w,h),initialFontName='R');c.setTitle('If You Were the CEO');c.setAuthor("Teddy Nana")
def box(x,y,w,h,col=N):
 c.setFillColor(HexColor(col));c.rect(x,y,w,h,fill=1,stroke=0)
def t(y,s,z=13,f='R',x=54,col=N,w=504):
 c.setFont(f,z);c.setFillColor(HexColor(col));c.drawString(x,y,s)
 assert pm.stringWidth(s,f,z)<=w+1,s
def p(y,s,z=13,x=54,w=504,f='R',col=N):
 for a in simpleSplit(s,f,z,w):
  t(y,a,z,f,x,col,w);y-=z*1.41
 return y
def tr(y,s,z=13,f='R',col=N,right=558):
 t(y,s,z,f,right-pm.stringWidth(s,f,z),col)
from check import *
import os
os.chdir(Path(__file__).resolve().parent)
V='#08273B';Y='#FFBD34';T='#76E6D2'
def spot(i,x,y,w=90):c.drawImage('spot%d.png'%i,x,y,w,w)
def lines(y,n,step=30):
 for a in range(n):box(54,y-a*step,504,.65,'#888888')
def start(n,label,title):
 t(733,'If You Were the CEO',13,'B');tr(733,label,13,'B')
 box(54,719,504,2);t(660,title,35,'B');box(54,62,504,.8);t(43,'The Cardboard Arcade',10,'S');tr(43,str(n),11,'S')
def end():c.showPage()
def info(n,lab,title,items):
 start(n,lab,title);y=609
 for a,b in items:
  t(y,a,19,'B');y=p(y-25,b,12)-24
 assert y>=43,(n,y)
 end()
def front():
 box(0,0,612,792,V);t(730,'IF YOU WERE THE',38,'B',54,W)
 t(564,'CEO',202,'B',47,Y)
 t(651,'A 30-Day',25,'B',377,T,200);t(619,'Business Challenge',25,'B',377,W,210);t(587,'for Ages 9–13',25,'B',377,W,210)
 box(53,151,506,386,Y);c.drawImage('print.jpg',60,158,492,372,preserveAspectRatio=True)
 t(77,'TEDDY NANA',34,'B',54,W);tr(83,'$10,000 and 30 decisions',18,'B',Y)
begin('face');front();c.save()
s=52*.002252*72
begin('../Amazon-KDP/Wrap',1242+s,810);box(0,0,1242+s,810,V)
t(708,'THE KEYS ARE YOURS.',46,'B',60,Y);t(652,'THE RENT IS DUE.',46,'B',60,W)
p(586,'You and Jo have one month to turn an old print shop into a cardboard arcade. Then the ramp jams, a van arrives early and a rival opens next door.',17,60,475,'R',W)
p(425,'Do you hire a helper or let visitors take a number? Spend money training a backup or save it for later? Every day, you make the call.',16,60,475,'R',W)
p(276,'Track cash and trust. Check the math. Pitch your next move.',19,60,450,'S',T)
c.translate(621+s,9);front();c.save()
LED=(35,41);REP=38;GUIDE=44;ROUTE=50;CMP=51;WORDS=52
begin('../Amazon-KDP/Interior')
t(675,'IF YOU WERE THE',40,'B');t(515,'CEO',185,'B',48);spot(2,350,505,98)
t(456,'A 30-Day Business Challenge for Ages 9–13',26,'B')
box(54,416,504,3);t(360,'Teddy Nana',24,'S');p(269,'One empty shop. One teammate. A little red marble that refuses to roll straight.',16)
t(130,'Your arcade’s name',12,'S');lines(90,1);end()
start(2,'The story','The last roll of paper')
p(611,'Jo’s grandfather printed the town newspaper here. Now the presses are gone. All he left behind was a roll of paper, a box of marbles and a pencil line on the wall showing how tall Jo was at seven.',13)
p(508,'“Listen,” Jo says. A marble rattles down a cardboard tube and drops into a coffee tin. Two kids outside press their noses to the window. “Can we try?”',13)
p(408,'You have a month to make this place work. As chief executive officer, or CEO, you make the final calls. Jo builds the games with you. The neighborhood decides whether to come back.',13)
spot(4,57,181,98);spot(5,179,181,98);p(255,f'Your board sets two goals. Finish with at least ${TARGET[0]:,} in cash and earn at least {TARGET[1]} trust points.',12,303,249)
p(132,'This is a fictional simulation. No real money, purchases or online accounts are needed. Use a pencil, scratch paper and an optional calculator. Play alone or take turns as CEO.',10);end()
info(3,'How to play','Start with $10,000',[
('1. Open your books','You start with $10,000 and no trust points. The days are on pages 5 to 34, and your ledger is on pages 35 to 37, so keep a finger there. The board report and your pitch are on pages 38 to 40.'),
('2. Decide before you peek','Each day brings two offers, and each one is its own deal. Pick A or B before you look anything up. Jot down why, and have a go at the questions. Count only the costs and sales the page gives you. If it says forty people come, forty people come. The offer you turn down is your opportunity cost.'),
('3. See what happened','Look up the day in the outcome guide on pages 44 to 49 and copy the result into your ledger. A few days depend on something you chose earlier. When they do, the guide tells you exactly what to change. Once a result is in your ledger, leave it there.'),
('4. Pay the bills','Every fifth day, after the result, pay $1,000 for staff and power. That bill is on top of any rent or helpers you chose that day. Then carry your closing cash and trust to the next row.'),
('5. Play again','Trust points are made up for this game. You can’t spend them, but on Days 20 and 29 a high trust score brings in extra cash. When you finish, compare your route with page 50. A second ledger on pages 41 to 43 lets you play again, and page 51 compares your two routes.')])
info(4,'Practice only','The lemonade rehearsal',[
('Try the numbers','Imagine a practice stand sells 20 cups at $3 each. The ingredients cost $1 per cup. The stand also pays $15 for a table. What is left?'),
('Count the money coming in','Twenty cups at $3 each bring in $60. The ingredients are a variable cost of $1 a cup, so $20 in all. Take away the ingredients and the $15 table, a fixed cost, and $25 is left.'),
('Check the break-even point','Each cup leaves $2 before the table fee. That $2 is its contribution per unit. Seven cups leave $14, which is short. Eight leave $16, enough to cover the $15. You must sell whole cups, so round up.'),
('Practice a billing day','Suppose your last balance was $9,000 and 6 trust. Today you gain $25 and 2 trust. It’s a bill day, so add the $25 and then pay $1,000. You finish with $8,025 and 8 trust.'),
('Now reset','Leave the practice stand behind. Your opening balance is $10,000 and 0 trust. For an extra challenge, solve each day without a calculator and explain what would make you change your mind.')])
icons=[0,4,1,8,2,3,5,3,8,3,4,5,2,4,5,3,1,8,6,4,3,4,6,1,7,8,6,2,7,0]
for n,(a,b,u,v,q,h,*_) in enumerate(D,1):
 start(n+4,f'Day {n}: '+['Opening the shop','Making sales','Adapting','Growing','Delivering','Finishing strong'][(n-1)//5],a)
 spot(icons[n-1],465,560,90);assert p(620,b,12,54,400)>511,n
 for i,desc in enumerate([u,v]):
  y=469-i*80;box(54,y,504,72,G);box(54,y,43,72);t(y+26,'AB'[i],22,'B',69,W)
  assert p(y+48,desc,11.5,110,434)>y-5,(n,desc)
 t(356,'My choice:   A   or   B',15,'B');t(356,'(circle one)',11,'R',214)
 tr(357,'Result on page '+str(GUIDE+(n-1)//5),11,'S')
 t(319,'Check the numbers',12,'S');p(298,h,11.5);lines(250,2,25)
 t(195,'Your decision',12,'S');p(174,q,11.5);lines(127,2,25)
 t(75,'Ledger on page %d, or page %d on a second try. '%(LED[0]+(n-1)//10,LED[1]+(n-1)//10)+('Then pay the $1,000 bill.' if n%5==0 else 'Update cash and trust.'),10,'S');end()
def ledger(base,route):
 for z in range(3):
  start(base+z,'Daily ledger, '+route,'Days %d to %d'%(1+z*10,10+z*10))
  t(619,'Open with $10,000 and zero trust.' if not z else 'Bring forward the last row from page '+str(base+z-1)+'.',12)
  t(582,'To close each day, start from yesterday’s cash. Add what you took in,',12,'S')
  t(565,'take away what you spent, pay any bill and add any trust bonus.',12,'S')
  t(545,'Then add today’s trust points to your running total.',12)
  box(54,505,504,32)
  for x,a in zip([59,104,166,258,327,433,497],['Day','Choice','In or out','Bill','Cash','Points','Trust']):t(516,a,10,'S',x,W)
  for r in range(10):
   n=z*10+r+1;y=505-38*(r+1)
   if n%5==0:box(54,y,504,38,G)
   t(y+14,str(n),11,'S',60);t(y+14,'$1,000' if not n%5 else '$0',10,'R',254);box(54,y,504,.6,'#888888')
  for x in [54,96,153,246,307,425,488,558]:box(x,125,.6,380,'#888888')
  t(87,'Double-check the two shaded rows before moving on.',10,'S');end()
def cmp():
 start(CMP,'Two routes','Compare your two months')
 p(622,'Fill in one column for each time you played. Then find the day where your two routes first split apart.',12)
 rows=['Closing cash','Profit or loss','Trust points',f'Reached ${TARGET[0]:,}?',f'Reached {TARGET[1]} trust points?','Trust bonus on Day 20?','Trust bonus on Day 29?','First day you chose differently']
 box(54,548,504,30)
 for x,h in [(62,'What to compare'),(326,'First route'),(446,'Second route')]:t(558,h,11,'S',x,W)
 for i,r in enumerate(rows):
  y=548-34*(i+1)
  if i%2:box(54,y,504,34,G)
  t(y+12,r,11,'R',62,w=250);box(54,y,504,.6,'#888888')
 for x in [54,318,438,558]:box(x,548-34*len(rows),.6,34*len(rows),'#888888')
 for k,q in enumerate(['Which single choice made the biggest difference? Give a number from each route.','Which route would you run for real, and why?']):
  y=244-86*k;t(y,q,11.5,'S');lines(y-32,2,26)
 end()
ledger(LED[0],'first route')
start(REP,'Board report','Did the arcade earn its keep?')
for i,(a,b) in enumerate([('Closing cash',f'Copy Day 30 after the final bill. Subtract $10,000 to find your profit. Did you reach ${TARGET[0]:,}?'),('Trust score',f'Copy your final points. How far above or below {TARGET[1]} did you finish?'),('The delayed effect','Pick one earlier choice that changed a later result. Include both day numbers.'),('The next month','Change one decision. Recalculate any linked day. How much difference did it make?')]):
 y=609-i*136;t(y,a,18,'B');p(y-23,b,11.5);lines(y-75,2,25)
end()
info(REP+1,'Board report','What did you build?',[
(f'${TARGET[0]:,} and {TARGET[1]} or more trust points','The board invites you back. Which decision would you keep even if a competitor copied your prices? Name a customer who benefited.'),
(f'${TARGET[0]:,} and fewer than {TARGET[1]} points','You earned money. Find a choice where you could have gained trust without giving up all your profit. Try Day 6 or Day 11.'),
(f'Under ${TARGET[0]:,} and {TARGET[1]} or more points','The community wants you to stay. Did your trust arrive in time for the bonuses on Days 20 and 29? Show the board one cost you could reduce.'),
(f'Under ${TARGET[0]:,} and fewer than {TARGET[1]} points','Jo puts the key on the table. “We can still learn from this.” Replay Days 1 and 25 together. What changed when you compared both bills?'),
('A final note from Jo','“Remember those two kids at the window? They brought their own game today. They want to know if we have a spare table.” What will you tell them?')])
start(REP+2,'Speaking challenge','Your 60-second pitch')
for i,a in enumerate(['Who came to your arcade, and what did they want?','Which game or service made them come back?','Give your cash result and trust score. Quote one decision as evidence.','Name one mistake and the change you would make.','Ask the board for one specific thing and explain how you would use it.']):
 y=603-i*105;t(y,a,12,'S');lines(y-35,2,27)
t(83,'Try it aloud. Ask a listener which number they remember.',11,'S');end()
ledger(LED[1],'second route')
def outcome(n,k):
 val,sco=map(int,D[n-1][6+k].replace('−','-').split(','))
 a='you spend $%s.'%format(-val,',') if val<0 else 'you take in $%s.'%format(val,',') if val else 'your cash stays the same.'
 b='Trust stays the same.' if not sco else 'You gain %d trust point%s.'%(sco,'s'*(sco>1))
 linked=len({value(n,k,{i:e for i in range(1,31)})[0] for e in (0,1)})>1
 return 'If you chose %s,'%'AB'[k],a,b+(' Read the note.' if linked else '')
for r in range(6):
 start(GUIDE+r,'Outcome guide','Days %d to %d'%(5*r+1,5*r+5))
 y=628
 for j in range(5):
  n=5*r+j+1;d=D[n-1]
  t(y,'Day %d: '%n+d[0],14,'B')
  for k in range(2):
   head,a,b=outcome(n,k);x=54+k*254
   box(x,y-38,246,30,G);t(y-20,head,10,'S',x+7,w=232);t(y-20,a,10,'R',x+11+pm.stringWidth(head,'S',10),w=232-4-pm.stringWidth(head,'S',10));t(y-33,b,10,'R',x+7,w=232)
  y=p(y-53,d[8],10)
  if n%5==0:t(y+1,'It’s a bill day, so pay $1,000 after this result.',10,'S');y-=13
  y-=11
 assert y>66,(r,y)
 end()
start(ROUTE,'Check your route','Three ways through the month')
p(615,'Each entry shows closing cash and trust after that day’s bill. The alternating route begins with A on Day 1 and uses B on even days.',12)
for i,(x,h) in enumerate(zip([54,147,286,418],['Day','Always A','Always B','Alternating'])):
 t(540,h,13,'S',x)
 for j in range(6):
  n=5*(j+1);v=str(n)
  if i:m,sco=sim(['0'*30,'1'*30,'01'*15][i-1])[n-1];v=f'${m:,}, {sco} trust'
  t(500-38*j,v,12,'R',x)
lines(488,6,38)
ex=[value(n,0,{}) for n in range(1,6)];assert all(v<=0 for v,_ in ex)
p(255,'For example, an all-A player pays '+', '.join(f'${-v:,}' for v,_ in ex[:4])+f' and ${-ex[4][0]:,}, then the $1,000 bill. That leaves ${sim("0"*30)[4][0]:,}. Trust adds up from '+', '.join(str(t) for _,t in ex[:4])+f' and {ex[4][1]} to {sim("0"*30)[4][1]}.',12)
p(163,'If your numbers don’t match, look first at Days 13, 16, 22, 23 and 25, where an earlier choice changes the result. Then check the trust bonuses on Days 20 and 29, and make sure you paid all six bills. Trust you build early can turn into cash later.',12);end()
cmp()
info(WORDS,'Reference','Words from the shop',[
('Revenue and cost','Revenue is what sales bring in. A cost is what you spend to run the business. The opening $10,000 is starting money, not a sale.'),
('Fixed and variable costs','Rent stays the same as more people visit. A spinner for each kit is a variable cost because selling more kits takes more spinners.'),
('Contribution per unit','Subtract the variable cost of one item from its selling price. What remains helps cover shared costs like rent.'),
('Profit, loss and break-even','Here every payment settles in the month. All purchases count as expenses. There are no loans, taxes or leftover stock values. Closing cash minus starting cash gives this game’s profit or loss. In real businesses cash and profit can differ.'),
('Opportunity cost','The value of the best alternative you give up. If you only have time for the party or the workshop, choosing the party costs you the chance to run the workshop.')])
c.save()
f=fitz.open('face.pdf');d=fitz.open('../Amazon-KDP/Interior.pdf');f.insert_pdf(d)
d.save('../Etsy/If-You-Were-the-CEO.pdf',garbage=4,deflate=True)
fitz.open('face.pdf').save('../Etsy/If-You-Were-the-CEO-Cover.pdf',garbage=4,deflate=True)
f[0].get_pixmap(matrix=fitz.Matrix(3,3)).save('../Promotion/Front.png')
q=fitz.open();q.insert_pdf(f,from_page=0,to_page=5);q.save('../Promotion/Read-First-Two-Days.pdf',garbage=4,deflate=True)
begin('guide')
info(1,'Family and classroom guide','Play in six sessions',[
('Before the first decision','The book has two ledgers, on pages 35 to 37 and 41 to 43. Print the replay sheets in this pack for extra players. Keep the outcome guide on pages 44 to 49 closed until each choice is written down. Try the practice example on page 4 together.'),
('Session routine','Run five days per session. In pairs, one player reads and makes a case while the other checks arithmetic. Swap jobs each day. At the fifth decision, pay the bill and verify both totals.'),
('Younger players','Circle the price, underline the quantity and box the costs. Have a partner read the options aloud. Use a calculator after estimating which option should leave more cash.'),
('Older players','Change the ticket demand on Day 10. How many $8 visitors match or beat $900? At 112 visitors sales are $896. At 113 they are $904. Discuss why the simulated demand might change.'),
('Exit ticket','After Day 30, ask which early choice mattered most. Require one number, one cause and one effect on a visitor. Use the pitch on page 40 for a 60-second presentation.')])
info(2,'Family and classroom guide','Score the explanation',[
('Record keeping (2 points)','Give one point for all six bills and one for tracking trust separately. A student can earn both points even if the arcade loses money.'),
('Arithmetic and reasoning (2 points)','Give one point for correctly multiplying a quantity by a price and one for subtracting a related cost correctly.'),
('Delayed effects (2 points)','Give one point for identifying a pair of linked days and one for calculating how a different early choice changes the result.'),
('Communication (2 points)','Give one point for a specific customer example and one for a clear, evidence-based request to the board. Ask the student to improve one part before presenting again.'),
('Worked example: Days 15 and 23','With shipment A, training costs $200 and the shipment leaves $480, for $280 combined. The one-day helper costs $80 and the rush shipment leaves $320, for $240 combined. Training wins by $40 in this case. With pickup B the cheaper helper wins by $120.')])
c.save()
r=fitz.open('guide.pdf');r.insert_pdf(d,from_page=40,to_page=42);r.save('../Etsy/Teaching-Guide-and-Replay-Sheets.pdf',garbage=4,deflate=True)
for i,(title,sub,num) in enumerate([('If You Were the CEO','A printable 30-day business challenge for ages 9 to 13',0),('Would you rent the whole shop?','Compare two leases. Decide before checking the outcome.',5),('A decision today changes Day 25','Earlier choices can change later costs and sales.',29),('Track cash and trust','Two ledgers, so you can play the month twice.',35),('Pitch your next move','Turn your final numbers into a 60-second presentation.',40),('Printable PDF bundle','A 52-page book, a color cover and a 5-page teaching pack',2)]):
 begin('slide',800,640);box(0,0,800,640,V);t(560,title,40,'B',65,Y,680);t(521,sub,17,'R',65,W,695)
 f[num].get_pixmap(matrix=fitz.Matrix(2,2)).save('page.png')
 box(410,52,326,420,T);c.drawImage('page.png',405,58,324,419)
 spotfile='spot%d.png'%[2,0,7,3,8,5][i]
 box(87,244,160,160,W);c.drawImage(spotfile,94,251,146,146)
 t(173,['$10,000 to start','Day 1','Day 25','All 30 days','Board report','US Letter'][i],30,'B',85,W,310)
 t(132,'Print and write',15,'S',86,T);t(99,'Digital download',15,'S',86,T);c.save()
 a=fitz.open('slide.pdf');a[0].get_pixmap(matrix=fitz.Matrix(3,3)).save('../Etsy/Gallery/%02d.jpg'%(i+1),jpg_quality=94);a.close()
