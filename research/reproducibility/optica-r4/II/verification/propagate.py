"""直接传播第三份补充材料中的三段构造。按真实光学截止细分，不强制差值为零。"""
import os
for key in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:os.environ[key]='1'
from pathlib import Path
from positive_pair import G,A,B,SCALE,EDGES
import numpy as np
from scipy.special import roots_legendre,j1
from scipy.interpolate import BPoly
import csv
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'rebuilt'/'numerics'
OUT.mkdir(parents=True,exist_ok=True)
pi=np.pi
def quad(n,l,h,soft=True):
    x,w=roots_legendre(n)
    if soft:x,w=np.sin(pi*x/2),w*(pi/2)*np.cos(pi*x/2)
    return l+(h-l)*(1+x)/2,w*(h-l)/2
def geometry(m):
    theta=2*pi*(np.arange(m)+.5)/m
    z=np.exp(1j*theta)
    a=float(A)
    h=1j*sum(c*z**k for k,c in G.items())/10000
    x,y=h.real,h.imag
    p=sum(c*a**k for k,c in G.items())/10000
    ww=(1-a*a)/m*(abs(z-a)**(-2)-abs(z+a)**(-2))
    C=8/(np.sum(ww*y*abs(h)**2)-2*p**3)
    err=max(abs((1j*p)**k-(-1j*p)**k-np.dot(ww,h**k)) for k in range(12))
    assert err<1e-12 and abs(C-11.65530223154)<1e-9
    return x,y,p,C,ww,err
def harmonics(K,L,d):
    x,y,p,C,w,_=d
    # 略去严格消去的一阶项，保护原点附近的有效数字。
    def rem(t):return np.where(abs(t)<.004,t**3*(-1/6+t*t*(1/120-t*t/5040)),np.sin(t)-t)
    v=K*K+L*L
    out=np.empty_like(K)
    for i in range(0,len(K),400):
        sl=slice(i,i+400)
        S=K[sl,None]*x
        T=L[sl,None]*y
        boundary=(rem(T)-2*np.sin(T)*np.sin(S/2)**2)@w
        out[sl]=C*(2*rem(L[sl]*p)-boundary)/v[sl]
    r=np.sqrt(v)/5000
    return out*2*j1(r)/r
def transform(freq,n):
    edges=np.array(EDGES,dtype=float)
    b=BPoly(np.array(B).T/SCALE,edges)
    def parts(s):
        return b(s,2),-s*s*b(s,2)-5*s*b(s,1)-3*b(s)
    t,w=quad(n,0.,1.)
    def one(f):
        ii=edges[:-1]<1/f
        l,h=edges[:-1][ii],np.minimum(1/f,edges[1:][ii])
        s=l[:,None]+(h-l)[:,None]*t
        q=f*s
        P=2/pi*(np.arccos(q)-q*np.sqrt(1-q*q))
        a,z=parts(s)
        u=(h-l)[:,None]*w*(a+z*f*f)*P
        return np.sum(u),np.sum(u*(1/s-1))
    g=0.
    J=0.
    for l,h in zip(edges,edges[1:]):
        s,w0=quad(n,l,h)
        g+=2*w0@(b(s,2)*s/(1+s))
        J+=w0@(b(s)/(1+s)**3)
    Z=1-np.log(1.5)
    assert abs(g+4*J)<2.e-12
    return np.array([one(f) for f in freq]).T,g/Z
def sweep(n,s,a,h):
    geo=geometry(h)
    endpoints=sorted([0.,*list(1/np.array(EDGES,dtype=float))])
    k,w=(np.concatenate(v) for v in zip(*(quad(n,l,u) for l,u in zip(endpoints,endpoints[1:]))))
    angle,aw=quad(a,0.,pi/2,False)
    c=(k[:,None]*np.cos(angle)).ravel()
    d=(k[:,None]*np.sin(angle)).ravel()
    delta,gap=transform(k,s)
    psi=harmonics(c,d,geo)
    factor=psi*np.sinc(c/(2*pi))*np.sinc(d/(2*pi))*(k[:,None]*w[:,None]*aw/pi**2).ravel()
    axis=np.arange(-24,25)/4
    ax=np.cos(axis[:,None]*c)
    ay=np.sin(axis[:,None]*d)
    f0,f1=[(ay*(-2*factor*np.repeat(row,a)))@ax.T for row in delta]
    return dict(radial=n,spectral=s,angular=a,boundary=h,covariance_difference=gap,
                harmonics_max=geo[-1],spectral_residual=abs(delta[0]).max(),plain_max=abs(f0).max(),
                tagged_max=abs(f1).max()),dict(x=geo[0],y=geo[1],pole=geo[2],axis=axis,plain=f0,tag=f1)
def main():
    rows=[]
    prior=None
    for args in [(22,16,16,128),(36,26,24,192),(56,38,36,320)]:
        row,arrays=sweep(*args)
        row['tag_change']=np.max(abs(prior-arrays['tag'])) if prior is not None else None
        prior=arrays['tag']
        rows.append(row)
        print('阶数',args,'交叉协方差差值',row['covariance_difference'],'普通场残差',row['plain_max'],'标记差峰值',row['tagged_max'],'加密改变量',row['tag_change'])
    assert row['plain_max']<1.e-12 and row['tag_change']<1.e-12 and row['tagged_max']>1.e-6
    assert abs(row['covariance_difference'])>.000282
    with np.load(ROOT/'evidence'/'directional.npz',allow_pickle=False) as ref:
        for k,v in arrays.items():assert np.allclose(v,ref[k],atol=1.e-14,rtol=1.e-9)
    with (ROOT/'evidence'/'directional.csv').open(encoding='utf-8-sig') as f:
        for cur,orig in zip(rows,csv.DictReader(f),strict=True):
            for key in ['covariance_difference','plain_max','tagged_max']:
                assert np.isclose(cur[key],float(orig[key]),rtol=1.e-8,atol=1.e-14)
    print('传播误差、交叉协方差和两幅概率场均已核对')
    np.savez_compressed(OUT/'directional.npz',**arrays)
    with (OUT/'directional.csv').open('w',newline='',encoding='utf-8-sig') as f:
        out=csv.DictWriter(f,fieldnames=rows[0])
        out.writeheader();out.writerows(rows)
if __name__=='__main__':main()
