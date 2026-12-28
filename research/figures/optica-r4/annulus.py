"""第一篇。两种空间分布经同一环形光瞳传播，最后只有一个可平移方窗。"""
from model import *
def annular():
    key='01-Annulus'
    g=Page(1220,404,'Broadband imaging through an annular pupil','The two source components illuminate the same annular pupil. A single square window samples the sum of their diffracted intensities.')
    sy=215;left=122;right=1099;cx=610;side=245;zoom=side/64
    r=136;rho=.4
    g.layer('planes','01　物面和像面')
    plane(g,'source-base',left,sy,side)
    plane(g,'focal-base',right,sy,side)
    g.end()
    g.layer('aperture','02　透光环与中心遮挡')
    lens(g,'mask',cx,sy,r,rho,k=.58,m=-.19,depth=12)
    g.end()
    g.layer('guides','03　轴线与代表性光路')
    g.line([(219,sy),(514,sy)],LINE,1.6,.78,'10 7')
    g.line([(703,sy),(1003,sy)],LINE,1.6,.78,'10 7')
    for i,c in enumerate(['short','long']):
        u,v=(-7*zoom,-12*zoom) if i==0 else (7*zoom,12*zoom)
        a=xy(left,sy,u,v);b=xy(right,sy,u,v)
        g.group('rays-'+c,'短波示意光束' if not i else '长波示意光束')
        for sign in (-1,1):
            outer=(i==0 and sign==-1) or (i==1 and sign==1)
            interval=(.62,.90) if outer else (.475,.715)
            q=[(cx,sy+r*sign*t) for t in interval]
            for p in (a,b):ribbon(g,p,q,i,.95 if outer else .59)
            g.line(q,SEA if not i else RUST,1.1,.46)
        g.end()
    g.end()
    x,raw,F=annular_data()
    g.layer('components','04　两个谱分量的空间等值线')
    g.group('profile-coordinates','物方',tr(left,sy,scale=zoom))
    for i,(m,C) in enumerate(zip(raw,[C1,C2])):
        g.group('source-'+str(i),'归一化源形态')
        trace(g,m/m.max(),x,x,C,[.001,.023,.08,.18,.33,.52,.73,.905],[SEA,RUST][i])
        g.end()
    g.end();g.end()
    g.layer('integrated-image','05　强度和与平移方窗')
    g.group('image-coordinates','像方',tr(right,sy,scale=zoom))
    field=F[0]+F[1]
    levels=[.008,.014,.023,.035,.055,.09,.14,.22,.32,.47,.64,.82]
    trace(g,field/field.max(),x,x,SLATE,levels)
    window(g,-2,-1,22,.74)
    g.end();g.end()
    g.layer('labels','06　说明与数学标注')
    for pos,t in [(left,'Source plane'),(cx,'Annular pupil'),(right,'Focal plane')]:
        g.text(pos,29,t,26.2,INK)
    for i in [0,1]:
        y=112 if i==0 else 333
        sign=-1 if i==0 else 1
        color=SEA_INK if not i else RUST_INK
        g.text(319,y,it('s')+' = '+(it('L') if not i else '2'+it('L')),29,color,math=True)
        a=xy(left,sy,sign*7*zoom,sign*12*zoom)
        x1=405
        y1=a[1]+(sy+sign*r*.76-a[1])*(x1-a[0])/(cx-a[0])
        g.line([(362,y-8),(395,y-8),(x1,y1+sign*6)],color,1.3)
    g.text(cx,392,it('ρ')+' = 0.4',28,INK,math=True)
    g.text(901,112,it('D')+' + '+it('p'),28.5,INK,math=True)
    q=xy(right,sy,-13*zoom,-12*zoom)
    g.line([(943,104),(975,104),q],INK,1.53)
    g.circle(*q,3.35,INK)
    g.end()
    g.save(key)
if __name__=='__main__':annular()
