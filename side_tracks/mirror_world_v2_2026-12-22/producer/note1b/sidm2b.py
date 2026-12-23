import sidm,numpy as np
from scipy.special import spherical_jn as J,spherical_yn as Y
def one(l,a,b,X,h):
  z=a*X;g=sidm.L.ld(l,a,b,X,h)/a;j,jp,y,yp=J(l,z),J(l,z,True),Y(l,z),Y(l,z,True);S,Sp,C,Cp=z*j,j+z*jp,z*y,y+z*yp
  return np.arctan((g*S-Sp)/(g*C-Cp)) if np.isfinite(C) and abs(C)<1e150 else 0.
