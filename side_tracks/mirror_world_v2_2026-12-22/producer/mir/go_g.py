import warnings;warnings.filterwarnings('ignore')
import signal,time,json
from mir_e import *
import mir_d
from scipy.integrate import solve_ivp
from multiprocessing import Pool
# --- taux par canal : reponse lineaire, unites T^8/(pi^5) ; |M|^2 somme = 8(t2+u2) ann, 8(s2+u2) diff, x 1/M^4
def rate(kind,fd,N=6_000_000,seed=3):
  g=np.random.default_rng(seed);E1=g.gamma(3.5,1.05,N);E2=g.gamma(3.5,1.05,N)
  from scipy.stats import gamma as G
  pw=G.pdf(E1,3.5,scale=1.05)*G.pdf(E2,3.5,scale=1.05)
  def iso():
    c=g.uniform(-1,1,N);p=g.uniform(0,2*np.pi,N);s=np.sqrt(1-c*c);return np.array([s*np.cos(p),s*np.sin(p),c])
  n1,n2=iso(),iso();p1,p2=E1*n1,E2*n2;P0=E1+E2;P=p1+p2;s=np.maximum(P0**2-(P**2).sum(0),1e-12);w=np.sqrt(s)
  k=iso()*w/2;b=P/P0;gm=P0/w;bk=(b*k).sum(0);E3=gm*(w/2+bk);p3=k+((gm-1)*bk/np.maximum((b*b).sum(0),1e-15)+gm*w/2)*b;E4=P0-E3
  t=-2*(E1*E3-(p1*p3).sum(0));u=-s-t
  F=(lambda e:1/(np.exp(e)+1)) if fd else (lambda e:np.exp(-e));B=(1-F(E3))*(1-F(E4)) if fd else 1.
  M2=8*((t*t if kind=='a' else s*s)+u*u);W=P0**2 if kind=='a' else .5*(E1-E3)**2
  x=(4*np.pi)**2*E1*E2/4/(2*np.pi)**6/(8*np.pi)*F(E1)*F(E2)*B*M2*W/pw
  return x.mean()*np.pi**5,x.std()/N**.5*np.pi**5
def r0(m):
  mp=m*.1497/(1-.039*m);Tcq=.1497+.039*mp;mN=.8+mp if mp<=.806 else 1.634+(4.796-1.634)/(2.984-.806)*(mp-.806)
  return 5.03/(mN/Tcq*Tc)
LM=np.log([5,8,8.5,9,10.06,12.575,16.77,21,40,1e4]);LS=np.log([4.607e-45,1.792e-46,1.367e-46,1.112e-46,4.73e-47,1.42e-47,5.22e-48,3.2647e-48,2.2e-48,2.2e-48])
def MDD(mX):
  mN=.939;mu=mX*mN/(mX+mN);q=.02212
  def L(M,m):
    r=4*m*m/q/q;b=np.sqrt(1+r);return np.log(M*M/m/m)+5/3-r-b*(1-r/2)*np.log((b+1)/(b-1))
  sg=lambda M:mu*mu/np.pi*(1/137.036/np.pi*54/131.3*sum(L(M,m) for m in(.000511,.10566,1.77686)))**2/M**4*.38938e-27
  return brentq(lambda M:sg(M)-float(np.exp(np.interp(np.log(mX),LM,LS))),100,1e6)/1e3
def run2(R,m,r,n,qonly,rtol=1e-6):
  G=TAB[n];Tp=r*Tc;mm=m*Tp;nq=21. if qonly else 37.
  def w_(T):u=min(1.,max(0.,(T-.9*Tp)/(.2*Tp)));return u**3*(10-15*u+6*u*u)
  def both(T):w=w_(T);h=3*(1-w)*f(mm/T);return 37*w+h,nq*w+h
  sv=lambda T:K*G(T)*T**3
  sd=lambda T:K*(2+both(T)[0])*T**3
  rc=lambda T:.75*K*both(T)[1]*T**4
  H=lambda T,t:np.sqrt(8*np.pi/3*.75*(T*sv(T)+t*sd(t)))/MPl
  H0=H(Tp,Tp);d=lambda s,T:(s(T*1.0005)-s(T*.9995))/np.log(1.0005/.9995)
  def rhs(N,y):
    T,t=np.exp(y);J=R*H0*(T/Tp)**5*(rc(T)-rc(t))/H(T,t);return [(-3*sv(T)-J/T)/d(sv,T),(-3*sd(t)+J/t)/d(sd,t)]
  ev=lambda N,y:y[0]-np.log(.004)
  ev.terminal=True;q=solve_ivp(rhs,[0,30],np.log([3*Tp]*2),method='BDF',events=ev,rtol=rtol,atol=rtol/100,max_step=.05)
  T,t=np.exp(q.y[:,-1]);return 4.40*(sd(t)*3.91/2/sv(T))**(4/3),H0
def M1(n,r,cr,qonly):
  Tp=r*Tc;G=TAB[n];H0=np.sqrt(8*np.pi/3*.75*Tp*K*(G(Tp)+2+18.5+1.5*0)*Tp**3)/MPl;nq=21 if qonly else 37
  return (27*cr/np.pi**5*Tp**8/(H0*3*K*nq*Tp**3))**.25/1e3
lR=np.arange(.75,3.51,.125);ETA=[.6,.5,.4,.3,.2,.15,.1]
J={f'{n}_m{m}_e{e:g}':(n,m,r0(m)/e,e,True) for n in('B','SS') for m in(4,5,6) for e in ETA};J['ctl_B_m6_e0.5']=('B',6,3.42/.5,.5,False)
def _h(*a):raise TimeoutError
def g(a):
  k,i=a;n,m,r,e,q=J[k];signal.signal(signal.SIGALRM,_h)
  try:signal.alarm(20);x=run2(10**lR[i],m,r,n,q)[0];signal.alarm(0);return x
  except Exception:signal.alarm(0);return np.nan
if __name__=='__main__':
  t0=time.time();ab,sb,af,sf=rate('a',0),rate('s',0),rate('a',1),rate('s',1);print('taux MB ann',ab,'(576) diff x4/ann',4*sb[0]/ab[0],7/36,'| FD ann/MB',af[0]/ab[0],'diff x4/MB',4*sf[0]/ab[0]);cFD=(af[0]+4*sf[0]);print('cFD/annMB',cFD/576)
  print('r0',[round(r0(m),3) for m in(4,5,6)],'MDD',[(e,round(MDD(5.03/e),2)) for e in ETA])
  with Pool(2) as p:o=p.map(g,[(k,i) for k in J for i in range(len(lR))],chunksize=2)
  res={}
  for k,D in zip(J,np.array(o).reshape(len(J),-1)):
    n,m,r,e,q=J[k];fl=4.40*(3.91/TAB[n](r*Tc))**(4/3);w=win(lR,np.nan_to_num(D,nan=9),.107);mdd=MDD(5.03/e);c=cFD if q else 576.;ra=None
    if w:hi=M1(n,r,c,q)*10**(-w[0]/4);lo=M1(n,r,c,q)*10**(-w[1]/4);ra=hi/mdd
    res[k]=dict(r=r,eta=e,min=float(np.nanmin(D)),floor=fl,MDD=mdd,ratio=ra,Mmax=hi if w else None,Mlow=lo if w else None,D=[float(x) for x in D])
    print('%-14s r=%.2f mB=%.1f min %.4f pl %.4f MDD %.2f'%(k,r,5.03/e,np.nanmin(D),fl,mdd),('Mmax %.2f Mlow<%.2f ratio %.3f %s'%(hi,lo,ra,'OUVERTE' if ra>1 else 'fermee DD')) if w else 'fermee chaleur','nan%d'%np.isnan(D).sum(),'' if np.nanmin(D)>=fl else 'SOUS PLANCHER',flush=True)
  json.dump(dict(lR=list(lR),cFD=cFD,res=res),open('RESULT_MIR4b.json','w'));print(time.time()-t0)
