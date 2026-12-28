"""从随包参数或输入重新计算论文中的核心读数。原表只读，所有差值在内存核对。"""
from pathlib import Path
import sys,os,math,json,csv,hashlib
from functools import lru_cache
from math import sqrt,factorial
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','NUMEXPR_NUM_THREADS'):os.environ[key]='1'
import numpy as np
from scipy.special import j0,j1,roots_legendre
from scipy.interpolate import CubicSpline
ROOT=Path(__file__).resolve().parent.parent
DATA=ROOT/'evidence'
INPUT=ROOT/'inputs'
PI=np.pi
SEED=20261228
def check(ok,label):
    if not ok:raise ArithmeticError(label)
def read(name):return json.loads((DATA/(name+'.json')).read_text('utf8'))
def table_read(name):
    with (DATA/(name+'.csv')).open(encoding='utf-8-sig',newline='') as src:return list(csv.DictReader(src))
def note(*args):print(*args,flush=True)
def close(got,expected,label,rtol=1.e-9,atol=1.e-12):
    arr=np.asarray(got)
    ref=np.asarray(expected)
    check(arr.shape==ref.shape and np.isfinite(arr).all() and np.isfinite(ref).all() and np.allclose(arr,ref,rtol=rtol,atol=atol),label)

@lru_cache(None)
def leg(n):return roots_legendre(n)

def quad(n,a,b,soft=False):
    t,w=leg(n)
    if soft:
        u=np.sin(t*PI/2)
        return (b+a)/2+u*((b-a)/2),w*((b-a)*PI/4)*np.cos(t*PI/2)
    return (b+a)/2+t*((b-a)/2),w*((b-a)/2)

def splitquad(n,points,soft=False):
    yy=np.unique(np.asarray(points,dtype=np.float64))
    pairs=[quad(n,a,b,soft) for a,b in zip(yy,yy[1:]) if b>a]
    return tuple(np.concatenate(v) for v in zip(*pairs))

def common(k,s):
    return np.sinc(k*s/(2*PI))

def acap(u):
    """单位圆弓形面积。小角度处改用级数。"""
    a=np.arccos(np.clip(u,-1.,1.))
    return np.where(a<0.002,a**3*(2/3+a*a*(-2/15+a*a*(4/315-2*a*a/2835))),a-0.5*np.sin(2*a))

def disk(y):
    return (2/PI)*acap(np.minimum(1.,np.abs(y)))

from scipy.optimize import linprog
from scipy.stats import qmc
from itertools import product
REGIMES={'A':(.5,3.5),'B':(2/3,3.)}

def psf(r,s,rho):
    """非相干硬孔径归一化强度。径向 r 在实空间。"""
    u=np.asarray(r)/(2*s)
    with np.errstate(invalid='ignore',divide='ignore'):
        f=(j1(u)-rho*j1(rho*u))/u
    f=np.where(abs(u)<1e-6,0.5*(1-rho**2)-(1-rho**4)*u*u/16,f)
    return f*f/(4*PI*s*s*(1-rho*rho))

def tent(x):
    return 2*np.abs(x-np.round(x))

def takagi(x,n,a=.75):
    h=np.zeros_like(x,dtype=np.float64)
    for i in range(n):
        h+=(1-a)*a**i*tent(x*(2.**i))
    return h

def triglabel(x,n,a=.75):
    out=np.zeros_like(x,dtype=np.float64)
    for j in range(n):
        for k in range(1,1<<(n-j),2):
            out+=a**j*(1-np.cos(2*PI*k*2**j*x))/(k*k)
    return 4*(1-a)/PI**2*out

def square_orbits(side,limit=12,cosine=False):
    if side==1:axis=np.array([0.])
    elif cosine:axis=limit*np.cos(np.arange((side+1)//2)*PI/(side-1))[::-1]
    else:axis=np.linspace(0,limit,side//2+1)
    axis[0]=0.
    sets=[]
    for i in axis:
        for j in axis:
            if j>i:continue
            sets.append(np.asarray(sorted({(a*z,b*t) for a,b in product([-1,1],repeat=2) for z,t in [(i,j),(j,i)]})))
    check(sum(len(u) for u in sets)==side**2,'方窗对称轨道划分')
    return sets

def tri(n,extent=2.):
    x=np.linspace(0,extent,n)
    return np.array([(a,b) for a in x for b in x if a>=b])

def one_label(s,B,rho,name):
    x=(s-1)/(B-1)
    C=(s**3-1)/(B**3-1)
    L=np.log(s)/np.log(B)
    if name=='plain':return np.ones((len(s),1))
    if name=='cubic':h=C
    elif name=='log':h=L
    elif name=='dual':return np.stack([C/2,L/2,1-(C+L)/2],axis=-1)
    elif name=='step2':h=(s<=math.sqrt(B)).astype(float)
    elif name=='step3':
        width=-math.log(rho)/1.5
        check(width<math.log((1+rho)/(1-rho)),'本次数值设置的三色宽度')
        pos=np.floor(np.log(s)/width).astype(int)%3
        return np.eye(3)[pos]
    elif name.startswith('tent'):h=takagi(x,int(name[4:]))
    elif name.startswith('trig'):h=triglabel(x,int(name[4:]))
    else:raise KeyError(name)
    return np.column_stack((h,1-h))

def blades(B,rho):
    y=-np.log(rho)/1.5
    return [math.sqrt(B)]+list(np.exp(np.arange(y,np.log(B),y)))

def design_domains(rho,B,kind):
    grid=[1.,B,(1+B)/2,1+(B-1)/3,1+2*(B-1)/3]
    if kind=='train':
        points=tri(4)
        raw=(1-np.cos(PI*np.arange(121)/120))/2
        s=1+(B-1)*raw
        for t in blades(B,rho):grid.extend([t-1e-10,t,t+1e-10])
    elif kind=='val':
        # 与训练位置不同的连续偏移样本，并保留边界压力点。
        points=qmc.Halton(2,scramble=True,seed=SEED+913).random(15)*2
        points=np.vstack([np.sort(points,axis=1)[:,::-1],np.array([[0.,0.],[2.,2.],[2.,0.],[2.,.85],[1.99,1.86],[1.09,.21]])])
        s=1+(B-1)*np.random.default_rng(SEED+246).random(384)
        grid+=[1+(B-1)*v for v in [1/7,1/5,3/8,2/5,.51,.68,.997,1/131071,1-1/131071]]
        for t in blades(B,rho):grid.extend([t-1e-7,t+1e-7])
    elif kind=='dense':
        points=tri(6)
        s=1+(B-1)*(np.arange(365)+0.367)/365
        for t in blades(B,rho):grid.extend([t-1e-11,t+1e-11])
    elif kind=='small':
        points=tri(3)
        s=1+(B-1)*(np.arange(59)+.21)/59
        for t in blades(B,rho):grid.extend([t-1e-10,t+1e-10])
    elif kind=='real':
        x=(np.arange(32)+.5)/16
        points=np.array([(a,b) for a in x for b in x if a>=b])
        return np.arange(400.,701.,10.)/400,points
    else:raise ValueError(kind)
    return np.unique(np.r_[s,grid]),points

def qtable(s,ys,orbits,rho,side=4.,order=7,nominal_shift=(0.,0.)):
    # 利用径向强度和方窗对称性去掉重复的相对位置。保留每个轨道内真实平均概率。
    xy=np.concatenate(orbits,axis=0)
    dx=xy[None,:,:]-ys[:,None,:]-np.asarray(nominal_shift)
    dxy=np.round(np.sort(abs(dx.reshape(-1,2)),axis=1),12)
    unique,inv=np.unique(dxy,axis=0,return_inverse=True)
    u,w=quad(order,-side/2,side/2)
    r=np.hypot(unique[:,0,None,None]+u[None,:,None],unique[:,1,None,None]+u[None,None,:]).reshape(len(unique),-1)
    W=(w[:,None]*w).ravel()
    start=np.cumsum([0]+[len(i) for i in orbits[:-1]])
    npts=np.array([len(i) for i in orbits])
    L=min(len(s),max(1,500000//r.size))
    P=np.empty((len(s),len(ys),len(orbits)),dtype=float)
    for i in range(0,len(s),L):
        z=s[i:i+L]
        val=psf(r[None,:,:],z[:,None,None],rho)@W
        full=val[:,inv].reshape(len(z),len(ys),len(xy))
        P[i:i+L]=np.add.reduceat(full,start,axis=2)/npts
    check(P.min()>0 and P.max()<1,'开方窗概率范围')
    return P

def mat(P,h):
    # 按端口序和位置轨道序展平。普通场仅需命中响应，剩余的常数由截距吸收。
    cats=[P*u[:,None,None] for u in h.T]
    if h.shape[1]>1:cats.append(1.-P)
    A=np.concatenate(cats,axis=2)
    return A.reshape(-1,A.shape[-1])

def functional(s,B,kind,ny):
    scalar=(s**3-1)/(B**3-1) if kind=='cubic' else np.log(s)/np.log(B)
    return np.repeat(scalar,ny)

class Frame:
    def __init__(self,Q0,tolerance=5e-9):
        self.K=Q0
        self.n,self.d=Q0.shape
        self.tolerance=tolerance
        # 大量接近 1 的漏失列先减 1，优化完成后修正截距。
        self.shift=(Q0.mean(axis=0)>.5).astype(float)
        M=Q0-self.shift
        self.sc=np.maximum(.001,np.max(abs(M),axis=0))
        M=M/self.sc
        G=np.column_stack((np.ones(self.n),M,-M))
        self.A=np.column_stack((-np.ones(self.n*2),np.vstack((G,-G))))
    def solve(self,f,t):
        weights=np.r_[1.,0.,t/self.sc,t/self.sc]
        for tol,method in [(self.tolerance,'highs-ds'),(1.e-8,'highs-ipm'),(1.e-7,'highs')]:
            r=linprog(weights,A_ub=self.A,b_ub=np.r_[f,-f],bounds=[(0,None),(None,None)]+[(0,None)]*(2*self.d),
              method=method,options={'dual_feasibility_tolerance':tol,'primal_feasibility_tolerance':tol})
            if r.success:break
        if not r.success:raise ArithmeticError('光子风险线性规划未求出可用解')
        raw=r.x
        w=(raw[2:2+self.d]-raw[2+self.d:])/self.sc
        c=raw[1]-self.shift@w
        A=abs(w).sum()
        E=np.max(abs(self.K@w+c-f))
        # 从乘子提取可行对偶。修补质量和绝对值约束，复核目标值。
        u=r.ineqlin.marginals
        nu=u[:self.n]-u[self.n:]
        nu[np.argmax(abs(nu))]-=nu.sum()
        ratio=max(1.,abs(nu).sum(),np.max(abs(nu@self.K))/t)
        nu/=ratio
        dual=abs(nu@f)
        top=E+A*t
        check(top+2e-8>=dual and abs(nu.sum())<1.e-12,'对偶小于原问题')
        diagnostic=dict(training_E=E,L1=A,training_D=top,dual=dual,primal_gap=top-dual,tolerance=tol,
             rank_support=np.count_nonzero(abs(w)>1e-7),method=method)
        return w,c,diagnostic

def risk_vectors(w,c,M,f,n):
    A=abs(w).sum()
    pred=c+M@w
    bias=pred-f
    probs=np.full(len(f),.5)
    if A>1e-14:probs=.5+(pred-c-.5*w.sum())/A
    check(probs.min()>-1e-8 and probs.max()<1+1e-8,'单次随机化估计量范围')
    probs=np.clip(probs,0,1)
    rmse=np.sqrt(bias**2+A*A*probs*(1-probs)/n)
    return A,probs,bias,rmse

def groups(rho,B):
    # 在检查粗格计算的偏差后，额外设置独立的约束库与第二批留出数据。
    seams=blades(B,rho)
    bank=[1.,B]
    for v in seams:bank.extend([v-1e-10,v+1e-10])
    for j in range(1,11):
        a=(np.arange(2**j)+1/3)/2**j
        b=(np.arange(2**j)+2/3)/2**j
        bank.extend(1+(B-1)*np.r_[a,b])
    # 低阶尖点、趋近端点的位置和整段上另一个规则格。
    bank.extend(1+(B-1)*np.arange(1025)/1024)
    bank.extend(1+(B-1)*(np.arange(1600)+.23457)/1600)
    bank=np.unique(bank)
    val=1+(B-1)*np.random.default_rng(SEED+998).uniform(size=1371)
    val=np.r_[val,[1.,B,1+(B-1)/3,1+2*(B-1)/3],np.array(seams)-3e-9,np.array(seams)+3e-9]
    ynew=qmc.Halton(2,scramble=True,seed=SEED+1524).random(13)*2
    ynew=np.vstack([np.sort(ynew,axis=1)[:,::-1],np.array([[0.,0.],[2.,2.],[2.,0.],[2.,1.11],[1.781,.9]])])
    return bank,tri(5),val,ynew

def constraint_fit(F0,f0,Ga,fa,timecost,maxiter=9):
    active=np.zeros(len(fa),dtype=bool)
    diagnostics=[]
    for j in range(maxiter):
        A=np.vstack([F0,Ga[active]])
        f=np.r_[f0,fa[active]]
        w,c,rec=Frame(A).solve(f,timecost)
        error=abs(Ga@w+c-fa)
        gap=max(0.,error.max()-rec['training_E'])
        diagnostics.append((rec['training_D'],gap))
        if gap<5e-6:break
        bad=np.flatnonzero((error>rec['training_E']+0.2*gap)&(~active))
        if not len(bad):break
        # 最多增加 32 个约束。先取每个空间轨道各自的最不利光谱，再在剩余点补充。
        pick=np.arange(15)+15*error.reshape(-1,15).argmax(0)
        idx=np.r_[pick[error[pick]>rec['training_E']],bad[np.argsort(error[bad])[-17:]]]
        active[idx]=True
    rec['iterations']=len(diagnostics)
    rec['extra_active']=len(f)-len(f0)
    rec['bank_excess']=diagnostics[-1][1]
    rec['bank_D']=rec['training_D']+rec['bank_excess']
    return w,c,rec

def compare(case):
    rho,B=REGIMES[case]
    s,y=design_domains(rho,B,'train')
    sb,yb,sv,yv=groups(rho,B)
    orbit=square_orbits(9)
    P=qtable(s,y,orbit,rho,order=7)
    bank=qtable(sb,yb,orbit,rho,order=7)
    val=qtable(sv,yv,orbit,rho,order=10)
    orig=table_read('refined_'+case)
    count=0
    for name in ['plain','step2','cubic','log']:
        K=mat(P,one_label(s,B,rho,name))
        G=mat(bank,one_label(sb,B,rho,name))
        M=mat(val,one_label(sv,B,rho,name))
        for label in ('cubic','log'):
            f=functional(s,B,label,len(y))
            fb=functional(sb,B,label,len(yb))
            fv=functional(sv,B,label,len(yv))
            for n in [10**4,10**6,10**8,10**9]:
                row=next(r for r in orig if (r['target'],r['style'],int(r['n']))==(label,name,n))
                w,c,info=constraint_fit(K,f,G,fb,.5/math.sqrt(n))
                score=risk_vectors(w,c,M,fv,n)[-1].max()
                # 在不同求解器上可能出现多个近似最优解。分别核对目标函数和读出误差。
                close(info['training_D'],float(row['training_D']),'加密训练的目标差值',atol=2.e-7)
                close(score,float(row['holdout_risk_max']),'固定样本集的重算误差',atol=2.e-6)
                count+=1
    note('已从零重新拟合并核对有限估计量',case,'比较数',count)
def calibration():
    rho,B=REGIMES['A']
    s,xy=design_domains(rho,B,'train')
    sv,yv=design_domains(rho,B,'val')
    orbit=square_orbits(9)
    train={delta:qtable(s,xy,orbit,rho+delta,order=7) for delta in [-.005,0,.005]}
    M={delta:qtable(sv,yv,orbit,rho+delta,order=9) for delta in [-.005,-.0025,0,.0025,.005]}
    def noisy(h,eps):return (1-eps)*h+eps*np.roll(h,1,axis=1)
    h=one_label(s,B,rho,'cubic')
    z=one_label(sv,B,rho,'cubic')
    K=np.vstack([mat(p,noisy(h,u)) for p in train.values() for u in (0,.01)])
    y=functional(s,B,'cubic',len(xy))
    yv0=functional(sv,B,'cubic',len(yv))
    n=10**9
    orig=[r for r in table_read('calibration_A') if r['design']==r['target']=='cubic' and int(r['count'])==n]
    for name,k,b in [('nominal',mat(train[0],h),y),('robust',K,np.tile(y,6))]:
        w,c,_=Frame(k).solve(b,.5/math.sqrt(n))
        for dx,p in M.items():
            for e in [0,.005,.01]:
                r=risk_vectors(w,c,mat(p,noisy(z,e)),yv0,n)[-1]
                row=next(r for r in orig if (r['fit'],float(r['delta_rho']),float(r['misroute']))==(name,dx,e))
                close(r.max(),float(row['maximum_RMSE']),'标定情况下的最大误差',atol=1.e-6)
    note('补充材料标定图中的两个估计器和 15 种状态均已重算')
if __name__=='__main__':
    for a in REGIMES:compare(a)
    calibration()
