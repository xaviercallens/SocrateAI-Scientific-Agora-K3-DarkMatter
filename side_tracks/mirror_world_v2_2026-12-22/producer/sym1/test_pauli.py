# reprise de phm.py avec le facteur <1-f+-f-> (non aveugle, controle de la remarque V2)
import re,sys
src=open('phm.py').read().split("if __name__")[0]
new=src.replace("df=-G*m/E*(f-1/np.expm1(np.minimum(E/T,600)))",
 "b=np.sqrt(1-4*me*me/m/m);BB=1+2*T/(b*p)*np.log((1+np.exp(-np.minimum((E+b*p)/2/T,600)))/(1+np.exp(-np.minimum((E-b*p)/2/T,600))));df=-G*m/E*BB*(f-1/np.expm1(np.minimum(E/T,600)))")
assert new!=src
A={};exec(src,A);B={};exec(new,B)
from scipy.optimize import brentq
import numpy as np
N0=A['neff'](50,0,0)
for x,m,v in((.6,14,.01822),(1.26,14,.01037),(.35,20,.13540),(.6,50,.05226),(1.26,350,.02745)):
  r=[]
  for M in(A,B):
    g=lambda l:M['neff'](m,np.exp(l),x)-N0+.194
    r.append(float(np.exp(brentq(g,np.log(v/2),np.log(v*2),xtol=3e-3))))
  print(x,m,'sans Pauli %.5f (%+.1f %%)  avec Pauli %.5f (%+.1f %%)  V2 %.5f'%(r[0],100*(r[0]/v-1),r[1],100*(r[1]/v-1),v),flush=True)
