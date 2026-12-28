"""用有理数隔离所有驻点，用球区间包住极值，比较两种环形孔径对平均能量的最坏歧义。"""
from pathlib import Path
import sys,json
from fractions import Fraction as F
from flint import arb,ctx,fmpq as Q
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'verification'))
import contact_check as cert

ctx.prec=512

def check(cond,reason):
    if not cond:
        raise ArithmeticError(reason)

def exact(x):
    y=F(x)
    return arb(Q(y.numerator,y.denominator))

def isolate(poly,lo,hi):
    lo,hi=F(lo),F(hi)
    check(poly(lo)*poly(hi)<0,'隔离端点的符号')
    for _ in range(112):
        mid=(lo+hi)/2
        if poly(mid)==0:
            return mid,mid
        if poly(mid)*poly(lo)<0:
            hi=mid
        else:
            lo=mid
    return lo,hi

def bound(k,c,limit):
    a,b,c1,d=map(F,c)
    # 幂次从高到低。第一条是误差的导数乘 x²，第二条乘 x。
    if k==-1:
        coefficients=[-3*d,0,-c1,-b,-1]
    else:
        coefficients=[-3*d,2,-c1,-b]
    signs=[x>0 for x in coefficients if x]
    variations=sum(u!=v for u,v in zip(signs,signs[1:]))
    check(variations==3,'笛卡尔符号规则给出的正根上界应为三')

    def poly(x):
        y=F(0)
        for factor in coefficients:
            y=y*x+factor
        return y
    # 三个互不相交的开区间各有根，结合正根上界，可知没有遗漏的驻点。
    edges=['1','1.25','1.6','2']
    intervals=[(1,1)]+[isolate(poly,x,y) for x,y in zip(edges,edges[1:])]+[(2,2)]
    errors=[]
    points=[]
    for lo,hi in intervals:
        ball=exact(lo).union(exact(hi))
        error=ball**k-(exact(a)+exact(b)*ball.log()+exact(c1)*ball+exact(d)*ball**3)
        check(2*abs(error)<exact(limit),'两倍残差未被目标上界覆盖')
        points.append(ball.str(18))
        errors.append(error.str(18))
    print('目标幂次',k,'两倍一致误差严格小于',limit)
    return dict(coefficients=c,points=points,signed_errors=errors,strict_upper_on_diameter=limit)

def run():
    # 这些小数就是定义所用的准确有理数，只证明给定逼近达到的上界，不假设它是最优逼近。
    energy=bound(-1,['0.019700029727366','-1.9102496769082','1.0058434757896','-0.025965614010728'],'0.00084422')
    variance=bound(2,['-2.0474112095335','-1.3715460592772','2.8975725100092','0.15044439628384'],'0.0012114')
    # 在 B=2、ρ=1/2、半径 64 的支撑圆盘上复算原稿的正源反例。
    _,delta=cert.run('disk.json')
    check(abs(delta)>exact('0.00090534')>exact(energy['strict_upper_on_diameter']),'两组能量歧义界未严格分离')
    result=dict(order=['1','log(x)','x','x^3'],energy=energy,variance=variance,
                gap_at_contact=abs(delta).str(18),half_gap_at_contact=(abs(delta)/2).str(18))
    folder=ROOT/'rebuilt'/'checks'
    folder.mkdir(exist_ok=True,parents=True)
    (folder/'energy.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print('相同两倍波段和支撑圆盘下，ρ=0.4 的平均能量最大歧义严格小于 ρ=0.5。')
if __name__=='__main__':
    run()
