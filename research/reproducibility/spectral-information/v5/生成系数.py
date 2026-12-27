"""可选的系数生成器。需 python-flint 0.9.0。由相对位移的平方根级数生成独立线性方程。"""
from math import comb
from pathlib import Path
import json
from flint import fmpq as Q, fmpq_poly as P, fmpq_mat as Mat

# 数域是有理数和二次域。多项式的两个分量表示 A(q)+B(q)√2。
class Pair:
    def __init__(self, a=0, b=0):
        self.a = a if isinstance(a,P) else P([a])
        self.b = b if isinstance(b,P) else P([b])

    def __add__(self, y):
        return Pair(self.a+y.a, self.b+y.b)
    def __sub__(self, y):
        return Pair(self.a-y.a, self.b-y.b)
    def __mul__(self, y):
        if not isinstance(y,Pair):
            return Pair(self.a*y, self.b*y)
        return Pair(self.a*y.a+2*self.b*y.b, self.a*y.b+self.b*y.a)
    def __truediv__(self, y):
        return Pair(self.a/y, self.b/y)
    def deg(self):
        return max(self.a.degree(),self.b.degree())

one=Pair(1)
q=Pair(P([0,1]))


def coeff(a,b,n):
    return sum((a[j]*b[n-j] for j in range(max(0,n-len(b)+1),min(len(a),n+1))),Pair())


def series(radii, order):
    # 在相对增量 u 中，把增量改为 D u。先开平方，再积分并恢复各阶共用的分母。
    ds=[r*r-q for r in radii]
    den=ds[0] if len(ds)==1 else ds[0]*ds[1]
    poly=[one]
    for j in range(len(ds)):
        v=q if len(ds)==1 else q*ds[1-j]
        b=[one,v*(-2),v*den*(-1)]
        poly=[coeff(poly,b,n) for n in range(len(poly)+2)]
    root=[one]
    for n in range(1,order):
        term=poly[n] if n<len(poly) else Pair()
        root.append((term-sum((root[k]*root[n-k] for k in range(1,n)),Pair()))/2)
    if len(ds)==2:
        for n in range(1,order):
            root[n]=root[n]-den*root[n-1]
    denpowers=[one]
    for j in range(order):
        denpowers.append(denpowers[-1]*den)
    return [Pair()]+[root[j-1]*denpowers[order-j]/j for j in range(1,order+1)]


def system(rho,m,tag,no_loss=False):
    h = [0]+[comb(5,k) if tag=='五次幂' else Q((-1)**(k-1),k) for k in range(1,m+1)]
    rhs = one if tag=='五次幂' or no_loss else q
    rows=[[one*h[j] for j in range(1,m+1)]]
    for radii in ((one,),(rho,),((one-rho)/2,(one+rho)/2)):
        f=series(radii,m)
        rows.append(f[1:])
        rows.append([coeff(f,h,j) for j in range(1,m+1)])
    return rows,[rhs]+[Pair() for _ in range(6)]


def solve(rows,targets,d,ext):
    m=len(rows[0])
    width=m*(d+1)
    matrix=[]
    for row,rhs in zip(rows,targets):
        for k in range(max(d+max(a.deg() for a in row),rhs.deg())+1):
            a=[p.a[k-j] if k>=j else 0 for p in row for j in range(d+1)]
            b=[p.b[k-j] if k>=j else 0 for p in row for j in range(d+1)] if ext else []
            if ext:
                matrix.extend([a+[2*v for v in b]+[rhs.a[k]], b+a+[rhs.b[k]]])
            else:
                matrix.append(a+[rhs.a[k]])
    ncols=width*(2 if ext else 1)
    rref,rank=Mat(matrix).rref()
    answer=[Q(0)]*(width*2)
    for k in range(rank):
        i=next(j for j in range(ncols+1) if rref[k,j])
        if i==ncols:
            return None
        answer[i]=rref[k,ncols]
    out=[]
    for i in range(m):
        out.append([[str(answer[j]),str(answer[j+width])] for j in range(i*(d+1),(i+1)*(d+1))])
    return out,rank,len(matrix),ncols


if __name__=='__main__':
    records=[]
    for name,rho in [('1/3',Pair(Q(1,3))),('1/2',Pair(Q(1,2))),('1/4',Pair(Q(1,4))),('√2−1',Pair(-1,1))]:
        ext=name=='√2−1'
        for tag in ('五次幂','对数'):
            m,d=12,15
            res=solve(*system(rho,m,tag),d,ext)
            if res is None:
                raise ArithmeticError(f'{name} 的{tag}方程无解')
            values,rank,nrow,ncol=res
            print(f'遮挡比 {name}，{tag}，有理方程数 {nrow}，未知数 {ncol}，秩 {rank}，已求解',flush=True)
            records.append({'遮挡比':name,'标签':tag,'阶数':m,'次数上限':d,'有理方程数':nrow,'有理未知数':ncol,'秩':rank,'系数':values})
    for tag in ('五次幂','对数'):
        if solve(*system(Pair(Q(1,3)),8,tag),8,False) is not None:
            raise ArithmeticError('低阶约束预期不符')
    if solve(*system(Pair(Q(1,3)),12,'对数',True),15,False) is not None:
        raise ArithmeticError('去掉一次频率因子后居然有解')
    print('两项低阶对照和强制消掉对数标签频率因子的对照均出现预期的不相容。')
    Path(__file__).with_name('分离算子系数.json').write_text(json.dumps(records,ensure_ascii=False),encoding='utf-8')
