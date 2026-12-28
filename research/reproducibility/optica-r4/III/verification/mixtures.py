"""第三篇固定估计量的二点极值。独立重算测试格上的方窗核和全部混合的最大均方误差。"""
from pathlib import Path
import os,csv,json
for name in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:os.environ[name]='1'
import numpy as np
from scipy.spatial import ConvexHull
from scipy.special import j1,roots_legendre
from scipy.stats import qmc
import math,itertools
ROOT=Path(__file__).resolve().parents[1]/'evidence'
def grid(rho,B):
    # 保留原方案取样时的浮点表达次序和端点指派。
    step=-np.log(rho)/1.5
    cuts=[math.sqrt(B),*np.exp(np.arange(step,np.log(B),step))]
    val=1+(B-1)*np.random.default_rng(20261228+998).uniform(size=1371)
    s=np.r_[val,[1.,B,1+(B-1)/3,1+2*(B-1)/3],np.array(cuts)-3.e-9,np.array(cuts)+3.e-9]
    y=qmc.Halton(2,scramble=True,seed=20261228+1524).random(13)*2
    y=np.vstack([np.sort(y,axis=1)[:,::-1],[[0.,0.],[2.,2.],[2.,0.],[2.,1.11],[1.781,.9]]])
    return s,y
def orbits():
    # 从全部位置按坐标绝对值的大小分组。
    groups={}
    for x,y in itertools.product(range(-12,13,3),repeat=2):
        k=tuple(sorted((abs(x),abs(y)),reverse=True))
        groups.setdefault(k,[]).append((x,y))
    return [np.array(groups[k]) for k in sorted(groups)]
def kernel(rho,s,y,m):
    # 逐波长用 Bessel 强度做面积求积，逐个位置组取平均。
    x,w=roots_legendre(m)
    x=2*x
    area=4*np.outer(w,w).ravel()
    P=[]
    for v in orbits():
        q=np.abs(v[None,:,:]-y[:,None,:])
        # 方窗的八种对称性，保留一份等价读数。
        rel,index=np.unique(np.sort(q.reshape(-1,2),axis=1),axis=0,return_inverse=True)
        r=np.hypot(rel[:,0,None,None]+x[None,:,None],rel[:,1,None,None]+x[None,None,:]).reshape(len(rel),-1)
        M=[]
        for batch in range(0,len(s),40):
            z=s[batch:batch+40,None,None]
            u=r[None,:,:]/(2*z)
            wgt=np.divide(j1(u)-rho*j1(rho*u),u,out=np.full_like(u,(1-rho*rho)/2),where=u!=0)
            V=((wgt**2)@area)/(4*np.pi*(1-rho*rho)*z[:,:,0]**2)
            M.append(V[:,index].reshape(len(z),len(y),len(v)).mean(axis=2))
        P.append(np.vstack(M))
    K=np.stack(P,axis=2)
    assert K.min()>0 and K.max()<1
    return K
def mark(s,B,style):
    if style=='plain':return np.ones_like(s)
    if style=='step2':return (s<=math.sqrt(B)).astype(float)
    if style=='cubic':return (s**3-1)/(B**3-1)
    if style=='log':return np.log(s)/np.log(B)
    raise KeyError(style)
def envelope(b,z,sigma):
    points=np.column_stack([z,b])
    # 将坐标量纲缩放后再构造平面凸包。每条边仅需一次二次多项式极值。
    unique,ind=np.unique(points,axis=0,return_index=True)
    shifted=unique-unique[0]
    spread=np.ptp(unique,axis=0)
    unit=shifted/np.where(spread>0,spread,1.)
    if len(unique)==1:ids=ind
    elif np.linalg.matrix_rank(unit)<2:
        d=unit[:,np.argmax(spread)]
        ids=ind[[np.argmin(d),np.argmax(d)]]
    else:ids=ind[ConvexHull(unit).vertices]
    a=ids;d=np.roll(ids,-1)
    db=b[d]-b[a];dz=z[d]-z[a]
    slope=b[a]*db-z[a]*dz
    curve=db**2-dz**2
    inner=np.clip(np.divide(-slope,curve,where=curve<0,out=np.zeros_like(curve)),0.,1.)
    val=(b[a]+inner*db)**2+sigma**2-(z[a]+inner*dz)**2
    idx=np.argmax(val)
    atom=b*b+sigma**2-z*z
    j=np.argmax(atom)
    if atom[j]>=val[idx]:return int(j),int(j),0.,float(np.sqrt(atom[j])),len(a)
    return int(a[idx]),int(d[idx]),float(inner[idx]),float(np.sqrt(val[idx])),len(a)
def evaluate(case,s,xy,P,B):
    weights=json.loads((ROOT/('weights_'+case+'.json')).read_text('utf-8'))
    with (ROOT/('refined_'+case+'.csv')).open(encoding='utf-8-sig') as fp:
        check={(r['style'],r['target'],int(r['n'])):float(r['holdout_risk_max']) for r in csv.DictReader(fp)}
    out=[]
    for d in weights:
        style,target,n=d['style'],d['target'],d['n']
        if style not in ['plain','step2','cubic','log']:continue
        p=mark(s,B,style)[:,None,None]
        M=P if style=='plain' else np.concatenate([p*P,(1-p)*P,1-P],axis=2)
        y=np.repeat(mark(s,B,target),len(xy))
        w=np.asarray(d['w'])
        A=np.abs(w).sum()
        mu=M.reshape(-1,len(w))@w
        b=d['c']+mu-y
        z=(mu-.5*w.sum())/math.sqrt(n)
        sigma=.5*A/math.sqrt(n)
        assert np.max(abs(z))<=sigma+1.e-13
        i,j,r,risk,k=envelope(b,z,sigma)
        atom=float(np.sqrt((b*b+sigma**2-z*z).max()))
        # 以直接的两点混合再核验取到的误差。
        v=(1-r)*mu[i]+r*mu[j]
        f=(1-r)*y[i]+r*y[j]
        direct=(d['c']+v-f)**2+(A*A/4-(v-.5*w.sum())**2)/n
        assert abs(direct-risk*risk)<1.e-12 and risk+1.e-12>=atom
        assert abs(atom-check[style,target,n])<2.e-9
        def item(k):
            a,c=divmod(k,len(xy))
            return [float(s[a]),float(xy[c,0]),float(xy[c,1])]
        out.append(dict(regime=case,style=style,target=target,n=n,sites=len(b),vertices=k,
                        atom_rmse=atom,hull_rmse=risk,excess=risk-atom,anchor=i,other=j,weight_other=r,
                        source_1=item(i),source_2=item(j)))
    return out
def main():
    out=[]
    for name,rho,B in [('A',.5,3.5),('B',2/3,3.)]:
        s,y=grid(rho,B)
        v=evaluate(name,s,y,kernel(rho,s,y,10),B)
        print('已独立复算四类读出所有测试原子和凸包',name,len(v),'混合增量最大值',max(d['excess'] for d in v),flush=True)
        out+=v
    assert len(out)==64
    with (ROOT/'mixtures.csv').open(encoding='utf-8-sig',newline='') as f:
        for row,old in zip(out,csv.DictReader(f),strict=True):
            for k in ['regime','style','target','n','sites']:assert str(row[k])==old[k]
            for k in ['atom_rmse','hull_rmse']:assert abs(row[k]-float(old[k]))<2.e-9
    print('64 组固定估计器的原子及二点混合误差与归档一致')
    dest=ROOT.parent/'rebuilt'/'numerics'
    dest.mkdir(parents=True,exist_ok=True)
    with (dest/'mixtures.csv').open('w',encoding='utf-8-sig',newline='') as f:
        fp=csv.DictWriter(f,fieldnames=out[0].keys());fp.writeheader();fp.writerows(out)
if __name__=='__main__':main()
