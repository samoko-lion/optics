"""第一篇。两组临界正源、光滑点谱与接触点附近的形变。"""
from figlib import *
from numpy.polynomial.legendre import legval
def contacts():
    d=data('spectra');t=data('scenes')
    f=plt.figure(figsize=(5.7,4.3))
    for i,(key,B,name) in enumerate([('D_',2,'Cubic'),('X_',3,'Log')]):
        bottom=.602-.517*i
        a=f.add_axes([.085,bottom,.306,.31])
        a.semilogy(d[key+'integral_s'],d[key+'p_s'],c=OCEAN,label=r'$+$')
        a.semilogy(d[key+'integral_s'],d[key+'q_s'],c=RUST,ls='--',label=r'$-$')
        a.set(xlim=(1,B),xticks=[1,(1+B)/2,B],xlabel=r'Scale $s$',ylabel='Spectral density')
        ticks=[.5,1,2,5,10] if B==2 else [.2,.5,1,2,5]
        a.set_yticks(ticks);ticknum(a.yaxis)
        a.yaxis.set_minor_locator(ticker.NullLocator())
        chart(a,'('+['a','d'][i]+r')  $B='+str(B)+r'$   '+name+' contact')
        a.legend(ncol=2,handlelength=1.3,handletextpad=.15,loc='upper center',borderpad=.06,columnspacing=.65)
        b=f.add_axes([.455,bottom,.232,.31])
        c=f.add_axes([.754,bottom,.232,.31])
        ordinary=(t[key+'plain_minus']+t[key+'plain_plus'])/2
        gap=t[key+['cubic_gap','log_gap'][i]]
        plate(b,ordinary*1e4,'('+['b','e'][i]+')  Common field',r'Hit prob. ($10^{-4}$)',(0,[3,3.5][i]),origin='upper')
        plate(c,gap*1e7,'('+['c','f'][i]+')  '+name+' tag',r'$\Delta$ hit prob. ($10^{-7}$)',(0,[3.3,6.8][i]),MAP,origin='upper')
    finish(f,'contact_pairs')
def finite():
    d=js('coefficients')
    q=rows('known_point')
    s=np.linspace(1.,2.,1201)
    c=next(r for r in d if r['N']==5)['coefficients']
    y=.9*legval(2*s-3,[0.]+[float(v) for v in c])
    f,(a,b)=plt.subplots(1,2,figsize=(5.63,2.23))
    f.subplots_adjust(left=.076,right=.984,bottom=.2,top=.851,wspace=.39)
    a.plot(s,1+y,c=OCEAN,label=r'$+$')
    a.plot(s,1-y,c=RUST,ls='--',label=r'$-$')
    a.set(xlabel=r'Scale $s$',ylabel='Spectral density',xticks=[1,1.25,1.5,1.75,2],xlim=(1,2),ylim=(0,2))
    chart(a,r'(a)  Matched on $5\times5$ centers')
    a.legend(loc='upper left',ncol=2,handlelength=1.7,handletextpad=.25)
    m=values(q,'n_side')
    for k,c,style,marker,name in [('cubic_gap',TEAL,'-','o','Cubic'),('log_gap',RUST,'--','s','Log')]:
        b.semilogy(m,values(q,k),color=c,ls=style,marker=marker,ms=3.6,label=name)
    b.set(xticks=m,xlabel='Centers per side',ylabel='Normalized gap',ylim=(1.e-15,1),yticks=[1,1e-3,1e-6,1e-9,1e-12,1e-15])
    chart(b,'(b)  A separate pair per grid')
    b.legend(loc='upper right',handlelength=1.5)
    finish(f,'finite_grid')
def closing():
    f,(a,b)=plt.subplots(1,2,figsize=(5.7,2.42))
    f.subplots_adjust(left=.093,right=.99,bottom=.21,top=.847,wspace=.405)
    for k,c,m,lab in [('disk',TEAL,'o','Cubic'),('log',RUST,'s','Log')]:
        v=[t for t in rows('near_contact',kind=k) if float(t['shift'])<0]
        x=-values(v,'shift')
        a.semilogx(x,values(v,'compressed_unit_contrast')*1e3,marker=m,c=c,label=lab,ms=3.3)
        b.loglog(x,values(v,'raw_gap_abs'),marker=m,c=c,ms=3.3)
    for ax,label in zip((a,b),[r'Target gap ($10^{-3}$)','Peak hit difference']):
        ax.set(xlabel=r'Band contraction $B_{\rm crit}-B$',ylabel=label,xticks=[1e-4,1e-3,1e-2,1e-1,1.])
    chart(a,'(a)  Normalized moment gap')
    chart(b,'(b)  Ordinary field at 25 sites')
    a.legend(loc='lower left',handlelength=1.5)
    finish(f,'compressed',True)
if __name__=='__main__':
    contacts()
    finite()
    closing()
