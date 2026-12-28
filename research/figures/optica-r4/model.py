"""衍射点响应和强度场。闭合等值线是矢量路径，按各自的标量场作图。"""
from pen import *
from scipy.signal import fftconvolve
from scipy.special import j1
import contourpy
def kernel(rho,s,r):
    u=r/(2*s)
    w=np.divide(j1(u)-rho*j1(rho*u),u,out=np.full_like(u,(1-rho**2)/2,dtype=float),where=u!=0)
    return w*w/(4*pi*s*s*(1-rho*rho))
def trace(g,z,x,y,inks,levels,edge=None,lw=.23):
    ctr=contourpy.contour_generator(x=x,y=y,z=z,fill_type='OuterOffset')
    for j,(th,col) in enumerate(zip(levels,inks,strict=True)):
        vs,indices=ctr.filled(th,1.05)
        paths=[]
        for pos,index in zip(vs,indices):
            for p,q in zip(index[:-1],index[1:]):
                arr=pos[p:q]
                if len(arr)<4:continue
                paths.append('M'+' '.join(f'{u:.3f},{v:.3f}' for u,v in arr)+'Z')
        if paths:
            g.path(''.join(paths),col,edge if edge and j in (0,3,6) else 'none',lw if edge else 0,1,
                   'fill-rule="evenodd" data-level="'+val(th)+'"')
def source(xx,yy,i):
    dx=xx-[-7.,7.][i];dy=yy-[-12.,12.][i]
    theta=(-.82,.67)[i]
    u=cos(theta)*dx+sin(theta)*dy
    v=-sin(theta)*dx+cos(theta)*dy
    a,b=[(10,5.8),(10.2,6.6)][i]
    t=(u/a)**2+(v/b)**2
    return np.maximum(0,1-t)**3*4/(pi*a*b)
def annular_data(n=640):
    xx=np.linspace(-32,32,n+1)
    dx=xx[1]-xx[0]
    X,Y=np.meshgrid(xx,xx)
    R=np.hypot(np.linspace(-64,64,n*2+1)[:,None],np.linspace(-64,64,n*2+1))
    raw=[source(X,Y,j) for j in range(2)]
    F=[fftconvolve(kernel(.4,s,R),raw[j],mode='valid')*dx**2*.5 for j,s in enumerate([1,2])]
    return xx,raw,F
C1=['#D0E9EB','#A4D6D8','#73C2C4','#4BB0B6','#2999A4','#108392','#006F7D','#085061']
C2=['#FAE1D2','#F6CCAF','#F2AF87','#EC9267','#E77B4B','#D96231','#BF4A20','#96381B']
SLATE=['#DFE7EB','#CEDDE3','#BCCFDB','#ABC2CF','#94AFBF','#829EAF','#6F90A2','#567C91','#40647B','#30546B','#213F57','#142F44']
def window(g,x,y,a,width=.7):
    g.rect(x-a/2,y-a/2,a,a,sc='white',lw=width*2.12)
    g.rect(x-a/2,y-a/2,a,a,sc=INK,lw=width)
