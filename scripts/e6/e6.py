import mpmath as mp
import csv,sys,os
from pathlib import Path
OUT=Path(__file__).resolve().parents[2]/'output'/'e6'
RATIOS=os.environ.get('E6_RATIOS','1,0.9,0.5,0.1,0.01,0.001,0.0001,0.000001').split(',')
DIGITS=[8,12,16,20,30]
CAP=3001

def run(dps):
 mp.mp.dps=dps; rows=[]
 target=OUT/f'e6_{dps}.csv'
 if target.exists():
  with target.open(newline='') as f: rows=list(csv.DictReader(f))
 completed={(x['r'],int(x['digits'])) for x in rows}
 for rs in RATIOS:
  r=mp.mpf(rs); A=(1+r)/2; lam=(1-r)/(1+r); P=4*mp.ellipe(1-r*r)
  def env(m):
   B=mp.exp(mp.loggamma(m-mp.mpf('.5'))-mp.loggamma(m+1))/(2*mp.sqrt(mp.pi)); q=lam**m
   base=A*B*q; s=1-lam*lam
   return base*mp.sqrt(s),base*mp.sqrt(s+3*lam*lam/(2*(mp.mpf(m)+1)))
  def bounds(m):
   if not lam:return mp.mpf(0),mp.mpf(0)
   lo,u=env(m); q=lam**m
   return 4*mp.pi/P*lo,4*mp.pi/P*u*mp.polylog(mp.mpf('1.5'),q)/q
  def first(pred):
   lo=0; hi=1
   while not pred(2*hi+1):hi*=2
   while hi-lo>1:
    mid=(lo+hi)//2
    if pred(2*mid+1):hi=mid
    else:lo=mid
   return 2*hi+1
  def alias(N):
   if not lam:return mp.mpf(0),mp.mpf(0),0
   m=N//(2 if N%2==0 else 1); q=lam**m; total=mp.mpf(0)
   for j in range(1,10001):
    k=j*m
    B=mp.exp(mp.loggamma(k-mp.mpf('.5'))-mp.loggamma(k+1))/(2*mp.sqrt(mp.pi))
    c=-A*B*lam**k*mp.hyp2f1(-mp.mpf('.5'),k-mp.mpf('.5'),k+1,lam*lam)
    total+=c*((-1)**j if N%2==0 else 1)
    tail=env((j+1)*m)[1]/(1-q)
    if tail <= abs(total)*mp.mpf('1e-35'):return 4*mp.pi*total/P,4*mp.pi*tail/P,j
   raise RuntimeError('alias cap')
  def direct(N):
   h=2*mp.pi/N; x,y=mp.mpf(1),mp.mpf(0); terms=[]
   for j in range(1,N+1):
    xx,yy=(mp.mpf(1),mp.mpf(0)) if j==N else (mp.cos(j*h),r*mp.sin(j*h))
    terms.append(mp.sqrt((xx-x)**2+(yy-y)**2)); x,y=xx,yy
   return mp.fsum(terms)/mp.sinc(mp.pi/N)/P-1
  def fmt(x):return mp.nstr(x,25) if x is not None else ''
  for d in DIGITS:
   if (rs,d) in completed:continue
   eps=mp.mpf(10)**(-d)
   ns=3 if r==1 else first(lambda n:bounds(n)[1]<=eps)
   nl=3 if r==1 else first(lambda n:bounds(n)[0]<=eps)
   er,tail,j=alias(ns); lo,up=bounds(ns)
   def meets(n):
    v,t,_=alias(n)
    if abs(v)+t<=eps:return True
    if abs(v)-t>eps:return False
    raise RuntimeError('ambiguous alias threshold')
   left=(nl-1)//2-1; right=(ns-1)//2
   while right-left>1:
    mid=(left+right)//2
    if meets(2*mid+1):right=mid
    else:left=mid
   nm=2*right+1
   de=direct(ns) if ns<=CAP else None
   lead=2*mp.sqrt(mp.pi*r)/P*mp.mpf(ns)**(-mp.mpf('1.5'))*lam**ns
   e3,t3,_=alias(3*ns); s=mp.sinc(mp.pi/ns); s3=mp.sinc(mp.pi/(3*ns))
   trip=(9*s3*(1+e3)-s*(1+er))/8-1
   strip=mp.mpf(0) if r==1 else mp.pi*mp.sqrt(1+(1-r*r)*mp.sinh(mp.mpf('.95')*mp.atanh(r))**2)/mp.expm1(2*mp.mpf('.95')*mp.atanh(r)*ns)
   passed=(r==1 or (lo<=abs(er)-tail and abs(er)+tail<=up and up<=eps))
   if de is not None:passed=passed and abs(de-er)<=tail+mp.mpf(10)**(-dps+8)
   rows.append(dict(r=rs,digits=d,N_safe=ns,N_necessary=nl,N_min_alias=nm,excess=ns-nm,alias_terms=j,error=fmt(abs(er)),tail=fmt(tail),lower=fmt(lo),upper=fmt(up),bound_ratio=fmt(up/abs(er) if er else None),leading_ratio=fmt(abs(er)/lead if lead else None),strip_bound=fmt(strip),direct_error=fmt(abs(de) if de is not None else None),direct_checked=de is not None,tripling_error=fmt(abs(trip)),matched_sinc_error=fmt(abs(e3)),passed=passed))
   print(dps,rs,d,ns,nm,passed,flush=True)
   with open(OUT/f'e6_{dps}.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]); w.writeheader();w.writerows(rows)
 return rows
if __name__=='__main__':
 for dps in map(int,sys.argv[1:] or ['80','120']):run(dps)
