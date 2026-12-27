"""Exact finite algebra fixture only. No optical propagation, data or simulation."""
from fractions import Fraction as F
from collections import defaultdict
from argparse import ArgumentParser

def req(condition, message):
    if not condition:
        raise ValueError(message)

def air_coefficients():
    b=F(1)
    out=[]
    for j in range(5):
        if j:
            b*= (F(1,2)-(j-1))/j
        out.append((-1)**j*b/F(2*j+1))
    return out

def det_inverse(a):
    n=len(a)
    aug=[list(row)+[F(int(i==j)) for j in range(n)] for i,row in enumerate(a)]
    det=F(1)
    for col in range(n):
        row=next((r for r in range(col,n) if aug[r][col]),None)
        req(row is not None,"singular Hankel")
        if row!=col:
            aug[row],aug[col]=aug[col],aug[row]; det=-det
        pivot=aug[col][col];det*=pivot
        aug[col]=[v/pivot for v in aug[col]]
        for r in range(n):
            if r!=col:
                v=aug[r][col]
                aug[r]=[x-v*y for x,y in zip(aug[r],aug[col])]
    return det,[row[n:] for row in aug]

def rank(polys):
    degrees=sorted({d for p in polys for d in p})
    a=[[p.get(d,F(0)) for d in degrees] for p in polys]
    r=0
    for j in range(len(degrees)):
        p=next((i for i in range(r,len(a)) if a[i][j]),None)
        if p is None: continue
        a[p],a[r]=a[r],a[p];v=a[r][j];a[r]=[x/v for x in a[r]]
        for i in range(r+1,len(a)):
            u=a[i][j];a[i]=[x-u*y for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a): break
    return r

def monomial(k,v=1):
    return {k:F(v)}

def normalize(m,c):
    result={}; dets=[]
    rem=[]
    for q in range(m+1):
        rem.append({(j,m-q+2*j+1):v for j,v in enumerate(c) if m-q+2*j+1>m})
    for parity in (0,1):
        n=len(range(parity,m+1,2))
        hankel=[[c[i+k+parity] for k in range(n)] for i in range(n)]
        det,inv=det_inverse(hankel);dets.append(det)
        for k in range(n):
            z=defaultdict(F)
            for i in range(n):
                for (j,sdeg),v in rem[2*i+parity].items():
                    power=j-i-k-parity
                    if power<=1:
                        z[power,sdeg]+=inv[k][i]*v
            z={key:v for key,v in z.items() if v}
            req(all(w>=0 for w,sdeg in z),f"negative Laurent coefficient m={m} parity={parity} k={k}: {z}")
            result[m+1+2*k+parity]=z
    return dets,result

# Pre-run design literals. Values above are computed independently.
EXPECTED= {
1: ([F(1),F(-1,6)],{2:{(0,2):F(1),(1,4):F(-1,6)},3:{(0,3):F(1),(1,5):F(3,20)}}),
2: ([F(-19,360),F(-1,6)],{3:{(0,3):F(1)},4:{(0,4):F(1),(1,6):F(3,20)},5:{(0,5):F(1),(1,7):F(33,133)}}),
3: ([F(-19,360),F(29,33600)],{4:{(0,4):F(1)},5:{(0,5):F(1)},6:{(0,6):F(1),(1,8):F(33,133)},7:{(0,7):F(1),(1,9):F(605,1044)}})
}
MOMENTS={
1:(F(15,64),F(63,2560),F(63,1280),F(-237,1280)),
2:(F(21,128),F(8415,272384),F(8415,136192),F(-13929,136192)),
3:(F(255,2048),F(41261,712704),F(41261,356352),F(-3109,356352))
}

def integral_power(d):
    return (1-F(1,2)**(d+1))/(d+1)

def main(mode):
    c=air_coefficients()
    req(c==[F(1),F(-1,6),F(-1,40),F(-1,112),F(-5,1152)],f"Airy coefficient formula {c}")
    for m in (1,2,3):
        use_c=c.copy()
        if mode=="flip-c4" and m==3: use_c[4]=-use_c[4]
        dets,rows=normalize(m,use_c)
        exp_dets,exp_rows=EXPECTED[m]
        req(dets==exp_dets,f"Hankel determinant m={m}: {dets} expected {exp_dets}")
        for d in exp_rows:
            req(rows[d]==exp_rows[d],f"normalized row m={m} s^{d}: {rows[d]} expected {exp_rows[d]}")
        leads=[monomial(i) for i in range(m+1)]+[{s:v for (w,s),v in p.items() if w==0} for p in rows.values()]
        req(set(rows)==set(range(m+1,2*m+2)) and rank(leads)==2*m+2,f"leading span m={m}")
        top=rows[2*m+1]
        M=sum((v*integral_power(s) for (w,s),v in top.items() if w==0),F())
        I=sum((v*integral_power(s) for (w,s),v in top.items() if w==1),F())
        # t^2=w, multiply independently by each formal unit-flux Taylor jet.
        f0=2*I; f1=2*(I-M/2)
        req((M,I,f0,f1)==MOMENTS[m],f"monomial integral fixture m={m}")
        corrected0=0-f0 if mode=="omit-correction" and m==1 else 2*I-f0
        req(corrected0==0,f"unit-flux correction m={m}: recovered {corrected0}, expected 0")
        req(2*I-f1==M,f"unit-flux nonzero moment m={m}")
        print(f"PASS m={m} det={dets[0]},{dets[1]} rank={rank(leads)} beta={top[1,2*m+3]} M={M} I={I} F0={f0} F1={f1}")
    # Legal separate m=2 fixed-menu example; actual denominator Q=1+s^2.
    q={0:F(1),2:F(1)}; p1=monomial(0,F(1,8)); p2=monomial(1,F(1,8))
    base=[q,p1,p2]
    dc=base+[{s+1:v for s,v in p.items()} for p in base]
    _,row2=normalize(2,c)
    full=base+[{s:v for (w,s),v in p.items() if w==0} for p in row2.values()]
    targets=[monomial(1,8),monomial(3,8),monomial(5,8)]
    counts=(rank(base),rank(dc),rank(dc+[targets[2]]),rank(full),rank(full+[targets[2]]))
    req(counts==(3,4,5,6,6) and all(rank(full+[p])==6 for p in targets),"strict fixed menu span")
    print("PASS SPAN base/DC/DC+s5/full/full+s5="+"/".join(map(str,counts)))

if __name__=="__main__":
    args=ArgumentParser()
    args.add_argument("--mode",choices=["normal","flip-c4","omit-correction"],default="normal")
    try:
        main(args.parse_args().mode)
    except ValueError as err:
        print("REJECT:",err)
        raise SystemExit(1)
