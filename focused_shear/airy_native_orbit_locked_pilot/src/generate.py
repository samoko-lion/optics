import decimal as D, math, hashlib, itertools, bisect, json, signal, sys, time
from fractions import Fraction as F

SEED="airy-orbit-confidence-v1-20261222"
N=100_000_000
a=F(5103,5000); R=F(9,5); DEG=110; PREC=76
dn=D.Context(prec=PREC,rounding=D.ROUND_FLOOR)
up=D.Context(prec=PREC,rounding=D.ROUND_CEILING)
mid=D.Context(prec=PREC)
Z=D.Decimal(0); O=D.Decimal(1)
state={"status":"START","science":[],"point":[],"qc_checked":0}
start=time.monotonic()
def alarm(*_): raise TimeoutError("170 second process guard")
signal.signal(signal.SIGALRM,alarm)
signal.alarm(170)
def frac(ctx,x): return ctx.divide(D.Decimal(x.numerator),D.Decimal(x.denominator))
def add(ctx,a,b): return ctx.add(a,b)
def summ(ctx,it):
    with D.localcontext(ctx): return sum(it,Z)
def sd(x): return str(x)
fact=[math.factorial(i) for i in range(2*DEG+5)]
def atan_brackets(d,n=90):
    s=sum((F((-1)**i,(2*i+1)*d**(2*i+1)) for i in range(n)),F(0))
    t=s+F((-1)**n,(2*n+1)*d**(2*n+1))
    return min(s,t),max(s,t)
l5,h5=atan_brackets(5);l239,h239=atan_brackets(239)
PI_L=16*l5-4*h239;PI_U=16*h5-4*l239
pil=frac(dn,PI_L);piu=frac(up,PI_U)
def cc(n): return F(math.comb(2*n+2,n),fact[n+1]**2)
z=F(15625,64)
assert F(4*z,(DEG+2)**2)<1
# r<12.5: max pixel radius sqrt(7.5^2+7.5^2) and aR below 12.5.
assert a*R < F(15,8) and F(225,2) < F(85,8)**2
TAIL=F(25,16)*z**(DEG+1)*cc(DEG+1)/(1-F(4*z,(DEG+2)**2))
tail=frac(up,TAIL)

def contract(roundctx):
    with D.localcontext(roundctx):
        n=DEG
        mom=[[frac(roundctx,F((2*i+1)**(2*d+1)-(2*i-1)**(2*d+1),(2*d+1)*2**(2*d+1)))
              for d in range(n+1)] for i in range(8)]
        comb=[[D.Decimal(math.comb(2*k,2*j)) for j in range(k+1)] for k in range(n+1)]
        Ap=[[[comb[k][j]*vals[k-j] for j in range(k+1)] for k in range(n+1)] for vals in mom]
        c=[F(25,16)*F(25,16)**j*cc(j) for j in range(n+1)]
        C=[[frac(roundctx,c[k+l]*math.comb(k+l,k)) for l in range(n+1-k)] for k in range(n+1)]
        E=[[frac(roundctx,R**(2*(i+j))*a**(2*(i-j))*F(24*fact[2*i]*fact[2*j],
               4**(i+j)*fact[i]*fact[j]*fact[i+j+4])) for j in range(n+1-i)] for i in range(n+1)]
        BB=[]
        for i in range(8):
            A=Ap[i]
            BB.append([[sum((A[k][b]*E[b][l] for b in range(k+1)),Z) for l in range(n+1-k)]
                       for k in range(n+1)])
        Pos=[]; Neg=[]
        for j in range(8):
            A=Ap[j]
            pp=[];nn=[]
            for k in range(n+1):
                ev=[];od=[]
                for b in range(n+1-k):
                    st=b+((b+k)&1)
                    ev.append(sum((C[k][l]*A[l][b] for l in range(st,n+1-k,2)),Z))
                    st=b+((b+k+1)&1)
                    od.append(sum((C[k][l]*A[l][b] for l in range(st,n+1-k,2)),Z))
                pp.append(ev);nn.append(od)
            Pos.append(pp);Neg.append(nn)
        science={};point={}
        for j in range(8):
            pp=Pos[j];nn=Neg[j]
            for i in range(8):
                B=BB[i]
                science[i,j]=(sum((B[k][b]*pp[k][b] for k in range(n+1) for b in range(n+1-k)),Z),
                              sum((B[k][b]*nn[k][b] for k in range(n+1) for b in range(n+1-k)),Z))
                point[i,j]=(sum((Ap[i][k][0]*pp[k][0] for k in range(n+1)),Z),
                            sum((Ap[i][k][0]*nn[k][0] for k in range(n+1)),Z))
        return science,point

def probabilities(lo,hi):
    out={}
    for key,(lp,ln) in lo.items():
        hp,hn=hi[key]
        v=dn.subtract(dn.subtract(lp,hn),tail)
        w=up.add(up.subtract(hp,ln),tail)
        assert v>=0 and w>=v
        out[key]=(dn.divide(v,piu),up.divide(w,pil))
    p=[out[abs(i),abs(j)] for j in range(-7,8) for i in range(-7,8)]
    pl=dn.subtract(O,summ(up,(u for l,u in p)))
    pu=up.subtract(O,summ(dn,(l for l,u in p)))
    assert pl>0 and pu>=pl
    return p+[(pl,pu)]

def tape(stream,j,blocks):
    i=0
    for b in range(blocks):
        h=hashlib.sha256(f"{SEED}|{stream}|{j}|{b}".encode("ascii")).digest()
        i= (i<<256) | int.from_bytes(h,"big")
    d=D.Decimal(1<<(256*blocks))
    return dn.divide(D.Decimal(i),d), up.divide(D.Decimal(i+1),d)

def bin_series(n,pl,pu):
    assert n>0 and 0<pl<=pu<1
    mode=int(mid.multiply(D.Decimal(n+1),mid.divide(mid.add(pl,pu),D.Decimal(2))))
    mode=min(mode,n)
    # High relative masses; geometric tails once beyond the respective bound.
    rU=up.divide(pu,dn.subtract(O,pu)); lU=up.divide(up.subtract(O,pl),pl)
    rL=dn.divide(pl,up.subtract(O,pl)); lL=dn.divide(dn.subtract(O,pu),pu)
    cut=D.Decimal("1e-23")
    with D.localcontext(up):
        uu=O;Right=[];i=mode
        while i<n:
            ratio=(rU*(n-i))/(i+1)
            if uu<cut and ratio<O:
                tailR=uu*ratio/dn.subtract(O,ratio)
                break
            uu*=ratio
            Right.append(uu);i+=1
        else: tailR=Z
        uu=O;Left=[];i=mode
        while i>0:
            ratio=(lU*i)/(n-i+1)
            if uu<cut and ratio<O:
                tailL=uu*ratio/dn.subtract(O,ratio)
                break
            uu*=ratio
            Left.append(uu);i-=1
        else: tailL=Z
        first=mode-len(Left)
        UU=list(itertools.accumulate(list(reversed(Left))+[O]+Right))
        zH=UU[-1]+tailL+tailR
    a=len(Left);b=len(Right)
    with D.localcontext(dn):
        m=O;r=[]
        for i in range(mode,mode+b):
            m*=rL*(n-i)/(i+1)
            r.append(m)
        m=O;l=[]
        for i in range(mode,mode-a,-1):
            m*=lL*i/(n-i+1)
            l.append(m)
        LL=list(itertools.accumulate(list(reversed(l))+[O]+r))
        zL=LL[-1]
    return first,LL,UU,zL,zH,tailL,tailR

def inverse(sr,stream,j):
    first,LL,UU,zL,zH,tL,tR=sr
    for blocks in range(1,17):
        uL,uH=tape(stream,j,blocks)
        i=bisect.bisect_left(LL,up.multiply(uH,zH))
        if i==len(LL): continue
        prev=up.add(UU[i-1] if i else Z,tL)
        if prev < dn.multiply(uL,zL):
            return first+i,blocks
    raise ArithmeticError(f"unresolved {stream}/{j}: 4096-bit uniform or CDF enclosure")

def multinomial(p,stream):
    L=O;H=O;n=N;maxbits=0
    for j,(pl,pu) in enumerate(p[:-1]):
        state["at"]=f"{stream}/{j}"
        if n==0: k=0
        else:
            lo=dn.divide(pl,H); hi=up.divide(pu,L)
            k,blocks=inverse(bin_series(n,lo,hi),stream,j)
            maxbits=max(maxbits,256*blocks)
        state[stream].append(k)
        n-=k
        L=dn.subtract(L,pu);H=up.subtract(H,pl)
        assert L>0
    state[stream].append(n)
    assert sum(state[stream])==N
    state[stream+"_max_uniform_bits"]=maxbits

def orbit(p,counts):
    pp=[[Z,Z] for _ in range(65)];yy=[0]*65
    for h,((l,u),y) in enumerate(zip(p,counts)):
        k=64 if h==225 else 8*abs((h%15)-7)+abs((h//15)-7)
        pp[k][0]=dn.add(pp[k][0],l); pp[k][1]=up.add(pp[k][1],u);yy[k]+=y
    assert sum(yy)==N
    return pp,yy

def tail_lowers(sr,y):
    j,LL,UU,zL,zH,tL,tR=sr
    i=y-j
    le=Z if i<0 else LL[min(i,len(LL)-1)]
    prev=i-1
    ge=Z if prev>=len(UU) else (zL if prev<0 else dn.subtract(zL,UU[prev]))
    return max(Z,dn.divide(le,zH)),max(Z,dn.divide(ge,zH))
def qc(p,yy):
    threshold=up.divide(O,D.Decimal(6500))
    lower=O;detail=[]
    for i,((l,h),y) in enumerate(zip(p,yy)):
        state["at"]=f"point_qc/{i}"
        a,b=tail_lowers(bin_series(N,l,h),y)
        state["qc_checked"]+=1
        lower=min(a,b,lower)
        detail.append([sd(a),sd(b)])
        if min(a,b)<=threshold:
            state["point_QC"]="NOT_CERTIFIED"
            state["point_QC_fail_index"]=i
            state["point_QC_tail_lower_partial"]=detail
            return
    state["point_QC"]="PASS"
    state["point_QC_min_tail_lower"]=sd(lower)
    state["point_QC_tail_lowers"]=detail

def outer_cp(ys):
    # Exact CP endpoints are implicit exact Bin(N,p) roots at tail 1/3250.
    # Hoeffding proves this conservative OUTER enclosure since log 3250<9.
    rad=D.Decimal("0.000213")
    return [[sd(max(Z,dn.subtract(dn.divide(D.Decimal(y),D.Decimal(N)),rad))),
              sd(min(O,up.add(up.divide(D.Decimal(y),D.Decimal(N)),rad)))] for y in ys]

try:
    state["at"]="forward_lower"
    low=contract(dn);state["at"]="forward_upper";high=contract(up)
    pp=[probabilities(lo,hi) for lo,hi in zip(low,high)]
    state["forward_probability_intervals_abs_x_abs_y"]=[
         [[sd(probs[15*(j+7)+(i+7)][0]),sd(probs[15*(j+7)+(i+7)][1])]
           for j in range(8) for i in range(8)] + [[sd(probs[-1][0]),sd(probs[-1][1])]]
         for probs in pp]
    state["forward_tail_pi_probability_bound"]=sd(tail)
    multinomial(pp[0],"science")
    multinomial(pp[1],"point")
    sp,sy=orbit(pp[0],state["science"]);cp,cy=orbit(pp[1],state["point"])
    state["science_orbits"]=sy;state["point_orbits"]=cy
    state["science_CP"]= "implicit exact per-side Binomial(100000000,p) roots at 1/3250"
    state["science_CP_outer_enclosure_not_exact_interval"]=outer_cp(sy)
    qc(cp,cy)
    state["status"]="COMPLETE" if state["point_QC"]=="PASS" else "QC_BLOCKED"
except Exception as e:
    signal.alarm(0)
    state["status"]="UNRESOLVED"
    state["error"]=type(e).__name__+": "+str(e)
finally:
    signal.alarm(0)
    state["elapsed_sec"]=round(time.monotonic()-start,6)
    print(json.dumps(state,sort_keys=True,separators=(",",":")),flush=True)
