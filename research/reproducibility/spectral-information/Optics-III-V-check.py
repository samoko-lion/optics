"""第三至第五卷的有限符号与有理算术复核。需要 Python 3 与 SymPy。

本文件只核对恒等式和选定参数的例子，不运行光学传播，也不把算术检查当作全称定理的证明。
"""
from fractions import Fraction as 分数
import sympy as sp


记录 = {}


def 核查(类别, *差):
    for 值 in 差:
        if sp.simplify(值) != 0:
            raise ArithmeticError(f"{类别} 有未消去的余项：{值}")
        记录[类别] = 记录.get(类别, 0) + 1


def 检查测光与外推():
    u, v, s = sp.symbols("u v s", positive=True)
    def E(f):
        return s*sp.diff(f, s)
    def L(f):
        g = E(f)-3*f
        return E(E(E(g)-g))
    for f, y in [(1, 0), (s, 0), (s**3, 0), (sp.log(s), 0), (1/s, 8/s), (s**2, -4*s**2)]:
        核查("纯谱响应", L(f)-y)
    line = (u+v-s)/(u*v)-1/s
    核查("平均能量上界", line.subs(s, sp.sqrt(u*v))-(1/sp.sqrt(u)-1/sp.sqrt(v))**2)
    for m in (2, 3, 4, 6):
        # 在精确代数数域复核区间外插值的总变差和保矩条件。
        x = [sp.cos(sp.pi*j/m) for j in range(m+1)]
        z = -sp.Rational(11, 10)
        weights = [sp.prod((z-x[k])/(x[j]-x[k]) for k in range(m+1) if k != j)
                   for j in range(m+1)]
        for k in range(m+1):
            核查("端外插值保矩", sum(weights[j]*x[j]**k for j in range(m+1))-z**k)
        核查("端外权重总变差", sum(abs(w) for w in weights)-abs(sp.chebyshevt(m, z)))


def 检查透明圆孔():
    r, s, x, w, s0 = sp.symbols("r s x w s0", positive=True)
    p1 = -4*r*sp.sqrt(1-r*r*s*s)/sp.pi
    核查("清孔核方程", (1-r**2*s**2)*sp.diff(p1, s)+r**2*s*p1)
    b = sp.Function("b")(s)
    adj = sp.diff((1-w*s*s)*b, s, 2)-sp.diff(w*s*b, s)
    核查("形式伴随", adj-((1-w*s*s)*sp.diff(b, s, 2)-5*w*s*sp.diff(b, s)-3*w*b))
    for i in (0, 1):
        for j in range(1, 7):
            m = i+2*j
            核查("外段递推", sp.diff(sp.Rational(m+1, m)*s**m, s, 2)-(m-1)*(m+1)*s**(m-2))
    k = sp.Symbol("k", positive=True)
    f = 1/(1+k)
    核查("具体反例", k**3*sp.diff(f, k, 2)+2*k**2*sp.diff(f, k)+2*k**2/(1+k)**3,
         sp.Rational(1,3)-2*sp.Rational(3,7)+sp.Rational(1,2)+sp.Rational(1,42))
    for order in (3, 5, 7):
        G = 1-w*s0**2
        coeff = [G**order, sp.S.Zero]
        for j in range(order):
            value = sp.cancel((w*s0*(2*j+5)*coeff[j+1]+w*(j+1)*(j+3)*coeff[j])/G)
            if not value.is_polynomial(w, s0):
                raise ArithmeticError("闭隙递推存在极点")
            coeff.append(value)
        poly = sum(y*x**j/sp.factorial(j) for j,y in enumerate(coeff))
        out = (1-w*(s0+x)**2)*sp.diff(poly,x,2)-5*w*(s0+x)*sp.diff(poly,x)-3*w*poly
        核查("闭隙低阶消去", *(sp.expand(out).coeff(x,j) for j in range(order)))


def 检查分离():
    s, z, t, R, ell, u = sp.symbols("s z t R ell u", positive=True)
    h, f = sp.Function("h")(s), sp.Function("f")(s)
    def E(x):
        return s*sp.diff(x, s)
    def jet(x, n):
        for _ in range(n):
            x = E(x)
        return x
    g = E(f)
    def row(n):
        a, c = jet(1, n), jet(h,n)
        p = (jet(f,n)-f*a)/g
        q = (jet(h*f,n)-h*jet(f,n)-f*c+h*f*a)/g
        return a,c,p,q
    for n in range(6):
        a,c,p,q = row(n)
        _,_,p1,q1 = row(n+1)
        核查("归一导数行", p1-E(p)-E(g)*p/g-a,
             q1-E(q)-E(g)*q/g-E(h)*p-c+h*a)
    y = z*s*s
    for pole, lam in ((R,1-y/(R**2-y)),(ell,-y/(u**2-y)+y/(y-ell**2)),
                      (u,-y/(u**2-y)+y/(y-ell**2))):
        T = z-pole**2/s**2
        at = pole**2/s**2
        核查("移动极点留数", sp.cancel(T*lam).subs(z,at)-E(T).subs(z,at)/2)
    for h0, rel in ((s**5, False), (s**3+sp.log(s), True),
                    ((s**3+sp.log(s))/(1+s), True), (s**3/(2+sp.log(s)), True)):
        # 在 s=1 处以有限 Taylor 系数对照独立类和单关系类，数值参数只作例子。
        cols = [1,h0,s,h0*s,s**3,h0*s**3,sp.log(s),h0*sp.log(s)]
        matrix = sp.Matrix([[sp.diff(f,s,n).subs(s,1) for f in cols] for n in range(8)])
        核查("指定点行秩",matrix.rank()-(7 if rel else 8))
    # 关系 h(1+s)=s³+log s 的一次修正。在一个确定点选取足量导数。
    h0 = (s**3+sp.log(s))/(1+s)
    u1, u3, ul = -sp.Rational(1,6),sp.Rational(3,4),-sp.Rational(40,9)
    correction = u1*h0*s**3-u3*s**5-ul*s**2
    functions = [1,h0,s,h0*s,s**3,h0*s**3,correction,h0*sp.log(s)]
    matrix = sp.Matrix([[sp.diff(f,s,n).subs(s,1) for f in functions] for n in range(10)])
    核查("单关系修正秩",matrix.rank()-8)


def 检查变差():
    a = 分数(3,4)
    for n in range(2,11):
        values = []
        for i in range(2**n+1):
            x = 分数(i, 2**n)
            value = 分数(0)
            for j in range(n):
                y = (2**j*x) % 1
                value += (1-a)*a**j*2*min(y,1-y)
            values.append(value)
        tv = sum(abs(x-y) for x,y in zip(values,values[1:]))
        if tv < 2*(1-a)*(2*a)**(n-1):
            raise ArithmeticError("变差下界未成立")
        记录["二进网格变差不等式"] = 记录.get("二进网格变差不等式",0)+1


if __name__ == "__main__":
    检查测光与外推()
    检查透明圆孔()
    检查分离()
    检查变差()
    for 名称, 数量 in 记录.items():
        print(f"{名称}通过 {数量} 项")
    print(f"合计通过 {sum(记录.values())} 项有限代数核对，未验证无限维推理。")
