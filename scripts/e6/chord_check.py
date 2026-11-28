from mpmath import mp, mpf, cos, sin, sqrt, pi, ellipe, fsum, sinc
mp.dps=45
r=mpf('1e-6'); P=4*ellipe(1-r*r)
for N,d in [(10811,8),(563307,12)]:
    h=2*pi/N
    pts=[(cos(j*h), r*sin(j*h)) for j in range(N)]+[(mpf(1),mpf(0))]
    PN=fsum(sqrt((pts[j+1][0]-pts[j][0])**2+(pts[j+1][1]-pts[j][1])**2) for j in range(N))
    print(f"N={N}: chord-based sinc error = {mp.nstr(abs(PN/sinc(pi/N)/P-1),8)}")
