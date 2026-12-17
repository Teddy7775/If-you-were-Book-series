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
from check import *
import os
os.chdir(Path(__file__).resolve().parent)
V='#08273B';Y='#FFBD34';T='#76E6D2'
def spot(i,x,y,w=90):c.drawImage('spot%d.png'%i,x,y,w,w)
def lines(y,n,step=30):
 for a in range(n):box(54,y-a*step,504,.65,'#888888')
def start(n,label,title):
 t(733,'IF YOU WERE THE CEO     /     TEDDY NANA',12,'B');t(733,label,12,'B',352,w=206)
 box(54,719,504,2);t(660,title,35,'B');box(54,62,504,.8);t(43,'THE CARDBOARD ARCADE     /     30-DAY CHALLENGE',10,'S');t(43,str(n).zfill(2),11,'S',536)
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
 t(651,'A 30-Day',25,'B',377,T,200);t(619,'Business Challenge',25,'B',377,W,210);t(587,'for Ages 10–17',25,'B',377,W,210)
 box(53,151,506,386,Y);c.drawImage('print.jpg',60,158,492,372,preserveAspectRatio=True)
 t(77,'TEDDY NANA',34,'B',54,W);t(83,'$10,000  /  30 DECISIONS',18,'B',354,Y,233)
begin('face');front();c.save()
s=52*.002252*72
begin('../Amazon-KDP/Wrap',1242+s,810);box(0,0,1242+s,810,V)
t(708,'THE KEYS ARE YOURS.',46,'B',60,Y);t(652,'THE RENT IS DUE.',46,'B',60,W)
p(586,'You and Jo have one month to turn an old print shop into a cardboard arcade. Then the ramp jams, a van arrives early and a rival opens next door.',17,60,475,'R',W)
p(425,'Do you hire a helper or let visitors take a number? Spend money training a backup or save it for later? Every day, you make the call.',16,60,475,'R',W)
p(276,'Track cash and trust. Check the math. Pitch your next move.',19,60,450,'S',T)
c.translate(621+s,9);front();c.save()
begin('../Amazon-KDP/Interior')
t(675,'IF YOU WERE THE',40,'B');t(515,'CEO',185,'B',48);spot(2,350,505,98)
t(456,'A 30-Day Business Challenge for Ages 10–17',26,'B')
box(54,416,504,3);t(360,'Teddy Nana',24,'S');p(269,'One empty shop. One teammate. A little red marble that refuses to roll straight.',16)
t(130,'YOUR ARCADE’S NAME',12,'S');lines(90,1);end()
start(2,'THE STORY','The last roll of paper')
p(611,'Jo’s grandfather printed the town newspaper here. Now the presses are gone. All he left behind was a roll of paper, a box of marbles and a pencil line on the wall showing how tall Jo was at seven.',13)
p(508,'“Listen,” Jo says. A marble rattles down a cardboard tube and drops into a coffee tin. Two kids outside press their noses to the window. “Can we try?”',13)
p(408,'You have a month to make this place work. As chief executive officer, or CEO, you make the final calls. Jo builds the games with you. The neighborhood decides whether to come back.',13)
spot(4,57,181,98);spot(5,179,181,98);p(255,f'Your board sets two goals. Finish with at least ${TARGET[0]:,} in cash and earn at least {TARGET[1]} trust points.',12,303,249)
p(132,'This is a fictional simulation. No real money, purchases or online accounts are needed. Use a pencil, scratch paper and an optional calculator. Play alone or take turns as CEO.',10);end()
info(3,'HOW TO PLAY','Start with $10,000',[
('01    /    Open your books','Start with $10,000 and zero trust. Bookmark the ledger on pages 35–37. Days 1–30 are on pages 5–34. The board report and pitch are on pages 38–40.'),
('02    /    Commit before you peek','Read the two offers. Each is a separate deal. Pick A or B, answer the questions and record your choice. Use only the costs and sales stated. Quoted attendance and orders are guaranteed in this game.'),
('03    /    Check the matching result','Look up the day on pages 41–50. Add its signed cash change and trust points to the previous totals. Apply the special rule on Days 13, 16, 22, 23 and 25, and check the trust bonus on Days 20 and 29. Never charge a listed cost twice.'),
('04    /    Pay the bills','At the end of Days 5, 10, 15, 20, 25 and 30, subtract another $1,000 for core staff and utilities. This is separate from rent and extra helpers. Copy your closing totals into the next day.'),
('05    /    Try again','Trust points are invented for this game. You can’t spend them, but on Days 20 and 29 high trust brings in extra cash. Compare your route with page 51 and look up new words on page 52. Replay by recording your decisions on fresh paper.')])
info(4,'PRACTICE ONLY','The lemonade rehearsal',[
('Try the numbers','Imagine a practice stand sells 20 cups at $3 each. The ingredients cost $1 per cup. The stand also pays $15 for a table. What is left?'),
('Count the money coming in','Revenue is 20 × $3 = $60. The ingredients cost 20 × $1 = $20. After paying the table fee, $60 − $20 − $15 = $25.'),
('Check the break-even point','Each cup leaves $2 before the table fee. Seven cups leave $14, which is short. Eight leave $16, enough to cover the $15. You must sell whole cups, so round up.'),
('Practice a billing day','Suppose your last balance was $9,000 and 6 trust. Today you gain $25 and 2 trust. On a bill day you finish with $9,000 + $25 − $1,000 = $8,025 and 8 trust.'),
('Now reset','Leave the practice stand behind. Your opening balance is $10,000 and 0 trust. For an extra challenge, solve each day without a calculator and explain what would make you change your mind.')])
icons=[0,4,1,8,2,3,5,3,8,3,4,5,2,4,5,3,1,8,6,4,3,4,6,1,7,8,6,2,7,0]
for n,(a,b,u,v,q,h,*_) in enumerate(D,1):
 start(n+4,'DAY %02d   /   '%n+['OPEN','SELL','ADAPT','GROW','DELIVER','FINISH'][(n-1)//5],a)
 spot(icons[n-1],465,560,90);assert p(620,b,12,54,400)>511,n
 for i,desc in enumerate([u,v]):
  y=469-i*80;box(54,y,504,72,G);box(54,y,43,72);t(y+26,'AB'[i],22,'B',69,W)
  assert p(y+48,desc,11.5,110,434)>y-5,(n,desc)
 t(356,'MY CALL     [    ]  A       [    ]  B',15,'B')
 t(357,'RESULTS    /    p. '+str(41+(n-1)//3),11,'S',422,w=130)
 t(319,'CHECK THE NUMBERS',12,'S');p(298,h,11.5);lines(250,2,25)
 t(195,'YOUR DECISION',12,'S');p(174,q,11.5);lines(127,2,25)
 t(75,'Ledger p. %d    /    '%(35+(n-1)//10)+('Pay the $1,000 bill after today’s result.' if n%5==0 else 'Update both cash and trust.'),10,'S');end()
for z in range(3):
 start(35+z,'DAILY LEDGER','Days %d–%d'%(1+z*10,10+z*10))
 t(619,'Open with $10,000 and zero trust.' if not z else 'Bring forward the last row from page '+str(34+z)+'.',12)
 t(582,'Closing cash = prior cash + signed change − bill + any trust bonus',13,'S')
 t(559,'Closing trust = prior trust + today’s points',12)
 box(54,505,504,32)
 for x,a in zip([59,104,166,258,327,433,497],['Day','A / B','Change','Bill','Cash','Points','Trust']):t(516,a,10,'S',x,W)
 for r in range(10):
  n=z*10+r+1;y=505-38*(r+1)
  if n%5==0:box(54,y,504,38,G)
  t(y+14,str(n),11,'S',60);t(y+14,'$1,000' if not n%5 else '$0',10,'R',254);box(54,y,504,.6,'#888888')
 for x in [54,96,153,246,307,425,488,558]:box(x,125,.6,380,'#888888')
 t(87,'Double-check the two shaded rows before moving on.',10,'S');end()
start(38,'BOARD REPORT','Did the arcade earn its keep?')
for i,(a,b) in enumerate([('Closing cash',f'Copy Day 30 after the final bill. Subtract $10,000 to find your profit. Did you reach ${TARGET[0]:,}?'),('Trust score','Copy your final points. How far above or below 40 did you finish?'),('The delayed effect','Pick one earlier choice that changed a later result. Include both day numbers.'),('The next month','Change one decision. Recalculate any linked day. How much difference did it make?')]):
 y=609-i*136;t(y,a,18,'B');p(y-23,b,11.5);lines(y-75,2,25)
end()
info(39,'BOARD REPORT','What did you build?',[
(f'${TARGET[0]:,} and 40 or more trust points','The board invites you back. Which decision would you keep even if a competitor copied your prices? Name a customer who benefited.'),
(f'${TARGET[0]:,} and fewer than 40 points','You earned money. Find a choice where you could have gained trust without giving up all your profit. Try Day 6 or Day 11.'),
(f'Under ${TARGET[0]:,} and 40 or more points','The community wants you to stay. Did your trust arrive in time for the bonuses on Days 20 and 29? Show the board one cost you could reduce.'),
(f'Under ${TARGET[0]:,} and fewer than 40 points','Jo puts the key on the table. “We can still learn from this.” Replay Days 1 and 25 together. What changed when you compared both bills?'),
('A final note from Jo','“Remember those two kids at the window? They brought their own game today. They want to know if we have a spare table.” What will you tell them?')])
start(40,'SPEAKING CHALLENGE','Your 60-second pitch')
for i,a in enumerate(['Who came to your arcade, and what did they want?','Which game or service made them come back?','Give your cash result and trust score. Quote one decision as evidence.','Name one mistake and the change you would make.','Ask the board for one specific thing and explain how you would use it.']):
 y=603-i*105;t(y,a,12,'S');lines(y-35,2,27)
t(83,'Try it aloud. Ask a listener which number they remember.',11,'S');end()
for r in range(10):
 start(41+r,'OUTCOME GUIDE','Days %d–%d'%(3*r+1,3*r+3))
 for j in range(3):
  n=3*r+j+1;d=D[n-1];y=612-177*j
  t(y,'DAY %02d    /    '%n+d[0],19,'B')
  for k in range(2):
   val,sco=map(int,d[6+k].replace('−','-').split(','));text='AB'[k]+'     '+('−' if val<0 else '+')+'$'+format(abs(val),',')+'     /     +'+str(sco)+' trust'
   if len({value(n,k,{i:e for i in range(1,31)})[0] for e in (0,1)})>1:text+=' *'
   box(54+k*254,y-49,246,32,G);t(y-38,text,11,'S',66+k*254)
  assert p(y-71,d[8],11.5)>y-151,n
  if n%5==0:t(y-143,'Then pay the $1,000 bill.',10,'S')
 t(79,'* Apply the earlier choice described under the amounts before recording cash.',10,'S');end()
start(51,'CHECK YOUR ROUTE','Three ways through the month')
p(615,'Each entry shows closing cash and trust after that day’s bill. The alternating route begins with A on Day 1 and uses B on even days.',12)
for i,(x,h) in enumerate(zip([54,147,286,418],['Day','Always A','Always B','Alternating'])):
 t(540,h,13,'S',x)
 for j in range(6):
  n=5*(j+1);v=str(n)
  if i:m,sco=sim(['0'*30,'1'*30,'01'*15][i-1])[n-1];v=f'${m:,}  /  {sco}'
  t(500-38*j,v,12,'R',x)
lines(488,6,38)
ex=[value(n,0,{}) for n in range(1,6)];assert all(v<=0 for v,_ in ex)
p(255,'For example, an all-A player pays '+', '.join(f'${-v:,}' for v,_ in ex[:4])+f' and ${-ex[4][0]:,}, then the $1,000 bill. That leaves ${sim("0"*30)[4][0]:,}. Trust is '+' + '.join(str(t) for _,t in ex)+f' = {sim("0"*30)[4][1]}.',12)
p(163,'If your route differs, recheck Days 13, 16, 22, 23 and 25 first, then the trust bonuses on Days 20 and 29. Look for all six bills. Trust you build early can turn into cash later.',12);end()
info(52,'REFERENCE','Words from the shop',[
('Revenue and cost','Revenue is what sales bring in. A cost is what you spend to run the business. The opening $10,000 is starting money, not a sale.'),
('Fixed and variable costs','Rent stays the same as more people visit. A spinner for each kit is a variable cost because selling more kits takes more spinners.'),
('Contribution per unit','Subtract the variable cost of one item from its selling price. What remains helps cover shared costs like rent.'),
('Profit, loss and break-even','Here every payment settles in the month. All purchases count as expenses. There are no loans, taxes or leftover stock values. Closing cash minus starting cash gives this game’s profit or loss. In real businesses cash and profit can differ.'),
('Opportunity cost','The value of the best alternative you give up. If you only have time for the party or the workshop, choosing the party costs you the chance to run the workshop.')])
c.save()
f=fitz.open('face.pdf');d=fitz.open('../Amazon-KDP/Interior.pdf');f.insert_pdf(d)
f.save('../Etsy/If-You-Were-the-CEO.pdf',garbage=4,deflate=True)
f[0].get_pixmap(matrix=fitz.Matrix(3,3)).save('../Promotion/Front.png')
q=fitz.open();q.insert_pdf(f,from_page=0,to_page=5);q.save('../Promotion/Read-First-Two-Days.pdf',garbage=4,deflate=True)
begin('guide')
info(1,'FAMILY & CLASSROOM GUIDE','Play in six sessions',[
('Before the first decision','Print numbered pages 35–37 for each player. Use the main book for all prompts. Set aside the key on pages 41–50 until each choice is written. Try the practice example on page 4 together.'),
('Session routine','Run five days per session. In pairs, one player reads and makes a case while the other checks arithmetic. Swap jobs each day. At the fifth decision, pay the bill and verify both totals.'),
('Younger players','Circle the price, underline the quantity and box the costs. Have a partner read the options aloud. Use a calculator after estimating which option should leave more cash.'),
('Older players','Change the ticket demand on Day 10. How many $8 visitors match or beat $900? At 112 visitors sales are $896. At 113 they are $904. Discuss why the simulated demand might change.'),
('Exit ticket','After Day 30, ask which early choice mattered most. Require one number, one cause and one effect on a visitor. Use the pitch on page 40 for a 60-second presentation.')])
info(2,'FAMILY & CLASSROOM GUIDE','Score the explanation',[
('Record keeping    /    0–2','Give one point for all six bills and one for tracking trust separately. A student can earn both points even if the arcade loses money.'),
('Mathematical reasoning    /    0–2','Give one point for showing an accurate quantity × price calculation and one for subtracting a related cost correctly.'),
('Delayed effects    /    0–2','Give one point for identifying a pair of linked days and one for calculating how a different early choice changes the result.'),
('Communication    /    0–2','Give one point for a specific customer example and one for a clear, evidence-based request to the board. Ask the student to improve one part before presenting again.'),
('Worked example    /    Days 15 and 23','With shipment A, training costs $200 and the shipment leaves $480, for $280 combined. The one-day helper costs $80 and the rush shipment leaves $320, for $240 combined. Training wins by $40 in this case. With pickup B the cheaper helper wins by $120.')])
c.save()
r=fitz.open('guide.pdf');r.insert_pdf(d,from_page=34,to_page=36);r.save('../Etsy/Teaching-Guide-and-Replay-Sheets.pdf',garbage=4,deflate=True)
for i,(title,sub,num) in enumerate([('If You Were the CEO','30-day printable business challenge   /   Ages 10–17',0),('Would you rent the whole shop?','Compare two leases. Decide before checking the outcome.',5),('A decision today changes Day 25','Earlier choices can change later costs and sales.',29),('Track cash and trust','Three ledger pages to record every decision.',35),('Pitch your next move','Turn your final numbers into a 60-second presentation.',40),('Printable PDF bundle','53-page book + 5-page teaching and replay pack',2)]):
 begin('slide',800,640);box(0,0,800,640,V);t(560,title,40,'B',65,Y,680);t(521,sub,17,'R',65,W,695)
 f[num].get_pixmap(matrix=fitz.Matrix(2,2)).save('page.png')
 box(410,52,326,420,T);c.drawImage('page.png',405,58,324,419)
 spotfile='spot%d.png'%[2,0,7,3,8,5][i]
 box(87,244,160,160,W);c.drawImage(spotfile,94,251,146,146)
 t(173,['$10,000 to start','Day 01','Day 25','Days 01–30','Board report','US Letter'][i],30,'B',85,W,310)
 t(132,'PRINT & WRITE',15,'S',86,T);t(99,'DIGITAL DOWNLOAD',15,'S',86,T);c.save()
 a=fitz.open('slide.pdf');a[0].get_pixmap(matrix=fitz.Matrix(3,3)).save('../Etsy/Gallery/%02d.jpg'%(i+1),jpg_quality=94);a.close()
