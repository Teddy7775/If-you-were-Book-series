from pathlib import Path
from itertools import product
D=[x.split('|') for x in Path(__file__).with_name('decisions.txt').read_text().splitlines()]
def value(n,b,x):
 m,r=map(int,D[n-1][6+b].replace('−','-').split(','))
 if n==13 and not b:m-=300*x[3]
 if n==16:m+=120*x[4]
 if n==22:m+=200*(1-x[11])
 if n==23 and not b:m-=160*x[15]
 if n==25 and not b:m-=500*x[1]
 return m,r
# Win conditions (P4): (cash target, trust target).
TARGET=(12600,40)
# Trust gates (P4): {day: (trust needed after that day's points, cash bonus)}.
GATES={20:(26,800),29:(38,800)}
def sim(route):
 x={};m=10000;r=0;out=[]
 for n,b in enumerate(route,1):
  x[n]=int(b);v,s=value(n,int(b),x);m+=v-1000*(n%5==0);r+=s
  if n in GATES and r>=GATES[n][0]:m+=GATES[n][1]
  out.append((m,r))
 return out
def wins(route):
 m,r=sim(route)[-1];return m>=TARGET[0] and r>=TARGET[1]
pairs={1:25,3:13,4:16,11:22,15:23}
def bounds(n):
 a=b=10000-1000*(n//5);c=d=0
 for i in range(1,n+1):
  if i in pairs.values():continue
  j=pairs.get(i,99)
  vals=[tuple(sum(z) for z in zip(value(i,x,{}),value(j,y,{i:x}) if j<=n else (0,0))) for x,y in product(range(2),repeat=2)]
  u,v=zip(*vals);a+=min(u);b+=max(u);c+=min(v);d+=max(v)
 return a,b,c,d
if __name__=='__main__':
 print(bounds(30),min(bounds(n)[0] for n in range(1,31)))
 for x in ['0'*30,'1'*30,'01'*15]:print(sim(x)[4::5])
