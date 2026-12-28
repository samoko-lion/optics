"""把第一篇的两组临界正源置于第三篇 A 的波段，在同一分光器下比较全平面总量与保留位置的读数。"""
from pathlib import Path
import sys,os,math,json,csv
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[key]='1'
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'verification'))
import fields as f
import contact_check as cert
from flint import arb,ctx,fmpq as Q
import numpy as np
from scipy.special import j1,roots_legendre
B=3.5
split=math.sqrt(B)
ctx.prec=512
def require(test,name):
    if not test:raise ArithmeticError(name)
def mass(d):
    # 直接积分带符号的谱边缘，核对两端口的全平面质量。共同的 15% 背景在求差时消去。
    coeff=[arb(Q(c)) for c in d['exact_coeff'][0]]
    N=arb(Q(d['norm_square_base'])).sqrt()
    if d['kind']=='disk':
        z=arb(Q(7,2)).sqrt()
        v=sum(c*(z**(i+1)-1)/(i+1) for i,c in enumerate(coeff))
        width=arb(1)
    else:
        # M_j 为从 β/B 到 β 的 v^(j-1) 乘两端根式的积分。用两个初值和分部积分递推。
        alpha=arb(1)/16
        beta=arb(9)/16
        z=beta*2/7
        m=(alpha+beta)/2
        r=(beta-alpha)/2
        theta=((z-m)/r).acos()
        J=(alpha*beta).sqrt()
        M=[m*theta-r*theta.sin()-2*J*((alpha/beta).sqrt()*(theta/2).tan()).atan(),
           r**2*(theta-theta.sin()*theta.cos())/2]
        D=((z-alpha)*(beta-z)).sqrt()**3
        for i in range(len(coeff)-2):
            M.append((z**i*D+(arb(i)+arb(3)/2)*(alpha+beta)*M[-1]-i*alpha*beta*M[-2])/(i+3))
        v=2/arb.pi()*sum(c*t for c,t in zip(coeff,M,strict=True))
        N*=4/arb.pi()
        width=arb(2)
    return arb(Q(17,20))*arb(Q(9,5))*v/(width.sqrt()*N)
def cores():
    ds=[f.model(k) for k in ('disk','mixed')]
    for d in ds:d['nominal']=B
    g3,e3=cert.run('disk.json')
    gl,el=cert.run('mixed.json')
    d1,d2=map(mass,ds)
    require(d1<0 and d2>0,'两对源必须给出相反的低端口质量差')
    # 保持同一正负取向，以精确积分定义权重，浮点近似只用来传播到方窗。
    w=d2/(d2-d1)
    require(0<w<1 and 0 in w*d1+(1-w)*d2,'混合的总量差')
    params={'d_c':d1,'d_x':d2,'w':w,
            'delta_cubic':arb(Q(17,20))*w*g3*7/(arb(Q(7,2))**3-1),
            'delta_log':arb(Q(17,20))*(1-w)*gl*arb(3).log()/arb(Q(7,2)).log(),
            'energy_half_gap_I':-el/2,'geometric_ratio_I':(gl*arb(3).log()).exp()}
    for k,v in params.items():print('区间值',k,v.str(18))
    return ds,params
def endpoint_mass(d,n):
    # 另一条路线。对原两张归一化正源的低谱段直接做二维求积。
    s,sw=f.quad(n,1.,split,True)
    _,_,_,ww,plus,minus=f.positive_source(d,n,n,raw_s=(s,sw))
    return np.array([.85*sw@(p@ww)+.15*(split-1)/(B-1) for p in (plus,minus)])
def fourier(d,order,centers):
    nk,ns,nr,na=order
    k,w,labs,C,A=f.group_transform(d,d['B'],nk,ns,nr,True)
    W=f.pose_coeff(k,w,centers,4.,na)
    ix=[labs.index(l) for l in ['plain','step']]
    center=C[ix]@W.T
    diff=2*A[ix]@W.T
    return np.array([center+diff/2,center-diff/2]),diff
def realspace(d,ns,nr,nang,nw):
    # 同一中心方窗。利用旋转对称性绕源点积分，空间域不使用圆盘重叠函数。
    s,sw=f.quad(ns,1.,split,True)
    _,_,v,vw,plus,minus=f.positive_source(d,ns,nr,raw_s=(s,sw))
    radii=64*np.sqrt(v)
    t,tw=roots_legendre(nang)
    co=np.cos(math.pi*(t+1)/2)
    u,uw=roots_legendre(nw)
    x=2*(u+1)/2
    pixels,idx=np.unique(np.round(np.hypot(x[:,None],x).ravel(),14),return_inverse=True)
    weights=4*np.bincount(idx,weights=np.outer(uw,uw).ravel())
    rr=np.sqrt(np.maximum(0,radii[:,None,None]**2+pixels[None,:,None]**2-
                            2*radii[:,None,None]*pixels[None,:,None]*co))
    ans=np.zeros(2)
    for i,scale in enumerate(s):
        r=rr/(2*scale)
        h=np.divide(j1(r)-.5*j1(.5*r),r,out=np.full_like(r,.375),where=r!=0)
        p=(h*h/(3*math.pi*scale**2)@(tw/2))@weights
        for j,F in enumerate([plus,minus]):
            ans[j]+=sw[i]*np.dot(vw*p,.85*F[i]+.15/(B-1))
    return ans
def run():
    ds,par=cores();w=float(par['w'])
    centers=[(0.,0.),(16.,0.),(32.,0.),(48.,0.),(64.,0.)]
    if '--profile' in sys.argv:centers=[(x/2,0.) for x in range(161)]
    out={k:v.str(18) for k,v in par.items()}
    m=np.array([endpoint_mass(d,210) for d in ds])
    require(np.allclose(m[:,0]-m[:,1],[float(par['d_c']),float(par['d_x'])],rtol=0,atol=3e-12),'谱质量差与区间结果不符')
    M=w*m[0]+(1-w)*m[1]
    require(abs(M[0]-M[1])<1e-12,'低端口两质量不相同')
    out['masses_low']=M.tolist()
    out['full_low_mass_by_core']=m.tolist()
    print('低端口总质量的正源数值积分',M)
    last=None
    for order in [(30,40,84,128),(56,84,156,240)]:
        (u,du),(v,dv)=[fourier(d,order,centers) for d in ds]
        z=w*u+(1-w)*v; dz=w*du+(1-w)*dv
        require(np.max(np.abs(dz[0]))<1.e-12,'普通窗残差')
        require(np.all((z[:,1]>0)&(z[:,0]>z[:,1])&(z[:,0]<1.)),'端口概率范围')
        if last is not None:out['refinement_max']=float(np.max(abs(last-z)))
        last=z
    out['center_field']=z[:,:,0].tolist()
    out['center_low_difference']=float(dz[1,0])
    out['ordinary_residual']=float(max(abs(dz[0])))
    print('普通命中、低端口命中在中心的两组概率',z[:,:,0],'低端口签名差',dz[1,0])
    print('全部核算位置上的普通残差最大值',out['ordinary_residual'],'加密改变量',out['refinement_max'])
    require(abs(dz[1,0])>1.e-4 and out['refinement_max']<1.e-9,'局部差值与收敛')
    if '--real' in sys.argv:
        for order in [(50,64,50,5),(88,112,90,7)]:
            a,b=[realspace(d,*order) for d in ds]
            ans=w*a+(1-w)*b
            err=float(np.max(abs(z[:,1,0]-ans)))
            print('实空间复核中心读数，阶数',order,'最大绝对差',err)
            out['realspace_check_'+str(order[1])]=dict(values=ans.tolist(),error=err)
        require(err<2.e-10,'光学双路核算未通过')
    folder=ROOT.parents[1]/'rebuilt'/'checks'/'R4'
    folder.mkdir(exist_ok=True,parents=True)
    (folder/'comparison.json').write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf-8')
    with (folder/'slice.csv').open('w',encoding='utf-8-sig',newline='') as fp:
        wr=csv.writer(fp)
        wr.writerow(['x','ordinary_plus','ordinary_minus','low_plus','low_minus','signed_difference'])
        for i,p in enumerate(centers):wr.writerow([p[0],z[0,0,i],z[1,0,i],z[0,1,i],z[1,1,i],dz[1,i]])
if __name__=='__main__':run()
