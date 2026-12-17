import math,os
def f(n,k=1):
 d,s=n-1,0
 while~d&1:d//=2;s+=1
 for a in range(2,38):
  if n%a<1:return a
  x=pow(a,d,n)
  if 1<x<n-1 and all((x:=x*x%n)+1-n for _ in range(s-1)):break
 else:return n
 x=y=2;d=1
 while d<2:x=(x*x+k)%n;y=(y*y+k)%n;y=(y*y+k)%n;d=math.gcd(x-y,n)
 return f(d)if d<n else f(n,k+1)
a,=os.listdir('/input');w=open('/output/'+a[:-2]+'out','w')
for n in map(int,open('/input/'+a).read().split()[1:]):
 t=1
 while n>1:
  p=f(n);e=0
  while n%p<1:n//=p;e+=1
  t*=(p**-~e-1)//(p-1)
 print(t,file=w)
