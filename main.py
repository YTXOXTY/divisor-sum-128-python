import os
from math import gcd,prod
def P(n):
 d=n-1
 s=0
 while d%2<1:
  d//=2
  s+=1
 for a in 2,3,5,7,11,13,17,19,23,29,31,37:
  x=pow(a,d,n)
  if x in(1,n-1):
   continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:
    break
  else:
   return 0
 return 1
def R(n):
 c=1
 while 1:
  y=2
  r=q=g=1
  while g<2:
   x=y
   for _ in range(r):
    y=(y*y+c)%n
   k=0
   while k<r and g<2:
    for _ in range(min(32,r-k)):
     y=(y*y+c)%n
     q=q*(x-y)%n
    g=gcd(q,n)
    k+=32
   r+=r
  if g<n:
   return g
  c+=1
def S(n):
 f=[]
 for p in range(2,100):
  while n%p<1:
   f.append(p)
   n//=p
 t=[n]
 while t:
  n=t.pop()
  if n>1:
   if P(n):
    f.append(n)
   else:
    d=R(n)
    t+=d,n//d
 return prod((p**(f.count(p)+1)-1)//(p-1) for p in set(f))
i=os.getenv('MAKEFUN_INPUT_DIR','/input')
o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0]
a=map(int,open(i+'/'+f).read().split()[1:])
open(o+'/'+f[:-3]+'.out','w').write('\n'.join(map(str,map(S,a))))
