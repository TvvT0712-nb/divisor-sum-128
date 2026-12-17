import math,os
def f(n,c=1):
 d=n-1;s=0
 while~d&1:d//=2;s+=1
 for a in range(2,38):
  if n%a<1:return a
  x=pow(a,d,n)
  if 1<x<n-1 and all((x:=x*x%n)!=n-1 for _ in range(s-1)):break
 else:return n
 x=y=2;d=1
 while d<2:
  x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n;d=math.gcd(x-y,n)
 return f(d)if d<n else f(n,c+1)
g,=os.listdir('/input');o=open('/output/'+g[:-2]+'out','w')
for n in map(int,open('/input/'+g).read().split()[1:]):
 t=1
 while n>1:
  p=f(n);e=0
  while n%p<1:n//=p;e+=1
  t*=(p**-~e-1)//(p-1)
 print(t,file=o)
