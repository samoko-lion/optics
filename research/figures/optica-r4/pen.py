"""分层矢量插图的几何基元。文本和曲线保持可编辑，图内不含任何光栅底图。"""
from pathlib import Path
from math import sin,cos,pi,sqrt,log
import html,json,os
import numpy as np
import resvg_py
ROOT=Path(__file__).resolve().parent
DST=ROOT/'figures'
DST.mkdir(exist_ok=True)
INK='#1E3241';GREY='#576E7B';LINE='#7F98A1';PALE='#CCD9DB'
SEA='#007B85';SEA_INK='#006771';SEA_WASH='#36B4B2'
RUST='#C4582F';RUST_INK='#AD4621';RUST_WASH='#F08B53'
FONT='Arial, Liberation Sans, sans-serif'
MATH='Times New Roman, Liberation Serif, serif'
def val(x):
    if isinstance(x,str):return x
    return ('%.4f'%x).rstrip('0').rstrip('.') if abs(x)>.00005 else '0'
def point(xy):return ' '.join(val(v) for v in xy)
def pts(seq):return ' '.join(point(x) for x in seq)
def esc(t):return html.escape(str(t),quote=True)
def blend(a,b,u):
    return '#'+''.join('%02x'%int(.5+int(a[i:i+2],16)*(1-u)+int(b[i:i+2],16)*u) for i in (1,3,5))
def it(t):return '<tspan font-family="'+MATH+'" font-style="italic">'+str(t)+'</tspan>'
def mi(t):return '<tspan font-family="'+MATH+'">'+str(t)+'</tspan>'
def sub(t):return '<tspan font-size="69%" dy="5">'+t+'</tspan><tspan dy="-5">&#8203;</tspan>'
class Page:
    def __init__(self,w,h,title,desc):
        self.w=w;self.h=h
        self.data=['<?xml version="1.0" encoding="UTF-8"?>',f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">','<title id="title">'+esc(title)+'</title>','<desc id="desc">'+esc(desc)+'</desc>']
        self.add('''<defs>
<pattern id="hatch" patternUnits="userSpaceOnUse" width="7" height="7" patternTransform="rotate(32)">
<path d="M0 0 V7" fill="none" stroke="#D7EAEE" stroke-width="1.55" stroke-opacity="0.34"/>
</pattern></defs>''')
        self.rect(0,0,w,h,'#FFFFFF')
    def add(self,v):self.data.append(v)
    def group(self,key,caption='',trans=None,layer=False,extra=''):
        self.add('<g id="'+key+'"'+(' inkscape:label="'+esc(caption)+'"' if caption else '')+(' inkscape:groupmode="layer"' if layer else '')+(' transform="'+trans+'"' if trans else '')+(' '+extra if extra else '')+'>')
    def end(self):self.add('</g>')
    def layer(self,k,t):self.group(k,t,layer=True)
    def circle(self,x,y,r,fc='none',sc='none',lw=0,op=1,more=''):
        self.add(f'<circle cx="{val(x)}" cy="{val(y)}" r="{val(r)}" fill="{fc}" stroke="{sc}" stroke-width="{val(lw)}" opacity="{val(op)}" {more}/>')
    def rect(self,x,y,w,h,fc='none',sc='none',lw=0,op=1,rx=0,extra=''):
        self.add(f'<rect x="{val(x)}" y="{val(y)}" width="{val(w)}" height="{val(h)}" rx="{val(rx)}" fill="{fc}" stroke="{sc}" stroke-width="{val(lw)}" opacity="{val(op)}" {extra}/>')
    def path(self,d,fc='none',sc='none',lw=0,op=1,extra=''):
        self.add(f'<path d="{d}" fill="{fc}" stroke="{sc}" stroke-width="{val(lw)}" opacity="{val(op)}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')
    def poly(self,arr,fc,sc='none',lw=0,op=1,more=''):
        self.path('M'+pts(arr)+'Z',fc,sc,lw,op,more)
    def line(self,arr,c=INK,w=1.5,o=1,dash=None,more=''):
        self.path('M'+pts(arr),'none',c,w,o,(' stroke-dasharray="'+dash+'" ' if dash else '')+more)
    def arrow(self,arr,c=INK,w=1.7,sz=9,o=1,dash=None):
        v=np.array(arr[-1],float)-arr[-2];v/=np.linalg.norm(v)
        u=np.array([-v[1],v[0]]);p=np.array(arr[-1],float)
        self.line([*arr[:-1],p-v*(sz*.58)],c,w,o,dash)
        self.poly([p,p-sz*v+.38*sz*u,p-.75*sz*v,p-sz*v-.38*sz*u],c,op=o)
    def text(self,x,y,t,size=26,c=INK,anchor='middle',bold=False,math=False,extra=''):
        self.add(f'<text x="{val(x)}" y="{val(y)}" font-family="{MATH if math else FONT}" font-size="{val(size)}" font-weight="{700 if bold else 400}" text-anchor="{anchor}" fill="{c}" {extra}>{t}</text>')
    def save(self,key):
        out='\n'.join(self.data+['</svg>'])+'\n'
        (DST/(key+'.svg')).write_text(out,encoding='utf-8')
        render(key,3520)
        (ROOT/'drafts').mkdir(exist_ok=True)
        (ROOT/'drafts'/(key+'.png')).write_bytes(resvg_py.svg_to_bytes(svg_string=out,width=self.w,background='#ffffff'))
        print('已由矢量母图生成高分辨率插图',key)
def render(key,width=3520,directory=None):
    d=DST if directory is None else Path(directory)
    png=resvg_py.svg_to_bytes(svg_path=str(d/(key+'.svg')),width=width,background='#ffffff',font_family='Arial')
    (d/(key+'.png')).write_bytes(png)
def tr(x,y,k=.74,m=-.265,scale=1):
    return 'matrix('+point([k*scale,m*scale,0,scale,x,y])+')'
def xy(x,y,u,v,k=.74,m=-.265):return x+k*u,y+m*u+v
def plane(g,key,x,y,side,k=.74,m=-.265,fill='#EDF3F4',edge='#657F8D',depth=6,tick=True,thin=1.6):
    h=side/2
    corners=[xy(x,y,u,v,k,m) for u,v in [(-h,-h),(h,-h),(h,h),(-h,h)]]
    def back(p):return p[0]-depth,p[1]-depth*.4
    g.group(key,'平面与边缘')
    g.poly([corners[0],back(corners[0]),back(corners[3]),corners[3]],'#90A9B2',edge,thin*.71)
    g.poly([corners[0],back(corners[0]),back(corners[1]),corners[1]],'#D2E2E4',edge,thin*.70)
    g.poly(corners,fill,edge,thin)
    g.group(key+'-local','平面坐标',tr(x,y,k,m))
    g.rect(-h+3,-h+3,side-6,side-6,sc='white',lw=1.35,op=.94)
    if tick:
        for j in [-1,1]:
            g.line([(j*h,0),(j*(h-9.4),0)],edge,1.66)
            g.line([(0,j*h),(0,j*(h-7))],edge,1.85)
    g.end();g.end()
def lens(g,key,x,y,r,rho=0.,k=.56,m=-.21,depth=11):
    # r 为通光半径，支架不计入通光半径。
    g.group(key,'光瞳与边缘材料')
    g.group(key+'-side','后缘',tr(x-depth,y-depth*.16,k,m))
    g.circle(0,0,r+9.5,'#A9BCC3',INK,1.6)
    g.circle(0,0,r+6.7,'none','#788F9C',1.2)
    g.end()
    g.group(key+'-face','孔径基面',tr(x,y,k,m))
    g.circle(0,0,r+9.5,'#405867',INK,2.1)
    g.circle(0,0,r+6.7,'none','#ACBFCA',1.1)
    g.circle(0,0,r,'#D0E8E9',INK,1.7)
    g.circle(3.6,0,r-4.3,'#E8F4F3','#85AFB5',1.3)
    g.circle(.6,0,r-1.5,sc='#FAFDFD',lw=1.6)
    for j in [0,pi/2,pi,3*pi/2]:
        g.line([((r+2)*cos(j),(r+2)*sin(j)),((r+8.7)*cos(j),(r+8.7)*sin(j))],'#F7FAFA',1.45)
    g.end()
    if rho:
        inner=r*rho
        g.group(key+'-stop','中心遮挡',tr(x,y,k,m))
        g.circle(0,0,inner,'#334C5C',INK,1.95)
        g.circle(0,0,inner-1,'url(#hatch)')
        g.circle(0,0,inner-3,sc='#B4C3CA',lw=1)
        g.end()
    g.end()
def ribbon(g,p,q,i,amp=1.,weight=1.):
    hi,lo=q
    edge,fill=(SEA,SEA_WASH) if i==0 else (RUST,RUST_WASH)
    g.poly([p,hi,lo],fill,op=.205*amp)
    mid=.5*(hi[1]+lo[1])
    g.poly([p,(hi[0],.5*mid+.5*hi[1]),(hi[0],.5*mid+.5*lo[1])],fill,op=.19*amp)
    for pair in (hi,lo):g.line([p,pair],edge,1.24*weight,.69*amp)
    g.line([p,(hi[0],mid)],edge,1.92*weight,.99*amp)
