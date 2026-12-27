"""独立验算器。只使用 Python 标准库，不导入求解器。

用 Euler 导数的有理递推核查完整多项式系数，而非取有限个频率点采样。
每个系数用有理数对表示 A + B√2，列表从常数项起按幂递增排列。
"""
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
import json


def require(ok, text):
    if not ok:
        raise ArithmeticError(text)


class Poly:
    def __init__(self, coeffs):
        c = list(coeffs)
        while c and c[-1] == (0, 0):
            c.pop()
        self.c = c

    def __add__(self, other):
        if not isinstance(other, Poly):
            other = const(other)
        v = [(0, 0)]*max(len(self.c), len(other.c))
        for item in (self, other):
            for j, (a, b) in enumerate(item.c):
                v[j] = (v[j][0]+a, v[j][1]+b)
        return Poly(v)

    __radd__ = __add__

    def __neg__(self):
        return Poly([(-a, -b) for a, b in self.c])

    def __sub__(self, other):
        return self+(-other)

    def __rsub__(self, other):
        return other+(-self)

    def __mul__(self, other):
        if not isinstance(other, Poly):
            return Poly([(a*other, b*other) for a, b in self.c])
        if not self.c or not other.c:
            return Poly([])
        v = [(0, 0)]*(len(self.c)+len(other.c)-1)
        for j, (a, b) in enumerate(self.c):
            if not a and not b:
                continue
            for k, (c, d) in enumerate(other.c):
                x, y = v[j+k]
                v[j+k] = (x+a*c+2*b*d, y+a*d+b*c)
        return Poly(v)

    __rmul__ = __mul__

    def d(self):
        return Poly([(j*a, j*b) for j, (a, b) in enumerate(self.c) if j])

    def dc(self):
        return Poly(self.c[:1])

    def zero(self):
        return not self.c


def const(a, b=0):
    return Poly([(a,b)])


q = Poly([(0,0), (1,0)])
zero = const(0)
one = const(1)


def to_euler(values):
    # s^n 乘 n 阶导数等于 E 的下降阶乘，所有频率系数在左。
    out = [zero]*(len(values)+1)
    fall = [1]
    for n, co in enumerate(values, 1):
        fall = [a-(n-1)*b for a,b in zip([0]+fall,fall+[0])]
        poly = Poly([(Q(a),Q(b)) for a,b in co])*Q(1,factorial(n))
        for j, number in enumerate(fall):
            out[j] = out[j]+poly*number
    return out


def verify_clear_and_cross(B, rho, hint):
    # E g/g 的分子、分母只从实际光瞳的导数公式得到。
    require(B[0].zero(),hint+'常数列失败')
    require(B[1].dc().zero(),hint+'零频对数列失败')
    for power in (1,3):
        value = sum((b.dc()*(power**k) for k,b in enumerate(B)),zero)
        require(value.zero(),hint+'零频幂次列失败')
    ell = (1-rho)*Q(1,2)
    u = (1+rho)*Q(1,2)
    for component, edges in [('外圆',(one,)),('内圆',(rho,)),('混合',(ell,u))]:
        # 清孔时 D=R²-q，混合时 D=(l²-q)(u²-q)。
        D = one
        for e in edges:
            D = D*(e*e-q)
        U = q*D.d()+(D if len(edges)==1 else zero)
        # g 是光学原函数的首个 Euler 导数。N_k / D^k 等于 E^k g / g。
        N = one
        total = zero
        for k in range(len(B)-1):
            total = total*D+B[k+1]*N
            N = 2*q*(D*N.d()-k*D.d()*N)+U*N
        require(total.zero(),hint+component+'余项不为零')


def verify(record, damage=False):
    name, tag = record['遮挡比'],record['标签']
    rho = const(-1,1) if name=='√2−1' else const(Q(name))
    co = record['系数']
    require(len(co)==12 and all(len(row)==16 for row in co),'系数维度错误')
    B = to_euler(co)
    if damage:
        B[5] = B[5]+q
    # 对数用 B 对 Euler 多项式自变量求导，五次幂用自变量平移。
    if tag=='对数':
        C = [i*B[i] for i in range(1,len(B))]
        C[0] = C[0]-q
    else:
        C = [sum((B[n]*(comb(n,k)*5**(n-k)) for n in range(k,len(B))),zero)
             for k in range(len(B))]
        C[0] = C[0]-1
    verify_clear_and_cross(B,rho,'未乘标签的行：')
    verify_clear_and_cross(C,rho,'乘标签的行：')


if __name__=='__main__':
    rows = json.loads(Path(__file__).with_name('分离算子系数.json').read_text(encoding='utf-8'))
    require(len(rows)==8 and {(r['遮挡比'],r['标签']) for r in rows}
            =={(a,b) for a in ('1/2','1/4','1/3','√2−1') for b in ('五次幂','对数')},
            '算例集合不完整')
    for record in rows:
        verify(record)
        try:
            verify(record,damage=True)
        except ArithmeticError as exc:
            require('余项不为零' in str(exc),'破坏对照没有在预期位置被拒绝')
        else:
            raise ArithmeticError('被改动的多项式应当失败')
        print(f"遮挡比 {record['遮挡比']}，{record['标签']}：全多项式系数成立，破坏对照被拒绝。")
    print('八组精确验算通过。未对任意标签、分布延拓或统计结论作机器证明。')
