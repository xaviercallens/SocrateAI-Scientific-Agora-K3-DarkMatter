from phm import *
N0=neff(50,0,0)
print('depart T0 (N_std)',[round(neff(50,0,0,T0=T)-N0,5) for T in(10.,30.)])
for t in(1e-4,1e-3,3e-3):print('m=200 tau',t,[round(neff(200,t,.6,T0=T)-neff(50,0,0,T0=T),5) for T in(10.,20.,30.)])
print('x=0, m=200, tau 1e-3 (aucun photon miroir)',neff(200,1e-3,0)-N0)
# reference sans taux d'echange apres coup : tolerance
