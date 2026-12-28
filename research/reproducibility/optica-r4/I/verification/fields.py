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

import stable
import re,io,zipfile
from PIL import Image
from scipy.signal import fftconvolve
from scipy.special import eval_jacobi
N=128
PITCH=4.
def cross(y,rho):
    """两圆交叠面积除以外圆面积，采用相距 2y 的几何约定。"""
    if not rho:return np.zeros_like(y)
    d=np.abs(np.asarray(y,dtype=np.float64))*2
    r=rho
    t=np.clip(d,1-r,1+r)
    a=(t*t+(1-r*r))/(2*t)
    b=(t*t-(1-r*r))/(2*r*t)
    part=(acap(a)+r*r*acap(b))/PI
    return np.where(d<=1-r,r*r,np.where(d>=1+r,0.,part))

def otf(y,rho):
    y=np.asarray(y,dtype=np.float64)
    if rho==0:return disk(y)
    if not 0<rho<1:raise ValueError('遮挡比超出定义域')
    out=(disk(y)+rho*rho*disk(y/rho)-2*cross(y,rho))/(1-rho*rho)
    return np.where(y==0,1.,out)

def psf(r,s,rho):
    """非相干硬孔径归一化强度。径向 r 在实空间。"""
    u=np.asarray(r)/(2*s)
    with np.errstate(invalid='ignore',divide='ignore'):
        f=(j1(u)-rho*j1(rho*u))/u
    f=np.where(abs(u)<1e-6,0.5*(1-rho**2)-(1-rho**4)*u*u/16,f)
    return f*f/(4*PI*s*s*(1-rho*rho))

def breaks(rho):
    if rho==0:return [0.,1.]
    return sorted({0.,rho,(1-rho)/2,(1+rho)/2,1.})

def scene_kernel(n,step,s,rho,side,order=3,shift=(0.,0.)):
    """对整个源及探测区所需的相对位移计算非周期方窗积分。"""
    d=np.arange(-n+1,n,dtype=np.float64)*step
    points,w=quad(order,-side/2,side/2)
    # 强度按无量纲半径插值，极小值处的负插值误差单独记录。
    bound=np.sqrt(2.)*(n*step+side+max(map(abs,shift)))/s+2
    u=np.arange(0.,bound,0.0125)
    spline=CubicSpline(u,psf(u,1.,rho))
    val=np.zeros((2*n-1,2*n-1))
    for p,wp in zip(points,w):
        for q,wq in zip(points,w):
            rr=np.sqrt((d-shift[0]+p)**2+(d[:,None]-shift[1]+q)**2)/s
            val+=wp*wq*spline(rr)/(s*s)
    check(val.min()>-1e-13,'方窗概率负值过大')
    return val

def project(plane,kernel):
    # 线性卷积仅取有完整相对位移核的视场。
    return fftconvolve(plane,kernel,mode='valid')

def trap_weights(s):
    return np.r_[s[1]-s[0],s[2:]-s[:-2],s[-1]-s[-2]]/2

def cave_files(z):
    groups={}
    for name in z.namelist():
        m=re.search(r'/([^/]+)_ms_(\d\d)\.png$',name)
        if m:groups.setdefault(m.group(1),{})[int(m.group(2))]=name
    check(len(groups)==32,'CAVE 场景数量')
    return groups

def cave_one(z,sc,n,groups=None):
    if groups is None:groups=cave_files(z)
    files=groups[sc]
    check(set(files)==set(range(1,32)),'CAVE 波段号完整')
    layers=[]
    formats=set()
    for i in range(1,32):
        im=Image.open(io.BytesIO(z.read(files[i])))
        formats.add(im.mode)
        layer=np.asarray(im)
        if im.mode=='RGBA':
            check((layer[:,:,3]==255).all() and (layer[:,:,0]==layer[:,:,1]).all() and (layer[:,:,1]==layer[:,:,2]).all(),'特殊灰度场景的透明度与通道一致')
            layer=layer[:,:,0]
        else:check(im.mode in ('I;16','I') and layer.ndim==2,'CAVE 灰度通道')
        check(layer.shape==(512,512) and 512%n==0,'CAVE 网格尺寸')
        layers.append(layer.reshape(n,512//n,n,512//n).mean(axis=(1,3)))
    check(len(formats)==1,'单场景位深一致')
    cube=np.asarray(layers)
    wave=np.arange(400.,701.,10.)
    cube*=trap_weights(wave)[:,None,None]
    cube/=cube.sum()
    return cube,wave,formats.pop()

def radial(j,p,R,w):
    f=4**j*factorial(j)*math.prod(range(p-j+1,p+1))/float(R)**(2*j)
    return f*(p+1)*(1-w)**(p-2*j)*eval_jacobi(j,0,p-2*j,1-2*w)

def target(s,B,kind):
    return (s**3-1)/(B**3-1) if kind=='disk' else np.log(s)/np.log(B)

def positive_source(data,ns,nw,raw_s=None,raw_w=None):
    p,R,cs,B=[data[k] for k in ['p','R','coeff','B']]
    s,ws=quad(ns,1.,B,True) if raw_s is None else raw_s
    w,ww=quad(nw,0.,1.,False) if raw_w is None else raw_w
    k=np.vstack([radial(j,p,R,w) for j in range(len(cs))])
    f=stable.evaluate(data,s)
    signed=(f.T@k)/data['scale']
    tau=data['reserve']
    # 共同均匀背景提供严格正性。面积变量 w=r²/R² 的角度已按 2π 归一。
    plus=(tau+0.5*(1-tau)*(1+signed)**2)/(B-1)
    minus=(tau+0.5*(1-tau)*(1-signed)**2)/(B-1)
    check(min(plus.min(),minus.min())>=tau/(B-1)-2e-15,'平方型构造的逐点正性')
    return s,ws,w,ww,plus,minus

def integrate_group(d,k,scale_B,n,tag=False,rho=None,nr=100):
    # 原始源谱 s 映射到 1+(s−1)λ。密度积分始终在原变量上进行。
    R=d['R']
    old=d['B']
    nominal=d.get('nominal',scale_B)
    rho=d['rho'] if rho is None else rho
    lam=(scale_B-1)/(old-1)
    p=d['p']
    J=d['J']
    norm=d['scale']
    tau=d['reserve']
    w,ww=quad(nr,0,1)
    K=np.vstack([radial(j,p,R,w) for j in range(J+1)])
    cs=stable.build(d)
    # 预先按原生节点定义分段。空段不参与计算。
    half=math.sqrt(nominal)
    labels=['plain','cubic','log']
    if tag:labels+=['step']
    double=d.get('case')=='double'
    if double:labels+=['flat']
    I0=np.empty((len(labels),len(k)))
    I1=np.empty_like(I0)
    def weights(t):
        out=[np.ones_like(t),(t**3-1)/(nominal**3-1),np.log(t)/np.log(nominal)]
        if tag:out.append((t<=half).astype(float))
        if double:
            from scipy.special import expit
            x=(t-1)/(nominal-1)
            with np.errstate(divide='ignore'):out.append(expit(-1/x+1/(1-x)))
        return np.stack(out)
    def multi_spec(lo,hi,special):
        y,wt=leg(n)
        y=np.sin(y*PI/2)
        wt=wt*PI/2*np.cos(leg(n)[0]*PI/2)
        ends=np.broadcast_to(np.array([lo,hi]+list(special))[None,:],(len(k),2+len(special)))
        cuts=np.array(breaks(rho))[1:][None,:]/np.maximum(k[:,None],1e-100)
        spans=np.sort(np.clip(np.hstack((ends,cuts)),lo,hi),axis=1)
        index,pos=np.nonzero(np.diff(spans,axis=1)>1e-14)
        left,right=spans[index,pos],spans[index,pos+1]
        spectrum=((right+left)[:,None]/2+(right-left)[:,None]/2*y).ravel()
        sw=((right-left)[:,None]/2*wt).ravel()
        ii=np.repeat(index,n)
        return spectrum,sw,ii
    disp,sw,ii=multi_spec(1,scale_B,[half] if tag else [])
    s=1+(disp-1)/lam
    sw=sw*otf(k[ii]*disp,rho)/lam
    mw=weights(disp)
    BB=j0(np.outer(k,R*np.sqrt(w)))*ww
    rad0=np.empty(len(s))
    rad1=np.empty(len(s))
    for start in range(0,len(s),2400):
        sl=slice(start,start+2400)
        f=stable.evaluate(d,s[sl],mat=cs)
        g=(f.T@K)/norm
        kernels=BB[ii[sl]]
        # 两个正源的公共部分、符号差分别累加，提高相近概率之差的有效位数。
        rad0[sl]=np.sum(kernels*(tau+0.5*(1-tau)*(1+g*g)),axis=1)/(old-1)
        rad1[sl]=np.sum(kernels*g,axis=1)*((1-tau)/(old-1))
    for j,z in enumerate(mw):
        I0[j]=np.bincount(ii,weights=sw*rad0*z,minlength=len(k))
        I1[j]=np.bincount(ii,weights=sw*rad1*z,minlength=len(k))
    if tag:
        # 两个世界再加入相同的全谱均匀背景，确保端口均有可观测质量，目标差同步乘 0.85。
        tt,ww0,ii=multi_spec(1.,nominal,[half])
        gg=ww0*otf(k[ii]*tt,rho)/(nominal-1)
        for j,z in enumerate(weights(tt)):
            I0[j]=.85*I0[j]+.15*BB.sum(1)*np.bincount(ii,weights=gg*z,minlength=len(k))
        I1*=.85
    return labels,I0,I1

def group_transform(d,B,nk=40,ns=36,nr=100,tag=False,rho=None):
    rho=d['rho'] if rho is None else rho
    ends=[1,B]
    if tag:ends.extend([d['nominal'],math.sqrt(d['nominal'])])
    pts=np.unique([z/t for t in ends for z in breaks(rho)])
    k,w=splitquad(nk,pts,True)
    label,c,a=integrate_group(d,k,B,ns,tag,rho,nr)
    return k,w*k/(2*PI),label,c,a

def pose_coeff(k,w,poses,side=4.,nang=192):
    theta=np.arange(nang)*2*PI/nang
    px=k[:,None]*np.cos(theta)
    py=k[:,None]*np.sin(theta)
    weight=side*side*common(px,side)*common(py,side)
    return np.stack([w*np.mean(weight*np.cos(px*x+py*y),axis=1) for x,y in poses])

def polar_component(d,ns=128,nr=96):
    s,ws,w,ww,p,m=positive_source(d,ns,nr)
    return s,ws*((p-m)@ww)

def kernel_on_lattice(d,tag,level):
    rho=d['rho'];B=d['B']
    marks=[1.,B]
    if tag:marks+=[d['nominal'],math.sqrt(d['nominal'])]
    change=np.unique([y/z for z in marks for y in breaks(rho)])
    nk,ns,nr,span,dr,nq=[(30,52,152,.034,.048,6),(42,80,208,.029,.032,8)][level]
    cuts=np.unique(np.r_[np.linspace(0,1,int(math.ceil(1/span))+1),change])
    k,w=splitquad(nk,cuts,True)
    labs,C,A=integrate_group(d,k,B,ns,tag,nr=nr)
    c=np.vstack([C,A])*(w*k/(2*PI))
    # 对空间视场所需的每一相对距离求解，径向 Bessel 积分分块进行。
    grid=np.arange(-N+1,N)*PITCH
    axis=np.arange(0.,math.sqrt(2)*(max(grid)+PITCH/2)+1.,dr)
    rad=np.empty((len(c),len(axis)))
    for i in range(0,len(axis),900):
        sl=slice(i,i+900)
        rad[:,sl]=c@j0(k[:,None]*axis[sl])
    interp=CubicSpline(axis,rad,axis=1)
    p,wt=quad(nq,-PITCH/2,PITCH/2)
    result=np.zeros((len(c),len(grid),len(grid)))
    for i,u in enumerate(p):
        for j,v in enumerate(p):
            rr=np.hypot(grid[:,None]+u,grid[None,:]+v)
            result+=wt[i]*wt[j]*interp(rr)
    commonpart,difference=np.split(result,2)
    check(commonpart.min()>-5.e-15 and (commonpart[0]-commonpart[1:]).min()>-5e-15,'扩域光学核的非负性')
    return labs,commonpart,2*difference,len(k)

def model(name):
    d=read(name)
    if 'case' not in d:
        d['B']=2. if name=='disk' else 3.
        d['rho']=.5
        d['scale']=d['n2']/math.sqrt(d['B']-1)
        d['reserve']=.1
    d['coeff']=np.zeros((d['J']+1,1))
    return d
def control(name):
    d=model(name)
    B=d['B']
    R=d['R']
    tag='case' in d
    step=R/4
    grid=[(step*i,step*j) for j in range(-2,3) for i in range(-2,3)]
    sites=[(0.,0.),(8.,0.),(16.,8.),(32.,0.),(41.5,7.25)]+grid
    k,w,labs,C,A=group_transform(d,B,*((64,92,220) if tag else (62,70,160)),tag)
    W=pose_coeff(k,w,sites,4.,256)
    table=table_read('test_windows' if tag else 'contact_windows')
    for j,port in enumerate(labs):
        rows=[r for r in table if r['example']==d.get('case',d['kind']) and r['port']==port]
        close(sites,[(float(r['x']),float(r['y'])) for r in rows],'中心顺序')
        close((C+A)[j]@W.T,[float(r['plus']) for r in rows],'第一组正源方窗')
        close((C-A)[j]@W.T,[float(r['minus']) for r in rows],'第二组正源方窗')
        close(2*A[j]@W.T,[float(r['diff']) for r in rows],'有符号响应')
    note('全部指定位置、所有端口的成像复算通过',name)
def scene(name,which,prefix,archive):
    d=model(name)
    tag='case' in d
    with np.load(DATA/'scenes.npz',allow_pickle=False) as ref,np.load(DATA/'backgrounds.npz',allow_pickle=False) as bg:
        T=ref[prefix+'template']
        real=bg[prefix+'real_base']
        close(T.sum(),1.,'模板的空间质量')
        if archive is not None:
            with zipfile.ZipFile(archive) as f:
                cube,wave,_=cave_one(f,which,N,cave_files(f))
            close(cube.sum(axis=0),T,'原始波段到归一化模板')
            raw=sum(project(v,scene_kernel(N,PITCH,t/400,d['rho'],PITCH,8)) for v,t in zip(cube,wave))
            close(raw,real,'实测模板传播')
        labs,mean,signed,_=kernel_on_lattice(d,tag,1)
        for j,k in enumerate(labs):
            diff=.35*project(T,signed[j])
            if prefix+k+'_gap' in ref:close(diff,ref[prefix+k+'_gap'],'按模板平移后的概率差',atol=3.e-14)
            if k=='plain':
                ordinary=.65*real+.35*project(T,mean[j])
                for sign,key in [(1,'plus'),(-1,'minus')]:
                    close(ordinary+sign*diff/2,ref[prefix+'plain_'+key],'全部普通窗读数',atol=1.e-13)
        note('空间模板和两组模拟源的合成与逐窗复算通过',which)
def contract(name,prefix):
    d=model(name)
    s,ws,wr,ww,p,q=positive_source(d,320,160)
    with np.load(DATA/'spectra.npz',allow_pickle=False) as ref:
        for key,val in [('integral_s',s),('p_s',p@ww),('q_s',q@ww)]:close(val,ref[prefix+key],'光谱边缘密度')
    s,signed=polar_component(d,220,130)
    crit=d['B']
    grid=[(i*16.,j*16.) for j in range(-2,3) for i in range(-2,3)]
    for row in table_read('near_contact'):
        if row['kind']!=d['kind'] or float(row['shift'])>=0:continue
        B=float(row['B'])
        k,w,_,C,A=group_transform(d,B,42,64,130)
        W=pose_coeff(k,w,grid,4.,192)
        m=C[0]@W.T
        a=A[0]@W.T
        f=target(1+(s-1)*(B-1)/(crit-1),B,d['kind'])
        close(f@signed,float(row['compressed_unit_contrast']),'压缩目标差')
        close(2*max(abs(a)),float(row['raw_gap_abs']),'压缩普通窗最大差',atol=3.e-15)
        # 对小概率差有理化平方根之差，避免直接相减导致的有效数字损失。
        dist=sum((2*a/(np.sqrt(u+a)+np.sqrt(u-a)))**2 for u in [m,1-m])/2
        h=-np.log1p(-dist).mean()
        close(h,-float(row['log_affinity_per_photon']),'亲和度对数',rtol=2.e-6,atol=1.e-26)
    note('光谱边缘、接触前的全部压缩例和亲和度通过',name)
def main():
    path=None
    if '--cave' in sys.argv:
        path=Path(sys.argv[sys.argv.index('--cave')+1])
        with path.open('rb') as stream:check(hashlib.file_digest(stream,'sha256').hexdigest()==read('cave')['sha256'],'CAVE 数据摘要')
        note('CAVE 原数据摘要通过')
    tagged=(DATA/'analytic.json').exists()
    cases=[('analytic','beads','A_'),('step','flowers','B_')] if tagged else [('disk','balloons','D_'),('mixed','fake_and_real_peppers','X_')]
    for name,which,prefix in cases:
        control(name)
        if not tagged:contract(name,prefix)
        scene(name,which,prefix,path)
if __name__=='__main__':main()
