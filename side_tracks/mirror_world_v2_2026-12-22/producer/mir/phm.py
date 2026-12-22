import numpy as np,json,time,warnings;warnings.filterwarnings('ignore')
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from multiprocessing import Pool
me=.51099895;GF=1.1663787e-11;MPl=1.2209e22;hb=6.582119569e-22;al=1/137.036  # MeV
u,w=np.polynomial.laguerre.laggauss(60);xx=np.geomspace(.005,60,400)
def eint(z):
  E=np.hypot(u,z);F=np.exp(u)/(np.exp(E)+1);return 2/np.pi**2*(w*F*u*u*E).sum(),2/np.pi**2*(w*F*u**4/3/E).sum()
T_=np.array([eint(z) for z in xx]);lr,lp=CubicSpline(np.log(xx),T_[:,0]),CubicSpline(np.log(xx),T_[:,1])
def em(T):
  z=np.log(np.clip(me/T,.005,60));r=float(lr(z));p=float(lp(z));return T**4*(np.pi**2/15+r),T**4*(np.pi**2/45+p)
gL,gR,mL,mR=.727,.233,-.273,.233
Fm=lambda a,b:32*.884*(a**9-b**9)+56*.829*a**4*b**4*(a-b)
rnu=7/8*np.pi**2/15
def neff(m,tau,x,ng=50,T0=20.,full=False):
  y=np.geomspace(.03,18,ng)*T0*(x if x>0 else 1.) ;yy=np.geomspace(min(y[0],.03*T0),max(y[-1],18*T0),ng) ;l=np.log(yy);W=np.gradient(l)
  f0=1/np.expm1(np.minimum(yy/(x*T0),600)) if x>0 else 0*yy
  G=hb/tau if tau else 0.
  def rhs(N,s):
    a=np.exp(N);T,Te,Tm=s[:3]*T0/a;f=s[3:];p=yy/a;E=np.hypot(p,m)
    r,P=em(T);d=1e-4;drdT=(em(T*(1+d))[0]-em(T*(1-d))[0])/(2*d*T)
    c3=3/(2*np.pi**2);rA=c3*(W*p**3*E*f).sum()
    H=np.sqrt(8*np.pi/3*(r+rnu*(Te**4+2*Tm**4)+rA))/MPl
    df=-G*m/E*(f-1/np.expm1(np.minimum(E/T,600)))
    Q=-c3*(W*p**3*E*df).sum()
    k=GF**2/np.pi**5;qe=k*(4*(gL**2+gR**2)*Fm(T,Te)+2*Fm(Tm,Te));qm=k*(4*(mL**2+mR**2)*Fm(T,Tm)-Fm(Tm,Te))
    dT=(-3*(r+P)+(Q-qe-2*qm)/H)/drdT
    dTe=-Te+qe/H/(4*rnu*Te**3);dTm=-Tm+qm/H/(4*rnu*Tm**3)
    return np.concatenate([[(dT/T+1)*s[0],(dTe/Te+1)*s[1],(dTm/Tm+1)*s[2]],df/H])
  ev=lambda N,s:s[0]*T0/np.exp(N)-.01
  ev.terminal=True
  q=solve_ivp(rhs,[0,12],np.concatenate([[1,1,1],f0]),method='BDF',rtol=1e-6,atol=1e-9,events=ev)
  s=q.y[:,-1];return (11/4)**(4/3)*(s[1]**4+2*s[2]**4)/s[0]**4
def width(m,e):
  g=0
  for ml in(me,105.658):
    if m>2*ml:g+=al*e*e*m/3*np.sqrt(1-4*ml*ml/m/m)*(1+2*ml*ml/m/m)
  return g
eps_of=lambda m,tau:np.sqrt(hb/tau/width(m,1.))
def edd(m,MX,lim,Ed):
  mu=MX*.939/(MX+.939);q2=2*122.3*Ed*1e-6;M2=(m*1e-3)**2+q2;return np.sqrt(lim/(16*np.pi*al**2*mu**2/M2**2*(54/131.3)**2*.38938e-27))
DM={'5 GeV':(5.03,4.36e-45,2.),'166 GeV':(166.,5e-48,10.),'469 GeV':(469.,1.4e-47,10.)}
MS=[5,7,9,11,14,20,30,50,80,120,170,250,350];TS=np.geomspace(.003,3,13)
def job(a):
  try:return neff(*a)
  except Exception:return np.nan
if __name__=='__main__':
  t0=time.time();N0=neff(50,0,0);print('N_std',N0,'grille x2',neff(50,0,0,ng=100)-N0)
  print('controle court m=200',neff(200,1e-4,.6)-N0,' grille',neff(50,.1,.6)-neff(50,.1,.6,ng=100))
  xp=.316*(10.75/8.25)**(1/3);n=3*1.20206/np.pi**2*xp**3/(2*np.pi**2/45*10.75)
  print('S1 x',xp,'Omega h2 (10 MeV)',.01*n*2891/1.054e-5,'masse max stable eV',.12/(n*2891/1.054e-5)*1e9)
  J=[(m,t,x) for x in(.35,.6,1.26) for m in MS for t in TS]+[(m,1e-3,.6) for m in(6,7,8,9,10,11,12,14)]
  with Pool(2) as p:R=np.array(p.map(job,J,chunksize=3))-N0
  eq=R[-8:];print('S2 equilibre',dict(zip((6,7,8,9,10,11,12,14),np.round(eq,3))))
  A=R[:-8].reshape(3,len(MS),len(TS));out={}
  for ix,x in enumerate((.35,.6,1.26)):
    for im,m in enumerate(MS):
      D=A[ix,im];ok=(D>-.194)&(D<.086);tm=None
      if ok[0]:
        i=np.argmin(ok) if not ok.all() else len(ok)
        if i<len(ok):
          b=-.194 if D[i]<0 else .086;tm=float(np.exp(np.interp(b,*(lambda a,c:(a,c) if a[0]<a[1] else (a[::-1],c[::-1]))(D[i-1:i+1],np.log(TS[i-1:i+1])))))
        else:tm=float(TS[-1])
      em_=float(eps_of(m,tm)) if tm else None;out[f'{x}_{m}']=dict(tau=tm,eps_min=em_,D=[float(v) for v in D])
      print('x=%.2f m=%d tau_max %s eps_min %s'%(x,m,'%.3g'%tm if tm else '-','%.2e'%em_ if em_ else '-'),'dN(tau=.003,.05,.5,3)',np.round([D[0],np.interp(np.log(.05),np.log(TS),D),np.interp(np.log(.5),np.log(TS),D),D[-1]],3))
  for k,v in DM.items():print(k,'eps_max DD',{m:'%.1e'%edd(m,*v) for m in MS})
  def fen(x,k,mSN,eSN):
    g=np.geomspace(9,350,400);xs=[m for m in MS if out[f'{x}_{m}']['eps_min']];lo=np.exp(np.interp(np.log(g),np.log(xs),np.log([out[f'{x}_{m}']['eps_min'] for m in xs])));lo[g<xs[0]]=9
    hi=np.array([edd(m,*DM[k]) for m in g]);sn=np.where(g<mSN,np.maximum(eSN,2e-9/g),1.);o=(lo<np.minimum(hi,sn))
    if k=='5 GeV':o&=g>29
    return (round(g[o][0],1),'trous' if (np.diff(o.astype(int))<0).any() else '') if o.any() else None
  for x in(.35,.6,1.26):
    for k in DM:print('masse min : x',x,k,'sans SN',fen(x,k,0,1),'SN faible',fen(x,k,160,2.2e-10),'SN moyen',fen(x,k,230,1.7e-10),'SN severe',fen(x,k,490,4.5e-11))
  json.dump(dict(N0=N0,TS=list(TS),out=out),open('RESULT_PHM1.json','w'));print(time.time()-t0)
