import os,math
def P(n):
 d,s=n-1,0
 while~d&1:d//=2;s+=1
 for a in 2,3,5,7,11,13,17,19,23,29,31,37:
  x=pow(a,d,n)
  if x-1 and x+1-n:
   for _ in range(s-1):
    x=x*x%n
    if x==n-1:break
   else:return 1
def R(n):
 c=1
 while 1:
  y=2
  r=q=g=1
  while g<2:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while g<2>k-r:
    for _ in range(min(128,r-k)):y=(y*y+c)%n;q=q*(x-y)%n
    g=math.gcd(q,n)
    k+=128
   r+=r
  if g<n:return g
  c+=1
def S(n):
 f=[]
 for p in range(2,99):
  while n%p<1:f+=[p];n//=p
 t=[n]
 for n in t:
  if n>1:
   if P(n):d=R(n);t+=d,n//d
   else:f+=[n]
 return math.prod((p**-~f.count(p)-1)//(p-1) for p in set(f))
i=os.getenv('MAKEFUN_INPUT_DIR','/input')
o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f,=os.listdir(i)
print(*map(S,map(int,open(i+'/'+f).read().split()[1:])),sep='\n',file=open(o+'/'+f[:-2]+'out','w'))
