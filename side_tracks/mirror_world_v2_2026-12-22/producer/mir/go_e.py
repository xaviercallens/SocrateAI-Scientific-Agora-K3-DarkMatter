import warnings;warnings.filterwarnings('ignore')
import signal
from mir_e import *
from multiprocessing import Pool
lR=np.arange(.5,6.01,.25);J={'old_m6':('old',6.,5.36)}
coh={2.:5.24,3.:4.62,4.:4.14,5.:3.75,6.:3.42}
for n in('B','SS'):
  for m in(.5,3.,6.,10.):J['%s_m%g'%(n,m)]=(n,m,5.36)
  for r in(2.5,3.,3.5,4.,4.5,6.,7.):J['%s_m6_r%g'%(n,r)]=(n,6.,r)
  for m,r in coh.items():J['%s_coh%g'%(n,m)]=(n,m,r)
def _h(*a):raise TimeoutError
def g(a):
  k,i=a;n,m,r=J[k];use(n);signal.signal(signal.SIGALRM,_h)
  try:
    signal.alarm(20);x=run(10**lR[i],mr=m,r=r);signal.alarm(0)
    if i%4:return x,0.
    signal.alarm(20);y=run(10**lR[i],mr=m,r=r,rtol=1e-9);signal.alarm(0);e=abs(x/y-1);return (x if e<.01 else np.nan),e
  except Exception:signal.alarm(0);return np.nan,-1.
if __name__=='__main__':
  T=np.geomspace(.13,1,200);print('ecart max B/SS',max(abs(TAB['B'](t)/TAB['SS'](t)-1) for t in T),'g(4 MeV)',TAB['B'](.004),TAB['SS'](.004),'saut SS a 0,12',gSS(.1199),gSS(.1201))
  t=time.time()
  with Pool(2) as p:o=p.map(g,[(k,i) for k in J for i in range(len(lR))],chunksize=2)
  O=np.array([x[0] for x in o]).reshape(len(J),-1);E=np.array([x[1] for x in o]).reshape(len(J),-1);res={}
  for k,D,e in zip(J,O,E):
    n,m,r=J[k];fl=4.40*(3.91/TAB[n](r*Tc))**(4/3);Z=np.nan_to_num(D,nan=9)
    i=np.nanargmin(D);c=np.polyfit(lR[i-1:i+2],D[i-1:i+2],2);mn=float(c[2]-c[1]**2/4/c[0])
    rd=lambda w:[round(w[0],2),round(w[1],2),w[3]] if w else None
    w=win(lR,Z,.14),win(lR,Z,.107);res[k]=dict(table=n,m=m,r=r,min=mn,floor=fl,w14=w[0],w107=w[1],D=[float(x) for x in D])
    print('%-10s r=%.2f min %.4f (lR %.2f) plancher %.4f'%(k,r,mn,lR[i],fl),'0,14:',rd(w[0]),'0,107:',rd(w[1]),'nan',int(np.isnan(D).sum()),'tol %.0e'%e.max(),'OK' if mn>=fl else 'SOUS PLANCHER')
  json.dump(dict(lR=list(lR),res=res),open('RESULT_MIR3.json','w'));print(time.time()-t)
