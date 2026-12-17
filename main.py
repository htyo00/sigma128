from math import gcd as G,prod
from os import listdir as L
B=range(2,38)
def P(n):
 for p in B:
  if n%p<1:return n==p
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in B:
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def R(n):
 if n%2<1:return 2
 c=1
 while 1:
  y=2;r=g=1
  while g<2:
   x=y;q=k=1
   for _ in range(r):y=(y*y+c)%n
   while k<=r and g<2:
    z=y
    for _ in range(min(128,r-k+1)):
     y=(y*y+c)%n;q=q*(x-y)%n
    g=G(q,n);k+=128
   r*=2
  if g<n:return g
  g=1
  while g<2:
   z=(z*z+c)%n;g=G(x-z,n)
  if g<n:return g
  c+=1
def F(n,d):
 if n<2:return
 if P(n):d[n]=d.get(n,0)+1;return
 p=R(n);F(p,d);F(n//p,d)
def S(n):
 d={};F(n,d);return prod((p**(e+1)-1)//(p-1)for p,e in d.items())
f=L('/input')[0]
open('/output/'+f[:-2]+'out','w').write('\n'.join(map(lambda x:str(S(int(x))),open('/input/'+f,'rb').read().split()[1:]))+'\n')
