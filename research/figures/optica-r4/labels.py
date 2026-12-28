"""第三篇。先作方窗判断，命中后才按 h(s) 条件分配一个互斥标签。"""
from model import *
def splitter(g,cx,cy):
    # 用半透明剖面表示概率分配。此符号不规定分光器件的实际光路。
    u,v=51,-31
    h=57
    x=cx-u/2-h;y=cy-v/2-h
    a,b,c,d=(x,y),(x+2*h,y),(x+2*h,y+2*h),(x,y+2*h)
    t=lambda p:(p[0]+u,p[1]+v)
    g.group('cube','逻辑分配器，图形只示意分流')
    g.poly([t(a),t(b),t(c),t(d)],'#E0EBEE','#708792',1.6)
    g.poly([a,t(a),t(b),b],'#E9F2F2','#597682',1.85)
    g.poly([c,b,t(b),t(c)],'#BDD5DB','#52717F',1.72)
    g.poly([a,b,c,d],'#E3EFF0',INK,1.75)
    g.poly([d,t(d),t(b),b],'#86B5B7','#4F8A91',1.45,.78)
    g.poly([a,b,d],'#D5EFEE',op=.85)
    g.poly([d,c,b],'#F3DDD1',op=.5)
    g.line([d,b],INK,2.6)
    g.line([t(a),t(d),t(c)],GREY,1.18,.77,'5 6')
    g.line([a,b,c,d,a],GREY,1.77)
    g.line([a,t(a),t(b),t(c),c],GREY,1.85)
    g.line([b,t(b)],INK,1.8)
    g.end()
def label():
    g=Page(1220,458,'One hit, one spectral label','For a given source point, the outcome is a hit at port 1, a hit at port 0, or a miss. These are three mutually exclusive records.')
    x=134;y=210;w=251
    cube=508;top=118;bottom=290;end=925;lost=412
    g.layer('square','01　平移方窗与示例中的命中、漏失位置')
    plane(g,'test',x,y,w)
    g.group('window-plane','入射单点的环形衍射响应',tr(x,y,scale=w/48))
    v=np.linspace(-24,24,481)
    R=np.hypot(v[None,:],v[:,None])
    H=kernel(.5,1,R)
    trace(g,H/H.max(),v,v,SLATE,[.001,.002,.0046,.007,.01,.015,.033,.065,.14,.26,.44,.76])
    window(g,0,0,15,.50)
    g.end()
    miss=xy(x,y,-6*w/48,17*w/48)
    g.circle(x,y,6.25,INK,'white',2.65)
    g.circle(*miss,5.5,'white',GREY,2.4)
    g.end()
    g.layer('hit','02　命中路径')
    g.line([(x+6,y),(229,y)],'white',5.7)
    g.arrow([(x+6,y),(cube-92,y)],INK,2.65,13.7)
    g.text(318,y-16,'Hit',24.7,INK)
    g.text(318,y+33,it('Q')+sub(it('p')),28.9,INK,math=True)
    g.end()
    g.layer('router','03　分光符号')
    splitter(g,cube,y)
    g.end()
    g.layer('branches','04　互斥的两个命中端口')
    for i,yy in enumerate([top,bottom]):
        c=[SEA,RUST][i];ink=[SEA_INK,RUST_INK][i]
        dy=-1 if i==0 else 1
        a=cube+82
        g.arrow([(a,y+dy*23),(728,yy),(end-61,yy)],c,2.85,14.6)
        g.text(774,yy-15,(it('h')+'('+it('s')+')') if i==0 else '1 − '+it('h')+'('+it('s')+')',28.3,ink,math=True)
        plane(g,'record-'+str(i),end,yy,95,.76,-.23,['#DAEFEB','#FAE6DB'][i],ink,4,False,1.5)
        g.group('event-'+str(i),'两面板的事件位置相同',tr(end,yy,.76,-.23))
        g.rect(-23,-23,46,46,'none',ink,1.68)
        g.circle(0,0,6.1,ink)
        g.end()
        g.text(1000,yy-5,'Port '+str(1-i),26.25,ink,'start')
        p=it('Q')+sub(it('p'))
        eq=it('h')+'('+it('s')+') '+p if i==0 else '[1 − '+it('h')+'('+it('s')+')] '+p
        g.text(1000,yy+29,eq,27.4,INK,'start',math=True)
    g.end()
    g.layer('miss','05　绕过分光的漏失')
    g.arrow([miss,(253,lost),(end-24,lost)],GREY,2.24,13,.94,'10 7')
    g.circle(end,lost,10,'white',GREY,2.55)
    g.text(1000,lost-4,'Miss',26.25,GREY,'start')
    g.text(1000,lost+28,'1 − '+it('Q')+sub(it('p')),27.4,INK,'start',math=True)
    g.end()
    g.layer('notes','06　分步名称')
    for i,s in [(x,'Square window'),(cube,'Spectral routing'),(1040,'One recorded outcome')]:g.text(i,29,s,26.5)
    g.end()
    g.save('03-Routing')
if __name__=='__main__':label()
