"""只读手工编辑后的 SVG，渲染成 PNG。加 --formulas 则从数学模型另生成一套 SVG 和 PNG。"""
from pathlib import Path
import argparse,sys,shutil,subprocess
import resvg_py
ROOT=Path(__file__).resolve().parent
def renderall(folder,out,width):
    out.mkdir(parents=True,exist_ok=True)
    for src in sorted(folder.glob('*.svg')):
        data=resvg_py.svg_to_bytes(svg_path=str(src),width=width,background='#ffffff',font_family='Arial')
        (out/(src.stem+'.png')).write_bytes(data)
        print('已渲染手工母图',src.name,'宽度',width)
def regenerate():
    # 独立复制计算程序，以免覆盖用户随后在矢量软件中进行的改动。
    d=ROOT/'rebuilt'/'from-calculation'
    d.mkdir(parents=True,exist_ok=True)
    for p in ['model','pen','annulus','airy','labels','verify_model']:shutil.copyfile(ROOT/(p+'.py'),d/(p+'.py'))
    for script in ('annulus','airy','labels','verify_model'):
        subprocess.run([sys.executable,'-B','-X','utf8',script+'.py'],cwd=d,check=True)
if __name__=='__main__':
    p=argparse.ArgumentParser(description='科研 SVG 的重绘与渲染')
    p.add_argument('--formulas',action='store_true',help='从公式和几何参数重新生成，不覆盖原件')
    p.add_argument('--width',type=int,default=3520,help='PNG 宽度，以像素为单位')
    args=p.parse_args()
    if args.formulas:regenerate()
    else:renderall(ROOT/'figures',ROOT/'rebuilt'/'rendered',args.width)
