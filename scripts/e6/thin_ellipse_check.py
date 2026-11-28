import time
from mpmath import mp, mpf, sin, sqrt, pi, ellipe, fsum, loggamma, exp, polylog
mp.dps=45
r=mpf('1e-6'); A=(1+r)/2; lam=(1-r)/(1+r); P=4*ellipe(1-r*r)
def up(n):
    B=exp(loggamma(n-mpf('.5'))-loggamma(n+1))/(2*sqrt(pi)); q=lam**n
    return 4*pi/P*A*B*sqrt(1-lam**2+3*lam**2/(2*(n+1)))*polylog(1.5,q)
def lo(n):
    B=exp(loggamma(n-mpf('.5'))-loggamma(n+1))/(2*sqrt(pi)); return 4*pi/P*A*B*lam**n*sqrt(1-lam**2)
def first(f):
    lo_,hi=0,1
    while not f(2*hi+1): hi*=2
    while hi-lo_>1:
        k=(lo_+hi)//2
        if f(2*k+1): hi=k
        else: lo_=k
    return 2*hi+1
def err(N):
    h=2*pi/N; s=fsum(sqrt(r*r+(1-r*r)*sin(h*(j+mpf(1)/2))**2) for j in range(N))
    return abs(h*s-P)/P
for d in [8,12,16,20,30]:
    eps=mpf(10)**-d; t=time.time()
    ns=first(lambda n: up(n)<=eps); nn=first(lambda n: lo(n)<=eps)
    e=err(ns)
    print(f"r=1e-6 d={d}: N_safe={ns} N_necessary={nn} direct_err={mp.nstr(e,6)} bound={mp.nstr(up(ns),6)} ratio={mp.nstr(up(ns)/e,5)} pass={e<=up(ns)<=eps} ({time.time()-t:.0f}s)", flush=True)
