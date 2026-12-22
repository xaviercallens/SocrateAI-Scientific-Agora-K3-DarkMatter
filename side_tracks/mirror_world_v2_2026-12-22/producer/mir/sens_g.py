# exploratoire (non prevu dans PREREG_MIR4b) : table SS abaissee de 8 % au-dessus de 0,1 GeV
from go_g import *
import go_g
def gm(T):
  w=np.clip((np.log(T)-np.log(.03))/(np.log(.15)-np.log(.03)),0,1);return SS(T)*(1-.08*w)
SS=TAB['SS'];TAB['SSm']=gm;c=json.load(open('RESULT_MIR4b.json'))['cFD']
def h(a):
  m,e=a;r=r0(m)/e;D=np.array([run2(10**l,m,r,'SSm',True)[0] for l in lR]);w=win(lR,D,.107)
  return m,e,D.min(),(M1('SSm',r,c,True)*10**(-w[0]/4)/MDD(5.03/e) if w else None)
if __name__=='__main__':
  with Pool(2) as p:
    for x in p.imap(h,[(m,e) for m in(4,5,6) for e in(.3,.2,.15,.1)]):print(x)
