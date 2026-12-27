from decimal import Decimal as D, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as F
from hashlib import sha256
from math import comb, factorial
import json

J = 80
PREC = 64
S = 10**30
SHEARS = (F(51,50), F(5106,5000))
RADII = tuple(F(i,4) for i in range(2,15))
CELLS = tuple((i,j) for j in range(4) for i in range(4))
ZMAX = F(43,2)
TAIL = F(25,16)*ZMAX**(2*J)/factorial(J)**2
REFERENCE = (SHEARS[0], 1, 1, RADII[-1], 4, 2)

def guard(ok, description):
    if not ok:
        raise ArithmeticError(description)

guard(F(99,20)**2 > F(49,2), "quadrant geometry majorant failed")
guard(F(5,2)*(F(99,20)+max(SHEARS)*max(RADII)) < ZMAX, "Airy argument cap failed")
guard(ZMAX**2 < (J+1)**2, "alternating remainder test failed")
guard(TAIL < F(13,10**19), "analytic remainder guard failed")

FAC = [factorial(j) for j in range(2*J+2)]
COEF = tuple(F(25,2)*F(25,4)**n*F(comb(2*n+2,n+1),
             (n+2)*(2*n+2)*4**(n+1)*FAC[n]**2) for n in range(J))
SCALE = [[COEF[n]*F(FAC[n],FAC[m+1]) for n in range(m,J)] for m in range(J)]

def power(c,k):
    return ((F(c)+F(1,2))**(2*k+1)-(F(c)-F(1,2))**(2*k+1))/(2*k+1)

def dec(v):
    return D(v.numerator)/D(v.denominator)

def directed(a, rounding):
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = rounding
        a2 = dec(a**2)
        ai2 = dec(a**(-2))
        pm = [[dec(power(c,k)/FAC[k]) for k in range(J)] for c in range(4)]
        rp = [[dec(R**(2*m)) for m in range(J)] for R in RADII]
        scale = [[dec(v) for v in row] for row in SCALE]
        half_ratios = [dec(F(2*k-1,2*k)) for k in range(1,J)]
        left = [D(1)]
        right = [D(1)]
        for ratio in half_ratios:
            left.append(left[-1]*a2*ratio)
            right.append(right[-1]*ai2*ratio)
        accum = [[[D(0),D(0)] for _ in RADII] for _ in CELLS]
        previous = None
        selected = None
        for m in range(J):
            side = J-m
            layer = []
            for p in range(side):
                row = []
                for q in range(side-p):
                    if m == 0:
                        z = D(1)
                    elif p:
                        z = layer[p-1][q]+a2*previous[p][q]
                    elif q:
                        z = row[q-1]+ai2*previous[0][q]
                    else:
                        z = sum((left[k]*right[m-k] for k in range(m+1)), D(0))
                    row.append(z)
                layer.append(row)
            bins = [[[D(0),D(0)] for _ in range(side)] for _ in range(4)]
            for p,row in enumerate(layer):
                for q,kval in enumerate(row):
                    n = p+q+m
                    kernel = kval*scale[m][p+q]
                    for ix in range(4):
                        bins[ix][q][n%2] += pm[ix][p]*kernel
            for idx,(ix,iy) in enumerate(CELLS):
                even = sum((pm[iy][q]*bins[ix][q][0] for q in range(side)), D(0))
                odd = sum((pm[iy][q]*bins[ix][q][1] for q in range(side)), D(0))
                for ri,rpowers in enumerate(rp):
                    accum[idx][ri][0] += rpowers[m]*even
                    accum[idx][ri][1] += rpowers[m]*odd
            if a == REFERENCE[0] and m == REFERENCE[5]:
                _,ix,iy,_,n,_ = REFERENCE
                selected = sum((pm[iy][q]*(pm[ix][n-m-q]*
                                (layer[n-m-q][q]*scale[m][n-m]))
                                for q in range(n-m+1)), D(0))*rp[-1][m]
            previous = layer
        return [[(F(e),F(o)) for e,o in row] for row in accum], (None if selected is None else F(selected))

def literal_control():
    a,ix,iy,R,n,m = REFERENCE
    ans = F(0)
    for i in range(n+1):
        for k in range(i+1):
            for l in range(n-i+1):
                if k+l != m:
                    continue
                sr = F(FAC[2*k]*FAC[2*l],4**(k+l)*FAC[k]*FAC[l]*FAC[k+l+1])*a**(2*k-2*l)
                ans += (comb(n,i)*comb(2*i,2*k)*comb(2*(n-i),2*l)*
                        power(ix,i-k)*power(iy,n-i-l)*sr)
    return COEF[n]*ans*R**(2*m)

def floor_scaled(q):
    return (q.numerator*S)//q.denominator

def ceil_scaled(q):
    return -floor_scaled(-q)

rows_by_shear = []
max_width = (0,None)
control_receipt = None
for a in SHEARS:
    low, c_lo = directed(a,ROUND_FLOOR)
    high, c_hi = directed(a,ROUND_CEILING)
    if a == REFERENCE[0]:
        control = literal_control()
        guard(c_lo is not None and c_lo <= control <= c_hi, "selected control misses literal Fraction term")
        control_receipt = {"exact_fraction":str(control),"scaled_interval":[floor_scaled(c_lo),ceil_scaled(c_hi)]}
    bank = []
    for ci, cell in enumerate(CELLS):
        row = []
        for ri,R in enumerate(RADII):
            el,ol = low[ci][ri]
            eh,oh = high[ci][ri]
            guard(0 <= el <= eh and 0 <= ol <= oh, "directed parity ordering failed")
            l = floor_scaled(el-oh-TAIL)
            u = ceil_scaled(eh-ol+TAIL)
            where = (str(a),cell,str(R))
            guard(0 < l <= u and u-l < S//10**17, ("serialized interval guard failed",where,l,u))
            if u-l > max_width[0]:
                max_width = (u-l,where)
            row.append([l,u])
        bank.append(row)
    rows_by_shear.append(bank)
guard(len(rows_by_shear)*len(CELLS)*len(RADII)==416, "cache count guard failed")
guard(control_receipt is not None, "missing control")
payload = {
    "schema":"airy-j80-quadrant-disk-interval-v1",
    "normalization":"pi times per-incident native probability, nominal unsmoothed uniform disk",
    "pitch_arcsec":"1/10", "dimensionless_cutoff":"5", "J":J,
    "decimal_precision":PREC,"interval_endpoint_denominator":str(S),
    "shears":[str(a) for a in SHEARS], "cells":[list(x) for x in CELLS],
    "radii":[str(R) for R in RADII], "analytic_argument_cap":str(ZMAX),
    "analytic_tail_upper_scaled":ceil_scaled(TAIL),
    "intervals_shear_cell_radius":rows_by_shear,
}
canonical=json.dumps(payload,sort_keys=True,separators=(",",":"),ensure_ascii=True)
print(json.dumps({
    "status":"PASS_NOMINAL_FORWARD_CACHE_ONLY",
    "count":416, "maximum_interval_width_scaled":max_width[0],
    "maximum_width_at":max_width[1],
    "control":control_receipt,
    "payload_sha256":sha256(canonical.encode("ascii")).hexdigest(),
    "payload":payload,
},sort_keys=True,separators=(",",":"),ensure_ascii=True))
