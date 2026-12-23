# corrige : phase libre (b=0) soustraite, seuil de coupure en l
import json,numpy as np,warnings;warnings.filterwarnings('ignore')
import sidm
from scipy.special import spherical_jn as J,spherical_yn as Y
def one(l,a,b,X,h):
  z=a*X;g=sidm.L.ld(l,a,b,X,h)/a;j,jp,y,yp=J(l,z),J(l,z,True),Y(l,z),Y(l,z,True);S,Sp,C,Cp=z*j,j+z*jp,z*y,y+z*yp
  return np.arctan((g*S-Sp)/(g*C-Cp)) if np.isfinite(C) and abs(C)<1e150 else 0.
def deltas(a,b,h=.05,tol=1e-6):
  X=max(25+np.log(1+b/a/a),0);d=[]
  for l in range(3000):
    d.append(one(l,a,b,X,h)-one(l,a,0.,X,h))
    if l>4 and max(abs(np.sin(d[-1])),abs(np.sin(d[-2])),abs(np.sin(d[-3])))<tol:break
  return np.array(d+[0,0])
sidm.deltas=lambda a,b,h=.05,tol=0:deltas(a,b,h)
old=json.load(open('RESULT_SIDM1.json'));out={};w=[]
for k,o in old.items():
  m,mp=map(float,k.split('_'));r=[sidm.sig(m,mp/1e3,v/sidm.c) for v in(10,30,100,1500)];out[k]=r
  for v,x,y in zip((10,30,100,1500),o,r):
    if abs(x/y-1)>2e-3:w.append((k,v,'%.3e -> %.3e'%(x,y)))
json.dump(out,open('RESULT_SIDM2.json','w'));print('changes >0.2% :',w);print('469,5,1500 :',out['469.0_5'][3])
