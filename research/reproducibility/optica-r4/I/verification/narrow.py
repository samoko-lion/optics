"""以符号运算核查对数与三次权重带来的平均光子能量上界。"""
import sympy as sp
x,B,rho,s=sp.symbols('x B rho s',positive=True)
R=sp.Rational
p=-R(8,9)+2*x-x**3/9-R(8,3)*sp.log(x)
e=1/x-p
g=(x+3)/(3*x**2)
a=2/(1+B)
h=(B-1)/(B+1)
assert sp.simplify(e.subs(x,1))==0
assert sp.simplify(sp.diff(e,x)-(x-1)**3*g)==0
assert sp.simplify(sp.diff(g,x)+(x+6)/(3*x**3))==0
assert sp.cancel(a*g.subs(x,a)*h**4/4-(3*B+5)*h**4/24)==0
assert sp.cancel(a*B-(1+h))==0 and sp.cancel(a-(1-h))==0
assert sp.limit(a*g.subs(x,a)*h**4/4/(B-1)**4,B,1)==R(1,48)
P=lambda y:1-4*y/sp.pi+2*y**3/(3*sp.pi)
H=sp.expand((P(x)+rho**2*P(x/rho)-2*rho**2)/(1-rho**2))
assert sp.cancel(H.coeff(x,1)+4/(sp.pi*(1-rho)))==0
assert sp.cancel(H.coeff(x,3)-2/(3*sp.pi*rho*(1-rho)))==0
print('平均能量的四次方上界、窄带首项常数和两项低频系数一致。')
