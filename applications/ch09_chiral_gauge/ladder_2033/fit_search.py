"""Ladder fit without a known frequency: least-squares scan of omega over a common grid for R=50 and R=100, then refine.
At fixed omega the amplitude, phase and offset are linear, so the scan is exact. Noise and times as in shots_omega.py: a cosine
with the zero-point spread only. R is computed from each fitted omega. Card R13-ch09-01, 2026-12-29.

Run: python3 fit_search.py > fit_search.out    (seconds)"""
import numpy as np
E2,V,KICK,T,N,L=.0025,2.,2.,47.5,40,48
t=T*(np.arange(N)+.5)/N; om=lambda R:np.sqrt(E2*V*R/(2*np.pi)); rng=np.random.default_rng(3)
grid=np.linspace(.05,.6,1101)
Q=[np.linalg.qr(np.c_[np.cos(w*t),np.sin(w*t),np.ones(N)])[0] for w in grid]; Q=np.array(Q)
c=[np.linalg.qr(np.cos(w*t)[:,None])[0] for w in grid]; C=np.array(c)
for R in(50,100):
    w=om(R); s=np.sqrt(w/(2*E2*L)); y=KICK*np.cos(w*t)+s*rng.standard_normal((4000,N))
    for name,B in(("four-parameter",Q),("amplitude+omega",C)):
        p=np.concatenate([(np.einsum('gnk,rn->rgk',B,yy)**2).sum(2) for yy in np.array_split(y,20)])
        f=grid[p.argmax(1)]; r=f/w-1; Rf=2*np.pi*f**2/(E2*V); ok=abs(r)<.5
        mid=np.sqrt(om(50)*om(100))
        print(R,name,"rms all %.3f"%np.sqrt((r**2).mean()),"outside +-50%%: %.4f"%(~ok).mean(),"outside +-20%%: %.4f"%(abs(r)>.2).mean(),"rms inside %.3f"%np.sqrt((r[ok]**2).mean()),"R rms inside %.3f"%np.sqrt(((Rf[ok]/R-1)**2).mean()),"wrong side of midpoint %.4f"%((f>mid)!=(R==100)).mean())
