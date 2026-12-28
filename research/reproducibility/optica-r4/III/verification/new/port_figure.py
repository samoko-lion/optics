"""根据计算表绘制第三篇的双源对照。纵轴为每百万入射事件的期望计数差和等先验误判率。"""
from pathlib import Path
import numpy as np
import json
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.ticker import NullLocator
from photon_test import binary_error
import sys
paper=Path(__file__).resolve().parents[2]
folder=paper/'rebuilt'/'checks'/'R4' if '--recomputed' in sys.argv else paper/'evidence'/'R4'
destination=paper/'rebuilt'/'figures'
destination.mkdir(parents=True,exist_ok=True)
profile=np.loadtxt(folder/'slice.csv',skiprows=1,delimiter=',')
table=np.loadtxt(folder/'photon_test.csv',skiprows=1,delimiter=',')
data=json.loads((folder/'comparison.json').read_text(encoding='utf8'))
x=profile[:,0]
delta=profile[:,-1]*1.e6
ordinary,low=np.array(data['center_field']).T
n=np.unique(np.r_[np.logspace(4,6,101).round(),table[:,0]]).astype(int)
p=np.array([binary_error(i,ordinary.mean(),*low)[2] for i in n])
ink,gray,sea,rust='#1E3241','#576E7B','#006F77','#AD4621'
plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'equal-totals','font.family':'sans-serif',
    'font.sans-serif':['Arial','Liberation Sans','DejaVu Sans'],'font.size':9.5,'mathtext.fontset':'stix',
    'axes.labelcolor':ink,'text.color':ink,'axes.edgecolor':gray,'axes.linewidth':.7,
    'axes.spines.top':False,'axes.spines.right':False,'xtick.color':ink,'ytick.color':ink,
    'xtick.major.width':.65,'ytick.major.width':.65,'xtick.major.size':3,'ytick.major.size':3})
fig,(a,b)=plt.subplots(1,2,figsize=(8.3,3.00))
fig.subplots_adjust(left=.097,right=.966,wspace=.30,bottom=.204,top=.834)
for ax,title in zip((a,b),['(a)   Change across the image','(b)   Two-source discrimination']):
    ax.set_title(title,loc='left',fontsize=10.7,pad=10,fontweight='bold')
    ax.tick_params(pad=4)
a.axhline(0,color=gray,linestyle=(0,(2.8,2.5)),linewidth=1)
a.plot(x,delta,lw=1.8,color=sea)
a.plot(x,-delta,lw=1.6,color=rust,linestyle=(0,(5,2)))
a.set(xlim=(0,80),ylim=(-149,149),xlabel=r'Window center $x$ at $y=0$',ylabel=r'Hit difference per $10^6$ incident photons')
a.set_xticks([0,20,40,60,80])
a.set_yticks([-120,-60,0,60,120])
a.text(17,108,'Long wavelengths',va='center',color=rust)
a.text(17,-108,'Short wavelengths',va='center',color=sea)
a.text(73,40,'Both ports combined',va='center',ha='right',color=gray)
a.plot([70,71.5],[0,25],lw=.65,color=gray)
b.axhline(50,color=gray,linestyle=(0,(2.8,2.5)),linewidth=1)
b.plot(n,p*100,lw=1.65,color=sea)
b.plot(table[:,0],table[:,2]*100,'o',ms=4.4,mec=sea,mew=1.15,mfc='white',clip_on=False)
b.set_xscale('log')
b.xaxis.set_minor_locator(NullLocator())
b.set(xlim=(8800,1160000),ylim=(0,54),xlabel=r'Incident photons at the central window',ylabel='Error probability (%)')
b.set_yticks(np.arange(0,51,10))
b.set_xticks([1e4,1e5,1e6],labels=[r'$10^4$',r'$10^5$',r'$10^6$'])
b.text(9.4e5,46.7,'Port discarded',ha='right',va='top',color=gray)
b.text(8.3e4,30.6,'Port recorded',color=sea)
b.annotate(f'{table[-1,2]*100:.2f}%',xy=(1e6,100*p[-1]),xytext=(8.9e5,9.2),
           va='center',ha='right',color=sea,arrowprops={'arrowstyle':'-','color':sea,'lw':.8})
plt.rcParams['pdf.fonttype']=42
for ext in ('svg','png','pdf'):
    fig.savefig(destination/('ports.'+ext),dpi=320,facecolor='white')
plt.close(fig)
print('已从光学计算和条件二项分布生成第三篇的双源对照图。')
