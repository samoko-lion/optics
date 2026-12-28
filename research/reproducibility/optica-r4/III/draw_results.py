"""第三篇。两个指定分光规则的反转、谐波尾界、有限读出与标定敏感性。"""
from figlib import *
def swap():
    f=plt.figure(figsize=(5.58,4.31))
    d=data('scenes')
    for i,k in enumerate(['A_','B_']):
        vals=[(d[k+'plain_plus']+d[k+'plain_minus'])/2,d[k+'cubic_gap'],d[k+'step_gap']]
        exp=7+i
        bound=[6.,1.7][i]
        for j,x in enumerate(vals):
            a=f.add_axes([.024+.339*j,.59-.512*i,.267,.346])
            if j==0:
                title=['(a)  A     Beads','(d)  B     Flowers'][i]
                plate(a,x*1.e4,title,r'Hit prob. ($10^{-4}$)',(0,[1.45,3.2][i]),origin='upper')
            else:
                title='('+['b','c','e','f'][2*i+j-1]+')  '+['Cubic routing','Binary split'][j-1]
                units=r'$\Delta$ hit prob. ($10^{-'+str(exp)+'}$)'
                plate(a,x*10.**exp,title,units,(-bound,bound),DIFF,origin='upper')
                if j==i+1:
                    a.text(.5,.5,'Equal fields',ha='center',va='center',transform=a.transAxes,color=MUTED,fontsize=7.5)
    finish(f,'routing')
def harmonics():
    d=data('oscillation')
    f,(a,b)=plt.subplots(1,2,figsize=(5.66,2.42))
    f.subplots_adjust(left=.086,right=.984,top=.85,bottom=.22,wspace=.352)
    ok=d['x']<=1/64
    for k,c,l,lab in [('reference',MUTED,.77,r'$h$'),('hN',TEAL,1.2,r'$h_8$'),('gN',RUST,1.2,r'$g_8$')]:
        a.plot(d['x'][ok]*1000,d[k][ok],color=c,lw=l,label=lab)
    r=rows('nondyadic',a='0.75')
    q=next(row for row in r if int(row['N'])==8)
    y=float(q['gN']);u=float(q['gap'])
    a.vlines(1000/768,y,y+u,color=INK,lw=1.1)
    a.scatter([1000/768]*2,[y,y+u],s=8,color=INK,zorder=4)
    a.text(1.92,.016,'0.07961',color=INK,fontsize=7.2)
    a.set(xlabel=r'Normalized coordinate $x$ ($10^{-3}$)',ylabel='Routing probability',xlim=(0,15.625),ylim=(-.008,.292),xticks=[0,5,10,15])
    a.legend(loc='upper left',ncol=3,handlelength=1.1,handletextpad=.25,columnspacing=.65,borderpad=.15)
    chart(a,'(a)  First four dyadic cells')
    w=rows('harmonics')
    n=values(r,'N')
    b.fill_between(n,values(r,'new_lower')/.75**n,values(r,'new_finite')/.75**n,fc='#b9e4da',label='Certified interval')
    b.plot(n,values(r,'gap')/.75**n,'-',color=INK,marker='o',ms=2.4,label='Off-grid value')
    m=values(w,'N')
    b.plot(m,values(w,'gN_grid_max')/.75**m,ls='--',c=RUST,marker='s',ms=2.5,label='Dyadic maximum')
    b.set(xlabel=r'Number of levels $N$',ylabel=r'Error divided by $a^N$',xlim=(1,16),ylim=(.38,.90),xticks=[1,4,8,12,16])
    b.legend(loc='lower left',fontsize=6.9,handlelength=1.4,borderpad=.1,labelspacing=.28)
    chart(b,'(b)  Uniform error and probes')
    finish(f,'tail',True)
def fixed_risk():
    f,(a,b)=plt.subplots(1,2,figsize=(5.66,2.64))
    f.subplots_adjust(left=.086,right=.984,top=.86,bottom=.319,wspace=.34)
    for j,(ax,group,kind) in enumerate([(a,'A','log'),(b,'B','cubic')]):
        D=rows('refined_'+group,target=kind)
        for lab,desc,c,ls,m in [('plain','Ordinary',MUTED,':','x'),('step2','Binary split',PURPLE,'--','s'),('cubic','Cubic',TEAL,'-','o'),('log','Log',RUST,'-.','^')]:
            r=[z for z in D if z['style']==lab]
            ax.loglog(values(r,'n'),values(r,'holdout_risk_max'),c=c,ls=ls,marker=m,ms=3.5,label=desc)
        ax.set(xlabel='Incident photons',ylabel='Max. test RMSE' if j==0 else '',ylim=(.001,.45),xticks=[1e4,1e6,1e8,1e9])
        chart(ax,['(a)  A     Log target','(b)  B     Cubic target'][j])
    f.legend(*a.get_legend_handles_labels(),loc='lower center',ncol=4,fontsize=7.2,handlelength=2.25,columnspacing=1.25,handletextpad=.42,bbox_to_anchor=(.53,.015))
    finish(f,'finite_risk')
def calibration():
    f,(a,b)=plt.subplots(1,2,figsize=(5.66,2.61))
    f.subplots_adjust(left=.116,right=.982,top=.86,bottom=.319,wspace=.29)
    for j,(ax,name) in enumerate([(a,'nominal'),(b,'robust')]):
        t=rows('calibration_A',design='cubic',target='cubic',fit=name,count=10**9)
        for v,c,ls,m in [(0.,TEAL,'-','o'),(.005,OCEAN,':','s'),(.01,RUST,'--','^')]:
            q=[p for p in t if float(p['misroute'])==v]
            ax.plot(values(q,'delta_rho')*1000,values(q,'maximum_RMSE')*1e3,c=c,ls=ls,marker=m,ms=3.6,label=f'{v*100:g}% misrouted')
        ax.set(xlabel=r'Obscuration error ($10^{-3}$)',ylabel=r'Max. test RMSE ($10^{-3}$)' if j==0 else '',ylim=(4,26),xticks=[-5,-2.5,0,2.5,5])
        chart(ax,['(a)  Nominal fit','(b)  Six-condition fit'][j])
    f.legend(*a.get_legend_handles_labels(),loc='lower center',ncol=3,fontsize=7.2,handlelength=2.25,columnspacing=1.25,handletextpad=.42,bbox_to_anchor=(.53,.01))
    finish(f,'calibration',True)
if __name__=='__main__':
    swap()
    harmonics()
    fixed_risk()
    calibration()
