import math,os
def r(n,c=1):
 d=n-1;s=0
 while~d&1:d//=2;s+=1
 for a in range(2,38):
  if n%a<1:return[n]if n<=a else r(a)+r(n//a)
  x=pow(a,d,n)
  if 1<x<n-1 and all((x:=x*x%n)!=n-1 for _ in range(s-1)):break
 else:return[n]
 x=y=2;d=1
 while d<2:
  x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n;d=math.gcd(x-y,n)
 return r(d)+r(n//d)if d<n else r(n,c+1)
f,=os.listdir('/input');o=open('/output/'+f[:-2]+'out','w')
for n in map(int,open('/input/'+f).read().split()[1:]):
 L=r(n)
 print(math.prod((p**(L.count(p)+1)-1)//(p-1)for p in set(L)),file=o)