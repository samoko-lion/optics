"""硬环形光瞳推导的独立代数复核。

依赖 Python 3 和 SymPy。只检查符号恒等式与 Laurent 主部，
不载入研究仓库，不执行光学传播，不以有限抽样代替全频证明。
"""
import sympy as sp

次数 = 0


def 核对(名称, *差值):
    global 次数
    for 项 in 差值:
        if sp.cancel(项) != 0:
            raise ArithmeticError(f"{名称} 未通过，差值为 {sp.factor(项)}")
        次数 += 1


def 核对清孔端点():
    s, rho, u = sp.symbols("s rho U", positive=True)
    a = rho*u
    delta = rho**(-2)-1
    def 端点算子(f):
        return -sp.diff(f, s, 2)/s-2*sp.diff(f, s)/s**2
    for f in (1, s, sp.log(s)):
        核对("清孔端点中性", 端点算子(sp.diff(f, s)))
    cubic = 端点算子(sp.diff(s**3, s))
    A = delta*端点算子(s**2).subs(s, u)/2
    B = -delta*端点算子(s**2).subs(s, a)/2
    contrast = A/rho*cubic.subs(s, a)-B*cubic.subs(s, u)
    核对("清孔三次矩", cubic+18/s, contrast-54*delta*(1+1/rho)/(a*u))
    x = sp.Symbol("x")
    disk = sp.integrate(-4/sp.pi*sp.sqrt(1-x*x).series(x, 0, 6).removeO(), x)
    c1, c3, c5 = [disk.coeff(x, j) for j in (1, 3, 5)]
    核对("清孔合流系数", c3/c1+sp.Rational(1, 6),
         c5*(rho**(-4)-1)/(c3*delta)-sp.Rational(3, 20)*(1+rho**(-2)),
         -c1/(c3*delta)-6/delta, c1*a/(rho**2*c3*delta)+6*a/(rho**2*delta))


def 核对混合接触():
    t, theta, v, n = sp.symbols("t theta v n")
    b0 = theta*(t+1)*(t+3)
    b1 = -(1+theta)*(t+4)*(t+3)*(t+1)/(t+4)
    b2 = (t+4)*(t+6)*(t+1)*(t+3)/((t+4)*(t+6))
    核对("两条清孔行", b0+b1+b2, b0+theta*b1+theta**2*b2)
    p2 = 4*(v-1)*(v-theta)
    p1 = 8*theta-14*(1+theta)*v+20*v**2
    p0 = 3*theta-12*(1+theta)*v+24*v**2
    mono = (theta*(2*n+1)*(2*n+3) - (1+theta)*v*(2*n+4)*(2*n+3)
            + v**2*(2*n+4)*(2*n+6))
    核对("混合微分算子", mono-p2*n**2-p1*n-p0)
    # 不展开根式，先移去权重中的平方根及常数因子。
    Q = sp.Function("Q")(v)
    A = v*p2
    E = p2+p1
    d = lambda f: sp.diff(f, v)
    root = sp.sqrt(Q)
    N = (v*(d(d(A))-d(E))+p0)*Q**2 + v*(d(A)-E/2)*Q*d(Q)
    N += v*A*Q*d(d(Q))/2 - v*A*d(Q)**2/4
    核对("混合行转置", v*Q*root*(d(d(A*root))-d(E*root)+p0*root/v)-N)
    alpha, beta, p = sp.symbols("alpha beta p")
    poly = (v-alpha)*(beta-v)
    核对("混合矩递推", p*poly+3*v*d(poly)
         - (-(p+6)*v**2+(p+3)*(alpha+beta)*v-p*alpha*beta))


def 核对局部极点():
    rho, gamma, eta = sp.symbols("rho gamma eta", nonzero=True)
    xi, y = sp.symbols("xi y")
    # 从清孔导数和饱和混合项恢复真实两行的低频系数。
    disk = 1+sp.integrate(-4/sp.pi*sp.sqrt(1-y**2).series(y, 0, 6).removeO(), y)
    summed = sp.expand(disk+rho**2*disk.subs(y, y/rho))
    def 留数(q):
        if q > 0:
            return sp.zeros(2, 1)
        if q < -5:
            raise ValueError("使用了未纳入展开范围的阶数")
        return sp.Matrix([summed.coeff(y, -q), rho**2 if q == 0 else 0])
    c = 1/(6*rho)
    zero = sp.zeros(2, 1)
    base = 留数(0)
    first = 留数(-1)
    核对("两列留数比", *(留数(-3)+c*first))

    def 主部(q, low, shift=0, derivative=False):
        # 物理核只含简单极点，导数行只含二阶主部。低列取精确多项式芽。
        result = sp.zeros(2, 1)
        for j, f in enumerate(low):
            f = sp.sympify(f)
            a, b = f.subs(xi, 0), sp.diff(f, xi).subs(xi, 0)
            factor = -a/xi**2-b/xi if derivative else a/xi
            result += 留数(q+shift+2*j)*factor
        return result

    records = {
        "A2": ({0:(xi**2, 0)}, 0, {}),
        "A5": ({-4:(1, c), -1:(xi/gamma, 0)}, 0,
               {(-4, 3):first/xi, (-1, -1):-first/(gamma*xi)}),
        "A6": ({-3:(1, c), -2:(0, eta*c*xi/gamma), 0:(xi/gamma, 0)}, eta,
               {(-3, 1):c*base/xi, (-3, 3):base/xi,
                (-2, -1):-eta*c*base/(gamma*xi), (0, -1):-base/(gamma*xi)})
    }
    for name, (cells, linear, target) in records.items():
        outputs = {}
        for q, low in cells.items():
            for k in (0, -1, 1, 3):
                actual = 主部(q, low, derivative=True) if k == -1 else 主部(q, low, shift=k)
                outputs[q, k] = actual
                核对(name+" 低列主部", *(actual-target.get((q, k), zero)))
        # 平移的是整个方程的参数，各中心使用同一局部增量。
        centers = {q+j for q in cells for j in (0, 1, 3)}
        for q in centers:
            total = (outputs.get((q-3, 3), zero)+linear*outputs.get((q-1, 1), zero)
                     + gamma*outputs.get((q, -1), zero))
            核对(name+" 混合行移位", *total)
        if name == "A2":
            核对("对数平方矩", sp.diff(cells[0][0], xi, 2)-2)


def 核对原稿余子式():
    p, a, b, g, h, x, y = sp.symbols("p a b g h x y")
    C, X, L = sp.Matrix([a, b]), sp.Matrix([g, h]), sp.Matrix([x, y])
    det = lambda u, v: u[0]*v[1]-u[1]*v[0]
    核对("宽带余子式", *(det(X, L)*C+det(L, C)*X+det(C, X)*L))
    K = sp.Function("K")
    mu = lambda t: K(t+1)*K(t+3)
    核对("原稿双中心平移", mu(p-1)-K(p)*K(p+2), mu(p-3)-K(p-2)*K(p))
    n0, n1, m0, m1, phi = sp.symbols("n0 n1 m0 m1 phi")
    n, dn = sp.Matrix([n0, n1]), sp.Matrix([m0, m1])
    e, de = sp.Matrix([n1, -n0]), sp.Matrix([m1, -m0])
    核对("归一化行导数", n.dot(e), dn.dot(e)+n.dot(de),
         n.dot(C)+dn.dot(e*phi)-n.dot(C-de*phi))


if __name__ == "__main__":
    核对清孔端点()
    核对混合接触()
    核对局部极点()
    核对原稿余子式()
    print(f"符号恒等式与主部核对完成，共通过 {次数} 个标量等式。")
    print("本记录仅覆盖有限代数，不构成完整证明或仪器验证。")
