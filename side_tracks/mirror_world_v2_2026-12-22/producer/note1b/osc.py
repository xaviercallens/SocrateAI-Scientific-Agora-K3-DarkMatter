# objection V2 : dim 6 (H'*H'/M_P^2) e'e'k' -> masse de Majorana ; l'asymetrie est-elle detruite ?
import math,numpy as np
MP=2.435e18;Mpl=1.2209e19;al=1/137.036;hb=6.582e-25;m=166.
for mg in(.155,.31):
  vk=mg/(2*math.sqrt(2)*math.sqrt(4*math.pi*al));dm=2*(5.7e7/MP)**2*vk
  # debut d'oscillation : H = dm
  for g in(10.75,):
    T=math.sqrt(dm*Mpl/(1.66*math.sqrt(g)))
  Y=.12/(2.74e8*m) ; sv0=math.pi*al**2/m**2
  H=1.66*math.sqrt(10.75)*T*T/Mpl;s=.4386*10.75*T**3
  # Sommerfeld attractif majore : Coulomb a v relique apres decouplage cinetique a Tk (majorant : Tk=6 GeV)
  v=math.sqrt(3*T*T/(6.*m));S=max(1,math.pi*al/v);Ssat=min(S,6*al*m/mg*2)
  print('m_g %.0f MeV : v_k %.3f GeV, dm %.1e GeV, T_osc %.3f GeV ; Gamma_ann/H = %.1e (sans S), %.1e (S Coulomb %.0f, majorant)'%(mg*1e3,vk,dm,T,Y*s*sv0/H,Y*s*sv0*S/H,S))
  print('   sigma v aujourd hui (sans S) %.1e cm3/s'%(sv0*1.1683e-17))
f=lambda d:d*d/(1+d*d)
def ps(M,mh,mW,mZ):
  # H' : h', W'L(2), Z'L ; (1-r)^2 (Goldstone, 1er ordre)
  g=lambda x:(1-(x/M)**2)**2
  return (g(mh)+g(mZ)+2*g(mW))/4
r=5.7e7/174.1
for M in(1e8,2e8):
  p=ps(M,125.1*r,80.38*r,91.19*r)
  for d in(.1,.105,.107):print('M_N %.0e d %.3f : f=%.4f (facteur phase %.3f) m_e=%.0f GeV'%(M,d,p*d*d/(1+p*d*d),p,1.66/(p*d*d/(1+p*d*d))))
