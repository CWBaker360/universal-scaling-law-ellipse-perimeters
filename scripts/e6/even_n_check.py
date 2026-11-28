from mpmath import mp, mpf, sin, sqrt, pi, ellipe, fsum, loggamma, exp
mp.dps=60
for r,N in [(mpf('0.5'),60),(mpf('0.1'),200),(mpf('0.01'),600),(mpf('0.001'),600),(mpf('1e-4'),2000)]:
    A=(1+r)/2; lam=(1-r)/(1+r); P=4*ellipe(1-r*r); m=N//2
    B=lambda k: exp(loggamma(k-mpf('.5'))-loggamma(k+1))/(2*sqrt(pi))
    U=lambda k: A*B(k)*lam**k*sqrt(1-lam**2+3*lam**2/(2*(k+1)))
    L=lambda k: A*B(k)*lam**k*sqrt(1-lam**2)
    h=2*pi/N; M=h*fsum(sqrt(r*r+(1-r*r)*sin(h*(j+mpf(1)/2))**2) for j in range(N))
    d=M-P
    print(f"r={float(r):g} N={N}: M-P={mp.nstr(d,6)} lower={mp.nstr(4*pi*(L(m)-U(2*m)),6)} upper={mp.nstr(4*pi*U(m),6)} ok={4*pi*(L(m)-U(2*m))<=d<=4*pi*U(m)}")
