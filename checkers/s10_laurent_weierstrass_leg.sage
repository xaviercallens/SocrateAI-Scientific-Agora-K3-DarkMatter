# s10_laurent_weierstrass_leg.sage -- SageMath leg of checkers/check_s10_laurent_weierstrass.py
#
# usage: sage s10_laurent_weierstrass_leg.sage <h> <witness.json>
#
# For the member S_L, L = h^2/(1+h), of the Laurent pencil of cooper_s10 and the registered
# configuration (two fibres F1, F2, a residual divisor R, a tri-degree):
#   1. builds the curves (lines, conics, exceptional curves) with the labelling of the junction
#      certificate (a conic is named by the node it passes through);
#   2. finds the forms A, B of the given tri-degree whose divisors on the resolved surface contain
#      F1 + R and F2 + R: linear conditions at rational sample points of each curve (power-series
#      charts of the surface transversal to the curve);
#   3. re-verifies the orders of vanishing of the A, B found, this time with the curve parameter s
#      symbolic (no sampling);
#   4. computes the eliminant in t of the critical values of u = A/B on S_L away from A B = 0
#      (Groebner saturation, Singular);
#   5. restricts u to the registered section.
# Output: one line "JSON{...}". Exact arithmetic over QQ throughout.
import json, sys, itertools, random

h = QQ(sys.argv[1])
W = json.load(open(sys.argv[2]))
deg = [int(v) for v in W['degree']]
lam = h^2/(1+h)
R.<s> = QQ[]
KS = FractionField(R)
S6.<x0,x1,y0,y1,z0,z1> = QQ[]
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
    """the conics of the fibres xy = 1+h (indices 0, 1) and xy = 1/(1+h) (indices 2, 3).
    Label rule, read on the junction certificate: index 0 and 3 pass through the node (inf, 0, -1),
    index 1 and 2 through (0, inf, -1)."""
    out = {}
    for which, t0 in enumerate((1+h, 1/(1+h))):
        A2.<X,Z> = QQ[]
        G = ((1+X)*(X+t0)*(1+Z)*(1+t0*Z) - lam*t0*X*Z)
        fs = [f for f,e in G.factor()]
        assert len(fs) == 2, 'fibre does not split'
        for f in fs:
            a = f.coefficient({Z:1}); b = f.coefficient({Z:0})
            a = R(a.subs({X:s})); b = R(b.subs({X:s})); g = gcd(a,b)
            a = R(a/g); b = R(-b/g)                       # z = b/a
            par = [(R(1), s), (s*t0.denominator(), R(t0.numerator())), (a, b)]
            z_at_0 = None if a(0) == 0 else b(0)/a(0)
            da, db = a.degree(), b.degree()
            z_at_inf = None if da > db else (None if da < db else b.leading_coefficient()/a.leading_coefficient())
            if z_at_inf == -1 and z_at_0 != -1:
                idx = 0 if which == 0 else 3
            elif z_at_0 == -1 and z_at_inf != -1:
                idx = 1 if which == 0 else 2
            else:
                raise AssertionError('conic not identified by its node')
            assert idx not in out
            out[idx] = par
    assert sorted(out) == [0,1,2,3]
    return out
perms = {'xy':(0,1,2), 'xz':(0,2,1), 'yz':(2,1,0)}
for nm in perms:
    for q,par in conics_template().items():
        newpar = [None]*3
        for r in range(3): newpar[perms[nm][r]] = par[r]
        curves['C[%s,%d]'%(nm,q)] = newpar
def evpar(f, par):
    return f.subs({x0:par[0][0],x1:par[0][1],y0:par[1][0],y1:par[1][1],z0:par[2][0],z1:par[2][1]})
for nm,par in curves.items(): assert R(evpar(Fh, par)) == 0, nm

A3.<w1,w2,w3> = QQ[]
def affine_f(inv):
    sub = {}
    for i,(c0,c1) in enumerate(CO):
        w = A3.gen(i)
        if inv[i]: sub[c0] = w; sub[c1] = 1
        else: sub[c0] = 1; sub[c1] = w
    return A3(Fh.subs(sub))
def coords_from_w(ws, inv):
    out = []
    for i in range(3):
        out += [ws[i], 1] if inv[i] else [1, ws[i]]
    return out

def chart_curve(par, s0, prec, base):
    """chart (s, e) -> S at the point s = s0 of a parametrised curve; e is a uniformiser of the curve on S."""
    P = PowerSeriesRing(base, 'e', default_prec=prec); e = P.gen()
    inv = [par[i][0] == 0 for i in range(3)]
    wfun = [(par[i][0]/par[i][1]) if inv[i] else (par[i][1]/par[i][0]) for i in range(3)]
    f = affine_f(inv)
    p = [i for i in range(3) if KS(wfun[i]).derivative() != 0][0]
    w0 = [base(KS(wf)(s0)) for wf in wfun]
    for r in [i for i in range(3) if i != p]:
        q = ({0,1,2} - {p, r}).pop()
        if f.derivative(A3.gen(r))(w0) != 0:
            break
    else:
        raise ValueError('no transversal coordinate')
    ws = [None]*3
    ws[p] = P(w0[p]); ws[q] = P(w0[q]) + e
    wr = P(w0[r]).add_bigoh(prec)
    fr = f.derivative(A3.gen(r))
    for _ in range(int(prec).bit_length() + 2):
        arg = [None]*3; arg[p] = ws[p]; arg[q] = ws[q]; arg[r] = wr
        wr = wr - f(arg)/fr(arg)
    ws[r] = wr
    assert f([ws[0], ws[1], ws[2]]).valuation() >= prec
    return coords_from_w(ws, inv), P

_conic_cache = {}
def chart_E(nd, s0, prec, base):
    """chart of the resolved surface along the exceptional curve over the node nd."""
    P = PowerSeriesRing(base, 'e', default_prec=prec+2); e = P.gen()
    inv = [v == 'inf' for v in nd]
    centre = [0 if v == 'inf' else QQ(VAL[v][1]) for v in nd]
    if nd not in _conic_cache:
        f = affine_f(inv)
        ft = f(w1 + centre[0], w2 + centre[1], w3 + centre[2])
        assert ft.constant_coefficient() == 0 and all(ft.monomial_coefficient(g) == 0 for g in A3.gens()), 'not a singular point'
        q2 = sum(c*m for c,m in ft if m.degree() == 2)
        assert matrix(QQ, 3, 3, lambda i,j: q2.derivative(A3.gen(i)).derivative(A3.gen(j))).rank() == 3, 'not a node'
        par = Conic(q2).parametrization()[0].defining_polynomials()
        _conic_cache[nd] = (ft, q2, par)
    ft, q2, par = _conic_cache[nd]
    d = [base(par[i](s0, 1)) for i in range(3)]
    grad = [q2.derivative(g)(d) for g in A3.gens()]
    r = [i for i in range(3) if grad[i] != 0][0]
    delta = P(0).add_bigoh(prec+2)
    ftr = ft.derivative(A3.gen(r))
    for _ in range(int(prec+2).bit_length() + 3):
        t = [e*d[i] for i in range(3)]; t[r] = e*(d[r] + delta)
        delta = delta - (ft(t)/e^2) / (ftr(t)/e)
    t = [e*d[i] for i in range(3)]; t[r] = e*(d[r] + delta)
    assert ft(t).valuation() >= prec + 2
    return coords_from_w([t[i] + centre[i] for i in range(3)], inv), P

def chart(nm, s0, prec, base):
    if nm.startswith('E'):
        return chart_E(tuple(nm[1:].split('/')), s0, prec, base)
    return chart_curve(curves[nm], s0, prec, base)

MONS = [(i,j,k) for i in range(deg[0]+1) for j in range(deg[1]+1) for k in range(deg[2]+1)]
def monomial_series(co, P):
    X0,X1,Y0,Y1,Z0,Z1 = [P(c) for c in co]
    px = [X1^i * X0^(deg[0]-i) for i in range(deg[0]+1)]
    py = [Y1^j * Y0^(deg[1]-j) for j in range(deg[1]+1)]
    pz = [Z1^k * Z0^(deg[2]-k) for k in range(deg[2]+1)]
    return [px[i]*py[j]*pz[k] for (i,j,k) in MONS]

def solve(divisor, nsamples=int(W.get('samples', 30)), seed=int(1)):
    rows = []; rnd = random.Random(seed); used = 0
    for nm, m in sorted(divisor.items()):
        for _ in range(nsamples):
            s0 = QQ(rnd.randint(2, 60)) / QQ(rnd.randint(1, 7))
            try:
                co, P = chart(nm, s0, m, QQ)
            except (ZeroDivisionError, ValueError, AssertionError):
                continue
            used += 1
            vals = monomial_series(co, P)
            for o in range(m):
                rows.append([v[o] for v in vals])
    M = matrix(QQ, rows)
    return M.right_kernel(), M.nrows()

def poly_from(v):
    return sum(v[t] * x1^i * x0^(deg[0]-i) * y1^j * y0^(deg[1]-j) * z1^k * z0^(deg[2]-k) for t,(i,j,k) in enumerate(MONS))

def order_along(pol, nm, m):
    """order of vanishing of pol along the curve nm on the resolved surface, capped at m + 1; s symbolic."""
    co, P = chart(nm, KS(s), m + 1, KS)
    X0,X1,Y0,Y1,Z0,Z1 = [P(c) for c in co]
    val = pol(X0, X1, Y0, Y1, Z0, Z1)
    v = val.valuation()
    return int(min(v, m + 1))

def add(d1, d2):
    out = dict(d1)
    for k,v in d2.items(): out[k] = out.get(k,0) + v
    return {k: int(v) for k,v in out.items()}

out = {'h': str(h), 'L': str(lam), 'degree': deg}
DA = add(W['F1'], W['R']); DB = add(W['F2'], W['R'])
if W.get('tamper'):
    k = W['tamper']; DA[k] = DA.get(k, 0) + 1
KA, nA = solve(DA); KB, nB = solve(DB)
out['kernel_dim_A'] = int(KA.dimension()); out['kernel_dim_B'] = int(KB.dimension())
out['conditions_A'] = int(nA); out['conditions_B'] = int(nB); out['unknowns'] = len(MONS)
if KA.dimension() != 1 or KB.dimension() != 1:
    print('JSON' + json.dumps(out, default=lambda o: int(o))); sys.exit(int(0))
va = KA.basis()[0]; vb = KB.basis()[0]
va = va * va.denominator(); vb = vb * vb.denominator()
Apol = poly_from(va); Bpol = poly_from(vb)
out['A'] = str(Apol.factor()); out['B'] = str(Bpol.factor())
# 3. symbolic re-verification of the orders
ordA = {nm: order_along(Apol, nm, m) for nm, m in DA.items()}
ordB = {nm: order_along(Bpol, nm, m) for nm, m in DB.items()}
out['orders_A_ok'] = all(ordA[nm] >= m for nm, m in DA.items())
out['orders_B_ok'] = all(ordB[nm] >= m for nm, m in DB.items())
out['orders_A_exact'] = all(ordA[nm] == m for nm, m in DA.items())
out['orders_B_exact'] = all(ordB[nm] == m for nm, m in DB.items())
# 5. u on the section
sec = curves[W['section']]
nu, de = R(evpar(Apol, sec)), R(evpar(Bpol, sec))
g = gcd(nu, de); nu, de = R(nu/g), R(de/g)
out['u_on_section_degree'] = int(max(nu.degree(), de.degree()))
# 4. critical values
Rg.<x,y,z,t> = PolynomialRing(QQ, order='degrevlex')
sub = {x0:1, x1:x, y0:1, y1:y, z0:1, z1:z}
A = Rg(Apol.subs(sub)); B = Rg(Bpol.subs(sub))
F = (1+x)*(1+y)*(1+z)*(1+x*y*z) - lam*x*y*z
gF = [F.derivative(v) for v in (x,y,z)]
gU = [B*A.derivative(v) - A*B.derivative(v) for v in (x,y,z)]
I = Rg.ideal([F] + [gF[i]*gU[j] - gF[j]*gU[i] for i,j in ((0,1),(0,2),(1,2))])
J = I
for g in [f for f,_ in (A*B).factor()] + [x, y, z]:
    J = J.saturation(g)[0]
out['critical_locus_dimension'] = int(J.dimension()) - 1          # t is a free variable of the ring
E = (J + Rg.ideal(t*B - A)).elimination_ideal([x,y,z]).gens()
assert len(E) == 1
q = E[0].univariate_polynomial()
q = q * q.denominator()
q = q / gcd([ZZ(c) for c in q.coefficients()])
out['eliminant'] = [str(c) for c in q.list()]                      # low -> high
out['eliminant_squarefree'] = bool(q.is_squarefree())
out['sage'] = version()
print('JSON' + json.dumps(out, default=lambda o: int(o)))
