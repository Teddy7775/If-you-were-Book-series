from itertools import product
from pathlib import Path
M=Path(__file__).resolve().parents[1].name=='Millionaire'
D=[l.split('|') for l in Path(__file__).with_name('story.txt').read_text().splitlines()]
links={3:16,2:21,19:24,6:28} if M else {2:11,5:15,12:22,18:27}
# Win conditions: (money target, points target).
TARGET=(890,50) if M else (95,60)
# Millionaire savings (P2, crunch plus return). Day 1 moves RESERVE[A/B] into
# locked savings that pay RETURN percent at the end. On DEPOSIT_DAY a
# refundable deposit leaves spendable cash; it comes back on REFUND_DAY. If
# spendable cash ever drops below zero, the savings are broken once: the whole
# reserve returns to spendable cash, FEE is paid and the return is lost.
RESERVE=(400,300);RETURN=10;FEE=20;DEPOSIT=350;DEPOSIT_DAY=20;REFUND_DAY=30
def delta(n,b,x):
 v,s=map(int,D[n-1][7+b].split(','))
 if M:
  if n==16:v+=35*x[3]
  if n==21 and not b:v+=28*x[2]
  if n==24:v+=3*(1-x[19])
  if n==28:v-=45*(1-x[6])
 else:
  if n==11:v+=8*x[2]
  if n==15:v+=6*x[5]
  if n==22:v+=7*x[12]
  if n==27:v+=5*x[18]
 return v,s
def bill(n):return 10 if M and n%5==0 else 0
def advance(n,b,x,m,s,res,broke):
 v,h=delta(n,b,x);m-=v+bill(n);s+=h
 if M:
  if n==1:res=RESERVE[b]
  if n==DEPOSIT_DAY:m-=DEPOSIT
  if n==REFUND_DAY:m+=DEPOSIT
  if m<0 and not broke:m+=res-FEE;res=0;broke=True
 return m,s,res,broke
def play(route):
 x={};st=(1000 if M else 240,0,0,False);out=[]
 for n,b in enumerate(route,1):
  x[n]=b;st=advance(n,b,x,*st);out.append(st)
 return out
def run(route):return [(m,s) for m,s,_,_ in play(route)]
def final_total(route):
 m,s,res,broke=play(route)[-1]
 return m+res+(0 if broke else res*RETURN//100),s
def wins(route):
 m,s=final_total(route);return m>=TARGET[0] and s>=TARGET[1]
def bounds(n):
 m=(1000-10*(n//5)) if M else 240
 a=b=m;c=d=0
 for i in range(1,n+1):
  if i in links.values():continue
  j=links.get(i,99)
  vals=[tuple(sum(z) for z in zip(delta(i,x,{}),delta(j,y,{i:x}) if j<=n else (0,0))) for x,y in product(range(2),repeat=2)]
  u,v=zip(*vals);a-=max(u);b-=min(u);c+=min(v);d+=max(v)
 return a,b,c,d
if __name__=='__main__':
 assert len(D)==30 and all(len(d)==10 for d in D)
 print(bounds(30),min(bounds(n)[0] for n in range(1,31)))
 for r in [[0]*30,[1]*30,[0,1]*15]:print(run(r)[4::5])
