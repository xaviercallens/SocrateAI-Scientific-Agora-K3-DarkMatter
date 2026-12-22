import numpy as np, json, time
from scipy.integrate import solve_ivp, quad
from scipy.interpolate import PchipInterpolator as P
from scipy.optimize import brentq
MPl=1.22e19;Tc=.155
_T=np.array([1e-3,.005,.02,.05,.1,.13,.15,.17,.2,.3,.5,1,2,5,20]);_g=np.array([10.75,10.75,10.9,12.,17.5,22,27,34,44,57,64,73,80,86,100.])
_gl=P(np.log(_T),_g);GS=[1.0];WD=[.05]
def gv(T):
  g=float(_gl(np.log(np.clip(T,1e-3,20))));w=np.clip((np.log(T)-np.log(.02))/(np.log(.1)-np.log(.02)),0,1);return g*(1+(GS[0]-1)*w)
# facteur entropie d'un boson massif (par d.l.), x=m/T
xs=np.concatenate([[1e-4],np.linspace(.05,80,600)])
def fs(x):
  I=quad(lambda u:u*u*(np.sqrt(u*u+x*x)+u*u/(3*np.sqrt(u*u+x*x)))/np.expm1(np.sqrt(u*u+x*x)),1e-9,60+x*.3,limit=200)[0]
  return 45/(4*np.pi**4)*I*1.0
F=np.array([fs(x) for x in xs]);lF=P(xs,np.log(np.maximum(F,1e-300)));f=lambda x:float(np.exp(lF(min(x,80.))))
def gc(T,Tcp,m): 
  u=min(1.,max(0.,(T-Tcp*(1-2*WD[0]))/(4*WD[0]*Tcp)));w=u*u*u*(10-15*u+6*u*u);return 37*w+(1-w)*3*f(m/T)
K=2*np.pi**2/45
def run(R,r=5.36,mr=3.,case='A',mode='cut',full=False,Tend=.004,rtol=1e-6):
  Tcp=r*Tc;m=mr*Tcp;gl=2. if case=='A' else 10.75
  gcut=lambda T:gc(T,Tcp,m)
  sv=lambda T:K*gv(T)*T**3
  sd=lambda T:K*(gl+gcut(T))*T**3
  if mode=='ref': rc=lambda T:.75*T*K*(gl+gcut(T))*T**3
  else: rc=lambda T:.75*T*K*gcut(T)*T**3
  H=lambda T,t:np.sqrt(8*np.pi/3*.75*(T*sv(T)+t*sd(t)))/MPl
  H0=H(Tcp,Tcp)
  d=lambda s,T:(s(T*1.0005)-s(T*.9995))/np.log(1.0005/.9995)
  off=[False]
  def rhs(N,y):
    T,t=np.exp(y);J=R*H0*(T/Tcp)**5*(rc(T)-rc(t))/H(T,t)
    if off[0]:J=0.
    return [(-3*sv(T)-J/T)/d(sv,T),(-3*sd(t)+J/t)/d(sd,t)]
  T0=3*Tcp;kw=dict(method='BDF',rtol=rtol,atol=rtol/100,max_step=.05);y0=np.log([T0,T0]);n0=0.
  if mode=='abrupt':
    e1=lambda N,y:y[0]-np.log(Tcp*1.15)
    e1.terminal=True;q=solve_ivp(rhs,[0,30],y0,events=e1,**kw);y0=q.y[:,-1];n0=q.t[-1];off[0]=True
  ev=lambda N,y:y[0]-np.log(Tend)
  ev.terminal=True;q=solve_ivp(rhs,[n0,n0+30],y0,events=ev,**kw)
  T,t=np.exp(q.y[:,-1]);a=np.exp(q.t[-1])
  # entropie comobile finale -> temps tardif
  if case=='A': x=(sd(t)*3.91/2/sv(T))**(1/3); D=8/7*(11/4)**(4/3)*x**4
  else: x=(sd(t)/sv(T))**(1/3); D=7.40*x**4
  if full:return D,q,(sv(T)*a**3/sv(T0),sd(t)*a**3/sd(T0))
  return D
def win(lR,D,th=.3):
  ok=D<th;n=ok.sum()
  if not n:return None
  i=np.where(ok)[0];lo,hi=i[0],i[-1]
  z=lambda a,b:lR[a]+(np.log(th)-np.log(D[a]))/(np.log(D[b])-np.log(D[a]))*(lR[b]-lR[a])
  return float(z(lo-1,lo) if lo else lR[0]),float(z(hi,hi+1) if hi<len(D)-1 else lR[-1]),bool(n==hi-lo+1),bool(hi==len(D)-1)
