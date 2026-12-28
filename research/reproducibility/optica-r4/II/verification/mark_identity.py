"""核查一维色散的目标特定标记。用符号代数核查一般协方差关系，再用精确有理数检查含混合色点的例子。"""
import sympy as sp
s,t,coef,offset,eps=sp.symbols('s t coef offset eps',real=True)
A,B,C,u,v,D=sp.symbols('A B C u v D')
R=sp.Rational
X=sp.Matrix([[A,B],[B,C]])
e=sp.Matrix([1,0])
c=sp.Matrix([u,v])
Z=X+c*e.T+e*c.T+D*e*e.T
z=c+D*e
assert (Z-z*e.T-e*z.T+D*e*e.T-X).applyfunc(sp.expand)==sp.zeros(2)
d=s/(1+s)
r=d-s/3-R(1,6)
peak=R(7,6)-2/sp.sqrt(3)
assert sp.cancel(r-(1-s)*(2*s-1)/(6*(1+s)))==0
assert sp.simplify(r.subs(s,sp.sqrt(3)-1)-peak)==0
assert sp.simplify(sp.diff(r,s).subs(s,sp.sqrt(3)-1))==0
assert sp.cancel(sp.diff(r,s,2)+2/(1+s)**3)==0
assert (0<peak) and (peak/100<R(1197,10**7)<R(141,10**6))
# 用若干点上的精确积分检查矩恢复式，可看成适用于任意权重的有限求积恒等式。
nodes=[R(1,2),R(4,7),R(7,10),R(4,5),R(9,10),R(1)]
w=[R(i,21) for i in (2,1,6,3,5,4)]
x=sp.Matrix([0,1,0,-1,0,R(3,5)])
y=sp.Matrix([1,0,-1,0,R(-1,3),R(4,5)])
dv=sp.Matrix([d.subs(s,k) for k in nodes])
h=sp.Matrix([r.subs(s,k)/peak for k in nodes])
def cov(x,y):
    return sum(p*a*b for p,a,b in zip(w,x,y))-sum(p*a for p,a in zip(w,x))*sum(p*a for p,a in zip(w,y))
z=x+dv
def correction(a):
    return cov(sp.Matrix(nodes),a)/3+peak*cov(h,a)
assert sp.simplify(cov(z,y)-correction(y)-cov(x,y))==0
assert sp.simplify(cov(z,z)-2*correction(z)+cov(dv,dv)-cov(x,x))==0
assert cov(x,y)!=cov(z,y)
print('色散余项、矩阵校正、误差尺度和有理积分关系均已核对。')
