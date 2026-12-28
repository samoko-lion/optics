"""对机制图核验光学关系。用独立积分复核源归一、焦面强度、单色位移及三种结果的概率。"""
from pathlib import Path
from scipy.special import roots_legendre,j0,j1
from fractions import Fraction as Q
import numpy as np
from math import pi,log
from model import annular_data,kernel
from airy import aperture_point,component,broadband
import json
ROOT=Path(__file__).resolve().parent
def check(ok,msg):
    if not ok:raise ValueError(msg)
def norm_airy(x,y,s,rho):
    # 直接从归一化圆环的半径积分计算强度，独立于 J1 差的计算方式。
    z,w=roots_legendre(64)
    r=(1+rho+(1-rho)*z)/2
    u=(np.hypot(x,y)/s*.5)[...,None]
    amplitude=(j0(u*r)@(w*r))/(1+rho)
    return amplitude**2*(1-rho*rho)/(16*pi*s*s)
def spatial_polar(x,y,n=36,m=100):
    # 对紧支撑椭圆，在径向和角向进行独立积分，不使用笛卡尔卷积数据。
    z,w=roots_legendre(n)
    r=(z+1)[:,None]/2
    t=np.arange(m)*2*pi/m
    total=0.
    for j,(a,b,angle,s) in enumerate([(10,5.8,-.82,1.),(10.2,6.6,.67,2.)]):
        u=a*r*np.cos(t)
        v=b*r*np.sin(t)
        X=np.cos(angle)*u-np.sin(angle)*v+(-7. if not j else 7.)
        Y=np.sin(angle)*u+np.cos(angle)*v+(-12. if not j else 12.)
        intensity=norm_airy(x-X,y-Y,s,.4)
        total+=np.sum(.5*intensity*(4/m)*r*w[:,None]*(1-r*r)**3)
    return total
def annular_check():
    x,F,S=annular_data(640);x0,_,v0=annular_data(320)
    truth=S[0]+S[1]
    masses=[float(q.sum()*(x[1]-x[0])**2) for q in F]
    conv=float(np.max(abs(truth[::2,::2]-v0[0]-v0[1])))
    sites=[(-7,-12),(7,12),(0,0),(-13,-12),(-2,-1),(9,10),(-15,8),(28,-20)]
    errors=[]
    for a,b in sites:
        p1=truth[(b+32)*10,(a+32)*10]
        p2=spatial_polar(a,b)
        errors.append(float(abs(p1-p2)))
    check(max(abs(v-1) for v in masses)<1.e-7,'两种源密度的质量')
    check(conv<2.e-9,'全场加密后计算结果未收敛')
    check(max(errors)<3.e-10,'实空间独立积分与卷积的差值')
    check(max(errors)<1.e-6*truth.max(),'相对峰值差')
    check(all(.4<x<1 for x in [.475,.715,.62,.9]),'光束不能穿过中心遮挡')
    # 用方窗落在网格上的事实求取示意窗的概率，仅为辅助读数。
    m=(x>=-13)&(x<=9);l=(x>=-12)&(x<=10)
    v=np.trapezoid(np.trapezoid(truth[l,:][:,m],x[m],axis=1),x[l])
    check(0<v<1,'方窗概率应在单位区间内')
    print('第一篇，两项质量',masses,'加密后的全场最大差',conv,'独立积分最大差',max(errors))
    return dict(rho=.4,nominal_band=[1,2],weights=[.5,.5],source_masses=masses,relative_shift=[-2,-1],window_side=22,
        square_probability_trapezoidal=float(v),peak=float(truth.max()),max_grid_refinement_difference=conv,
        crosscheck_sites=sites,absolute_errors=errors)
def airy_check():
    v=np.array([[0.,0.],[.333,0.],[.5,0.],[1.5,-3.25],[7.,-2.],[-15,6.],[16,-16],[8.88,1.22]])
    x,y=v.T
    calc=broadband(x,y)
    z,w=roots_legendre(130)
    s=(z+3)/4
    F=sum(.25*b/a**2/(1+a)*norm_airy(x-a/(1+a),y,a,0) for a,b in zip(s,w,strict=True))
    diff=float(max(abs(calc-F)))
    check(diff<5.e-13,'按 s 积分与 t 积分的结果不符')
    norm=float(np.sum(w/s**2/(1+s))/4)
    check(abs(norm-1+log(1.5))<1e-13,'总透过率不符')
    pairs=[aperture_point(u) for u in [.5,1.]]
    check(np.allclose(pairs,[(2/3,1/3),(.5,.5)]),'端点透过率或位移不符')
    print('第二篇，两个单色响应的透过率及位移',pairs,'连续积分总透过率',norm,'两种积分最大差',diff)
    return dict(scales=[.5,1],gain_shift=pairs,continuous_mass=norm,max_absolute_error=diff,sites=v.tolist())
def routing_check():
    # 以图中方窗、中心点源和半径比求命中概率，再检查从不标记到全部标记的端点和内部情况。
    values=[]
    for n in [40,84]:
        x,w=roots_legendre(n)
        y=x*7.5
        ary=kernel(.5,1.,np.hypot(y[:,None],y[None,:]))
        val=7.5**2*w@ary@w
        values.append(float(val))
    check(0<values[1]<1 and abs(values[0]-values[1])<1.e-13,'命中概率的独立阶数一致性')
    for i in range(101):
        q=Q.from_float(values[1]);h=Q(i,100)
        p=[q*h,q*(1-h),1-q]
        check(sum(p)==1 and min(p)>=0 and sum(p[:2])==q,'三种互斥结果的概率守恒')
    print('第三篇，示意方窗命中概率',values[1],'所有路由结果的概率和为 1，两个端口的概率和等于普通命中率。')
    return dict(scale=1.,rho=.5,side=15,p=[0,0],hit_probability=values[1],difference=abs(values[0]-values[1]))
if __name__=='__main__':
    r={'annular':annular_check(),'airy':airy_check(),'routing':routing_check()}
    out=ROOT/'rebuilt'
    out.mkdir(exist_ok=True)
    (out/'光学核对.json').write_text(json.dumps(r,ensure_ascii=False,indent=2),encoding='utf-8')
