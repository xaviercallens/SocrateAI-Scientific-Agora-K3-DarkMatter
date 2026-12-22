import mir_d,numpy as np
from mir_d import *
from scipy.interpolate import CubicSpline
_B=np.loadtxt('Borsanyi2016_tableS2.txt');_a=CubicSpline(_B[:,0],_B[:,1]);_b=CubicSpline(_B[:,0],_B[:,2])
def gB(T):x=np.log10(T*1e3);return float(_a(x)/_b(x))
_C=np.loadtxt('SS2018_table1.txt')
def gSS(T):
  if T>=.12:
    p=np.log(T)**np.arange(12);return float((p@_C[:,0])/(p@_C[:,1])/(1+(p@_C[:,2])/(p@_C[:,3])))
  fs=lambda x:np.exp(-1.0419*x)*(1+1.034*x+.456426*x*x+.0595248*x**3)
  bs=lambda x:np.exp(-1.03365*x)*(1+1.03397*x+.342548*x*x+.0506182*x**3)
  Sf=lambda x:1+1.75*np.exp(-1.0419*x)*(1+1.034*x+.456426*x*x+.0595249*x**3)
  me=511e-6
  return float(2.008+1.923*Sf(me/T)+3.442*fs(me/T)+3.468*fs(.1056/T)+1.034*bs(.135/T)+2.068*bs(.14/T)+4.16*bs(.5/T)+30.55*bs(.77/T)+90*bs(1.2/T)+6209*bs(2./T))
_old=mir_d.gv;_t=np.geomspace(.0011,20,1500)
TAB={'old':_old}
for n,g in(('B',gB),('SS',gSS)):
  P_=P(np.log(_t),[g(x) for x in _t]);TAB[n]=(lambda q:lambda T:float(q(np.log(min(20.,max(.0011,T))))))(P_)
def use(n):mir_d.gv=TAB[n]
