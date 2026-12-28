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

from scipy.ndimage import gaussian_filter
from scipy.interpolate import RegularGridInterpolator
T_EDGES=[1.,6/5,12/7,2.]
X0=5/12
R=11/12
TH=2**(-1/3)
M=40/(PI*R**5*(1-TH**2))
Z=1-math.log(1.5)
def arrays(name,**kwargs):
    with np.load(DATA/'source.npz',allow_pickle=False) as ref:
        for k,v in kwargs.items():
            if k in ref:close(v,ref[k],'源数组 '+k)

def field_grid(n,span):
    return (np.arange(n)-(n-1)/2)*(span/n)

def moments(w,x,y):
    w=np.asarray(w,dtype=float)
    a=w.sum()
    ex=(w*x).sum()/a
    ey=(w*y).sum()/a
    return np.array([a,ex,ey,(w*(x-ex)**2).sum()/a,(w*(x-ex)*(y-ey)).sum()/a,(w*(y-ey)**2).sum()/a])

def xdf_path(name):
    # 全量仓库复用早期归档的四个 XDF 切片。独立副本也可直接放在 inputs。
    local=INPUT/name
    if local.is_file():
        return local
    archive=ROOT.parents[2]/'early-projects'/'2026-12-21'/'data'/'MUSE-XDF'
    return archive/('hlsp_xdf_hst_acswfc-60mas_hudf_'+name.removeprefix('xdf_').replace('_','_v1_',1)+'.cut.fits')

def read_floatfits(name):
    b=xdf_path(name).read_bytes()
    offset=0
    result={}
    while offset<len(b):
        h={}
        m=offset
        while m+80<=len(b):
            card=b[m:m+80].decode('ascii')
            m+=80
            if card[:8].strip()=='END':break
            if card[8]=='=':h[card[:8].strip()]=card[10:31].strip().strip("'").strip()
        start=((m+2879)//2880)*2880
        count=0
        if int(h['NAXIS']):
            check(int(h['BITPIX'])==-32 and float(h.get('BSCALE','1'))==1 and float(h.get('BZERO','0'))==0,'本地 FITS 标度及位深')
            dims=tuple(int(h['NAXIS'+str(i+1)]) for i in range(int(h['NAXIS'])))
            count=int(np.prod(dims))
            data=np.frombuffer(b,dtype='>f4',count=count,offset=start).reshape(dims[::-1]).astype(float)
            result[h.get('EXTNAME','main')]=(data,h)
        offset=start+((count*4+2879)//2880)*2880
    check(offset==len(b),'本地 FITS 长度')
    return result

def xdf():
    imgs=[]
    masks=[]
    for b in ['606','814']:
        fn='xdf_f'+b+'w_'
        a,_=read_floatfits(fn+'sci.fits')['main']
        v,_=read_floatfits(fn+'wht.fits')['main']
        masks.append(np.isfinite(a)&np.isfinite(v)&(v>0))
        imgs.append(a)
    good=masks[0]&masks[1]
    check(good.sum()==141**2,'两张星系图有效像素')
    yy,xx=np.ogrid[-70:71,-70:71]
    rr=np.sqrt(yy*yy+xx*xx)
    out=[]
    for im in imgs:
        bg=float(np.median(im[rr>62]))
        med=float(np.median(abs(im[rr>62]-bg)))
        # 用边缘估计背景，平滑并截去负强度，只保留半径 60 像素的形态模板。
        a=np.maximum(gaussian_filter(im-bg,0.75)-0.5*med,0.)*(rr<=60)
        out.append(a/a.sum())
    return np.asarray(out)

def UV(t):
    t=np.asarray(t)
    U=(t+1)*np.where(t<6/5,(6*t*t-6*t+1)/2,
        np.where(t<12/7,-(53*t*t-78*t+18)/24,5*(3*t*t-6*t+2)/8))
    V=(t+1)/t*np.where(t<6/5,-.5,np.where(t<12/7,13/24,-5/8))
    return U,V

def profile(r):
    chi=np.where(r<=TH*R,r*r/3-(2*TH-1)*R*r/2,
                 -R**3/(6*np.maximum(r,1e-200))+R*r/2-r*r/3)
    return M*np.where(r<=R,chi,0.),M*np.where(r<=TH*R,1.,np.where(r<=R,-1.,0.))

def radial_uniform(n):
    r,w=splitquad(n,[0,TH*R,R])
    return (r,w,*profile(r))

def spectral_nodes(n):
    t,w=splitquad(n,T_EDGES)
    u,v=UV(t)
    return t,w,u,v,t/(1+t),1/(1+t)

def draw_source():
    # 仅用笛卡尔格生成源密度示意数据。定量矩、场残差均另做分段求积。
    n=481
    grid=field_grid(n,2.06)
    x=grid[None,:]
    y=grid[:,None]
    U=((x*x+y*y)<=1.)/PI
    def pert(t):
        rho=np.hypot(x-X0+1/(1+t),y)
        cp,wp=profile(rho)
        u,v=UV(t)
        return (u*cp-v*wp)*y/np.maximum(rho,1e-40)/192
    t,w,u,v,eta,d=spectral_nodes(70)
    delta=np.zeros_like(U)
    for j in range(len(t)):delta+=w[j]*eta[j]*pert(t[j])/Z
    temp=xdf()
    # 模板像素中心位于单位圆内，质量由模板本身给出。
    xyz=np.arange(141)/60.-70/60
    maps0=np.stack([RegularGridInterpolator((xyz,xyz),a,bounds_error=False,fill_value=0)((y,x))*3600 for a in temp])
    spect=(w*eta)@(t-1)/Z
    galaxy=spect*maps0[0]+(1-spect)*maps0[1]
    mono=pert(1.95)
    arrays('S3_源图.npz',x=grid,uniform=U,mono_delta=mono,throughput_delta=delta,galaxy=galaxy,
        galaxy_mix_frac=.1,templates=temp)

def integrate_optical(nr,nt,na,axis,templates=None,side=1.):
    # 选择相位中心 x0=(5/12,0)。源位置和频率都使用无量纲单位。
    k,w=splitquad(nr,[0.,*T_EDGES],True)
    th=2*PI*np.arange(na)/na
    kx=(k[:,None]*np.cos(th)).ravel()
    ky=(k[:,None]*np.sin(th)).ravel()
    angweight=np.repeat(k*w/(2*PI*na),na)*side**2*common(kx,side)*common(ky,side)
    ax=np.exp(1j*axis[:,None]*kx[None,:])
    ay=np.exp(1j*axis[:,None]*ky[None,:])
    def picture(amp):
        return ((ay*(amp.ravel()*angweight))@ax.T).real
    radial=radial_uniform(48)
    r,rw,cp,wp=radial
    bessel=j1(k[:,None]*r[None,:])
    g1=bessel@(rw*r*cp)
    g2=bessel@(rw*r*wp)
    errweak=np.max(abs(g2+k*k*g1))
    diskamp=2*j1(k)/k
    fields=['plain','tag','noshift']
    distort=[-0.03,-0.01,-0.003,0.003,0.01,0.03]
    for d in distort:fields+=['shift'+str(d),'gain'+str(d)]
    symbols={name:np.zeros((len(k),na),complex) for name in fields}
    unif=np.zeros((len(k),na),complex)
    unif_tag=np.zeros_like(unif)
    gals=np.zeros_like(unif)
    gal_tag=np.zeros_like(unif)
    if templates is not None:
        xx=(np.arange(141)-70)/60
        model=np.empty((2,len(kx)),complex)
        for ss in range(0,len(kx),1024):
            ii=slice(ss,ss+1024)
            hx=np.exp(-1j*kx[ii,None]*xx)
            hy=np.exp(-1j*ky[ii,None]*xx)
            for p,raw in enumerate(templates):
                model[p,ii]=np.sum((hy@raw)*hx,axis=1)
        model=model.reshape(2,len(k),na)
    for i,ki in enumerate(k):
        t,w0=splitquad(nt,np.unique(np.clip(T_EDGES,max(1.,ki),2.)),True)
        u,v=UV(t)
        eta=t/(1+t)
        d=1/(1+t)
        h=t-1
        wt=w0*eta*disk(ki/t)
        k0=ki*np.cos(th)
        ph=np.exp(-1j*(d-X0)[:,None]*k0)
        unif[i]=diskamp[i]*(wt@ph)
        unif_tag[i]=diskamp[i]*((wt*h)@ph)
        if templates is not None:
            sky=ph*(h[:,None]*model[0,i]+(1-h[:,None])*model[1,i])
            gals[i]=wt@sky
            gal_tag[i]=(wt*h)@sky
        # 计算两个真实空间径向积分，而不强制代入理论消去关系。
        amp=wt*(u*g1[i]-v*g2[i])
        factor=(-2j*PI/192)*np.sin(th)
        symbols['plain'][i]=factor*amp.sum()
        symbols['tag'][i]=factor*(amp@h)
        # 令仪器实际色散为零，保持源坐标的原有平移，用于辨识条件的正向对照。
        symbols['noshift'][i]=factor*(amp@np.exp(1j*d[:,None]*k0))
        for e in distort:
            symbols['shift'+str(e)][i]=factor*(amp@np.exp(-1j*e*d[:,None]*k0))
            symbols['gain'+str(e)][i]=factor*(amp@(1+e*(2*t-3)))
    out=dict(axis=axis,plain=picture(unif),plus=picture(unif+symbols['plain']),minus=picture(unif-symbols['plain']),
        tagged=picture(unif_tag),tag_plus=picture(unif_tag+symbols['tag']),tag_minus=picture(unif_tag-symbols['tag']))
    out['signed_gap']=picture(2*symbols['plain'])
    out['tag_delta']=picture(2*symbols['tag'])
    if templates is not None:
        mix=.1
        mid=(1-mix)*gals+mix*unif
        tmid=(1-mix)*gal_tag+mix*unif_tag
        out.update(xdf_plus=picture(mid+mix*symbols['plain']),xdf_minus=picture(mid-mix*symbols['plain']),
            xdf_tag_plus=picture(tmid+mix*symbols['tag']),xdf_tag_minus=picture(tmid-mix*symbols['tag']))
    mismatch=[]
    for name in ['plain','tag','noshift']+['shift'+str(z) for z in distort]+['gain'+str(z) for z in distort]:
        value=picture(2*symbols[name])
        ix=np.unravel_index(abs(value).argmax(),value.shape)
        if name in ('shift0.01','gain0.01','noshift'):out[name]=value
        mismatch.append(dict(case=name,peak_gap=np.max(abs(value)),x=axis[ix[1]]+X0,y=axis[ix[0]],rms=np.mean(value**2)**.5))
    return out,mismatch,float(errweak)

@lru_cache(None)
def sky():
    models=xdf()
    x=(np.arange(141)-70)/60
    data=.5*(models[0]+models[1])
    xx,yy=np.meshgrid(x,x)
    s,x1,x2,m11,m12,m22=moments(data,xx,yy)
    return x,models,np.array([m12+x1*x2,x1,x2,m12,m11,m22])

def char(k,nw=112):
    # 正相位特征函数中只计透过的入射事件。漏失光子贡献 0，归一分母是总入射数。
    grid,im,_=sky()
    points=np.asarray(k)
    x=points[:,0];y=points[:,1]
    freq=np.hypot(x,y)
    t,w=leg(nw)
    start=np.clip(freq,1.,2.)[:,None]
    u=start+(2-start)*(.5+.5*np.sin(t[None,:]*PI/2))
    wt=(2-start)*w[None,:]*np.cos(t[None,:]*PI/2)*PI/4
    lens=wt*u/(u+1)*disk(freq[:,None]/u)*np.exp(1j*x[:,None]/(u+1))
    H=np.exp(1j*grid[None,:]*x[:,None])
    G=np.exp(1j*grid[None,:]*y[:,None])
    ga=np.sum((G@im[0])*H,axis=1)
    gb=np.sum((G@im[1])*H,axis=1)
    return np.sum(lens*(ga[:,None]*(u-1)+gb[:,None]*(2-u)),axis=1)

def linear(k,z,c=0.,nw=112):
    # L 是每个入射的实线性读出。二次矩由和频、差频与漏失的共同零贡献求得。
    mean=(char(k,nw)@z).real
    plus=char((k[:,None,:]+k[None,:,:]).reshape(-1,2),nw).reshape(len(z),-1)
    minus=char((k[:,None,:]-k[None,:,:]).reshape(-1,2),nw).reshape(len(z),-1)
    second=.5*(z@plus@z+z@minus@np.conjugate(z)).real
    var=second-mean**2
    check(var>0,'单光子线性读出的方差')
    return dict(k=k,z=z,c=c,mean=mean+c,var=var)

def design(n,fmax,nw=112):
    t=np.linspace(.25,1.,n)
    grid=t*fmax
    A=np.vander(t,n,increasing=True).T
    L0=np.linalg.solve(A,np.eye(n)[0])
    L1=np.linalg.solve(A,np.eye(n)[1])/fmax
    C=4/PI
    T=L0-L1/C
    # 对应两个正交对角方向，光谱已知的常数在相减时消去。
    dplus=np.array([1.,1.])/sqrt(2)
    dminus=np.array([1.,-1.])/sqrt(2)
    k=np.vstack([grid[:,None]*dplus,grid[:,None]*dminus])
    q=-T/grid**2-1j*L1/(sqrt(2)*C*grid)
    first=linear(k,np.r_[q,-q],0.,nw)
    q1=-1j*T/grid
    mx=linear(grid[:,None]*np.array([1.,0.]),q1,-math.log(1.5),nw)
    my=linear(grid[:,None]*np.array([0.,1.]),q1,0.,nw)
    val=first['mean']-mx['mean']*my['mean']
    return [first,mx,my],val

def theory(info,val,npart):
    vr,vx,vy=[d['var']/npart for d in info]
    _,x,y=[d['mean'] for d in info]
    bias=val-sky()[-1][3]
    var=vr+vx*y*y+vy*x*x+vx*vy
    return dict(n=3*npart,mean=val,bias=bias,sd=sqrt(var),rmse=sqrt(var+bias*bias),
         second=info[0]['mean'],mx=x,my=y,variance_cross=vr,variance_x=vx,variance_y=vy)

def airy_radius(m,rng):
    # 目标径向密度为 2J1(y)^2/y。用 y/4 和 1/y² 两段密度的两倍包络，直接保留长尾。
    values=np.empty(m)
    used=0
    events=0
    accepted=0
    while used<m:
        K=max(128,int(2.04*(m-used)))
        u=rng.random(K)
        small=u<.5
        r=np.where(small,np.sqrt(8*u),1/(1-u))
        rate=np.where(small,4*(j1(r)/r)**2,j1(r)**2*r)
        check(rate.max()<1+1.e-14,'Airy 半径接受拒绝包络')
        a=r[rng.random(K)<rate]
        n=min(len(a),m-used)
        values[used:used+n]=a[:n]
        used+=n;events+=K;accepted+=len(a)
    return values,events,accepted

def sample(n,rng):
    # 先抽原始谱 t=1/s、透过与否和两个形态通道，再抽无截尾 Airy 光子坐标。
    x,images,_=sky()
    t=1+rng.random(n)
    ii=np.nonzero(rng.random(n)<t/(1+t))[0]
    t=t[ii]
    select=(rng.random(len(ii))>t-1).astype(int)
    pos=np.empty(len(t),dtype=int)
    for j in [0,1]:
        ix=np.flatnonzero(select==j)
        pos[ix]=np.searchsorted(np.cumsum(images[j].ravel()),rng.random(len(ix)))
    y,xidx=np.divmod(pos,141)
    phi=2*PI*rng.random(len(t))
    rad,events,wins=airy_radius(len(t),rng)
    xy=np.column_stack([x[xidx]+1/(1+t)+np.cos(phi)*2*rad/t,x[y]+np.sin(phi)*2*rad/t])
    return ii,xy,rad,events,wins

def direct(groups,seed,npart=10000,reps=6000):
    rng=np.random.default_rng(seed)
    raw=[np.zeros((reps,3)) for _ in groups]
    radii=np.array([.1,.5,1.,2.,5.,10.,50.,100.,1000.])
    found=np.zeros(len(radii))
    total=hits=events=wins=0
    for part in range(3):
        for j in range(0,reps,16):
            size=min(reps-j,16)
            ix,xy,r,p,z=sample(npart*size,rng)
            found+=np.sum(r[:,None]<=radii[None,:],axis=0)
            total+=npart*size;hits+=len(r);events+=p;wins+=z
            index=ix//npart
            for m,(degree,top,info,val) in enumerate(groups):
                c=info[part]
                a=xy@c['k'].T
                # 省去零贡献的漏失。除数保持为每部分的入射光子总数。
                score=np.cos(a)@c['z'].real-np.sin(a)@c['z'].imag
                raw[m][j:j+size,part]=c['c']+np.bincount(index,weights=score,minlength=size)/npart
    true=sky()[-1][3]
    table_rows=[]
    # 相邻重复拼成十倍与百倍的三个独立入射组。先拼接各分量的测量均值，最后计算质心乘积。
    for block in [1,10,100]:
        for values0,(degree,fmax,info,val) in zip(raw,groups):
            values=values0.reshape(-1,block,3).mean(1)
            used=len(values)
            stats=theory(info,val,npart*block)
            estimate=values[:,0]-values[:,1]*values[:,2]
            err=estimate-true
            rms=np.mean(err**2)**.5
            se=err.std(ddof=1)/sqrt(used)
            se2=np.std(err**2,ddof=1)/sqrt(used)
            table_rows.append(dict(nodes=degree,fmax=fmax,repeats=used,**stats,mc_mean=estimate.mean(),mc_mean_se=se,mc_rms=rms,mc_mse_se=se2,
                                mc_025=np.quantile(estimate,.025),mc_975=np.quantile(estimate,.975)))
            note('逐光子恢复',degree,fmax,'理论均方根误差',stats['rmse'],'模拟',rms,'计数',3*npart*block,'重复数',used)
            check(abs(estimate.mean()-val)<6*se and abs(rms**2-stats['rmse']**2)<6*se2,'逐光子坐标与特征函数均方误差')
    ref=1-j0(radii)**2-j1(radii)**2
    err=np.max(abs(found/hits-ref))
    check(err<.002 and abs(hits/total-Z)<.002,'无裁切的径向分布与透过率')
    return table_rows,np.asarray(raw),dict(total=total,hits=hits,miss=total-hits,accepted_rate=wins/events,
       photon_cdf_sample=found/hits,photon_cdf_exact=ref,largest_cdf_abs=err,radii=radii)

def main():
    for name,digest in json.loads((INPUT/'checksums.json').read_text('utf8')).items():
        check(hashlib.sha256(xdf_path(name).read_bytes()).hexdigest()==digest,'输入摘要不符')
    draw_source()
    field,_,_=integrate_optical(40,36,96,(np.arange(97)-48)/4,xdf())
    with np.load(DATA/'field.npz',allow_pickle=False) as ref:
        for name in ref.files:close(field[name],ref[name],'方窗场 '+name)
    note('由四个 XDF 原始文件与径向公式复算源、方窗概率场和标记对照通过')
    configs=[(2,.9),(3,.5),(3,.9),(4,.9)]
    groups=[(m,hi,*design(m,hi)) for m,hi in configs]
    with np.load(DATA/'replicates.npz',allow_pickle=False) as ref:
        raw=ref['results']
        true=ref['truth']
    close(sky()[-1],true,'原始入射矩')
    if '--photons' in sys.argv:
        _,sim,summary=direct(groups,SEED+2197)
        close(sim,raw,'逐光子采样记录',atol=1.e-9)
        check(summary['hits']==read('full_plane')['cdf']['hits'],'透过数')
        note('重新产生的逐光子采样与归档一致，入射总数',summary['total'])
    rec=table_read('sample')
    for i,(degree,r,info,mu) in enumerate(groups):
        for b in [1,10,100]:
            d=next(q for q in rec if int(q['nodes'])==degree and float(q['fmax'])==r and int(q['n'])==30000*b)
            u=raw[i].reshape(-1,b,3).mean(1)
            err=u[:,0]-u[:,1]*u[:,2]-true[3]
            rmse=np.mean(err*err)**.5
            se=np.std(err*err,ddof=1)/math.sqrt(len(u))
            pred=theory(info,mu,b*10000)
            close([rmse,se,pred['rmse'],pred['bias']],[float(d[k]) for k in ['mc_rms','mc_mse_se','rmse','bias']],'直接抽样误差、偏差、标准误和理论方差')
    for d in table_read('predictions'):
        m,hi=int(d['nodes']),float(d['fmax'])
        if (m,hi) not in configs:continue
        _,_,info,mu=groups[configs.index((m,hi))]
        pred=theory(info,mu,int(d['n'])//3)
        close(pred['rmse'],float(d['rmse']),'曲线计算')
    note('四个频率方案、三个模拟预算和绘图所用全部理论值通过')
if __name__=='__main__':main()
