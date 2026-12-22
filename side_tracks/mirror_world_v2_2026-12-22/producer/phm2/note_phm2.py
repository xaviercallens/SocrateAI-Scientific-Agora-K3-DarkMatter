# NOTE PHM2 : verifications apres lecture des nombres V2 (PAS en aveugle). Palier vise X.
import json,math
import numpy as np
R=json.load(open('RESULT_PHM1.json'))['out']
V={('0.35',14):.0239,('0.35',50):.1271,('0.35',350):.0489,('0.6',14):.0182,('0.6',50):.0523,('0.6',350):.0321,('1.26',14):.0104,('1.26',50):.0290,('1.26',350):.0275}
print('A. tau_max producteur / V2');[print('  x',k[0],'m',k[1],'%.4f %.4f ecart %+.1f %%'%(R[f'{k[0]}_{k[1]}']['tau'],v,100*(R[f'{k[0]}_{k[1]}']['tau']/v-1))) for k,v in V.items()]
hb=6.582119569e-25;al=1/137.036;GF=1.1663787e-5;MPl=1.2209e19
print('B. couplage max y (Gamma=y2 m/64pi), m=166');[print('  tau',t,'%.2e'%math.sqrt(64*math.pi*hb/166/t)) for t in(4.35e17,7.9e18,1e25,1e27)]
print("C. decouplage des neutrinos miroir, T'=Br^(1/4) T, taux ~ G'^2 T'^5 calibre sur 2 MeV")
mf=dict(e=.000511,mu=.10566,tau=1.777,u=.0022,d=.0047,s=.095,c=1.27,b=4.18,t=173.)
from scipy.integrate import quad
def geff(z,g,s):  # entropie
  I=lambda E:0
  f=lambda p:p*p*(math.sqrt(p*p+z*z)+p*p/3/math.sqrt(p*p+z*z))/(math.exp(min(math.sqrt(p*p+z*z),600))+s)
  return 45/(4*math.pi**4)*g*quad(f,0,60)[0]
def gp(T,r):
  g=2+16+5.25
  for k,m in mf.items():g+=geff(m*r/T,4 if k in('e','mu','tau') else 12,1)
  return g+geff(80.4*r/T,6,-1)+geff(91.2*r/T,3,-1)+geff(125*r/T,1,-1)
for nom,r in(('electron miroir',1.66/.01/.000511),('baryon miroir',235/.01)):
  Br=.01;b=Br**.25
  # G'^2 T'^5 = H ~ sqrt(g) T^2 ; reference T=2e-3 GeV, g=10.75, notre bain g=106.75
  T1=2e-3*(r**4*math.sqrt(106.75/10.75)/b**2)**(1/3)
  g=gp(T1,r);c_nu=3*(10.75/g)**(4/3);c_g=8/7*((g-5.25)/2)**(4/3)*(10.75/g)**(4/3)
  print("  %s v'/v=%.2e T'dec=%.2e GeV g'=%.1f : nu' seuls %.3f Br ; avec photon miroir SANS masse %.2f Br -> Br<%.4f"%(nom,r,T1,g,c_nu,c_nu+c_g,.107/(c_nu+c_g)))
  MZ=91.19*r;c4=(1-.2312)**2
  for m in(.01,.1):
    G=al*m*(m/MZ)**4/(8*c4);tau=hb/G
    # abondance: T'_gamma/T apres annihilations miroir et notre plasma ; rho/rho_rad a la desintegration
    x=b*((g-5.25)/2/ (g/106.75) /106.75)**(1/3)  # placeholder verifie ci-dessous
    X=b*(((g-5.25)/2)/(g)*10.75)**(1/3)           # T'_gamma/T a g=10.75, entropies conservees (g initial=106.75 des deux cotes)
    n_s=3*1.2020569/math.pi**2*X**3/(2*math.pi**2/45*10.75)
    Tm=m*n_s*4/3                                  # T ou rho_photon = rho_rad approx
    Oh2=n_s*m*2891/1.054e-5
    # radiation sombre produite si desintegration a t=tau (univers rayonnement standard, borne basse)
    Td=1.32e-3/math.sqrt(tau)*(10.75/3.36)**.25*1.0
    r_=4/3*m*n_s/Td;dN=r_*(3.36/2)*(8/7)*(11/4)**(4/3)
    print("    m=%g MeV : Omega h2 si stable %.0f ; photon miroir -> nu' nu' par melange Z' tau=%.1e s ; Delta N si desintegration alors > %.0e"%(m*1e3,Oh2,tau,dN))
