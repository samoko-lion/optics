"""第二篇。相同的入射点、同一仪器、两种尺度的单色响应与整段连续积分。"""
from model import *
from scipy.special import roots_legendre
def aperture_point(s):return 1/(1+s),s/(1+s)
def component(X,Y,s):
    gain,shift=aperture_point(s)
    return gain*kernel(0.,s,np.hypot(X-shift,Y))
def broadband(X,Y,n=64):
    # 用 t=1/s 的均匀分布，避免把两端点的图误用为双谱线的总和。
    t,w=roots_legendre(n)
    return sum(.5*a*component(X,Y,2/(3+z)) for z,a in zip(t,w,strict=True))
def plate_field(g,key,x,y,side,mode,frame=.76,tilt=-.265):
    v=np.linspace(-16.,16.,361)
    X,Y=np.meshgrid(v,v)
    if mode=='integral':
        f=broadband(X,Y)
        C=SLATE
    else:
        f=component(X,Y,.5 if mode=='short' else 1.)
        hues=C1 if mode=='short' else C2
        C=[blend('#EDF3F4',hues[0],.48),hues[0],blend(hues[0],hues[1],.54),hues[1],blend(hues[1],hues[2],.64),*hues[2:],blend(hues[-1],INK,.38)]
    # 保留衍射暗环。不同单色板分别以自身峰值归一，传输率由数字单列。
    g.group(key,'强度等值带',tr(x,y,frame,tilt,side/32))
    levels=[.0007,.0016,.003,.005,.009,.015,.032,.073,.16,.31,.54,.81]
    trace(g,f/f.max(),v,v,C,levels)
    if mode=='integral':window(g,1,-.5,9.7,.40)
    g.end()
def airy():
    key='02-Airy'
    g=Page(1250,549,'Two spectral scales in a single Airy imager',
        'A fixed incident point produces two illustrative Airy responses. The final field integrates the full continuous spectrum. Displacement rulers are magnified independently of the maps.')
    src=89;cx=320;out=647;end=1116;mid=277
    rows=[153,411]
    g.layer('base','01　物点与各幅强度图的坐标平面')
    for j,y in enumerate(rows):
        plane(g,'entrance-'+str(j),src,y,137,k=.78,m=-.28)
    plane(g,'sum-plane',end,mid,244,k=.76,m=-.265)
    g.end()
    g.layer('pupils','02　同一清孔的单色分解')
    for j,y in enumerate(rows):lens(g,'clear-'+str(j),cx,y,80,0.,.535,-.16,9.)
    g.end()
    g.layer('guides','03　两种波长的方向示意')
    for j,y in enumerate(rows):
        c=[SEA,RUST][j]
        gain,d=aperture_point([.5,1.][j])
        p1=xy(out,y,d*156/32,0,.76,-.265)
        # 同一孔径，入射代表线从原点发出，出射代表线指向配准后的峰值位置。
        for sign in [-1,1]:
            arc=[(cx,y+sign*a) for a in (19.,56.)]
            ribbon(g,(src,y),arc,j,.86)
            ribbon(g,p1,arc,j,.91)
        g.line([(src,y),(cx,y),p1],c,1.7,.78)
        for u,v in [((0,-11),(0,11)),((-12,0),(12,0))]:
            g.line([xy(src,y,*w,.78,-.28) for w in (u,v)],INK,1.57)
        g.circle(src,y,6.12,c,'white',1.85)
    g.end()
    g.layer('single-scale','04　两个端点的单色响应')
    # 在二维强度图前终止示意光线，避免将线条误读为衍射结构。
    for j,y in enumerate(rows):
        plane(g,'response-surface-'+str(j),out,y,156,k=.76,m=-.265)
    for j,y in enumerate(rows):plate_field(g,'airy-'+str(j),out,y,156,['short','long'][j])
    g.end()
    g.layer('integral','05　连续宽带积分后的方窗')
    plate_field(g,'continuous',end,mid,244,'integral')
    # 仅把最后一面视为观测。积分汇集整段谱，省略号代表所有中间尺度。
    for j,y in enumerate(rows):
        h=1 if j==0 else -1
        g.path('M'+point((723,y))+' H758 Q771 '+val(y)+' 780 '+val(y+13*h)+' L'+point((857,mid)),sc=GREY,lw=2.14)
    for y in (mid-16,mid,mid+16):g.circle(750,y,2.9,LINE)
    g.circle(857,mid,4.2,GREY)
    g.arrow([(857,mid),(1009,mid)],GREY,2.25,13.7)
    g.end()
    g.layer('rulers','06　位移的单独放大标尺')
    for j,y in enumerate(rows):
        c=[SEA_INK,RUST_INK][j]
        yb=y+116;zero=515
        d=aperture_point([.5,1][j])[1]
        g.line([(zero,yb-7),(zero,yb+7)],c,1.6)
        g.line([(zero,yb),(zero+90,yb)],PALE,1.5)
        g.arrow([(zero,yb),(zero+180*d,yb)],c,2.32,11)
        g.text(621,yb+7.2,it('d')+sub('1')+' = '+['1/3','1/2'][j],26.4,c,'start',math=True)
    g.end()
    g.layer('labels','07　标注和测量条件')
    for x,v in [(src,'Point source'),(cx,'Clear pupil'),(out,'Airy response'),(end,'Broadband image')]:g.text(x,29,v,26.2,INK)
    for j,y in enumerate(rows):
        col=[SEA_INK,RUST_INK][j]
        g.text(src,y+123,it('s')+' = '+['1/2','1'][j],27.8,col,math=True)
        g.text(cx,y+123,it('η')+' = '+['2/3','1/2'][j],27.8,col,math=True)
    g.text(923,250,'∫ '+it('q')+'('+it('s')+') '+it('I')+sub(it('s'))+' d'+it('s'),26.2,INK,math=True)
    g.end()
    g.save(key)
if __name__=='__main__':airy()
