"""第三篇 R2.1 的符号核查。使用精确代数、有理数与有限维矩阵。
不运行图像成像、数据拟合、谱段网格或随机实验。
"""
from math import comb
import sympy as sp

Q = sp.Rational
s, t, x, y, z, m, c, g, r, w = sp.symbols('s t x y z m c g r w', positive=True)
count = 0

def require(name, ok):
    global count
    if not bool(ok):
        raise ArithmeticError('未通过：'+name)
    count += 1

def same(name, expr):
    require(name, sp.cancel(sp.expand(expr)) == 0)

# 主文与两份补充证明中的基础代数关系。
a,L,H,p,alpha,beta=sp.symbols('a L H p alpha beta',positive=True)
j=sp.Symbol('j',integer=True,nonnegative=True)
# 用形式幂序列核对尾项证明的逐项分解。
Y,Z,B=sp.symbols('Y Z B')
same('尾项的递推',(a*Y+Z/2)/(a+Q(1,2))+(Y-Z)/(2*(a+Q(1,2)))-Y)
same('权重和',(a/(1-a)+Q(1,3))/(a+Q(1,2))-Q(2,3)/(1-a))
same('两个层的下支',t+2*t/2-2*t)
same('两个层的上支',t+2*(1-t)/2-1)
require('层数例子',Q(3,4)**25<Q(1,1000)<Q(3,4)**24)
require('尾差例子',Q(2,3)*Q(3,4)**25<Q('0.000502'))
f=sp.Function('f')(s)
def E(v):return s*sp.diff(v,s)
def op(v):return E(E(v)-v)
same('非标记分支',op(f)-(E(E(f))-E(f)))
same('标记一次幂分支',op(s*f)-s*(E(E(f))+E(f)))
# 一般标签分支的乘积拆分。形式微分只核对有限阶，任意阶由莱布尼茨公式给出。
h=sp.Function('h')(s)
ef=[f]
eh=[h]
ehf=[h*f]
for i in range(1,6):
    ef.append(sp.expand(E(ef[-1])))
    eh.append(sp.expand(E(eh[-1])))
    ehf.append(sp.expand(E(ehf[-1])))
    same('一般标签的乘积递推',ehf[i]-f*eh[i]-sum(comb(i,j)*eh[i-j]*ef[j] for j in range(1,i+1)))
def logder(h):return sp.cancel(2*x*sp.diff(h,x)/h)
same('清孔分支的有理递推',logder(sp.sqrt(x*(a*a-x)))-(1-x/(a*a-x)))
same('混合分支的有理递推',logder(sp.sqrt((beta-x)*(x-alpha)))-(-x/(beta-x)+x/(x-alpha)))
# 补充 A.2 在移动因子附近的主留数。
T=z-beta**2/s**2
same('移动分母的导数',E(T)-2*beta**2/s**2)
same('清孔行的极点主部',1-z*s**2/(beta**2-z*s**2)-E(T)/(2*T)-2)
same('混合行单个极点主部',-z*s**2/(beta**2-z*s**2)-E(T)/(2*T)-1)
same('支撑剩余幂',3*m+2+c-m+Q(1,2)-m-(m+1)-c-Q(3,2))
# 补充 B 的 Mellin 关系在多项式系数层面复算。
W=(x-alpha)*(beta-x)
same('混合 Mellin 递推',p*W+3*x*sp.diff(W,x)-(-(p+6)*x**2+(p+3)*(alpha+beta)*x-p*alpha*beta))
same('共同谱点得到一致正下界的 KL 常数',6*(H/12)/H-Q(1,2))
require('第一个反转例',2<3<Q(7,2)<2*2)
require('第二个反转例',Q(3,2)<Q(3,2)**2<3<5)

# 光学接触与有限确定性颜色分配。
rho=sp.Symbol('rho', positive=True)
ell=(1-rho)/2
up=(1+rho)/2
same('两条边界重合时的半径比',sp.simplify((up/ell-1/rho).subs(rho,sp.sqrt(2)-1)))
same('普通混合带比',up/ell-(1+rho)/(1-rho))
same('三色周期构造的偏移',(3*j+Q(3,2))-3*j-Q(3,2))
same('单次核的面积系数',2*sp.pi*sp.integrate(r**2,(r,0,1/L))/(2*sp.pi)**2-1/(6*sp.pi*L**3))
same('单次核的解析余项常数',2*sp.pi*sp.integrate(r,(r,0,1/L))/(2*sp.pi)**2-1/(4*sp.pi*L**2))
# 先对未作内外圆差商的归一化行做独立直接微分。
g=E(f)
logg=E(g)/g
p0,t0=sp.S.Zero,sp.S.Zero
for order in range(1,6):
    ev0=sp.S.One if order==1 else sp.S.Zero
    pn=ef[order]/g
    tn=(ehf[order]-h*ef[order]-f*eh[order])/g
    same('归一化原函数行递推',pn-E(p0)-logg*p0-ev0)
    same('归一化乘积行递推',tn-E(t0)-logg*t0-E(h)*p0-eh[order-1]+h*ev0)
    p0,t0=pn,tn
# 对移动极点及局部去分母的乘积法则逐项核对。
same('混合行另一侧极点',z*s**2/(z*s**2-beta**2)-E(T)/(2*T)-1)
M0,delta,K0,J0=sp.symbols('M0 delta K0 J0')
U=sp.Function('U')(s)
same('移动因子降阶公式',sp.simplify(sp.diff(x**4*sp.Function('w')(x),x)+delta/x*x**4*sp.Function('w')(x)-x**3*((4+delta)*sp.Function('w')(x)+x*sp.diff(sp.Function('w')(x),x))))
for k0,j0 in [(1,0),(3,1),(4,3)]:
    X=s-a
    layer=X**(k0-j0)*U**j0
    same('局部去分母递推',U*E(layer)-(k0-j0)*s*X**(k0-j0-1)*U**(j0+1)-j0*E(U)*layer)
# 检查两个光学原函数的最低阶，混合分支使用导数除以其对数系数的形式。
pder=sp.series(sp.sqrt(1-x),x,0,3).removeO()
same('外圆导数的零频展开',pder-1+x/2+x*x/8)
same('三次幂列的下一系数',Q(1,40)/Q(1,6)*(rho**-4-1)/(rho**-2-1)-Q(3,20)*(1+rho**-2))
mixed=sp.sqrt((1-x/alpha)*(1-x/beta))
same('对数列的下一系数',sp.diff(mixed,x).subs(x,0)/2+(1/alpha+1/beta)/4)
# 利用 E^n 等价于对 log(s) 求 n 阶导，在 s=1 计算三个独立的有限阶行列式。
# 用 (幂指数，对数幂次，系数) 表示单项式。不同例子覆盖普通秩和两种一阶修复。
def jet(power,logpower,order):
    if order<logpower:return 0
    return sp.factorial(order)/sp.factorial(order-logpower)*sp.Integer(power)**(order-logpower)
def jetmat(cols):
    return sp.Matrix([[sum(scale*jet(pow0,log0,n0) for pow0,log0,scale in col)
                        for col in cols] for n0 in range(8)])
base=[[(0,0,1)],[(1,0,1)],[(3,0,1)],[(0,1,1)]]
def weighted(k0,l0):
    return [[(q0+k0,l+l0,scale) for q0,l,scale in col] for col in base]
require('独立例子的零频满秩',jetmat(base+weighted(7,0)).det()!=0)
# 取半径比二分之一，混合原函数的二阶系数为负。
mixcoef=sp.cancel(((ell**-2+up**-2)/4).subs(rho,Q(1,2)))
cubcoef=Q(3,20)*5
for pow0,index,replacement in [
    (0,4,[(2,0,mixcoef)]),(-3,6,[(2,0,mixcoef),(2,1,cubcoef)])]:
    cols=base+weighted(pow0,1)
    require('带对数关系的一阶缺秩',jetmat(cols).rank()==7)
    cols[index]=replacement
    require('首个校正方向恢复满秩',jetmat(cols).det()!=0)
# 与第一篇 R2 对接的端点符号、Euler 伴随和单侧接触系数。
def Lzero(expr):
    return sp.expand(E(E(E(E(expr)-3*expr)-(E(expr)-3*expr))))
for expr in (sp.S.One,s,s**3,sp.log(s)):
    same('四维零频核',Lzero(expr))
same('Euler 伴随分部积分',E(h)*f+h*(E(f)+f)-sp.diff(s*h*f,s))
for d0 in (7,8,11,12):
    require('端点幂次与响应奇偶',sp.sign(-(-Q(1,4))**d0)==(-1)**(d0+1))
def minimizer(g0):
    return -sp.diff(g0,s,2)/s-2*sp.diff(g0,s)/s**2
same('配对算子对常数',minimizer(sp.S.One))
same('配对算子对对数导数',minimizer(1/s))
same('配对算子对三次幂导数',minimizer(3*s**2)+18/s)
Delt=rho**(-2)-1
same('双端接触响应',-18*(-3*Delt/H)/(rho*L)+18*(3*Delt/L)/H-54*Delt*(1+1/rho)/(L*H))
same('内外圆边缘相位相消',(s/rho).subs(s,rho*H)-H)

# 在正实参考点建立偏移量矩阵。所有输入均为整数和有理数。
# 高偏移的额外行由 D(2m) 的精确递推给出，不需要数值积分。
def optics(r0):
    alp=((1-r0)/2)**2
    bet=((1+r0)/2)**2
    return alp+bet,alp*bet

def disk_step(v):
    return v*(v+1)/((v+2)*(v+4))

def shifted_cols(r0,exps,p0,indices,extra=False):
    ref=2
    sum0,prod0=optics(r0)
    t0=r0*r0
    maxindex=max(max(indices),2)
    if extra:
        require('增广行采用确切零频矩',p0==0 and min(indices)>0)
    mixed={0:t0,1:t0/4}
    for i0 in range(0,maxindex-1):
        v0=2*i0
        mixed[i0+2]=((v0+3)*sum0*mixed[i0+1]-v0*prod0*mixed[i0])/(v0+6)
    radii=[sp.S.One]
    for i0 in range(maxindex):
        radii.append(radii[-1]*(p0+2*i0+1)/(p0+2*i0+4))
    rows=[]
    for m0 in indices:
        v=p0+2*m0
        loc=[sp.prod(v+c0 for c0 in exps if c0!=c1) for c1 in exps]
        Wm=sp.prod(v+c0 for c0 in exps)
        col=[loc[0]*radii[m0],t0**m0*loc[0]*radii[m0]]
        for j0,c0 in enumerate(exps[1:],1):
            u0=p0+c0+2*ref
            if m0>=ref:
                disk=sp.S.One
                A1,A2=sp.S.One,sp.S.Zero
                B1,B2=sp.S.Zero,sp.S.One
                for i0 in range(m0-ref):
                    v1=u0+2*i0
                    disk*=disk_step(v1)
                    A1,A2=A2,((v1+3)*sum0*A2-v1*prod0*A1)/(v1+6)
                    B1,B2=B2,((v1+3)*sum0*B2-v1*prod0*B1)/(v1+6)
            else:
                require('小偏移仅为零且使用非奇异实参',m0==0 and p0!=0)
                disk=sp.S.One
                A1,A2=sp.S.One,sp.S.Zero
                B1,B2=sp.S.Zero,sp.S.One
                for i0 in (1,0):
                    v1=p0+c0+2*i0
                    disk/=disk_step(v1)
                    A1,A2=((v1+3)*sum0*A1-(v1+6)*A2)/(v1*prod0),A1
                    B1,B2=((v1+3)*sum0*B1-(v1+6)*B2)/(v1*prod0),B1
            col.extend((Wm*disk,t0**m0*Wm*disk,loc[j0]*A1,loc[j0]*B1))
        if extra:col.append(loc[0]*mixed[m0])
        rows.append(col)
    ans=sp.Matrix(rows).T
    require('偏移行全为精确有理数',all(val.is_Rational for val in ans))
    return ans

def cofactor_vector(mat):
    # 取各列带交替符号的余子式，核验其和基列的消去关系。
    nrows,ncols=mat.shape
    require('余子式维数',ncols==nrows+1)
    return sp.Matrix([(-1)**i0*mat[:,[l0 for l0 in range(ncols) if l0!=i0]].det(method='domain-ge')
                      for i0 in range(ncols)])

# 先核对偏移零的逆递推在 p=0 消去所有可能的一阶极点。
for exp0 in (-3,-2,-1,1,2,3):
    alpha0,beta0=optics(Q(1,3))
    q0=p+exp0
    aa,bb=sp.S.One,sp.S.Zero
    cc,dd=sp.S.Zero,sp.S.One
    for ix in (1,0):
        v0=q0+2*ix
        aa,bb=((v0+3)*alpha0*aa-(v0+6)*bb)/(v0*beta0),aa
        cc,dd=((v0+3)*alpha0*cc-(v0+6)*dd)/(v0*beta0),cc
    for entry in (aa,cc,1/(disk_step(q0)*disk_step(q0+2))):
        reg=sp.cancel(p*entry)
        require('偏移零的潜在奇点已经消除',sp.denom(reg).subs(p,0)!=0)
# 权重指数取自 1、s、s^3 平移后的三种完整列表。
lists=[(0,1,3),(0,-1,2),(0,-3,-2)]
for r0 in (Q(1,3),Q(1,2),Q(2,3)):
    for exps in lists:
        size=2+4*(len(exps)-1)
        cols=list(range(2,size+3))
        augmented=shifted_cols(r0,exps,sp.S.Zero,cols,True)
        require('前十个高偏移的基行列式非零',augmented[:size,:size].det(method='domain-ge')!=0)
        require('第十一个高偏移实现增广满秩',augmented.det(method='domain-ge')!=0)
        if r0==Q(1,3):
            base0=augmented[:size,:]
            minors=cofactor_vector(base0)
            require('带符号的余子式消去十行',base0*minors==sp.zeros(size,1))
            require('剩余混合行在零频非零',(augmented[-1:,:]*minors)[0]!=0)
        print('通过有理偏移秩核查，半径比',r0,'，指数',exps,'，增广秩',size+1,'。')
# 消去不为零的高频行，并对照插入单项式后产生的真正偏移。
def actual_pupil_rows(r0,exps,p0,indices):
    t0=r0*r0
    sum0,prod0=optics(r0)
    out=[]
    for c0 in exps:
        inner,outer,first,second=[],[],[],[]
        for j0 in indices:
            zp=p0+c0
            dr=sp.S.One
            AA,BB=sp.S.One,sp.S.Zero
            CC,DD=sp.S.Zero,sp.S.One
            for v0 in range(j0):
                q0=zp+2*v0
                dr*=disk_step(q0)
                AA,BB=BB,((q0+3)*sum0*BB-q0*prod0*AA)/(q0+6)
                CC,DD=DD,((q0+3)*sum0*DD-q0*prod0*CC)/(q0+6)
            W0=sp.prod(p0+c1+2*j0 for c1 in exps)
            inner.append(dr*t0**j0*W0)
            outer.append(dr*W0)
            if c0!=0:
                first.append(AA*W0/(zp+2*j0))
                second.append(CC*W0/(zp+2*j0))
        out.extend([inner,outer])
        if c0!=0:out.extend([first,second])
    return sp.Matrix(out)
for exps in lists:
    for offset0 in (0,3):
        p0=Q(10,3)
        idx0=[0]+list(range(2,12))
        choice=shifted_cols(Q(1,3),exps,p0+2*offset0,idx0)
        minors=cofactor_vector(choice)
        require('包含第一列的余子式向量非零',minors[0]!=0)
        actual=actual_pupil_rows(Q(1,3),exps,p0,[n0+offset0 for n0 in idx0])
        require('直接移位后的两行圆盘与加权混合行全部消去',actual*minors==sp.zeros(10,1))
    W0=sp.prod(p+c0 for c0 in exps)
    correction=sp.prod((p+c0)/c0 for c0 in exps[1:])
    require('零列原点单零',sp.diff(W0*correction,p).subs(p,0)!=0)
    for c0 in exps[1:]:
        require('零列其余指定点有重零',all(sp.diff(W0*correction,p,j0).subs(p,-c0)==0 for j0 in [0,1]))
# 在无量纲坐标中对 Abel 的常数、零阶延拓和多项式逼近做离散代数核查。
for i0 in (0,1,3,7):
    exponent=i0+Q(5,2)
    expected=sp.pi*sp.factorial2(2*i0+3)/2**(i0+2)
    actual=sp.factorial(i0+2)*sp.gamma(exponent)*sp.gamma(Q(1,2))/sp.gamma(exponent+Q(1,2))
    same('Abel 反演主项系数',actual-expected)
    same('半阶积分后的幂次',exponent-Q(1,2)-(i0+2))
same('光学边缘归一化',sp.simplify(4*sp.sqrt(2)*Q(2,3)-8*sp.sqrt(2)/3))
for m0 in (1,2,3,7,11):
    def fejer(j0,k0):
        return max(sp.S.Zero,1-Q(abs(k0),j0))
    weights={k0:2*fejer(2*m0,k0)-fejer(m0,k0) for k0 in range(-2*m0+1,2*m0)}
    require('有效频率内系数等于一',all(weights[l0]==1 for l0 in range(-m0,m0+1)))
    require('离散正交无混叠',all([k0 for k0 in weights if (k0-l0)%(4*m0)==0]==[l0] for l0 in range(-m0,m0+1)))
    require('余弦对称合并的坐标个数',len({min(l0,4*m0-l0) for l0 in range(4*m0)})==2*m0+1)
    require('非负核的离散平均只保留常数',all(sum(fejer(m1,k0) for k0 in weights if k0%(4*m0)==0)==1 for m1 in (m0,2*m0)))
require('七次多项式的空间位置数',(2*7+1)**2==225)
require('二十五级的谱格数',2**25==33554432)
require('谱近似与空间近似误差合计',10/sp.factorial(8)+Q(3,4)**25/3<Q(1,2000))
require('区间中点节省一半的函数误差',Q(2,3)-Q(1,3)==Q(1,3))

# 有限谐波分支。直接求三角波分段傅里叶积分，核对奇偶号和比例。
kfrac=sp.Symbol('kfrac',positive=True,integer=True)
complex_wave=sp.exp(-2*sp.pi*sp.I*kfrac*x)
coef=sp.integrate(2*x*complex_wave,(x,0,Q(1,2)))+sp.integrate(2*(1-x)*complex_wave,(x,Q(1,2),1))
same('三角波的复傅里叶系数',sp.simplify(coef-((-1)**kfrac-1)/(sp.pi**2*kfrac**2)))
same('三角波的平均值',sp.integrate(2*x,(x,0,Q(1,2)))+sp.integrate(2*(1-x),(x,Q(1,2),1))-Q(1,2))
l0=sp.Symbol('l0',integer=True,positive=True)
same('奇数频率的中点积分比较',1/(l0-1)-1/(l0+1)-2/l0**2-2/(l0**2*(l0**2-1)))
for depth in (1,2,5,8):
    pairs=[(p1,k1) for p1 in range(depth) for k1 in range(1,2**(depth-p1),2)]
    require('奇数和二次幂的分解没有重频',sorted(k1*2**p1 for p1,k1 in pairs)==list(range(1,2**depth)))
    series=sum(a**p1/2**(depth-p1) for p1 in range(depth))
    same('有限层截尾的等比级数',series-(a**depth-Q(1,2**depth))/(2*a-1))
    require('谱中点第一谐波正下界',sum(Q(1-(-1)**(k1*2**p1),k1**2) for p1,k1 in pairs)>=2)
# 不重复计算相同的理想标签最大值。仅对所用端口估计与常数做交叉核查。
u1=sp.Symbol('u1',real=True)
same('对偶总质量缩放',2*(1-(1-u1/2))-u1)
same('三分类散度常数',3*(H/12)/(H/2)-Q(1,2))
same('截断误差条件中的余量',g+2*H*z-2*(g/3+H*z)-g/3)
same('有限次数累积误差的分母',2*(g/3)**2*9/(2*g*g)-1)
# 保留项和丢弃项分别估计。尾项要使用 1-cos 的上界 2。
K=sp.symbols('K',positive=True)
same('余弦尾项的最大振幅',4/sp.pi**2*2/(2*K)-4/(sp.pi**2*K))
same('非二进点的保留项上界',4/sp.pi**2*(K/2)*(2*sp.pi/(3*K))**2/2-4/(9*K))
same('每层保留项引出的差异下界',Q(2,3)/K-4/(9*K)-2/(9*K))
same('第一层原式的超出量',Q(1,3)-2/sp.pi**2-1/sp.pi**2-(sp.pi**2-9)/(3*sp.pi**2))
require('第一层在所有允许的比率下超出旧有限界',sp.pi>3)
# π>3.14，故 a=3/4 取第八层时，旧的简写上界也严格偏小。
require('第八层超出旧简写界', (1-Q(2,3)**8)*Q(314,100)**2>9)
print('总计通过',count,'项符号、秩或有理数检查。')
print('有限阶和选定参数核查不代替一般证明。未运行任何图像仿真、取样或反演。')
