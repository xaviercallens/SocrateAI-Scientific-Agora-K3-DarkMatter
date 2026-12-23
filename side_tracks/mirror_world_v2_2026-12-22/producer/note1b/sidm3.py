# PHM : la soustraction de phase libre (sidm2.py) n'a PAS corrige le bug. Ici : pas plus fin et coupure relative.
import numpy as np,json,warnings;warnings.filterwarnings('ignore')
import sidm
from sidm2b import one
def sig(m,mp,v,h,tol,al=1/137.036):
  k=m*v/2;a=k/mp;b=al*m/mp;X=max(25+np.log(1+b/a/a),0);d=[]
  for l in range(3000):
    d.append(one(l,a,b,X,h))
    if l>8 and max(abs(np.sin(x)) for x in d[-4:])<tol:break
  n=len(d);d=np.array(d+[0,0]);l=np.arange(n);t=4*np.pi/k**2*(l+1)*(l+2)/(2*l+3)*np.sin(d[2:]-d[:-2])**2
  return 1.5*(t[::2].sum()+3*t[1::2].sum())/2*.3893794e-27/(m*1.78266e-24),n
for m,mp,v in((469,.005,1500),(469,.01,1500),(166,.005,1500),(469,.005,30),(166,.03,30),(166,.155,30)):
  print(m,mp,v,[('%.4e'%s,n) for s,n in(sig(m,mp,v/sidm.c,h,t) for h,t in((.05,1e-3),(.02,1e-3),(.01,1e-4)))],flush=True)
