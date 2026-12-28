"""从第一篇图解版的数值程序保留本次计算所用的径向积分、窗口和传递函数。"""
from pathlib import Path
import math,json
from math import factorial
from functools import lru_cache
import numpy as np
from scipy.special import j0,roots_legendre,eval_jacobi
import stable
DATA=Path(__file__).resolve().parent.parent/'evidence'
PI=np.pi

def check(ok,label):
    if not ok:raise ArithmeticError(label)

def read(name):return json.loads((DATA/(name+'.json')).read_text('utf8'))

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

def breaks(rho):
    if rho==0:return [0.,1.]
    return sorted({0.,rho,(1-rho)/2,(1+rho)/2,1.})

def radial(j,p,R,w):
    f=4**j*factorial(j)*math.prod(range(p-j+1,p+1))/float(R)**(2*j)
    return f*(p+1)*(1-w)**(p-2*j)*eval_jacobi(j,0,p-2*j,1-2*w)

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

def model(name):
    d=read(name)
    if 'case' not in d:
        d['B']=2. if name=='disk' else 3.
        d['rho']=.5
        d['scale']=d['n2']/math.sqrt(d['B']-1)
        d['reserve']=.1
    d['coeff']=np.zeros((d['J']+1,1))
    return d
