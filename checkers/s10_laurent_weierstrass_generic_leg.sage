# s10_laurent_weierstrass_generic_leg.sage -- SageMath leg, generic member (h symbolic)
#
# usage: sage s10_laurent_weierstrass_generic_leg.sage <witness.json> <qh_witness.json> <INOSE_MODEL_M10.json>
#
# Over QQ(h), for the member S_L, L = h^2/(1+h), of the Laurent pencil of cooper_s10:
#   1. builds the curves of the registered configuration over QQ(h);
#   2. verifies, with h and the curve parameter s both symbolic, that the registered forms A and B vanish along
#      every curve of F1 + R, resp. F2 + R, to exactly the registered order;
#   3. restricts u = A/B to the registered section;
#   4. verifies by substitution in QQ(h)[t]/(Q) that the registered points (X(t), Y(t), Z(t)) lie on the
#      surface, on the fibre u = t, and are critical points of u; that B, x, y, z and one partial derivative of
#      F are invertible there; that Q is squarefree with Q(0) != 0;
#   5. reads the two normal-form invariants on Q and compares them, as rational functions of h, with those of
#      the Inose model at x = -h/(h+1) and at x = h.
# The registered forms and points were found by interpolation (not versioned). Nothing here depends on how:
# every statement is an exact identity checked in this script. Output: one line "JSON{...}".
import json, sys, itertools, random, time
T0 = time.time()
def log(*a):
    print('[%6.0fs]' % (time.time()-T0), *a, file=sys.stderr, flush=True)
W = json.load(open(sys.argv[1]))
QW = json.load(open(sys.argv[2]))
deg = [int(v) for v in W['degree']]
Bh.<h> = QQ[]
Kh = FractionField(Bh)
lam = h^2/(1+h)
R.<s> = Kh[]
B2 = PolynomialRing(QQ, 'h,s'); K2 = FractionField(B2)
h2, s2 = B2.gens()
def kh_to_k2(c):
    c = Kh(c); return K2(B2(c.numerator().subs(h=h2))) / K2(B2(c.denominator().subs(h=h2)))
def r_to_k2(p):      # p in R = Kh[s]  -> K2
    return sum(kh_to_k2(c) * s2^i for i, c in enumerate(R(p).list()))
S6.<x0,x1,y0,y1,z0,z1> = Kh[]
Fh = (x0+x1)*(y0+y1)*(z0+z1)*(x0*y0*z0+x1*y1*z1) - lam*x0*x1*y0*y1*z0*z1
VAL = {'m1':(1,-1), '0':(1,0), 'inf':(0,1)}; V = ['m1','0','inf']
CO = [(x0,x1),(y0,y1),(z0,z1)]
curves = {}
for i,j in ((0,1),(0,2),(1,2)):
    for a,b in itertools.permutations(V,int(2)):
        k = ({0,1,2}-{i,j}).pop(); par = [None]*3
        par[i] = (R(VAL[a][0]),R(VAL[a][1])); par[j] = (R(VAL[b][0]),R(VAL[b][1])); par[k] = (R(1),s)
        curves['L[%s=%s,%s=%s]'%('xyz'[i],a,'xyz'[j],b)] = par
def conics_template():
    out = {}
    for which, t0 in enumerate((1+h, 1/(1+h))):
        A2.<X,Z> = Kh[]
        G = ((1+X)*(X+t0)*(1+Z)*(1+t0*Z) - lam*t0*X*Z)
        fs = [f for f,e in G.factor()]
        assert len(fs) == 2, 'fibre does not split'
        for f in fs:
            a = f.coefficient({Z:1}); b = f.coefficient({Z:0})
            a = R(a.subs({X:s})); b = R(b.subs({X:s})); g = gcd(a,b)
            a = R(a/g); b = R(-b/g)
            t0n, t0d = Kh(t0).numerator(), Kh(t0).denominator()
            par = [(R(1), s), (s*t0d, R(t0n)), (a, b)]
            z_at_0 = None if a(0) == 0 else b(0)/a(0)
            da, db = a.degree(), b.degree()
            z_at_inf = None if da > db else (None if da < db else b.leading_coefficient()/a.leading_coefficient())
            if z_at_inf == -1 and z_at_0 != -1: idx = 0 if which == 0 else 3
            elif z_at_0 == -1 and z_at_inf != -1: idx = 1 if which == 0 else 2
            else: raise AssertionError('conic not identified by its node')
            assert idx not in out
            out[idx] = par
    assert sorted(out) == [0,1,2,3]
    return out
perms = {'xy':(0,1,2), 'xz':(0,2,1), 'yz':(2,1,0)}
tpl = conics_template()
for nm in perms:
    for q,par in tpl.items():
        newpar = [None]*3
        for r in range(3): newpar[perms[nm][r]] = par[r]
        curves['C[%s,%d]'%(nm,q)] = newpar
def evpar(f, par):
    return f.subs({x0:par[0][0],x1:par[0][1],y0:par[1][0],y1:par[1][1],z0:par[2][0],z1:par[2][1]})
for nm,par in curves.items(): assert R(evpar(Fh, par)) == 0, nm
log('curves built over QQ(h):', len(curves))

A3.<w1,w2,w3> = Kh[]
A3K2 = PolynomialRing(K2, 'w1,w2,w3')
def affine_f(inv):
    sub = {}
    for i,(c0,c1) in enumerate(CO):
        w = A3.gen(i)
        if inv[i]: sub[c0] = w; sub[c1] = 1
        else: sub[c0] = 1; sub[c1] = w
    return A3(Fh.subs(sub))
def lift(f, base):
    if base is Kh: return f
    return A3K2({e: kh_to_k2(c) for e, c in f.dict().items()})
def coords_from_w(ws, inv):
    out = []
    for i in range(3):
        out += [ws[i], 1] if inv[i] else [1, ws[i]]
    return out
def ev_s(p, s0, base):
    """p in R evaluated at s0; s0 rational (base Kh) or None = symbolic (base K2)"""
    if base is Kh: return Kh(R(p)(s0))
    return r_to_k2(p)
def chart_curve(par, s0, prec, base):
    P = PowerSeriesRing(base, 'e', default_prec=prec); e = P.gen()
    inv = [par[i][0] == 0 for i in range(3)]
    num = [par[i][0] if inv[i] else par[i][1] for i in range(3)]
    den = [par[i][1] if inv[i] else par[i][0] for i in range(3)]
    f = affine_f(inv)
    p = [i for i in range(3) if (num[i]/den[i]).derivative() != 0][0]
    w0 = [ev_s(num[i], s0, base)/ev_s(den[i], s0, base) for i in range(3)]
    fb = lift(f, base); gens = fb.parent().gens()
    for r in [i for i in range(3) if i != p]:
        q = ({0,1,2} - {p, r}).pop()
        if fb.derivative(gens[r])(w0) != 0: break
    else:
        raise ValueError('no transversal coordinate')
    ws = [None]*3
    ws[p] = P(w0[p]); ws[q] = P(w0[q]) + e
    wr = P(w0[r]).add_bigoh(prec)
    fr = fb.derivative(gens[r])
    for _ in range(int(prec).bit_length() + 2):
        arg = [None]*3; arg[p] = ws[p]; arg[q] = ws[q]; arg[r] = wr
        wr = wr - fb(arg)/fr(arg)
    ws[r] = wr
    assert fb([ws[0], ws[1], ws[2]]).valuation() >= prec
    return coords_from_w(ws, inv), P
_cc = {}
def chart_E(nd, s0, prec, base):
    P = PowerSeriesRing(base, 'e', default_prec=prec+2); e = P.gen()
    inv = [v == 'inf' for v in nd]
    centre = [0 if v == 'inf' else QQ(VAL[v][1]) for v in nd]
    if nd not in _cc:
        f = affine_f(inv)
        ft = f(w1 + centre[0], w2 + centre[1], w3 + centre[2])
        assert ft.constant_coefficient() == 0 and all(ft.monomial_coefficient(g) == 0 for g in A3.gens()), 'not a singular point'
        q2 = sum(c*m for c,m in ft if m.degree() == 2)
        assert matrix(Kh, 3, 3, lambda i,j: q2.derivative(A3.gen(i)).derivative(A3.gen(j))).rank() == 3, 'not a node'
        # a rational point of the tangent cone: the direction of a line through the node (a coordinate axis)
        pt = [v for v in ((1,0,0),(0,1,0),(0,0,1)) if q2(v) == 0][0]
        # parametrise by lines through pt: pt + m*(direction (a, b) in the two other coordinates)
        k = list(pt).index(1); o = [i for i in range(3) if i != k]
        Pm.<mu,nu,ta> = Kh[]
        vec = [None]*3; vec[k] = ta; vec[o[0]] = mu; vec[o[1]] = nu     # point = ta*pt + (mu,nu)
        qq = q2(vec)                                                    # = ta*lin(mu,nu) + quad(mu,nu), no ta^2 term
        lin = qq.coefficient({ta:1}); quad = qq.coefficient({ta:0})
        assert qq == ta*lin + quad
        # ta = -quad/lin ; projectively: (ta, mu, nu) = (-quad, mu*lin, nu*lin), with (mu, nu) = (s, 1)
        par = [None]*3
        par[k] = -quad; par[o[0]] = mu*lin; par[o[1]] = nu*lin
        par = [R(pp(s, 1, 0)) for pp in par]
        assert q2(par) == 0
        _cc[nd] = (ft, q2, par)
    ft, q2, par = _cc[nd]
    d = [ev_s(par[i], s0, base) for i in range(3)]
    ftb = lift(ft, base); q2b = lift(q2, base); gens = ftb.parent().gens()
    grad = [q2b.derivative(g)(d) for g in gens]
    r = [i for i in range(3) if grad[i] != 0][0]
    delta = P(0).add_bigoh(prec+2)
    ftr = ftb.derivative(gens[r])
    for _ in range(int(prec+2).bit_length() + 3):
        t = [e*d[i] for i in range(3)]; t[r] = e*(d[r] + delta)
        delta = delta - (ftb(t)/e^2) / (ftr(t)/e)
    t = [e*d[i] for i in range(3)]; t[r] = e*(d[r] + delta)
    assert ftb(t).valuation() >= prec + 2
    return coords_from_w([t[i] + centre[i] for i in range(3)], inv), P
def chart(nm, s0, prec, base):
    if nm.startswith('E'): return chart_E(tuple(nm[1:].split('/')), s0, prec, base)
    return chart_curve(curves[nm], s0, prec, base)
def order_along(pol, nm, m):
    co, P = chart(nm, None, m + 1, K2)
    X0,X1,Y0,Y1,Z0,Z1 = [P(c) for c in co]
    val = sum(kh_to_k2(c) * X0^e[0]*X1^e[1]*Y0^e[2]*Y1^e[3]*Z0^e[4]*Z1^e[5] for e, c in pol.dict().items())
    return int(min(val.valuation(), m + 1))
def add(d1, d2):
    out = dict(d1)
    for k,v in d2.items(): out[k] = out.get(k,0) + v
    return {k: int(v) for k,v in out.items()}
DA = add(W['F1'], W['R']); DB = add(W['F2'], W['R'])
loc6 = {'x0':x0,'x1':x1,'y0':y0,'y1':y1,'z0':z0,'z1':z1,'h':Kh(h)}
Apol = S6(sage_eval(QW['A'], locals=loc6)); Bpol = S6(sage_eval(QW['B'], locals=loc6))
if QW.get('swap_for_control'): Apol, Bpol = Bpol, Apol
out = {'degree': deg, 'sage': version()}
out['tri_degree_ok'] = all(tuple(e[2*k] + e[2*k+1] for k in range(3)) == tuple(deg) for P in (Apol, Bpol) for e in P.dict())
ordA = {nm: order_along(Apol, nm, m) for nm, m in DA.items()}; log('orders A done')
ordB = {nm: order_along(Bpol, nm, m) for nm, m in DB.items()}; log('orders B done')
out['orders_A_exact'] = all(ordA[nm] == m for nm, m in DA.items())
out['orders_B_exact'] = all(ordB[nm] == m for nm, m in DB.items())
out['curves_checked'] = [len(DA), len(DB)]
sec = curves[W['section']]
nu, de = R(evpar(Apol, sec)), R(evpar(Bpol, sec)); g = gcd(nu, de)
out['u_on_section_degree'] = int(max(R(nu/g).degree(), R(de/g).degree()))
if not (out['orders_A_exact'] and out['orders_B_exact']):
    print('JSON' + json.dumps(out, default=lambda o: int(o))); sys.exit(int(0))
# ---- 4. substitution in QQ(h)[t]/(Q)
coefX, coefY, coefZ, coefQ = [[Kh(sage_eval(c, locals={'h': h})) for c in QW[k]] for k in ('X', 'Y', 'Z', 'Q')]
Kt.<tt> = Kh[]
Qh = tt^4 + sum(coefQ[k]*tt^k for k in range(4))
T = Kt.quotient(Qh, 'tb'); tb = T.gen()
xs, ys, zs = [T(sum(c[k]*tt^k for k in range(4))) for c in (coefX, coefY, coefZ)]
A3a.<x,y,z> = Kh[]
sub = {x0:1, x1:x, y0:1, y1:y, z0:1, z1:z}
A = A3a(Apol.subs(sub)); B = A3a(Bpol.subs(sub))
F = (1+h)*(1+x)*(1+y)*(1+z)*(1+x*y*z) - h^2*x*y*z
def powers(v, n):
    o = [T(1)]
    for _ in range(n): o.append(o[-1]*v)
    return o
PX = powers(xs, 3); PY = powers(ys, 12); PZ = powers(zs, 12)
def ev(P): return sum(c * PX[e[0]] * PY[e[1]] * PZ[e[2]] for e, c in P.dict().items())
a, b = ev(A), ev(B)
gF = [ev(F.derivative(v)) for v in (x,y,z)]
gA = [ev(A.derivative(v)) for v in (x,y,z)]; gB = [ev(B.derivative(v)) for v in (x,y,z)]
gU = [b*gA[i] - a*gB[i] for i in range(3)]
unit = lambda e: gcd(e.lift(), Qh) == 1
out['substitution'] = {
    'on_the_surface': bool(ev(F) == 0), 'on_the_fibre_u_eq_t': bool(a - tb*b == 0),
    'critical_point_of_u': bool(all(gF[i]*gU[j] - gF[j]*gU[i] == 0 for i,j in ((0,1),(0,2),(1,2)))),
    'B_invertible': bool(unit(b)), 'smooth_point_of_the_surface': bool(any(unit(g) for g in gF)),
    'x_y_z_invertible': bool(all(unit(v) for v in (xs, ys, zs))),
    'Q_squarefree': bool(gcd(Qh, Qh.derivative()) == 1), 'Q_at_0_nonzero': bool(Qh(0) != 0)}
log('substitution done')
# ---- 5. invariants
q0, q1, q2, q3 = coefQ
c2 = q1/q3; b2 = q3^2/(16*c2); a3 = (2 + 4*b2 - q2/c2)/4
m = json.load(open(sys.argv[3]))
Rx.<xr> = QQ[]
Np = Rx(sage_eval(m['M3_algebra']['N'].replace('**','^'), locals={'x':xr})); Mp = Rx(sage_eval(m['M3_algebra']['M_factored'].replace('**','^'), locals={'x':xr}))
den = lambda xv: 12^6*(xv+1)^7
xd = -h/(h+1)
out['invariants'] = {'c^2': str(c2.factor()), 'beta^2': str(b2.factor()), 'alpha^3': str(a3.factor()),
    'c^4_eq_q0': bool(c2^2 == q0),
    'equal_at_x_deck': bool(a3 == Kh(Np(xd))^3/den(xd) and b2 == Kh(Mp(xd))^2/den(xd)),
    'equal_at_x_h': bool(a3 == Kh(Np(Kh(h)))^3/den(Kh(h)) and b2 == Kh(Mp(Kh(h)))^2/den(Kh(h)))}
out['degrees_in_h'] = {k: [max(c.numerator().degree() for c in cs), max(c.denominator().degree() for c in cs)]
                       for k, cs in (('X', coefX), ('Y', coefY), ('Z', coefZ), ('Q', coefQ))}
print('JSON' + json.dumps(out, default=lambda o: int(o)))
