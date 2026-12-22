import math
hb=6.582119569e-25;MP=2.435e18;pi=math.pi
v=174.;me=.000511;f=.01
print('A. partage : theta=delta_b ; article Br=d^4 ; ici f=d^2/(1+d^2)')
for d in(.01**.25,.1005):print('  d=%.3f d^4=%.4f f=%.4f DeltaN(7.0 f)=%.3f'%(d,d**4,d*d/(1+d*d),7*d*d/(1+d*d)))
vp=5.7e7;M=1e6;yN=1.3e-7;d=.316
mW=80.4*vp/v;mZ=91.19*vp/v;mh=125.25*vp/v
G2=yN**2*M/(8*pi);GF=1.1663787e-5*(v/vp)**2;th=yN*d*vp/M
G3=GF**2*M**5/(192*pi**3)*th**2*10
print('B. jeu I : mW\' %.2e mh\' %.2e > M_N 1e6 ; visible 2 corps %.1e GeV ; miroir 3 corps ~%.1e ; part miroir ~%.0e'%(mW,mh,G2,G3,G3/G2))
MPhi,MN,yP=1e9,1e8,1e-8
TR=math.sqrt(yP**2/(4*pi)*MPhi*MP/math.sqrt(pi**2*106.75/90));K=TR/MPhi;ns=79/28*8.7e-11;eps=MPhi/MP*K**3/ns
print('C. autre jeu MPhi 1e9 MN 1e8 yPhi 1e-8 : TR %.2e K %.1e eps %.1e ; 10 y^2/4pi %.1e ; yN %.1e'%(TR,K,eps,10*yP**2/4/pi,math.sqrt(5e-11*MN/(v*vp*.1))))
print('   controle jeu I : TR %.2e'%math.sqrt(1e-14/(4*pi)*1e7*MP/math.sqrt(pi**2*106.75/90)))
y=vp/MP;print('D. dim 5 : y=v\'/M_P %.2e ; tau %.1e s'%(y,hb*64*pi/(y*y*166)))
e=math.sqrt(4*pi/137.036)
for m in(.01,.1,.3):
  vs=m/(math.sqrt(2)*e);print('E. m=%g GeV v_eta %.3f GeV ; lambda pour m_Re=v\' : %.1e ; m_Re max (lambda=4pi) %.1f GeV'%(m,vs,(vp/vs)**2/4,2*math.sqrt(4*pi)*vs))
