import warnings;warnings.filterwarnings('ignore')
import mir_c
from mir_c import *
from multiprocessing import Pool
lR=np.arange(0,12.01,.25)
jobs={'m6':dict(kw=dict(mr=6.)),'m10':dict(kw=dict(mr=10.)),'m20':dict(kw=dict(mr=20.)),'m6_g1.1':dict(kw=dict(mr=6.),gs=1.1),'m6_g0.9':dict(kw=dict(mr=6.),gs=.9),
 'm6_w2.5':dict(kw=dict(mr=6.),wd=.025),'m6_w10':dict(kw=dict(mr=6.),wd=.10),'m3_g1.1':dict(kw=dict(),gs=1.1),'m0.5_g1.1':dict(kw=dict(mr=.5),gs=1.1)}
def g(a):
  k,l=a;j=jobs[k];mir_c.GS[0]=j.get('gs',1.);mir_c.WD[0]=j.get('wd',.05)
  try:return run(10**l,**j['kw'])
  except Exception:return float('nan')
old=json.load(open('RESULT_MIR1b.json'))
t=time.time()
with Pool(2) as p:o=p.map(g,[(k,l) for k in jobs for l in lR],chunksize=4)
O=np.array(o).reshape(len(jobs),-1);res={}
Tcp=5.36*Tc
for k,D in zip(jobs,O):
  gs=jobs[k].get('gs',1.);mir_c.GS[0]=gs;fl=4.40*(3.91/gv(Tcp))**(4/3)
  res[k]=dict(D=[float(x) for x in D],floor=fl,w14=win(lR,D,.14),w107=win(lR,D,.107))
  print(k,'min %.4f lR=%.2f'%(np.nanmin(D),lR[np.nanargmin(D)]),'plancher %.4f'%fl,'w0.14',res[k]['w14'],'w0.107',res[k]['w107'],'nan',int(np.isnan(D).sum()))
mir_c.GS[0]=1.
for k in('refA','m0.5','m1','m2','m3'):
  D=np.array(old['res'][k]['D']);l=np.array(old['lR']);print('MIR1b',k,'min %.4f'%D.min(),'w0.14',win(l,D,.14),'w0.107',win(l,D,.107))
print('g_vis(Tc\')',gv(Tcp),'g(0.5)',gv(.5))
# taux : controle Monte-Carlo de <(1-c)^2 E1E2(E1+E2)> en Maxwell-Boltzmann
rng=np.random.default_rng(1);N=4_000_000
E1=rng.gamma(3,1,N);E2=rng.gamma(3,1,N);c=rng.uniform(-1,1,N)
# n = T^3/pi^2 par etat ; Gamma_E/kappa = n^2 <s v_Mol (E1+E2)> = n^2 <2E1E2(1-c)^2 (E1+E2)>
mc=(1/np.pi**2)**2*np.mean(2*E1*E2*(1-c)**2*(E1+E2));print('C+ MC',mc,'analytique',192/np.pi**4,'ecart',mc/(192/np.pi**4)-1)
H0=np.sqrt(8*np.pi/3*.75*Tcp*K*(gv(Tcp)+39)*Tcp**3)/MPl
A=3*2*4.5*4*192/np.pi**4/(12*np.pi)      # couleurs x saveurs sombres x leptons x spins
M1=lambda c:(c*9*A*Tcp**5/(48.7*H0))**.25/1e3
print('M(R=1) TeV : annihilation',M1(1),' x2',M1(2))
# detection directe
al=1/137.036;mN=.939;mX=5.03;mu=mX*mN/(mX+mN);q=mu*1e-3*2;lim=6.0e-45;cm=.3894e-27
def sig(M,portal):
  if portal=='q':amp=9.
  else:
    L=sum(np.log(M*M/max(m*m,q*q)) for m in(.000511,.1057,1.777));amp=3*al/(3*np.pi)*L*(54/131.3)
  return mu*mu/np.pi*amp**2/M**4*cm
MD={p:brentq(lambda M:sig(M,p)-lim,100,1e6)/1e3 for p in('q','l')};print('M_DD TeV',MD,'amp lept a 3 TeV',(sig(3e3,'l')/sig(3e3,'q'))**.5*9)
for k in('m6','m3_g1.1','m6_g1.1'):
  for th,w in(('0.14',res[k]['w14']),('0.107',res[k]['w107'])):
    if not w:print(k,th,'pas de fenetre');continue
    for c in(1,2):
      lo,hi=M1(c)*10**(-w[1]/4),M1(c)*10**(-w[0]/4);print(k,th,'c=%d'%c,'M thermique [%.2f, %.2f] TeV'%(lo,hi),'leptons: [%.2f, %.2f] x%.1f'%(max(lo,MD['l']),hi,hi/max(lo,MD['l'])),'quarks:','vide' if hi<MD['q'] else 'non vide')
json.dump(dict(lR=list(lR),res=res,MD=MD,M1=[M1(1),M1(2)]),open('RESULT_MIR2.json','w'));print(time.time()-t)
