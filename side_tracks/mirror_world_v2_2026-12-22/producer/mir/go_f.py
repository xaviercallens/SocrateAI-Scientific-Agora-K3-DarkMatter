import warnings;warnings.filterwarnings('ignore')
import signal,mir_d
from fractions import Fraction as Fr
from mir_e import *
from multiprocessing import Pool
lR=np.arange(.5,6.01,.25);r0={4.:4.14,5.:3.75,6.:3.42};ETA=[1.,.9,.8,.7,.6,.5,.4,.3];J={}
g0=mir_d.gc
def gq(T,Tcp,m):
  w=g0(T,Tcp,1e9)/37 if T>Tcp*.89 else 0.
  return w*(16+21*f(1.5*Tcp/T))+(1-w)*3*f(m/T)
for n in('B','SS'):
  for m in r0:
    for e in ETA:J[f'{n}_m{m:g}_e{e:g}']=(n,m,r0[m]/e,e,0)
  for e in(1.,.7,.6,.5,.4):J[f'{n}_m6q_e{e:g}']=(n,6.,3.42/e,e,1)
  J[f'{n}_m0.5_e0.5']=(n,.5,10.,.5,0)
def _h(*a):raise TimeoutError
def g(a):
  k,i=a;n,m,r,e,q=J[k];use(n);mir_d.gc=gq if q else g0;signal.signal(signal.SIGALRM,_h)
  try:
    signal.alarm(20);x=run(10**lR[i],mr=m,r=r);signal.alarm(0)
    if i%4:return x,0.
    signal.alarm(20);y=run(10**lR[i],mr=m,r=r,rtol=1e-9);signal.alarm(0);d=abs(x/y-1);return (x if d<.01 else np.nan),d
  except Exception:signal.alarm(0);return np.nan,-1.
LM=np.log([3,5,9,40]);LS=np.log([2.1e-42,6e-45,1.1e-46,2.2e-48]);lim=lambda m:float(np.exp(np.interp(np.log(m),LM,LS)))
def MDD(mX,portal):
  mN=.939;mu=mX*mN/(mX+mN);q=2e-3*mu
  def s(M):
    a=9. if portal=='q' else 3/(137.036*3*np.pi)*sum(np.log(M*M/max(x*x,q*q)) for x in(.000511,.1057,1.777))*54/131.3
    return mu*mu/np.pi*a*a/M**4*.3894e-27
  return brentq(lambda M:s(M)-lim(mX),100,1e6)/1e3
def M1(n,r,c):
  G=TAB[n];Tcp=r*Tc;H0=np.sqrt(8*np.pi/3*.75*Tcp*K*(G(Tcp)+39)*Tcp**3)/MPl
  return (c*9*3*2*4.5*4*192/np.pi**4/(12*np.pi)*Tcp**5/(48.7*H0))**.25/1e3
if __name__=='__main__':
  S=lambda NH,Ng=3:Fr(8*Ng+4*NH,22*Ng+13*NH)
  print('spharelons',S(1),S(2),'eta NH=1..5',[round(float(S(h)/S(1)),4) for h in range(1,6)],'NH->inf',round(4/13/(28/79),4))
  t=time.time()
  with Pool(2) as p:o=p.map(g,[(k,i) for k in J for i in range(len(lR))],chunksize=2)
  O=np.array([x[0] for x in o]).reshape(len(J),-1);E=np.array([x[1] for x in o]).reshape(len(J),-1);res={};old=json.load(open('RESULT_MIR3.json'))['res']
  for k,D,e_ in zip(J,O,E):
    n,m,r,e,q=J[k];fl=4.40*(3.91/TAB[n](r*Tc))**(4/3);Z=np.nan_to_num(D,nan=9);i=int(np.nanargmin(D))
    i=min(max(i,1),len(D)-2);c=np.polyfit(lR[i-1:i+2],D[i-1:i+2],2);mn=float(c[2]-c[1]**2/4/c[0]);mX=5.03/e;out={}
    for th in(.14,.107):
      w=win(lR,Z,th)
      if w:
        for c_ in(1,2):
          lo,hi=M1(n,r,c_)*10**(-w[1]/4),M1(n,r,c_)*10**(-w[0]/4);L=max(lo,MDD(mX,'l'));out[f'{th}_c{c_}']=dict(th=[lo,hi],lept=[L,hi,hi/L],quark=hi/MDD(mX,'q'))
    res[k]=dict(table=n,m=m,r=r,eta=e,q=q,mB=mX,min=mn,floor=fl,MDD=MDD(mX,'l'),win=out,D=[float(x) for x in D])
    s=' '.join('%s th[%.1f-%.1f] lept x%.2f'%(a,*b['th'],b['lept'][2]) for a,b in out.items() if a in('0.107_c1','0.107_c2','0.14_c1'))
    print('%-10s r=%.2f mB=%.1f min %.4f pl %.4f MDD %.1f | %s'%(k,r,mX,mn,fl,MDD(mX,'l'),s),'nan%d tol%.0e'%(np.isnan(D).sum(),e_.max()),'' if mn>=fl else 'SOUS PLANCHER')
  for n in('B','SS'):
    for m in r0:
      print('controle MIR3',n,m,res[f'{n}_m{m:g}_e1']['min']/old[f'{n}_coh{m:g}']['min']-1)
      V=[res[f'{n}_m{m:g}_e{e:g}']['min'] for e in ETA]
      for th in(.14,.107):
        for a,b,u,v in zip(ETA,ETA[1:],V,V[1:]):
          if u>th>=v:print('  seuil',th,n,m,'eta %.3f'%(a+(b-a)*np.log(u/th)/np.log(u/v)))
  print('quarks max hi/MDD',max(b['quark'] for v in res.values() for b in v['win'].values()))
  json.dump(dict(lR=list(lR),res=res),open('RESULT_MIR4.json','w'));print(time.time()-t)
