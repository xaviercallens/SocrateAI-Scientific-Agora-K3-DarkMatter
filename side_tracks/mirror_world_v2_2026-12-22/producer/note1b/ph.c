#include <math.h>
// x=mphi r ; u''=[l(l+1)/x^2 + b e^-x/x - a^2]u ; b=alpha m/mphi, a=k/mphi. renvoie u'/u (derivee log) a X
double ld(int l,double a,double b,double X,double h0){
  double x=1e-4/(1+b); if(l>0){double t=(l+0.5)/a*1e-3; if(t>x)x=t; double c=0.02*l; if(c>x&&c<0.2*l/a)x=c;}
  // Riccati y=u'/u instable aux noeuds : on integre (u,u') en RK4 avec renormalisation
  double u=1,v=(l+1)/x*(1+0.0); if(l==0)v=1/x+b/2; 
#define Q(z) (l*(l+1.0)/((z)*(z))+b*exp(-(z))/(z)-a*a)
  while(x<X){double q=fabs(Q(x));double h=h0/sqrt(q+1.0+1.0/(x*x)); if(x+h>X)h=X-x;
    double k1=v,m1=Q(x)*u,k2=v+h/2*m1,m2=Q(x+h/2)*(u+h/2*k1),k3=v+h/2*m2,m3=Q(x+h/2)*(u+h/2*k2),k4=v+h*m3,m4=Q(x+h)*(u+h*k3);
    u+=h/6*(k1+2*k2+2*k3+k4);v+=h/6*(m1+2*m2+2*m3+m4);x+=h;
    double n=fabs(u)+fabs(v); if(n>1e100||n<1e-100){u/=n;v/=n;} if(h<=1e-15*X)break;}
  return v/u;}
