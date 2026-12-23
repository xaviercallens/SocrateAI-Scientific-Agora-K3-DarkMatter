import ctypes,numpy as np,json
from scipy.special import spherical_jn as J,spherical_yn as Y
L=ctypes.CDLL('./ph.so');L.ld.restype=ctypes.c_double;L.ld.argtypes=[ctypes.c_int]+[ctypes.c_double]*4
def deltas(a,b,h=.05,tol=1e-5):
  X=max(25+np.log(1+b/a/a),0);d=[];
  for l in range(0,3000):
    XX=X;z=a*XX;g=L.ld(l,a,b,XX,h)/a
    j,jp,y,yp=J(l,z),J(l,z,True),Y(l,z),Y(l,z,True)
    S,Sp,C,Cp=z*j,j+z*jp,z*y,y+z*yp
    if not np.isfinite(C) or abs(C)>1e150: d.append(0.);
    else: d.append(np.arctan((g*S-Sp)/(g*C-Cp)))
    if l>4 and max(abs(np.sin(d[-1])),abs(np.sin(d[-2])),abs(np.sin(d[-3])))<tol:break
  return np.array(d+[0,0])
def sig(m,mp,v,al=1/137.036,h=.05):   # GeV, GeV, c -> cm2/g
  k=m*v/2;d=deltas(k/mp,al*m/mp,h);l=np.arange(len(d)-2);t=4*np.pi/k**2*(l+1)*(l+2)/(2*l+3)*np.sin(d[2:]-d[:-2])**2
  s=1.5*(t[::2].sum()+3*t[1::2].sum())/2
  return s*.3893794e-27/(m*1.78266e-24)
c=299792.458
if __name__=='__main__':
  # controle Born : potentiel faible, fermions identiques
  m,mp,v,al=1.,.1,.2,1e-5;k=m*v/2;th=np.linspace(0,np.pi,20001);f=al*m/(mp**2+2*k*k*(1-np.cos(th)));ft=f[::-1]
  I=.5*np.trapezoid(np.sin(th)**3*(.25*(f+ft)**2+.75*(f-ft)**2),th)*2*np.pi*1.5*.3893794e-27/(m*1.78266e-24)
  import warnings;warnings.filterwarnings('ignore')
  k=m*v/2
  def sg(tol):
    d=deltas(k/mp,al*m/mp,.02,tol);l=np.arange(len(d)-2);t=4*np.pi/k**2*(l+1)*(l+2)/(2*l+3)*np.sin(d[2:]-d[:-2])**2
    return 1.5*(t[::2].sum()+3*t[1::2].sum())/2*.3893794e-27/(m*1.78266e-24)
  print('Born',I,'dephasages',sg(1e-9),'rapport',sg(1e-9)/I)
  print('pas h, h/2 :',[sig(166,mp,30/c,h=.025)/sig(166,mp,30/c) -1 for mp in(.01,.05,.15)],[sig(166,mp,1500/c,h=.025)/sig(166,mp,1500/c)-1 for mp in(.01,.05,.15)])
  out={}
  for m in(5.03,166.,469.):
    for mp in(5,10,20,30,40,50,60,80,100,130,175,250,310,400):
      r=[sig(m,mp/1e3,v/c) for v in(10,30,100,1500)];out[f'{m}_{mp}']=r;print(m,mp,'MeV sigma/m (10,30,100,1500 km/s)',' '.join('%.2e'%z for z in r))
    from scipy.optimize import brentq
    for t in(.1,1.):
      try:print('  m_photon max pour sigma/m(30)>=%g :'%t,round(brentq(lambda q:np.log(sig(m,np.exp(q),30/c)/t),np.log(.001),np.log(.4))and np.exp(brentq(lambda q:np.log(sig(m,np.exp(q),30/c)/t),np.log(.001),np.log(.4)))*1e3,1),'MeV')
      except Exception as e:print('  -',e)
  json.dump(out,open('RESULT_SIDM1.json','w'))
