import warnings;warnings.filterwarnings('ignore')
from mir_b import *
from multiprocessing import Pool
import sys
lR=np.arange(-3,12.01,.25)
jobs={'refA':dict(mode='ref'),'refB':dict(mode='ref',case='B'),'cutB':dict(case='B'),'m0.5':dict(mr=.5),'m1':dict(mr=1.),'m2':dict(mr=2.),'m3':dict(),'m6':dict(mr=6.),'abrupt':dict(mode='abrupt')}
for r in(1,1.5,2,2.5,3,4):jobs['r%g'%r]=dict(r=float(r))
def g(a):
  k,l=a
  try:return run(10**l,**jobs[k])
  except Exception as e:return float('nan')
D,q,(cv,cd)=run(0.,full=True);print('C0 entropies',cv,cd)
D,q,_=run(1e9,mode='ref',full=True);print('C+ max|T/T-1|',np.max(np.abs(np.exp(q.y[1]-q.y[0])-1)[q.y[0]>np.log(.1)]))
for k in('refA','m3','m6','abrupt'):
  for l in(1,4,8,11): 
    a,b=run(10.**l,**jobs[k]),run(10.**l,rtol=1e-9,**jobs[k]);print('conv',k,l,'%.4f %.4f'%(a,b))
t=time.time()
with Pool(2) as p:o=p.map(g,[(k,l) for k in jobs for l in lR],chunksize=4)
O=np.array(o).reshape(len(jobs),-1);res={}
for k,D in zip(jobs,O):
  w=win(lR,D);res[k]=dict(D=[float(x) for x in D],win=w);i=np.nanargmin(D);print(k,'min %.3f a lR=%.2f'%(D[i],lR[i]),'fenetre',w,'M x%.2f'%10**((w[1]-w[0])/4) if w else '','nan',np.isnan(D).sum())
json.dump(dict(lR=list(lR),res=res),open('RESULT_MIR1b.json','w'));print(time.time()-t)
