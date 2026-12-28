"""以三个矢量分层文件组合一张连续阅读图，保留全部轮廓坐标。"""
from pathlib import Path
import re,resvg_py
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parent
def make():
    keys=['01-Annulus','02-Airy','03-Routing']
    top=28;W=1312
    pages=[]
    for i,name in enumerate(keys):
        s=(ROOT/'figures'/(name+'.svg')).read_text('utf8')
        x=ET.fromstring(s)
        h=int(x.attrib['height']);w=int(x.attrib['width'])
        s=s[s.index('<defs>'):s.rindex('</svg>')]
        s=s.replace('id="','id="'+name+'-').replace('url(#hatch)','url(#'+name+'-hatch)')
        if i:pages.append('<path stroke="#CBD7DB" stroke-width="1.5" d="M33 '+str(top-33)+' H1279"/>')
        pages.append(f'<g id="article-{i+1}" transform="translate({(W-w)/2} {top})">'+s+'</g>')
        top+=h+66
    H=top-37
    content=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="white"/>'+''.join(pages)+'</svg>'
    d=ROOT/'rebuilt'/'overview';d.mkdir(parents=True,exist_ok=True)
    f=d/'Optics-Mechanisms.svg'
    f.write_text(content,encoding='utf8')
    f.with_suffix('.png').write_bytes(resvg_py.svg_to_bytes(svg_string=content,width=2380,background='#fff'))
if __name__=='__main__':make()
