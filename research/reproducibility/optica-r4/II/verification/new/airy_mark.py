"""核算第二篇的色散余项分光方案。先按解析式算矩，再对原稿的均匀中点正源复算有标记与无标记的光学信号。"""
from pathlib import Path
import json,os,sys
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent))
import readout as f
import mpmath as mp
import numpy as np
from scipy.special import j1
from flint import arb,ctx

def check(cond,label):
    if not cond:
        raise ArithmeticError(label)

def arithmetic():
    ctx.prec=240
    r=arb(7)/6-2/arb(3).sqrt()
    check(0<r and r/100 < arb('0.00011967') < arb('0.000141'),'色散余项误差界')
    mp.mp.dps=55
    t0=mp.mpf(6)/5
    t1=mp.mpf(12)/7
    scale=mp.mpf(7)/6-2/mp.sqrt(3)
    Z=1-mp.log(mp.mpf(3)/2)
    J=(305*mp.log(mp.mpf(11)/5)-314*mp.log(mp.mpf(19)/7)-156*mp.log(2)+165*mp.log(3))/48
    # t=1/s 在 [1,2] 上均匀。u 是 b''(s)/γ(s)，对空间变量积分后两源的条件均值之差为 -2u/192。
    def u(t):
        if t<t0:
            return (1+t)*(6*t*t-6*t+1)/2
        if t<t1:
            return -(1+t)*(53*t*t-78*t+18)/24
        return (1+t)*5*(3*t*t-6*t+2)/8
    def D(t):
        return 1/(1+t)
    def mark(t):
        return ((t-1)*(2-t))/(6*t*(t+1)*scale)
    def integrate(fun):
        return mp.quad(lambda t:t/(1+t)/Z*fun(t),[1,t0,t1,2])
    def delta(g):
        return integrate(lambda t:-2*u(t)*g(t)/192)
    a=delta(lambda t:1)
    b=delta(lambda t:1/t)
    cd=-delta(D)
    hd=delta(mark)
    reverse=delta(lambda t:mp.mpf(5)/12-2*D(t))
    check(abs(a)+abs(b)<mp.mpf('1e-45'),'普通场的两个一阶权重')
    check(abs(cd+4*J/(192*Z))<mp.mpf('1e-45'),'与原稿给出的同场协方差差值相符')
    check(abs(cd+scale*hd)<mp.mpf('1e-45'),'新端口的协方差恢复公式')
    check(abs(reverse-2*cd)<mp.mpf('1e-45'),'反向色散时的位移后协方差差值')
    out=dict(residual_amplitude=r.str(18),bias_upper_if_001=(r/100).str(18),
             Z0=mp.nstr(Z,19),delta_cross=mp.nstr(cd,19),
             delta_marked_first=mp.nstr(hd,19),mean_mark=mp.nstr(integrate(mark),19),
             delta_displaced_reversed=mp.nstr(reverse,19))
    print('原同场源的交叉协方差差值',out['delta_cross'],'新端口的一阶矩差值',out['delta_marked_first'])
    return out

def propagate(nk,nt,na,nr):
    # 按第二篇补充材料中的径向核及分段三次函数计算。两源之差用带符号偶极子直接积分。
    radius=11/12
    theta=2**(-1/3)
    M=40/(np.pi*radius**5*(1-theta**2))
    r,w=f.splitquad(nr,[0.,theta*radius,radius])
    chi=M*np.where(r<=theta*radius,r*r/3-(2*theta-1)*radius*r/2,
                   -radius**3/(6*r)+radius*r/2-r*r/3)
    lap=M*np.where(r<=theta*radius,1.,-1.)
    knots=np.array([1.,6/5,12/7,2.])
    k,kw=f.splitquad(nk,[0.,*knots],True)
    J=j1(k[:,None]*r[None,:])
    u0=J@(w*r*chi)
    u1=J@(w*r*lap)
    check(np.max(abs(u1+k*k*u0))<5.e-12,'径向拉普拉斯关系')
    D=7/6-2/np.sqrt(3)
    amp=[]
    for i,a in enumerate(k):
        t,v=f.splitquad(nt,np.unique(np.clip(knots,max(a,1.),2.)),True)
        U=(t+1)*np.where(t<6/5,(6*t*t-6*t+1)/2,
            np.where(t<12/7,-(53*t*t-78*t+18)/24,5*(3*t*t-6*t+2)/8))
        V=(t+1)/t*np.where(t<6/5,-.5,np.where(t<12/7,13/24,-5/8))
        kernel=(U*u0[i]-V*u1[i])*v*t/(1+t)*f.disk(a/t)
        h=(t-1)*(2-t)/(6*t*(1+t)*D)
        check(((h>=0)&(h<=1)).all(),'分光概率')
        amp.append([kernel.sum(),kernel@(t-1),kernel@h])
    # 在 x=5/12 的垂线上取边长为 1 的方窗。相位中心抵消，只需正弦分量。
    angle=2*np.pi*np.arange(na)/na
    kx=k[:,None]*np.cos(angle)
    ky=k[:,None]*np.sin(angle)
    weight=f.common(kx,1)*f.common(ky,1)*np.sin(angle)
    vertical=np.arange(-24,25)/4
    transform=np.stack([np.mean(weight*np.sin(ky*y),axis=1) for y in vertical])
    fields=(transform*(2*k*kw/192))@np.array(amp)
    return vertical,fields

def run():
    out=arithmetic()
    y,base=propagate(26,28,96,40)
    _,new=propagate(44,48,144,64)
    err=float(np.max(abs(new-base)))
    peak=np.max(abs(new),axis=0)
    check(err<1e-12 and peak[0]<1e-12,'光学积分加密与普通场消去')
    check(1.50e-5<peak[1]<1.52e-5 and peak[2]>0,'原有端口与新增端口读数')
    print('普通、原稿标记、新标记的方窗命中概率差绝对值在所采垂线上的最大值',peak)
    out.update(vertical_ordinary_max=float(peak[0]),vertical_old_mark_max=float(peak[1]),
               vertical_new_mark_max=float(peak[2]),refinement_max=err)
    folder=ROOT.parents[1]/'rebuilt'/'checks'/'R4'
    folder.mkdir(exist_ok=True,parents=True)
    np.savetxt(folder/'airy_slice.csv',np.c_[y,new],delimiter=',',comments='',
               header='y,ordinary_delta,old_mark_delta,residual_mark_delta')
    (folder/'airy.json').write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf-8')
if __name__=='__main__':
    run()
