"""Formal exact-rational fixture only; no sampled source, bump integral or optics."""
from fractions import Fraction as F
from argparse import ArgumentParser

class Poly:
    def __init__(self, d):
        self.d={tuple(k):F(v) for k,v in d.items() if v}
    @staticmethod
    def lift(x):
        return x if isinstance(x,Poly) else Poly({(0,0):F(x)})
    def __add__(self, other):
        other=self.lift(other); out=self.d.copy()
        for k,v in other.d.items(): out[k]=out.get(k,F(0))+v
        return Poly(out)
    __radd__=__add__
    def __neg__(self): return Poly({k:-v for k,v in self.d.items()})
    def __sub__(self,o): return self+-self.lift(o)
    def __rsub__(self,o): return self.lift(o)+-self
    def __mul__(self,other):
        other=self.lift(other);out={}
        for (i,j),v in self.d.items():
            for (k,l),w in other.d.items():
                key=i+k,j+l;out[key]=out.get(key,F(0))+v*w
        return Poly(out)
    __rmul__=__mul__
    def __pow__(self,n):
        out=Poly.lift(1)
        for _ in range(n):out=out*self
        return out
    def diff(self,axis=0):
        out={}
        for k,v in self.d.items():
            if k[axis]:
                q=list(k);q[axis]-=1;out[tuple(q)]=v*k[axis]
        return Poly(out)
    def equal(self,o):return self.d==self.lift(o).d
    def ev(self,x,u=0):return sum((v*F(x)**i*F(u)**j for (i,j),v in self.d.items()),F())
    def __repr__(self):return str(self.d)

x=Poly({(1,0):1});u=Poly({(0,1):1})
one=Poly.lift(1); zero=Poly.lift(0)
class Rat:
    def __init__(self,n,d=1):
        self.n=Poly.lift(n);self.d=Poly.lift(d)
        if not self.d.d: raise ValueError("zero denominator")
    @staticmethod
    def lift(x):return x if isinstance(x,Rat) else Rat(x)
    def __add__(self,o):
        o=self.lift(o);return Rat(self.n*o.d+o.n*self.d,self.d*o.d)
    __radd__=__add__
    def __neg__(self):return Rat(-self.n,self.d)
    def __sub__(self,o):return self+-self.lift(o)
    def __rsub__(self,o):return self.lift(o)+-self
    def __mul__(self,o):
        o=self.lift(o);return Rat(self.n*o.n,self.d*o.d)
    __rmul__=__mul__
    def diff(self):return Rat(self.n.diff()*self.d-self.n*self.d.diff(),self.d**2)
    def equal(self,o):
        o=self.lift(o);return (self.n*o.d).equal(o.n*self.d)

def req(ok,label):
    if not ok:raise ValueError(label)

def main(mode):
    # Given G^2=x^2-u; differentiate G/x^3 using G'=x/G.
    Hxx_numerator=x*x-3*(x*x-u)
    req(Hxx_numerator.equal(3*u-2*x*x),"cutoff derivative coefficient")
    # Common factor C G/x^3 cancels from the two active-branch terms.
    drift=2*x*x+(3*u if mode=="flip-drift" else -3*u)
    residual=Hxx_numerator+drift
    req(residual.equal(0),f"interior residual={residual}; expected zero")
    # Product differentiation gives transpose coefficients for b'',b',b.
    lead=x*(x*x-u)
    A=(x**3,2*(x**3).diff()-2*x*x,(x**3).diff().diff()-(2*x*x).diff())
    B=(-x,-2*x.diff()+3,-x.diff().diff()+zero)
    trans=tuple(a+u*b for a,b in zip(A,B))
    req(all(a.equal(b) for a,b in zip(A,(x**3,4*x*x,2*x))),"A transpose")
    req(all(a.equal(b) for a,b in zip(B,(-x,one,zero))),"B transpose")
    req(all(a.equal(b) for a,b in zip(trans,(lead,4*x*x+u,2*x))),"L transpose")
    print("PASS OPERATOR residual=0 transpose=(x^3-xu,4x^2+u,2x)")
    # Prescribed compact support makes b,b'=0 at endpoints, so the explicit
    # boundary expression has no term. No numerical bump or derivative.
    for endpoint in (F(1),F(2)):
        b0,b1=F(0),F(0)
        x3b=endpoint**3*b0
        x3b_deriv=3*endpoint**2*b0+endpoint**3*b1
        req(x3b==x3b_deriv==2*endpoint**2*b0==0,"compact support endpoint")
    s=Rat(1,x);d1=Rat(1,1+x)
    rows=[Rat(1),s,d1]
    L0=[f.diff().diff()*Rat(x**3)+f.diff()*Rat(2*x*x) for f in rows]
    for g,expected in zip(L0,[Rat(0),Rat(0),Rat(-2*x*x,(1+x)**3)]):
        req(g.equal(expected),"L0 action")
    bfactor=Rat((1+x)**3,x*x)
    action_coeffs=(F(0),F(0),F(-2))
    for g,coef in zip(L0,action_coeffs):
        req((bfactor*g).equal(Rat(coef)),"symbolic bump mass coefficient")
    mu=F(2) if mode=="double-mass" else F(1)
    actions=tuple(v*mu for v in action_coeffs)
    req(actions==(0,0,-2),f"spectral pairing={actions[2]}; expected -2")
    lam=actions[2]
    # True normalized incident rows, and Z-scaled effective rows.
    inveta=Rat(1+x,x)
    req(inveta.equal(Rat(1)+s) and (inveta*d1).equal(s),"incident exact target guard")
    vals=[v/(1+v) for v in (F(1,2),F(3,4),F(1))]
    req(vals==[F(1,3),F(3,7),F(1,2)] and vals[0]-2*vals[1]+vals[2]==F(-1,42),"effective non-affine")
    print("PASS SPECTRAL actions=(0,0,-2mu) unit_mass=-2 incident_guard=YES effective_second_difference=-1/42")
    # For T=∂_y2, integration by parts pairs -∂_2 monomial with
    # the shifted unit-mass bump. Derivatives of degree <=2 are affine;
    # its centered first moment is zero, translation is (c,0).
    # Keep c as a formal x-variable, not a numeric bump.
    monomials=[one,x,u,x*x,x*u,u*u]
    t_moments=[-f.diff(1) for f in monomials]
    shifted=[Poly({(i,0):v for (i,j),v in f.d.items() if j==0}) for f in t_moments]
    req(all(a.equal(b) for a,b in zip(shifted,[zero,zero,-one,zero,-x,zero])),"dipole monomial moments")
    for f in monomials:
        third=f.diff(1).diff(0).diff(0)+f.diff(1).diff(1).diff(1)
        req(third.equal(0),"Laplacian dipole degree three action")
    # Effective ∫ A c = x0 ∫A ± ∫A d ; incident weighted counterpart zero.
    sign=1 if mode=="flip-shift" else -1
    cx=Rat(F(2,5))+d1*sign
    c_action=F(2,5)*actions[0]+sign*lam
    # (1+s)d1=s; both ∫A and ∫sA vanish.
    inc_c_action=F(2,5)*(actions[0]+actions[1])+sign*actions[1]
    eff_plus12=-c_action # coefficient multiplying formal epsilon/Z=e
    req(eff_plus12==-2,f"effective plus-world 12/e={eff_plus12}; expected -2; constant phase={ (cx+d1).equal(Rat(F(2,5))) }")
    req((cx+d1).equal(Rat(F(2,5))) and inc_c_action==0,"shift compensation and incident moments")
    req(actions[0]+actions[1]==actions[0]==0,"aggregate centroid")
    e=F(1,8) if mode=="violate-tensor-cap" else F(1,16)
    off=abs(eff_plus12*e);low=F(1,4)-off;high=F(1,4)+off
    det=F(1,16)-off*off
    req(low>=F(1,8),f"smallest eigenvalue={low}; expected at least 1/8")
    req(high<=F(3,8) and det>=F(3,64),"tensor cap")
    print(f"PASS SPATIAL incident_cross=0 effective_cross_coefficients={eff_plus12},{-eff_plus12} determinant_cap={det} eigen_caps={low},{high}")
    endpoints=[F(4,11),F(4,9)]
    maxdiff=max(abs(v-F(2,5)) for v in endpoints)
    radius=F(1,4)+maxdiff
    M=Rat(x);debit=Rat(1)-Rat(x,4*(1+x))-Rat(F(3,4))
    req(maxdiff==F(2,45) and radius==F(53,180) and radius<1,"support bound")
    req(debit.equal(Rat(1,4*(1+x))),"symbolic positivity cap")
    print(f"PASS SUPPORT radius={radius} positive_density_cap=3/(4pi) formal_M>=0")

if __name__=="__main__":
    p=ArgumentParser()
    p.add_argument("--mode",default="normal",choices=["normal","flip-drift","double-mass","flip-shift","violate-tensor-cap"])
    try:main(p.parse_args().mode)
    except ValueError as err:
        print("REJECT:",err);raise SystemExit(1)
