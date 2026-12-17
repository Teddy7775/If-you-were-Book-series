from itertools import product
from pathlib import Path
M=Path(__file__).resolve().parents[1].name=='Millionaire'
D=[l.split('|') for l in Path(__file__).with_name('story.txt').read_text().splitlines()]
links={3:16,2:21,19:24,6:28} if M else {2:11,5:15,12:22,18:27}
# Win conditions: (money target, points target). Final money for Millionaire
# is spendable cash plus the Day 1 reserve (400 for A, 300 for B).
TARGET=(850,50) if M else (95,60)
def final_total(route):
 m,s=run(route)[-1]
 return m+((400 if route[0]==0 else 300) if M else 0),s
def wins(route):
 m,s=final_total(route);return m>=TARGET[0] and s>=TARGET[1]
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
def run(route):
 x={};m=1000 if M else 240;s=0;out=[]
 for n,b in enumerate(route,1):
  x[n]=b;v,h=delta(n,b,x);m-=v+(10 if M and n%5==0 else 0);s+=h;out.append((m,s))
 return out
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
