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
 c=canvas.Canvas(f+'.pdf',pagesize=(w,h),initialFontName='R');c.setTitle(title);c.setAuthor("Teddy Nana")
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
from model import *
import os
os.chdir(Path(__file__).resolve().parent)
def pick(a,b):return a if M else b
role=pick('Millionaire','President');title='If You Were '+pick('a ','the ')+role
sub='A 30-Day '+pick('Money','Leadership')+' Challenge for Ages 9–13'
V=pick('#053C35','#102C5A');Y='#FFCA5D';T=pick('#92EDCE','#99E5FA')
world=pick('The Harbor Light Cinema','The Republic of Lumera')
score=pick('Impact','Voice')
def icon(i,x=470,y=546,z=82):c.drawImage(f'i{i}.png',x,y,z,z)
def lines(y,n,st=27):
 for j in range(n):box(54,y-j*st,504,.6,'#777777')
def start(n,label,h):
 t(731,title,13,'B');tr(731,label,13,'B');box(54,716,504,2);t(661,h,34,'B')
 box(54,62,504,.7);t(43,world,10,'S');tr(43,str(n),11,'S')
def end():c.showPage()
def notes(n,label,h,items):
 start(n,label,h)
 for i,(a,b) in enumerate(items):
  y=606-i*108;t(y,a,18,'B');assert p(y-23,b,11.6)>y-101,(n,b)
 end()
def front():
 box(0,0,612,792,V);t(715,pick('IF YOU WERE A','IF YOU WERE THE'),34,'B',54,W)
 t(604,role.upper(),pick(100,116),'B',49,Y,527);t(559,sub,23,'B',55,W)
 box(50,174,512,350,Y);c.drawImage('art.jpg',56,180,500,338,preserveAspectRatio=True)
 t(90,'TEDDY NANA',32,'B',55,W);t(96,pick('$1 million','240 credits')+' and 30 days',16,'B',368,T,213)
begin('front');front();c.save()
spine=52*.002252*72;begin('../KDP/Wrap',1242+spine,810);box(0,0,1242+spine,810,V)
tag=pick('YOU HAVE A MILLION.','THE FIRST SEAT IS EMPTY.')
hook=pick('HOW MUCH WILL YOU KEEP?','DO YOU START WITHOUT THEM?')
lead=pick('You have a million dollars, a key to a shuttered cinema and a friend with a plan. Can you bring the Harbor Light back to life and still protect your future?','On your first morning as president, the ferry fails to bring a delegate to the meeting. Do you begin without West Reef or spend scarce public funds to connect the island?')
pitch=pick('Compare leases, catch a duplicate bill and discover what a sold-out show really costs. Four early decisions come back to change the numbers.','Your island republic has 240 credits. A bridge rumor spreads. A court stops a rule. A nearly tied vote puts your promises to the test.')
final=pick('Protect your savings. Count the cost. Give your closing pitch.','Balance the budget. Hear the islands. Deliver your address.')
t(692,tag,38,'B',58,Y);t(641,hook,37,'B',58,W);p(563,lead,17,59,479,'R',W);p(392,pitch,16,59,477,'R',W);p(243,final,17,59,470,'S',T)
c.translate(621+spine,9);front();c.save()
LED=(35,41);REP=38;GUIDE=44;ROUTE=50;CMP=51;WORDS=52
begin('../KDP/Interior');t(665,title.rsplit(' ',1)[0].upper(),34,'B');t(553,role.upper(),pick(96,109),'B');t(494,sub,25,'B');box(54,453,504,3)
icon(0,56,304,98);t(335,'Teddy Nana',23,'S',194);p(249,lead,14);t(123,'Your name',12,'S');lines(89,1);end()
notes(2,'The story',pick('The last light on the pier','The islands are listening'),[
('The invitation',pick('Luz pushes a ticket through the dusty brass slot. It says “Admit one.” Her grandmother kept it from the last night the Harbor Light showed a film. The owner will lease the building for one season. You have 30 decision days to make it count.','Your aide Sami puts a worn map of Lumera on the table. A coffee stain covers West Reef. “That happens a lot,” the delegate wrote on the back. “People forget we’re here.” Your first month in office starts now.')),
('Your authority',pick('You have $1 million in fictional cash, no debt and no other assets. You can give, spend or earn money. You cannot borrow. The cinema belongs to its owner, even after you help fix it.','In this fictional republic, the Assembly makes laws. Its 21 delegates need 11 yes votes for a bill. You lead the administration, negotiate and spend only within the approved programs. Courts can stop rules.')),
('The challenge',pick(f'Finish with at least ${TARGET[0]*1000:,} in total cash, counting your reserve and any savings return, and {TARGET[1]} impact points. Impact is a made-up score for benefits to the community. You can succeed at one goal and miss the other.',f'Keep at least {TARGET[0]} of your 240 public credits for the next month. Earn at least {TARGET[1]} voice points for participation and transparency. These points are invented for this story. No credits may be used personally.')),
('Inside the story',pick('The prices, agreements and sales are invented. Results are fixed so you can check your work. The game leaves out taxes, loans and changing asset values. The only interest is the return on your locked savings. Nothing here requires you to spend or invest real money.','Both choices each day are authorized under Lumera’s fictional charter. Other officials retain their powers. Procedures here do not describe any real country. You can question the scores if you can explain your reasons.')),
('Your tools','Use a pencil and scratch paper. A calculator is optional. Try one day at a time or six sessions of five days. In pairs, switch between decision maker and fact checker each day.')])
notes(3,'Rules','Make a call, then check it',[
('1. Open the ledger',pick('Start with 1,000 cash units and 0 impact. One unit equals $1,000. Write all ledger numbers in units. Day 1 moves money into locked savings that pay 10% at the end. Keep it separate until page 38.','Start with 240 credits and 0 voice. All costs are in public budget credits. There are no new credits this month. Take each cost out of the remaining budget.')),
('2. Choose once a day','Each day on pages 5 to 34 gives you two choices. Pick A or B before you look anything up. Jot down why, and have a go at the questions. Then check the guide.'),
('3. See what happened',pick('Find the day on pages 44 to 49. It tells you how many units you spend or take in, so take them away from your cash or add them on. Points go in their own column.','Find the day on pages 44 to 49. It tells you how many credits you spend, so take them away from your budget. Points go in their own column.')+' Some days depend on an earlier choice, and the guide says what to change. Once a result is in your ledger, leave it there.'),
('4. Finish the row',pick('On Days 5, 10, 15, 20, 25 and 30, subtract another 10 units for staff and utilities. On Day 20 you also pay a 350-unit deposit, which comes back on Day 30. If your spendable cash ever drops below zero, you must break your savings. The reserve comes back, you pay a 20-unit fee and you lose the return.','Record the updated budget and voice totals. On every fifth day, pause and check the last five rows. No extra payment is due.')),
('5. Defend your choices','Keep your ledger on pages 35 to 37 and finish your report on pages 38 to 40. To play again, use the second ledger on pages 41 to 43 and compare both routes on page 51. Sample routes are on page 50 and words on page 52.')])
notes(4,'Practice','A round that does not count',[
('Start here',pick('A club has 100 units of cash, worth $100,000. It sets aside 30 units. It still owns 100 total, but only 70 can be spent.','You have 20 practice credits. A council plans two hearings. A room costs 3 credits per hearing. A radio link for both meetings costs 4 extra credits in total.')),
('Find the cost',pick('A club screening sells 500 tickets at $12 each. That brings in $6,000, or 6 units. The screening costs $2,000, or 2 units. So the day adds 4 units.','Two rooms at 3 credits each cost 6. Add 4 once for the link. The package costs 10 credits, so the guide would say you spend 10 credits.')),
('Close the day',pick('Add 4 to 70 and subtract a 10-unit regular bill. That leaves 64 spendable units. The reserve is still 30. Total cash is 94 units, or $94,000.','Take 10 from 20 and you have 10 credits left. If the meetings earn 3 voice points, add them to the points column only. You cannot use points to pay for the next meeting.')),
('Think again',pick('Would a $6,000 ticket total make this day profitable after both costs? No. The day’s net cash change was negative $6,000.','The island hall seats 80 and the radio reaches 200. Can we say 280 different people heard the meeting? No. Some listeners might have used both.')),
('Reset',pick('Return to 1,000 spendable units. Nothing is protected until you choose your reserve on Day 1. Start at zero impact.','Return to 240 public credits and zero voice. Open your first meeting and take a look at the empty chair.'))])
for n,(ico,a,b,u,v,h,q,*_) in enumerate(D,1):
 start(n+4,f'Day {n} of 30',a);icon(int(ico));assert p(620,b,12,54,401)>508,(n,b)
 for i,x in enumerate([u,v]):
  y=470-80*i;box(54,y,504,72,G);box(54,y,42,72);t(y+26,'AB'[i],21,'B',68,W);assert p(y+47,x,11.5,108,437)>y-6,n
 t(354,'My choice:   A   or   B',15,'B');t(354,'(circle one)',11,'R',214);tr(355,'Result on page '+str(GUIDE+(n-1)//5),11,'S')
 for k,(lab,question) in enumerate([('Check the facts',h),('Your reasoning',q)]):
  y=320-122*k;t(y,lab,11,'S');assert p(y-21,question,11.5)>y-62,n;lines(y-71,2,25)
 t(89,'Ledger on page %d, or page %d on a second try.'%(LED[0]+(n-1)//10,LED[1]+(n-1)//10),10,'S');t(75,({20:'Pay the 10-unit bill and the 350-unit deposit.',30:'Add back the 350-unit deposit, then pay the 10-unit bill.'}.get(n,'Remember the 10-unit bill.') if M and not n%5 else 'Write down your new balance and points.'),10,'S');end()
def ledger(base,route):
 for z in range(3):
  start(base+z,'Ledger, '+route,'Days %d to %d'%(1+10*z,10+10*z))
  t(615,('You start with '+pick('1,000 units and 0 impact.','240 credits and 0 voice.')) if not z else 'Carry forward both totals from the last row on page '+str(base+z-1)+'.',12,'S')
  p(586,pick('To close each day, start from yesterday’s balance. Take away what you spent, add what you took in, then pay any bill. Write everything in units of $1,000. The Day 20 deposit goes in the bill column, and you add it back on Day 30.','To close each day, start from yesterday’s budget and take away what you spent. Write everything in public credits. In the last column, name a group affected by today’s choice.'),11)
  head=pick(['Day','Choice','In or out','Bill','Balance','Points','Impact'],['Day','Choice','Spent','Balance','Points','Voice','Group'])
  X=[54,95,151,228,306,391,463,558];box(54,501,504,32)
  for x,l in zip(X,head):t(512,l,10,'S',x+4,W)
  for j in range(10):
   y=501-37*(j+1);n=z*10+j+1
   if not n%5:box(54,y,504,37,G)
   t(y+13,str(n),11,'S',60)
   if M:t(y+13,{20:'10 and 350'}.get(n,'10') if not n%5 else '0',11,'R',236,w=66)
   box(54,y,504,.5,'#888888')
  for x in X:box(x,131,.5,370,'#888888')
  t(92,'Points is what you gained today. '+score+' is your running total. Check the shaded rows.',10,'S');end()
ledger(LED[0],'first route')
for i,(h,qs) in enumerate([
('Your final report',[pick('Add Day 30 spendable cash, your reserve and its 10% return (none if you broke your savings). Multiply by $1,000. You own no building or equipment by now, so this total is your net worth.','Subtract your final balance from 240. How many credits did you spend?'),pick(f'Compare total cash with ${TARGET[0]*1000:,} and impact with {TARGET[1]}. Did you meet both goals?',f'Compare credits left with {TARGET[0]} and voice with {TARGET[1]}. Did you meet both goals?'),'Which two linked days surprised you? Record both amounts.',pick('Your million got smaller, but spending is not the same as losing. Money for repairs, leases and gifts bought impact you can’t put in a bank. Which payment bought something that will last?','Who benefited most from your choices? Give one example.')]),
('Change one decision',[pick('Change your Day 3 choice. Recalculate the repair on Day 16.','Change your Day 2 decision. Recalculate your Day 11 replacement cost.'),'How does the new route affect your final balance and points?','Would a different group benefit from the change? Explain.','Set one new goal for a second playthrough. How will you measure it?']),
(pick('Your closing pitch','Address the republic'),[pick('Open with the story of a person who came to the cinema.','Address the West Reef delegate. What did you hear?'),'Explain one choice with two numbers from your ledger.','Name a mistake. What will you change next time?',pick('Ask the community to support one specific future project.','Make one promise within your authority. Say who will check your work.')])]):
 start(i+REP,'Final challenge',h)
 for k,q in enumerate(qs):
  y=610-133*k;p(y,q,12,54,504,'S');lines(y-50,3,26)
 t(83,'Read your answer aloud. Can a listener follow the evidence?',10,'S');end()
ledger(LED[1],'second route')
unit=pick('units','credits')
def outcome(n,k):
 v,s=map(int,D[n-1][7+k].split(','))
 if M and n==1:a=f'you lock {v} units in savings.'
 elif v>0:a=f'you spend {v:,} {unit}.'
 elif v<0:a=f'you take in {-v:,} {unit}.'
 else:a=pick('your cash stays the same.','the budget stays the same.')
 b=f'{score} stays the same.' if not s else f'You gain {s} {score.lower()} point{"s"*(s>1)}.'
 linked=len({delta(n,k,{i:e for i in range(1,31)})[0] for e in (0,1)})>1
 return 'If you chose %s,'%'AB'[k],a,b+(' Read the note.' if linked else '')
for r in range(6):
 start(GUIDE+r,'Outcome guide','Days %d to %d'%(5*r+1,5*r+5))
 y=628
 for j in range(5):
  n=5*r+j+1;d=D[n-1]
  t(y,'Day %d: '%n+d[1],14,'B')
  for k in range(2):
   head,a,b=outcome(n,k);x=54+k*254;hw=pm.stringWidth(head,'S',10)
   box(x,y-38,246,30,G);t(y-20,head,10,'S',x+7,w=232);t(y-20,a,10,'R',x+11+hw,w=228-hw);t(y-33,b,10,'R',x+7,w=232)
  y=p(y-53,d[9],10)
  if M and not n%5:t(y+1,{20:'Now pay the 10-unit bill and the 350-unit deposit.',30:'Add back the 350-unit deposit, then pay the 10-unit bill.'}.get(n,'It’s a bill day, so pay 10 units after this result.'),10,'S');y-=13
  y-=11
 assert y>66,(r,y)
 end()
def cmp():
 start(CMP,'Two routes','Compare your two routes')
 p(622,'Fill in one column for each time you played. Then find the day where your two routes first split apart.',12)
 rows=pick(['Total cash in units','Total cash in dollars','Impact points',f'Reached ${TARGET[0]*1000:,}?',f'Reached {TARGET[1]} impact points?','Reserve on Day 1','Broke your savings?','First day you chose differently'],['Credits left','Credits spent','Voice points',f'Kept {TARGET[0]} credits?',f'Reached {TARGET[1]} voice points?','Group helped most','Promise you kept','First day you chose differently'])
 box(54,548,504,30)
 for x,h in [(62,'What to compare'),(326,'First route'),(446,'Second route')]:t(558,h,11,'S',x,W)
 for i,r in enumerate(rows):
  y=548-34*(i+1)
  if i%2:box(54,y,504,34,G)
  t(y+12,r,11,'R',62,w=250);box(54,y,504,.6,'#888888')
 for x in [54,318,438,558]:box(x,548-34*len(rows),.6,34*len(rows),'#888888')
 for k,q in enumerate(['Which single choice made the biggest difference? Give a number from each route.',pick('Which route would you choose with real money, and why?','Which route would you defend to the islands, and why?')]):
  y=244-86*k;t(y,q,11.5,'S');lines(y-32,2,26)
 end()
start(ROUTE,'Route check','Three possible routes')
p(611,'Each entry shows the balance in '+unit+' and the points after that day. Alternating means A on odd days and B on even days. '+pick('These balances leave out the reserve, unless the savings were broken and it came back.','Compare your results with the goals on page 2.'),12)
for i,(x,h) in enumerate(zip([54,149,288,417],['Day','Always A','Always B','Alternating'])):
 t(538,h,13,'S',x)
 for j in range(6):
  n=5*(j+1);v=str(n)
  if i:m,s=run([[0]*30,[1]*30,[0,1]*15][i-1])[n-1];v=f'{m:,}, {s} {score.lower()}'
  t(500-38*j,v,12,'R',x)
lines(487,6,38)
routes=dict(zip(['Always A','Always B','Alternating'],[[0]*30,[1]*30,[0,1]*15]))
fin={k:final_total(r) for k,r in routes.items()};won=[k for k,r in routes.items() if wins(r)]
(ca,pa),(cb,pb),(cc,pc)=fin.values();ra=run(routes['Always A'])[-1][0]
if M:
 sm,_,sres,sbroke=play(routes['Always A'])[-1]
 bday=next(i for i,q in enumerate(play(routes['Always A']),1) if q[3]) if sbroke else 0
 parts=f'ends with {sm} spendable units, plus {sres} in reserve and a {sres*RETURN//100}-unit return, for {ca} units' if not sbroke else f'has to break its savings on Day {bday} and ends with {ca} units'
 summary=f'Always A {parts}, or ${ca*1000:,}. Always B ends with ${cb*1000:,}. Alternating ends with ${cc*1000:,}. Which of these three meets both targets?'
else:
 summary=f'Always A keeps {ca} credits and earns {pa} voice points. Always B keeps {cb} credits and earns {pb}. Alternating keeps {cc} and earns {pc}. Which hits both targets?'
days=sorted(links.values());check='Check Days '+', '.join(map(str,days[:-1]))+f' and {days[-1]} if the totals differ.'
if won:verdict=' and '.join(won)+(' clears both.' if M else ' meets both goals.')+' Other routes can also succeed. '+check
else:verdict='None of these three '+('clears both.' if M else 'meets both goals.')+' Some routes that mix A and B do. '+check
p(247,summary,12)
p(141,verdict,11);end()
cmp()
notes(WORDS,'Reference','Words to take with you',pick([
('Reserve','Money you set aside for a future purpose. Here it sits in locked savings: it earns 10% if you leave it alone, but using it early costs a fee.'),
('Net worth','The value of what you own minus what you owe. A building or a projector can count too. You only lease the cinema, and Day 28 settles the equipment, so on Day 30 your net worth is your total cash.'),
('Cash flow','Money moving in and out. A payment can arrive before you deliver a service. Gift cards are one example.'),
('Opportunity cost','The best alternative you give up. A larger donation could mean less available for restoring the next film.'),
('Break-even','A point where two choices cost the same, or where income just covers expenses. Check which comparison a question asks for.')],[
('Charter','The rules that give the republic’s institutions their powers and limits. Each country can have different arrangements.'),
('Assembly','In Lumera, a group of 21 elected delegates who make laws and approve the budget. The president does not have an Assembly vote.'),
('Abstention','Choosing neither yes nor no. In Lumera an abstention does not lower the eleven-vote requirement.'),
('Oversight','Checking how power or money is used. A public spending register gives residents evidence to ask questions.'),
('Conflict of interest','A personal connection that could interfere with a public duty. In the printing case you disclose it and step out of the decision.')]))
c.save()
f=fitz.open('front.pdf');d=fitz.open('../KDP/Interior.pdf');f.insert_pdf(d)
slug=title.replace(' ','-')
d.save('../Etsy/'+slug+'.pdf',garbage=4,deflate=True)
fitz.open('front.pdf').save('../Etsy/'+slug+'-Cover.pdf',garbage=4,deflate=True)
f[0].get_pixmap(matrix=fitz.Matrix(2,2)).save('../Promotion/Cover.jpg',jpg_quality=95)
q=fitz.open();q.insert_pdf(f,from_page=0,to_page=6);q.save('../Promotion/Three-Day-Preview.pdf',garbage=4,deflate=True)
begin('guide')
notes(1,'Teacher guide','Six sessions of five days',[
('Setup','Give each learner the three replay sheets following this guide. Book pages 1 to 4 are the opening and practice, and pages 5 to 34 hold the decisions. The two ledgers are on pages 35 to 37 and 41 to 43, and the report is on pages 38 to 40. Keep the key and sample routes separate until choices are marked.'),
('Session 1: Define the challenge',pick('Ask why a transfer to a reserve changes spending power but leaves ownership unchanged. Have learners label each amount in units and dollars.','Sketch a power map. Ask who votes on bills, who runs approved programs and who can stop a rule. Refer only to Lumera’s charter.')),
('Sessions 2 and 3: Test the evidence',pick('Use Days 8 and 9 to compare percentages with fixed amounts. Ask pairs to design a different discount with the same final bill.','Compare the cropped photograph on Day 7 with the petition on Day 10. What must be checked before making each decision?')),
('Sessions 4 and 5: Trace the effects',pick('Connect Days 19 and 24. Have one partner play a gift card holder. Explain what was paid earlier and why a seat is still owed.','Compare the original budget estimate and the revision on Day 21. Ask students to defend a headline using the base amount.')),
('Session 6: Speak and reflect','Finish the ledger. Give learners one minute to deliver their closing remarks. Invite a listener to challenge one figure and one assumption. Allow revisions before scoring.')])
notes(2,'Teacher guide','Assess the reasoning',[
('Arithmetic (2 points)','Give one point for a consistent running balance and one for tracking points independently. If a total differs, check whether each amount was added or taken away.'),
('Consequences (2 points)','Give one point for identifying a pair of linked days and one for correctly recalculating the alternative.'),
('Perspective (2 points)','Give one point for naming an affected group and one for explaining a cost or benefit that the point system misses.'),
('Communication (2 points)','Give one point for citing two figures and one for a specific proposal. A student can earn all eight points even if the simulation targets were missed.'),
('Extension for older learners',pick('Raise the Day 16 repair from 35 to 45 units. The basic roof path becomes 48 plus 45, or 93 units, before the hall. The comprehensive path stays at 75. Ask how this changes the first decision.','Suppose a bill requires two thirds of all 21 votes. That is 14 votes. Day 29 would fall short by 3 votes. Discuss the advantages and costs of asking for broader agreement.') )])
c.save()
r=fitz.open('guide.pdf');r.insert_pdf(d,from_page=40,to_page=42);r.save('../Etsy/Teacher-Guide-and-Replay.pdf',garbage=4,deflate=True)
for i,(h,b,num) in enumerate([(title,sub,0),(pick('How much will you protect?','Who gets a seat at the table?'),'Choose one of two paths before checking the result.',5),(pick('When the rain comes back','When the ferry breaks down'),'An earlier choice changes what you pay today.',pick(20,15)),('Keep your own ledger',pick('Track cash, regular bills and community impact.','Record the budget, voice points and affected groups.'),35),(pick('Make a closing pitch','Speak to the islands'),'Support your decision with two numbers.',40),('Three printable PDFs','A 52-page book, a color cover and a 5-page teaching pack',2)]):
 begin('panel',800,640);box(0,0,800,640,V);t(560,h,39,'B',65,Y,685);t(517,b,17,'R',65,W,690)
 f[num].get_pixmap(matrix=fitz.Matrix(2,2)).save('page.png')
 box(408,51,326,420,T);c.drawImage('page.png',403,58,324,419)
 c.drawImage('art.jpg',58,269,302,201,preserveAspectRatio=True)
 t(196,'30 daily decisions',23,'B',68,W);t(145,'Print and write',16,'S',68,T);t(109,'US Letter PDF',14,'S',68,T);c.save()
 a=fitz.open('panel.pdf');a[0].get_pixmap(matrix=fitz.Matrix(3,3)).save('../Etsy/Gallery/%02d.jpg'%(i+1),jpg_quality=92);a.close()
tags=pick('money skills|money workbook|kids budgeting|financial literacy|cinema game|math enrichment|money simulation|homeschool math|money choices|percent practice|savings challenge|life skills for kids|budget worksheet','civics workbook|leadership activity|student government|civic education|president activity|critical thinking|social studies|mock government|public speaking|homeschool civics|debate prompts|government lesson|classroom role play').split('|')
assert len(tags)==13 and all(len(x)<=20 for x in tags)
keywords=pick('financial literacy for ages 9 to 13|student money management practice|real world math for kids|family savings simulation|budgeting activities for kids|community cinema project|percentage word problems','civics for middle school students|school government simulation|leadership activities for kids|public speaking and debate|democracy role play|social studies critical thinking|student council classroom').replace('|','\n')
descr=lead+'\n\n'+pitch+'\n\n'+pick('Set aside a reserve, handle a leaky roof and decide how much of your fortune to use for the community. Track available cash and impact separately.','Lead Lumera, a fictional island republic with its own charter. Work with an Assembly, respect a court order and account for every public credit. The scenarios are nonpartisan and use invented institutions.')+'\n\nEach day presents two choices. Commit to one, check the evidence and record the result. Four early decisions change later costs. Includes a practice round, two ledgers so you can play twice, a page to compare both routes, explained outcomes, three worked routes and a final speaking challenge. Play independently or in pairs. All amounts and events are fictional.'
def put(n,v):Path('../'+n).write_text(v,encoding='utf-8')
put('KDP/Submission.txt',f"""PAPERBACK   /   https://kdp.amazon.com/
Title    {title}
Subtitle    {sub}
Author    Teddy Nana
Language    English
Intended ages    9–13
Suggested US test price    $14.99
Category themes    {pick('Juvenile nonfiction, money management, mathematics and financial literacy','Juvenile nonfiction, government, civics and leadership')}
Choose relevant available categories for the marketplace and age band. Leave series details blank unless you have established a series record.

DESCRIPTION
{descr}

KEYWORD FIELDS
{keywords}

PRODUCTION
Choose paperback, black ink on white paper, 8.5 by 11 inches, no interior bleed. Suggested matte cover. Submit Interior.pdf as the 52-page manuscript and Wrap.pdf as the full cover with bleed. Full cover size 17.367104 by 11.25 inches. Blank spine. Leave barcode placement to Amazon.
Review as an original activity book with substantial authored scenarios. Select a valid ISBN option offered by KDP. Confirm your rights, author identity, territories and pricing. Disclose generated text throughout and multiple generated images including the cover and interior. Tools used were ChatGPT and OpenAI image generation, and the cover art was redrawn with Kling AI. Indicate your actual editing level. No translation.
Use the print previewer. Check that the cover matches the metadata, pages 35–37 have writing space, the barcode clears the back text and the illustrations print clearly. Inspect a physical proof before publication. Check live royalties before confirming the price.
https://kdp.amazon.com/en_US/help/topic/G201857950
https://kdp.amazon.com/en_US/help/topic/G200672390
""")
put('Etsy/Listing.txt',f"""TITLE
{title} | Printable {pick('Money Management','Civics and Leadership')} Simulation for Ages 9–13

DESCRIPTION
{descr}

Three digital downloads for printing and writing by hand. The main book has 52 pages, and every PDF page number matches the number printed on the page. The color cover is a separate one-page file, so you can skip it to save ink. The five-page teaching pack includes a two-page lesson and scoring guide plus three spare ledger pages for another player. Print US Letter at actual size. No interactive fields or physical shipment.

One household or one educator may reproduce pages for their own learners. Please do not redistribute the files or sell copies. Text, layout and illustrations were created with generative AI.

SELLER ONLY
Test price USD 9.99. Select instant digital download. Attach only {slug}.pdf, {slug}-Cover.pdf and Teacher-Guide-and-Replay.pdf. Use the six Gallery images in order. Check storefront thumbnail, category, AI disclosure, seller eligibility, shop policies and payment settings before publishing.
Tags
"""+'\n'.join(tags)+'\nhttps://www.etsy.com/legal/creativity/')
put('Promotion/Pitches.txt',f"""LIBRARY OR BOOKSELLER
Subject    {title} by Teddy Nana, an illustrated decision workbook for ages 9–13

Hello,

{lead}

That question opens my book {title}. Students work through thirty decisions, follow consequences and make a short final presentation. Library readers can keep answers on separate sheets. Would you consider the enclosed three-day preview for your youth enrichment program?

Teddy Nana

TEACHERS AND HOMESCHOOL GROUPS
Subject    Could your students defend a difficult decision with two numbers?

Hello,

{pitch}

My printable workbook {title} includes a six-session plan, an eight-point reasoning rubric and reusable ledger pages. The attached preview contains the first three scenarios. Would you try the opening decision in pairs and ask each learner to explain the other side?

Teddy Nana

SHORT PROMOTIONAL CAPTION
{tag} {hook} {final} Try the first three days of {title} by Teddy Nana.

The sample omits the outcome guide. Supply your live listing link when available. These are optional outreach drafts. No messages have been sent.""")
put('START-HERE.txt',f"""{title} • Teddy Nana • English
Read Etsy/{slug}.pdf first. This is the customer workbook. Its PDF page numbers match the printed page numbers. The color cover is a separate file.
Etsy    Attach only the three PDFs in Etsy: the book, its cover and the teacher guide. See Listing.txt and Gallery for sales assets.
KDP    Use Submission.txt and the two production PDFs inside KDP.
Promotion    Cover, sample and outreach drafts. The sample is for discovery.
Source    Private text, artwork and production scripts. Do not distribute this ZIP to customers.

Review before release. Price suggestions are untested. No listing, ISBN, proof order or external outreach has been completed. The artwork is AI-generated. The cover illustration was redrawn with Kling AI at 2496 pixels wide and resampled to 2100 for print placement. Check detail on a physical proof. The age range is a design target. Younger readers may need help with percentages and following linked choices.

To rebuild, keep the {role} folder name and directory structure. Edit story.txt with vertical bars separating illustration ID, title, story, A, B, question one, question two, cost and points A, cost and points B, explanation. In the source, positive costs reduce the balance. Edit the model and worked examples together if values change. Use Python 3, ReportLab, PyMuPDF, Barlow Condensed Bold and Inter Regular and Bold. Update font paths at the start of produce.py for your computer. Run produce.py on a copy. It overwrites output files.""")
