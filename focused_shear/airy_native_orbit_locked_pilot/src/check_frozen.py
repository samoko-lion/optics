
import json,hashlib,math
from fractions import Fraction as F
assert hashlib.sha256(raw.encode("ascii")).hexdigest()=="20fd3c579e6fa11567a4c52df72f90e5790eeec030d1c75ffae73c25c994a70e"
p=json.loads(raw); row=json.loads(wtext)
assert p["status"]=="COMPLETE" and p["point_QC"]=="PASS" and p["qc_checked"]==65
n=100000000
assert sum(p["science"])==sum(p["point"])==n
base={(i,j):F(z,10**10) for i,j,z in row}
assert len(base)==32
keys=set(base)|{(j,i) for i,j in base}
s={i:base.get(i,0)+base.get(i[::-1],0) for i in keys}
q={i:base.get(i,0)-base.get(i[::-1],0) for i in keys}
science_s=sum(w*p["science"][15*(j+7)+(i+7)] for (i,j),w in s.items())/n
science_q=sum(w*p["science"][15*(j+7)+(i+7)] for (i,j),w in q.items())/n
point=p["forward_probability_intervals_abs_x_abs_y"][1]
point_sL=sum(w*F(point[8*i+j][w<0]) for (i,j),w in s.items())
point_sU=sum(w*F(point[8*i+j][w>=0]) for (i,j),w in s.items())
assert all(max(F(point[8*i+j][0]),F(point[8*j+i][0]))<=min(F(point[8*i+j][1]),F(point[8*j+i][1])) for i,j in keys)
tU0=(science_s-point_sU,science_s-point_sL)
assert tU0[0]>0 and science_q>0
Dhat=(science_q/tU0[1],science_q/tU0[0])
def logs(x,m=56):
    z=(x-1)/(x+1)
    t=2*sum((z**(2*k+1)/(2*k+1) for k in range(m)),F(0))
    err=2*z**(2*m+1)/((2*m+1)*(1-z*z))
    return t,t+err
l2,h2=logs(F(2)); l3,h3=logs(F(75,64))
xx=(7*l2+l3,7*h2+h3)
def sqrtb(x):
    s=10**30; d=math.isqrt(x.numerator*s*s//x.denominator)
    return F(d,s),F(d+1,s)
def pi_bracket(d,m=36):
    a=sum((F((-1)**k,(2*k+1)*d**(2*k+1)) for k in range(m)),F(0))
    b=a+F((-1)**m,(2*m+1)*d**(2*m+1))
    return min(a,b),max(a,b)
ll,hh=pi_bracket(5); l2,h2=pi_bracket(239)
pib=16*ll-4*h2,16*hh-4*l2
Swide=(tU0[0]*pib[0],tU0[1]*pib[1]);Qwide=(science_q*pib[0],science_q*pib[1])
piplus=F(22,7);mmin=F("0.17405");mmax=F("7.105");e=F("0.0000003276")
sosc=F("64.8329862844");rosc=F("95.548538306")
assert max([F(0),*s.values()])-min([F(0),*s.values()])==sosc
assert all(max([F(0),*(q[i]-d*s[i] for i in keys)])-min([F(0),*(q[i]-d*s[i] for i in keys)])==rosc for d in (F("-0.044"),F("0.044")))
def BW(m,t):
    vv=piplus**2*((80+29*m) if t else (22+36*m))
    if t: vv-=(F("13.05251028")-F("1.001")*m)**2
    u=(piplus*(sosc if t else rosc)/n)/3
    return sqrtb(2*xx[0]*vv/n)[0]+u*xx[0],sqrtb(2*xx[1]*vv/n)[1]+u*xx[1]
BT=BW(mmin,True); BR=BW(mmin,False); b0=2*e/(1-2*e); Tstar=mmin*(1-2*e)
assert Tstar>BT[1]
rad=(b0+BR[0]/(Tstar-BT[0]),b0+BR[1]/(Tstar-BT[1]))
aL,aH=F(51,50),F(5106,5000)
g=lambda a:(a*a-1)/(a*a+1)
d=lambda x: 2*x/(1+x*x)
gL,gH=g(aL),g(aH);dL,dH=d(gL),d(gH)
inner=(Dhat[1]-rad[0],Dhat[0]+rad[0])
assert inner[0]<dL and inner[1]>dH
def dec(f,places=18,isupper=False):
    den=10**places; num=(f.numerator*den)//f.denominator
    if isupper and f != F(num,den): num+=1
    sg="-" if num<0 else ""; nn=abs(num)
    return f"{sg}{nn//den}.{(nn%den):0{places}d}"
def br(t): return [dec(t[0]),dec(t[1],isupper=True)]
o={
 "n_s":n,"alpha":"0.04","log150":br(xx),"point_trace_anchor":br((point_sL*pib[1],point_sU*pib[0])),
 "science_corrected_trace":br(Swide),"science_corrected_spin":br(Qwide),"D_hat":br(Dhat),
 "trace_B_at_M2_min_for_RELATIVE_only":br(BT),"contrast_B_at_M2_min_for_RELATIVE_only":br(BR),
 "trace_B_at_M2_max_valid_absolute":br(BW(mmax,True)),"contrast_B_at_M2_max_valid_absolute":br(BW(mmax,False)),
 "uniform_D_radius":br(rad),"guaranteed_inside_D_band":br(inner),
 "physical_D_endpoints":br((dL,dH)),"frozen_g_endpoints":br((gL,gH)),
 "verified_exact_full_prior_width":str(gH-gL),"width_outward":br((gH-gL,gH-gL)),
 "guard_lower":dec(Tstar-BT[1]),"point_ref_QC":p["point_QC"],"comparator":"FULL_PRIOR",
 "weight_json_sha256":hashlib.sha256(json.dumps(row,separators=(",",":")).encode()).hexdigest()
}
print(json.dumps(o,sort_keys=True,separators=(",",":")))
