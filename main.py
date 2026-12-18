import math,glob
h,=glob.glob('/input/*')
p=open(h.replace('in','out'),'w')
def e(f,d=1):
 i=f-1 or 1;i//=i&-i
 if all(pow(d,i,f)<2 or f-1 in(pow(d,i<<p,f)for p in range(91))for d in range(91)):return f
 i=p=n=1
 while n==1:p=p*p%f+d;i=i*i%f+d;i=i*i%f+d;n=math .gcd(i-p,f)
 return e(n,d+1)
d,*n=map(int,open(h))
for d in n:
 i,f=2,1
 while d-1:
  n=1
  while d%i<1:d//=i;n=n*i+1
  f*=n;i=e(d)
 print(f,file=p)