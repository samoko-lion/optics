"""第一篇修订稿的精确代数检查。只做形式恒等变换，不生成图像、不抽样。"""
from sympy import Matrix, symbols, expand, diff, cancel, log, Function, Rational, sqrt, Poly

checks = 0
def verify(name, expr):
    global checks
    val = cancel(expr)
    if val != 0:
        raise ArithmeticError('未通过：' + name + '，余项为 ' + str(val))
    checks += 1

def reject(name, expr):
    global checks
    if cancel(expr) == 0:
        raise ArithmeticError('负对照失效：' + name)
    checks += 1

s,rho,U,a,b,z,q,v,alpha,beta,theta = symbols(
    's rho U a b z q v alpha beta theta', positive=True)
n,p,X = symbols('n p X')
delta = rho**(-2)-1

# 独立从平方根的一阶展开计算三行的合流行列式，内行减外行再除以 q。
cols = range(4)
rows = [[1]*4,[-delta*(3**j-1)/2 for j in cols],[1,0,0,0]]
char = expand(Matrix(rows+[[X**j for j in cols]]).det())
verify('首项行列式的三个根',char-char.coeff(X,3)*X*(X-1)*(X-3))
verify('首项行列式的最高系数',char.coeff(X,3)+3*delta)
reject('合流满秩', char.coeff(X,3))
verify('能量权重响应',(X**2*(X-1)*(X-3)).subs(X,-1)-8)
verify('二阶权重响应',(X**2*(X-1)*(X-3)).subs(X,2)+4)
for radius in [1,rho]:
    h0 = sqrt(1-q/radius**2)
    for j in cols:
        val = h0 / sqrt(1-q/radius**2)
        verify('圆盘归一化导数的常数项',val.subs(q,0)-1)
        verify('圆盘归一化导数的一次项',diff(val,q).subs(q,0)+Rational(3**j-1,2)/radius**2)
        h0 = h0+2*q*diff(h0,q)
print('合流行列式及强制零频谱根通过。')

# 在零频附近用一次幂级数复算端点通量，无需在光学边界除以平方根。
go = 1-z*s**2/2
gi = 1-z*s**2/(2*rho**2)
gc = (1-z*s**2*(1/alpha+1/beta)/2)/s
def wr(f,g,h):
    return Matrix([[diff(t,s,k) for t in (f,g,h)] for k in range(3)]).det()
def initial(g,h):
    return cancel(wr(g,gc,h).diff(z).subs(z,0)/(g*gc*h).subs(z,0))
au = initial(gi,go).subs(s,U)
ba = initial(go,gi).subs(s,a)
verify('上端系数',au+3*delta/U)
verify('下端系数',ba-3*delta/a)
verify('匹配两端的截断根式',go.subs(s,U)-gi.subs(s,rho*U))
verify('匹配两端的根式平方，保留任意频率',(1-z*U**2)-(1-z*(rho*U)**2/rho**2))
def flux(f):
    m = cancel(wr(1,1/s,diff(f,s))*s)
    return cancel(au*m.subs(s,a)/rho-ba*m.subs(s,U))
for name,f in [('质量',1),('一次矩',s),('对数矩',log(s))]:
    verify('端点不改变'+name,flux(f))
verify('三次响应的系数与方向',flux(s**3)-54*delta*(1+1/rho)/(a*U))
reject('端点内圆若少乘倒半径则不能匹配', rho-1)
# 用一般四阶算子验证格林恒等式与端点三角映射，导数视为独立变量。
y,h=Function('y')(s),Function('h')(s)
c=[Function('c'+str(j))(s) for j in range(5)]
G=expand(sum((-1)**k*diff(c[j]*h,s,k)*diff(y,s,j-1-k)
             for j in range(1,5) for k in range(j)))
verify('格林边界型符号',diff(G,s)-sum(c[j]*h*diff(y,s,j)-(-1)**j*y*diff(c[j]*h,s,j) for j in range(5)))
J=Matrix([[G.coeff(diff(y,s,3-i)).expand().coeff(diff(h,s,j)) for j in range(4)] for i in range(4)])
verify('端点解算行列式',J.det()-c[4]**4)
for j in range(4):
    verify('附加端点约束的最高系数',diff(sum((-1)**i*diff(c[i]*h,s,i) for i in range(5)),s,j).expand().coeff(diff(h,s,4+j))-c[4])
print('附录 A 端点通量、格林边界型和负对照通过。')

# 直接用符号偏移检验两清孔项。两行的公因子不同。
t=p+2*n
A=[theta*(t+1)*(t+3),-(1+theta)*(t+4)*(t+3),(t+4)*(t+6)]
rat=[1,(t+1)/(t+4),(t+1)*(t+3)/((t+4)*(t+6))]
for k in (1,theta):
    verify('清孔移位行',sum(A[j]*rat[j]*k**j for j in range(3)))
reject('删去内圆的幂偏移将破坏清孔配对',sum(A[j]*rat[j]*theta**(2*j) for j in range(3)))
Q=(v-alpha)*(beta-v)
D=lambda f: v*diff(f,v)
P2=4*(v-1)*(v-theta)
P1=8*theta-14*(1+theta)*v+20*v**2
P0=3*theta-12*(1+theta)*v+24*v**2
verify('任意单项式的完整频率移位',sum(A[j]*v**j for j in range(3))-(P2*(n+p/2)**2+P1*(n+p/2)+P0))
F=v*P2
E=P2+P1
N=expand((v*(diff(F,v,2)-diff(E,v))+P0)*Q**2+
         v*(diff(F,v)-E/2)*Q*diff(Q,v)+v*F*Q*diff(Q,v,2)/2-v*F*diff(Q,v)**2/4)
# 约去平方根的对数导数，独立形成二阶伴随量。
def droot(f):
    return diff(f,v)+f*diff(Q,v)/(2*Q)
verify('伴随分子', v*Q**2*(droot(droot(F))-droot(E)+P0/v)-N)
verify('混合上边界不消失',N.subs(v,beta)+beta**2*(beta-1)*(beta-theta)*(alpha-beta)**2)
verify('正定配对权重指数',v*Q**7*N*(N/(v*Q**2))-Q**5*N**2)
for j in range(3):
    r = v**j*Q**7
    left=P2*(D(D(r))+p*D(r)+p**2*r/4)+P1*(D(r)+p*r/2)+P0*r
    # 先对七次幂输入展开，再逐列使用原三项式，核对求和与移位的次序。
    direct=sum(coeff*v**i*sum(A[k].subs(n,i)*v**k for k in range(3)) for (i,),coeff in Poly(r,v).terms())
    verify('整列对齐校验',direct-left)
S0,S1,dS1=symbols('S0 S1 dS1')
for m in (7,8):
    # 偶数阶时表明符号可变，但响应始终非零。
    F0=p*theta*(p+1)*(p+3)*(-alpha*beta)**m*(S1+p*dS1)
    for root in (0,-1,-3):
        verify('零频矩匹配',F0.subs(p,root))
    verify('对数响应',-diff(F0,p).subs(p,0)+3*theta*(-alpha*beta)**m*S1)
reject('混合项同号相加无法消去',S0*S1+S1*S0)
print('附录 B 两圆盘行、移位算子、正定配对及奇偶次对照通过。')

# 有限观测与风险部分的代数归一化。测度对偶及极限另见文字证明。
A0,d0,m0=symbols('A0 d0 m0', positive=True)
verify('两概率总质量',d0*m0/2+(1-d0*m0/2)-1)
verify('切比雪夫变量换元常数',(1+A0)**2/4*(1+((1-A0)/(1+A0))**2)-(1+A0**2)/2)
verify('切比雪夫变量换元一次项',2*(1+A0)**2/4*(1-A0)/(1+A0)-(1-A0**2)/2)
verify('替换带外节点的端点像', (2*(A0-d0*(1-A0))-1-A0)/(1-A0)+1+2*d0)
mu,sign,offset,M=symbols('mu sign offset M')
verify('随机采样中心化后的无偏修正',offset+M*sign/2+M*sign*(mu-Rational(1,2))-(offset+M*sign*mu))
verify('中心化后的二阶矩',mu*(1-Rational(1,2))**2+(1-mu)*Rational(1,2)**2-Rational(1,4))
reject('漏掉已知补偿项造成的偏差',M*sign*(mu-Rational(1,2))-M*sign*mu)
print('精确代数核查完成，共通过', checks, '项。未运行任何成像、光谱采样或光子仿真。')
