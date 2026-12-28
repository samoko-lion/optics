"""阅读版科研制图的共用数值读取与绘制函数。"""
from pathlib import Path
import io,csv,json,math,os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import colors,cm,ticker
from matplotlib.lines import Line2D
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'evidence'
INK='#102e41'
OCEAN='#146488'
RUST='#bb4f29'
TEAL='#097d70'
PURPLE='#734b85'
MUTED='#4e6673'
FAINT='#d9e3e7'
COOL=LinearSegmentedColormap.from_list('field',['#061829','#14365c','#126482','#2a9d93','#8dcaa7','#e9e098','#fff9dc'])
DIFF=LinearSegmentedColormap.from_list('difference',['#0e3879','#2d73a9','#95cedc','#fbfaf7','#f0c596','#d06532','#902122'])
MAP=LinearSegmentedColormap.from_list('magnitude',['#fff8e8','#f5cd77','#ea8947','#be4931','#7d1933','#380f2f'])
plt.rcParams.update({'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans','font.size':8.5,
 'xtick.labelsize':7.4,'ytick.labelsize':7.4,'axes.titlesize':8.3,'axes.titleweight':'bold','axes.titlepad':5,
 'axes.labelsize':8.1,'axes.labelpad':2.5,'legend.fontsize':7.2,'legend.frameon':False,
 'lines.linewidth':1.35,'xtick.major.width':.55,'ytick.major.width':.55,'xtick.major.size':2.6,'ytick.major.size':2.6,
 'axes.edgecolor':'#889ca7','axes.linewidth':.62,'xtick.color':MUTED,'ytick.color':MUTED,
 'axes.labelcolor':INK,'text.color':INK,'axes.titlecolor':INK,'axes.spines.right':False,'axes.spines.top':False,
 'pdf.fonttype':42,'ps.fonttype':42,'savefig.dpi':420})
def data(name):
    return np.load(DATA/(name+'.npz'),allow_pickle=False)
def js(name):
    return json.loads((DATA/(name+'.json')).read_text('utf8'))
def rows(name,**kwargs):
    with (DATA/(name+'.csv')).open(encoding='utf-8-sig') as f:
        return [r for r in csv.DictReader(f) if all(r[k]==str(q) for k,q in kwargs.items())]
def values(v,key):
    return np.array([float(r[key]) for r in v])
def ticknum(a,fmt='{x:g}'):
    a.set_major_formatter(ticker.StrMethodFormatter(fmt))
def chart(a,title,axis='y'):
    a.set_title(title,loc='left')
    a.set_axisbelow(True)
    a.grid(axis=axis,lw=.46,c=FAINT)
def plate(a,z,heading,scale,limits,cmap=COOL,origin='lower',ticks=None,stretch=None):
    lo,hi=limits
    scale_map=colors.Normalize(lo,hi) if stretch is None else colors.AsinhNorm(linear_width=stretch,vmin=lo,vmax=hi)
    q=a.imshow(z,cmap=cmap,norm=scale_map,origin=origin,interpolation='nearest')
    a.set_title(heading,loc='left')
    a.set_xticks([]);a.set_yticks([])
    for p in a.spines.values():p.set_visible(False)
    b=a.inset_axes([0.,-.078,1.,.040])
    cb=a.figure.colorbar(q,cax=b,orientation='horizontal')
    cb.outline.set_visible(False)
    if ticks is None:ticks=[lo,0,hi] if lo<0 else [0,hi/2,hi]
    cb.set_ticks(ticks)
    b.xaxis.set_major_formatter(ticker.FuncFormatter(lambda val,i: ('0' if abs(val)<1.e-13 else f'{val:.3g}').replace('-','−')))
    b.tick_params(labelsize=6.8,length=1.4,pad=1.6)
    b.set_xlabel(scale,fontsize=7.4,labelpad=1.1)
def finish(f,stem,supp=False):
    path=ROOT/'rebuilt'/'figures'/(stem+'.pdf')
    path.parent.mkdir(parents=True,exist_ok=True)
    f.savefig(path,bbox_inches='tight',pad_inches=.035,metadata={'Title':stem,'Creator':'Matplotlib','CreationDate':None,'ModDate':None})
    plt.close(f)
    print('由随包原表写出科研图',path.name)
