import hashlib,json,sys
from fractions import Fraction as F
sep="\n!FARKAS5_AUDIT_SPLIT!\n"
source,cache_raw,target_raw,cert_raw,checker=sys.stdin.read().split(sep)
if checker.endswith("\n"):
    checker=checker[:-1]
sha=lambda x:hashlib.sha256(x.encode("ascii")).hexdigest()
c,t,w=map(json.loads,(cache_raw,target_raw,cert_raw))
assert sha(cache_raw)==w["cache_sha256"]=="49b52c6067eddc5c25171f8e22c8871e668fc1866378240933824b5360133441"
assert sha(target_raw)==w["target_sha256"]=="e4fe515e04cbb8fbecd80adc0a3522f77ec4617c9530a86cb4938a403f375117"
assert [F(a) for a in c["shears"]]==[F(51,50),F(2553,2500)]
assert c["dimensionless_cutoff"]=="5" and c["pitch_arcsec"]=="1/10" and c["J"]==80
assert c["normalization"]=="pi times per-incident native probability, nominal unsmoothed uniform disk"
S=int(c["interval_endpoint_denominator"]); assert S==10**30
A=[[F(q) for q in row[:-1]] for row in t["A_eq"]]
b=list(map(F,t["b_eq"]))
C=[[-F(q) for q in row[:-1]] for row in t["A_ub"][26:]]
d=[-F(q) for q in t["b_ub"][26:]]
assert b==[F(0)]*9+[F(1),F(1)] and d==[F(-1,2),F(1,2)]*2
cells=[tuple(x) for x in t["cells"]]
assert cells==[(i,j) for j in range(3) for i in range(3)]
assert len(A)==11 and len(C)==4 and all(len(row)==26 for row in A+C)
assert A[-2:]==[[F(1)]*13+[F(0)]*13,[F(0)]*13+[F(1)]*13]
radii=[F(v) for v in c["radii"]]
assert radii==[F(i,4) for i in range(2,15)]
for side in (0,1):
    for r in (0,1):
        limit=(F(59,100),F(7,5))[r]
        coeff=[(-1 if r==0 else 1)*min(F(1),(limit/R)**2) for R in radii]
        expected=[F(0)]*26
        expected[13*side:13*(side+1)]=coeff
        assert C[2*side+r]==expected
E=[]
for ri,cell in enumerate(cells):
    ci=4*cell[1]+cell[0]
    er=[]
    for side in (0,1):
        for k,(l,u) in enumerate(c["intervals_shear_cell_radius"][side][ci]):
            assert 0<l<=u and u-l<10**13
            assert A[ri][13*side+k]==(1-2*side)*F(l+u,2*S)
            er.append(F(u-l,2*S))
    E.append(er)
E.extend([[F(0)]*26 for _ in range(2)])
raw=list(map(F,w["decimal_split_proposal"]))
y=[raw[j]-raw[11+j] for j in range(11)]; eta=raw[22:]
assert list(map(F,w["unshifted_y"]))==y and list(map(F,w["eta"]))==eta and min(eta)>=0
assert F(w["rational_split_total"])==sum(raw)
assert F(w["rational_signed_norm"])==sum(map(abs,y))+sum(eta)
eps=F(1,10**10)
assert F(125,32)*F(2553,2500)*max(radii)+F(22,7)<18
assert 1/(1-eps)**2-1<3*eps
margins=[]
for p,expected in zip(w["proofs"],[(F(0),F(0)),(18*eps,4*eps)]):
    pix,cdf=expected
    assert [F(p["pixel_tube"]),F(p["cdf_tube"])]==[pix,cdf]
    pre=[]
    for j in range(26):
        center=sum(y[i]*A[i][j] for i in range(11))-sum(eta[i]*C[i][j] for i in range(4))
        rad=sum(abs(y[i])*(E[i][j]+(pix if i<9 else 0)) for i in range(11))
        rad+=cdf*sum(eta[2*(j//13):2*(j//13)+2])
        pre.append(center-rad)
    minimum=[min(pre[:13]),min(pre[13:])]
    assert list(map(F,p["unshifted_block_minima"]))==minimum
    shift=[max(F(0),-v) for v in minimum]
    assert list(map(F,p["flux_shift"]))==shift
    yy=y[:9]+[y[9]+shift[0],y[10]+shift[1]]
    assert list(map(F,p["y_shifted"]))==yy
    lower=[v+shift[j//13] for j,v in enumerate(pre)]
    rhs=sum(i*j for i,j in zip(yy,b))-sum(i*j for i,j in zip(eta,d))
    assert min(lower)>=0 and rhs<0
    assert list(map(F,p["outward_column_lowers"]))==lower
    assert F(p["rhs_shifted"])==rhs and F(p["strict_margin"])==-rhs and p["certified"]
    margins.append(str(-rhs))
print(json.dumps({"audit":"PASS_EXACT_26x2_NO_SOLVER","source_bytes":len(source),"source_sha":sha(source),
 "checker_bytes":len(checker),"checker_sha":sha(checker),"certificate_bytes":len(cert_raw),
 "certificate_sha":sha(cert_raw),"margins":margins},sort_keys=True))