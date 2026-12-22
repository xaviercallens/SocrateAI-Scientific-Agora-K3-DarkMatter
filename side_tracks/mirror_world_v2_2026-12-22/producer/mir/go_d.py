import warnings;warnings.filterwarnings('ignore')
import mir_d,signal,sys
from mir_d import *
from multiprocessing import Pool
lR=np.arange(0,6.01,.25)
J={'refA':dict(kw=dict(mode='ref')),'m0.5_g1.1':dict(kw=dict(mr=.5),gs=1.1),'m2':dict(kw=dict(mr=2.)),'m3':dict(kw=dict()),'m3_g1.1':dict(kw=dict(),gs=1.1),
 'm6':dict(kw=dict(mr=6.)),'m10':dict(kw=dict(mr=10.)),'m6_g1.1':dict(kw=dict(mr=6.),gs=1.1),'m6_g0.9':dict(kw=dict(mr=6.),gs=.9),'m6_w2.5':dict(kw=dict(mr=6.),wd=.025),'m6_w10':dict(kw=dict(mr=6.),wd=.10)}
for r in(1,1.5,2,3,4):J['r%g'%r]=dict(kw=dict(mr=6.,r=float(r)),fast=True)
class TO(Exception):pass
def _h(*a):raise TO()
def g(a):
  k,i=a;j=J[k];mir_d.GS[0]=j.get('gs',1.);mir_d.WD[0]=j.get('wd',.05);l=lR[i]
  signal.signal(signal.SIGALRM,_h)
  try:
    signal.alarm(25);a1=run(10**l,**j['kw']);signal.alarm(0)
    if i%2 or j.get('fast'):return a1,0
    signal.alarm(25);a2=run(10**l,rtol=1e-9,**j['kw']);signal.alarm(0)
    return (a1 if abs(a1/a2-1)<.01 else float('nan')),abs(a1/a2-1)
  except Exception:
    signal.alarm(0);return float('nan'),-1
t=time.time()
with Pool(2) as p:o=p.map(g,[(k,i) for k in J for i in range(len(lR))],chunksize=2)
O=np.array([x[0] for x in o]).reshape(len(J),-1);E=np.array([x[1] for x in o]).reshape(len(J),-1);res={};Tc_=Tc
for k,D,e in zip(J,O,E):
  gs=J[k].get('gs',1.);mir_d.GS[0]=gs;r=J[k]['kw'].get('r',5.36);fl=4.40*(3.91/gv(r*Tc_))**(4/3)
  res[k]=dict(D=[float(x) for x in D],floor=fl,w14=win(lR,np.nan_to_num(D,nan=9),.14),w107=win(lR,np.nan_to_num(D,nan=9),.107))
  print(k,'min %.4f lR=%.2f'%(np.nanmin(D),lR[np.nanargmin(D)]),'plancher %.4f'%fl,'w.14',[round(x,2) if isinstance(x,float) else x for x in (res[k]['w14'] or [])],'w.107',[round(x,2) if isinstance(x,float) else x for x in (res[k]['w107'] or [])],'nan',int(np.isnan(D).sum()),'ecart max %.1e'%e.max(),flush=True)
json.dump(dict(lR=list(lR),res=res),open('RESULT_MIR2b.json','w'));print(time.time()-t)
