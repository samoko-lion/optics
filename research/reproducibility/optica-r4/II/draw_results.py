"""第二篇。单位圆盘同场对、方向性下界与可恢复目标的频率外推。"""
from figlib import *
def fields():
    v=data('source');u=data('field')
    f=plt.figure(figsize=(5.55,4.24))
    base=v['uniform']
    h=v['throughput_delta']
    # 第一排保持真实密度幅度，第二排显示以共同相位为原点的窗口中心。
    for j in range(3):
        x=.025+.34*j
        p=f.add_axes([x,.59,.267,.35])
        q=f.add_axes([x,.074,.267,.35])
        if j<2:
            plate(p,base+(-1)**j*h,['(a)  Source +','(b)  Source −'][j],'Density',(0,.50))
        else:
            plate(p,2*h,'(c)  Source difference',r'$\Delta$ density',(-.34,.34),DIFF)
        t=np.s_[24:73,24:73]
        if j==0:plate(q,u['plain'][t]*1e2,'(d)  Common field',r'Hit prob. ($10^{-2}$)',(0,2.6))
        if j==1:plate(q,u['noshift'][t]*1e7,'(e)  Shift removed',r'$\Delta$ hit prob. ($10^{-7}$)',(-6.8,6.8),DIFF)
        if j==2:plate(q,u['tag_delta'][t]*1e5,'(f)  Added color tag',r'$\Delta$ hit prob. ($10^{-5}$)',(-1.52,1.52),DIFF)
    finish(f,'source_pair')
def positive():
    f=plt.figure(figsize=(5.62,2.42))
    a=f.add_axes([.013,.23,.292,.672])
    b=f.add_axes([.452,.208,.54,.654])
    raw=data('source')['templates'].mean(0)
    plate(a,raw[10:131,10:131]*1000,'(a)  Incident template',r'Cell mass ($10^{-3}$)',(0,2.6),ticks=[0,.1,.5,2.6],stretch=.08)
    v=rows('predictions',fmax='0.9')
    t=rows('sample',fmax='0.9')
    for m,c,line in [(2,TEAL,'-'),(3,RUST,'--'),(4,OCEAN,'-.')]:
        z=[r for r in v if int(r['nodes'])==m]
        p=[r for r in t if int(r['nodes'])==m]
        b.loglog(values(z,'n')/3,values(z,'rmse'),line,c=c,label=str(m)+' nodes')
        b.scatter(values(p,'n')/3,values(p,'mc_rms'),marker='o',s=17,c=c,edgecolor='white',lw=.55,zorder=5)
    b.axhline(abs(float(v[0]['truth'])),lw=.92,c=MUTED,ls=':')
    b.set(xlabel=r'Incident photons per group  $n/3$',ylabel='RMSE',xticks=[1.e3,1.e5,1.e7,1.e9,1.e11],ylim=(1e-4,6.5))
    chart(b,'(b)  Incident cross covariance')
    b.legend(loc='upper right',frameon=False,ncol=1,handlelength=2.3,fontsize=7.,labelspacing=.2)
    finish(f,'recover')
def green():
    f=plt.figure(figsize=(5.57,2.16))
    d=data('directional')
    theta=np.linspace(0,2*np.pi,500)
    a=f.add_axes([.025,.215,.298,.723])
    for t in [-1,1]:a.plot(np.cos(theta)+t/12,np.sin(theta),c=MUTED,lw=.8,ls=':')
    a.fill(d['x'],d['y'],fc='#d6eee9',ec=TEAL,lw=.88)
    for sign in [-1,1]:
        a.plot(0,sign*d['pole'],'o',ms=3.8,color=OCEAN if sign<0 else RUST)
    a.set_aspect('equal')
    a.set(xticks=[-1,0,1],yticks=[-1,0,1],xlim=(-1.09,1.09),ylim=(-1.09,1.09))
    a.set_title('(a)  Common support',loc='left')
    for j,k in enumerate(['plain','tag']):
        p=f.add_axes([.386+j*.336,.237,.269,.694])
        plate(p,d[k]*1e5,['(b)  Ordinary field','(c)  Tagged field'][j],r'$\Delta$ hit prob. ($10^{-5}$)',(-7.1,7.1),DIFF)
        if not j:p.text(.5,.5,r'$|\Delta p|<10^{-18}$',ha='center',va='center',color=MUTED,transform=p.transAxes,fontsize=8.)
    finish(f,'green',True)
if __name__=='__main__':
    fields()
    positive()
    green()
