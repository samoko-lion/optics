"""第二篇 R2 的独立符号核查。只用精确恒等式、Bernstein 系数与有理端点界。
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

def bern(poly, var, left, right, degree):
    local = sp.Poly(sp.cancel(poly.subs(var, left+(right-left)*x)), x)
    require('多项式次数界',local.degree() <= degree)
    return [sum(local.nth(j)*Q(comb(i,j),comb(degree,j)) for j in range(i+1))
            for i in range(degree+1)]

# 以 log(x)=2 arctanh((x-1)/(x+1)) 的正项级数做有理区间。
def logbox(num):
    require('对数参数必须为正',num > 0)
    u=sp.cancel((num-1)/(num+1))
    v=abs(u)
    k=36
    val=sum(2*v**(2*j+1)/(2*j+1) for j in range(k))
    rem=2*v**(2*k+1)/((2*k+1)*(1-v*v))
    return (val,val+rem) if u>=0 else (-val-rem,-val)

def atanbox(v):
    # Machin 恒等式中所需的 arctan 有理围栏。
    k=20
    L=sum((-1)**j*v**(2*j+1)/(2*j+1) for j in range(k))
    return L,L+v**(2*k+1)/(2*k+1)
al,ah=atanbox(Q(1,5))
bl,bh=atanbox(Q(1,239))
pil,pih=16*al-4*bh,16*ah-4*bl
require('圆周率区间',Q('3.14159')<pil<pih<Q('3.14160'))
ll,lh=logbox(Q(3,2))
Zl,Zh=1-lh,1-ll
require('透过率质量为正',0<Zl<Zh<1)

def certificate(name, low, high, small, large):
    require(name, Q(small) < low <= high < Q(large))
    print(name,'位于',small,'和',large,'之间。')

# 第一部分，给定的 Airy 核及弱伴随。
b=sp.Function('b')(s)
A=sp.diff(b,s,2)
B=-sp.diff(s*s*b,s,2)-sp.diff(s*b,s)
same('伴随展开',B+s*s*A+5*s*sp.diff(b,s)+3*b)
P1=-4*sp.sqrt(1-w*s*s)
same('活动域微分方程',(1-w*s*s)*sp.diff(P1,s)+w*s*P1)
same('反例谱响应的符号',sp.diff(s/(1+s),s,2)+2/(1+s)**3)
gamma=1/(s*s*(1+s))
rho=sp.Symbol('rho',positive=True)
same('透过率积分的原函数',sp.diff(-1/s+sp.log((1+s)/s),s)-gamma)
same('色位移与谱响应',gamma*s/(1+s)-1/(s*(1+s)**2))
phi=y*(x*x+y*y)
same('三阶测试的一阶项',sp.diff(phi,y)-(x*x+3*y*y))
same('三阶测试的拉普拉斯项',sp.diff(sp.diff(phi,x,2)+sp.diff(phi,y,2),y)-8)
W=(s-m)**2-c
same('跨谱配对的零频项',sp.diff(W,s,2)-2)
same('跨谱配对的高阶项',-s*s*sp.diff(W,s,2)+s*sp.diff(W,s)+2*m*s)
lo,hi=Q(4,7),Q(4,5)
R=Q(1,4)
C=4*R**3*gamma.subs(s,lo)*(hi-lo)**3/(3*24*(1+lo)**3)
same('评审粗上界有理常数',C-Q(343,65884500))
certificate('旧扰动系数粗界',C/pih,C/pil,'1.65714e-6','1.65715e-6')
certificate('旧单侧交叉项粗界',2*C/(pih*Zh),2*C/(pil*Zl),'5.57459e-6','5.57460e-6')
mid=(lo+hi)/2
e=(hi-lo)/4
c0=mid**2-e**2
prim=-(2*mid+c0)*sp.log(s)-c0/s+(1+2*mid+c0)*sp.log(1+s)
same('三阶测试绝对积分的分段原函数',sp.diff(prim,s)-((s-mid)**2-e**2)*gamma)
def Fbox(u):
    vl,vh=logbox(u)
    wl,wh=logbox(1+u)
    return (-(2*mid+c0)*vh-c0/u+(1+2*mid+c0)*wl,
            -(2*mid+c0)*vl-c0/u+(1+2*mid+c0)*wh)
lower=upper=0
for p,weight in [(hi,1),(lo,-1),(mid+e,-2),(mid-e,2)]:
    fl,fh=Fbox(p)
    lower+=min(weight*fl,weight*fh)
    upper+=max(weight*fl,weight*fh)
fac=4*R**5/(5*16*mid*lo*(1+lo)**3)
certificate('旧扰动系数加强上界',fac*lower/pih,fac*upper/pil,'1.01780e-8','1.01781e-8')
certificate('旧单侧交叉项加强上界',2*fac*lower/(pih*Zh),2*fac*upper/(pil*Zl),'3.42386e-8','3.42387e-8')


# 两个对称分支在零频处的三阶校正。以标量代表固定方向上的矩。
z1,z2=sp.symbols('z1 z2')
phi0=1-sp.I*t*z1-t**2*z2/2
V0=s-t**2*s**3/6
same('一阶位移矩',sp.I*sp.diff(phi0*V0,t).subs(t,0)-s*z1)
same('原始二阶位移矩',-sp.diff(phi0*V0,t,2).subs(t,0)-s**3/3-s*z2)
same('线性色散权重',sp.cancel((1+s)*s/(1+s))-s)
aa,bb,dd,ee=sp.symbols('aa bb dd ee')
same('反平方律的负幂约束',sp.expand(((aa+bb*s)/s**2-dd-ee*s)*s*s)-(aa+bb*s-dd*s*s-ee*s**3))
# 完整补充证明中的递推与小间隙消去。
def adj(v):
    return (1-w*s*s)*sp.diff(v,s,2)-5*w*s*sp.diff(v,s)-3*w*v
same('展开后伴随算子',adj(b)-A-w*B)
same('幂函数的高频项',sp.simplify((adj(s**m)-sp.diff(s**m,s,2))/w+(m+1)*(m+3)*s**m))
same('相邻阶递推',sp.simplify(sp.diff((m+3)/(m+2)*s**(m+2),s,2)-(m+1)*(m+3)*s**m))
s0=sp.Symbol('s0',positive=True)
G=1-w*s0**2
# 随机数不参与检查。对两个具体阶数作独立展开。
for power in (3,5):
    seq=[G**power,sp.S.Zero]
    for j0 in range(power):
        nex=sp.cancel(w*(s0*(2*j0+5)*seq[-1]+(j0+1)*(j0+3)*seq[-2])/G)
        seq.append(nex)
        require('没有截止处分母',sp.denom(sp.cancel(nex/G**(power-j0-1)))==1)
    poly=sum(seq[j1]*(s-s0)**j1/sp.factorial(j1) for j1 in range(len(seq)))
    vals=sp.Poly(sp.expand(adj(poly).subs(s,s0+x)),x)
    require('消去规定的低阶幂',all(vals.nth(i)==0 for i in range(power)))
    same('保留零频',poly.subs(w,0)-1)
# 全谱带证书使用两个有理接缝和三个三次函数。
R=Q(11,12)
cuts=[sp.S.One,Q(6,5),Q(12,7),sp.Integer(2)]
pieces=[t*(t-1)**2/4,-t*(53*t*t-156*t+108)/288,5*t*(t-2)**2/32]
Us=[(t+1)*(6*t*t-6*t+1)/2,-(t+1)*(53*t*t-78*t+18)/24,5*(t+1)*(3*t*t-6*t+2)/8]
Vs=[-(t+1)/(2*t),13*(t+1)/(24*t),-5*(t+1)/(8*t)]
prims=[t**2/8-5*t/4+(6*t+5)/(2*(t+1)**2)+13*sp.log(1+t)/4,
       -53*t**2/576+35*t/32-(1792*t+1475)/(576*(1+t)**2)-149*sp.log(1+t)/48,
       5*t**2/64-35*t/32+(240*t+195)/(64*(1+t)**2)+55*sp.log(1+t)/16]
integral=0
ends=[]
for i in range(3):
    C=pieces[i]
    l0,u0=cuts[i:i+2]
    Bs=C.subs(t,1/s)
    same('一阶空间项',sp.diff(Bs,s,2)/gamma-Us[i].subs(t,1/s))
    same('三阶空间项',(-sp.diff(s*s*Bs,s,2)-sp.diff(s*Bs,s))/gamma-Vs[i].subs(t,1/s))
    for j0 in (0,1):
        before=pieces[i-1] if i else sp.S.Zero
        same('接缝取值或斜率相等',sp.diff(C-before,t,j0).subs(t,l0))
        if i==2:same('右端迹为零',sp.diff(C,t,j0).subs(t,2))
    sign=(-1)**i
    require('一阶空间项在各段上的符号',min(bern(sign*Us[i],t,l0,u0,3))>0)
    require('一阶空间项的绝对值凸性',min(bern(sign*sp.diff(Us[i],t,2),t,l0,u0,1))>0)
    require('三阶空间项符号与凸性',min(bern(-sign*t*Vs[i],t,l0,u0,1))>0 and
            -sign*sp.cancel(t**3*sp.diff(Vs[i],t,2))>0)
    require('谱函数非负',min(bern(C,t,l0,u0,3))>=0)
    for endpoint in [l0,u0]:
        ends.append((abs(Us[i].subs(t,endpoint)),abs(Vs[i].subs(t,endpoint))))
    same('分段谱响应原函数',sp.diff(prims[i],t)-t*C/(1+t)**3)
    integral+=prims[i].subs(t,u0)-prims[i].subs(t,l0)
coeffs=[-156,305,-314,165]
same('三段谱响应的确切合并值',integral-sum(a*sp.log(1+c0)/48 for a,c0 in zip(coeffs,cuts)))
il=ih=0
for a0,c0 in zip(coeffs,cuts):
    vl,vh=logbox(1+c0)
    il+=min(a0*vl,a0*vh)/48
    ih+=max(a0*vl,a0*vh)/48
certificate('三段谱响应',il,ih,'0.0016981191478','0.0016981191479')
require('谱函数逐段单侧界',ends==[(1,1),(Q(671,250),Q(11,12)),(Q(33,500),Q(143,144)),
              (Q(6213,1372),Q(247,288)),(Q(1235,1372),Q(95,96)),(Q(15,4),Q(15,16))])
D=sp.Symbol('D',positive=True)
inner=r-(2*D-1)*R
outer=R-r
same('分片接缝连续',inner.subs(r,D*R)-outer.subs(r,D*R))
def rad(j):
    return sp.integrate(inner*r**j,(r,0,D*R))+sp.integrate(outer*r**j,(r,D*R,R))
same('拉普拉斯总质量可消去',rad(1)-R**3*(1-2*D**3)/6)
same('单位空间核的归一化',rad(3)-R**5*(1-2*D**5)/20)
same('内片的原函数',sp.diff(r*(r*r/3-(2*D-1)*R*r/2),r)-r*inner)
same('内片导数极值',(r*r/3-(2*D-1)*R*r/2).subs(r,3*(2*D-1)*R/4)+3*(2*D-1)**2*R**2/16)
dlo,dhi=Q('0.7937'),Q('0.7938')
require('分片转折点有理围栏',dlo**3<Q(1,2)<dhi**3)

def ub(a0,b0):
    return 40/(R**5*(1-dhi**2))*(b0+a0*Q(3,16)*(2*dhi-1)**2*R**2)
def vb(a0,b0):
    return a0*64/(9*pil*R0)+b0*128/(pil*R0**3)
R0=Q(183,200)
require('平移圆盘不越界',R+max(abs(Q(5,12)-i) for i in (Q(1,3),Q(1,2)))<=1)
for i,(u0,v0) in enumerate(ends):
    require('均匀背景下的逐点非负性余量',ub(u0,v0)<191)
    require('随谱背景下的逐点非负性余量',vb(u0,v0)<Q(119,2))
    print('分段端点序号',i+1,'密度界小于',sp.ceiling(100*ub(u0,v0))/100,'总变差界小于',sp.ceiling(100*vb(u0,v0))/100)
wlo,whi=4*il/(192*Zh),4*ih/(192*Zl)
certificate('均匀背景两源交叉项差',wlo,whi,'5.9504467658e-5','5.9504467659e-5')
certificate('均匀背景两源椭率分量差',4*wlo,4*whi,'2.380178706e-4','2.380178707e-4')
# 在倒数坐标中，两个分割点之间的权重与一阶矩恰好各占一半。
us=sp.sqrt(Q(3,2))
same('中段的长度',us+Q(1,2)-us-Q(1,2))
same('对数配对半质量条件',(1+us+Q(1,2))/(1+us)-us)
same('交叉项误差原函数',sp.diff(sp.log(1+t)+1/(1+t),t)-t/(1+t)**2)
same('全局上界代数化简',Q(1,6)-1/((1+us)*(1+us+Q(1,2)))-(Q(49,6)-10*sp.sqrt(6)/3))
rtlo,rthi=Q('2.4494897427831780'),Q('2.4494897427831781')
require('根号六有理围栏',rtlo**2<6<rthi**2)
ulo=2*(Q(49,6)-10*rthi/3)/Zh
uhi=2*(Q(49,6)-10*rtlo/3)/Zl
certificate('所有同场对的交叉项上界',ulo,uhi,'0.00572164026','0.00572164028')
require('均匀背景下的可行差小于一般上界',whi<ulo)

# 对随谱改变的共同背景，只需逐色变差质量界。径向分段核先作精确积分。
W0=32/(3*sp.pi*R0**4)
def W_integral(j):
    return W0*(-3*sp.integrate(r**j,(r,0,R0/2))+sp.integrate(r**j,(r,R0/2,R0)))
same('径向跳跃核的零总质量',W_integral(1))
same('径向小团积分为一',sp.pi/2*W_integral(3)-1)
chi_inner=-3*W0*r/2
chi_outer=W0*(r*r-R0**2)/(2*r)
same('内外径向导数相接',(chi_inner-chi_outer).subs(r,R0/2))
same('外边界导数为零',chi_outer.subs(r,R0))
same('内圈拉普拉斯',sp.diff(r*chi_inner,r)/r+3*W0)
same('外圈拉普拉斯',sp.diff(r*chi_outer,r)/r-W0)
same('偶极导数的绝对积分',-4*(sp.integrate(r*chi_inner,(r,0,R0/2))+sp.integrate(r*chi_outer,(r,R0/2,R0)))-64/(9*sp.pi*R0))
same('两条圆周的跳跃总量',4*(4*W0*R0/2+W0*R0)-128/(sp.pi*R0**3))

require('卷积后仍在单位支撑内',R0+Q(1,1000)+Q(1,12)<1)
biglo,bighi=4*il/(60*Zh),4*ih/(60*Zl)
certificate('随谱背景的交叉项差',biglo,bighi,'0.00019041429650','0.00019041429651')
require('上界与新下界之间的比例',whi<biglo<bighi<ulo and Q('30.0')<ulo/bighi and uhi/biglo<Q('30.1'))
print('总计通过',count,'项符号或有理区间检查。')
print('未计算任何光学图像、光谱数据拟合、光子样本或高精度振荡积分。')
