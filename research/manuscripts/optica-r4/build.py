"""编译三篇独立文稿。每个入口各用一份 LaTeX 源文件，按目录分别处理，互不依赖。"""
from pathlib import Path
import subprocess,sys,re,json,os
ROOT=Path(__file__).resolve().parent
KINDS={'Integrated':('paper','Unified'),'Article':('article','Article'),'Supplement':('supplement','Supplement-1')}
BOOKS=['I','II','III']
def generate(b,k):
    fn,v=KINDS[k]
    src=ROOT/b/k
    dest=ROOT/'rebuilt'/b/k
    dest.mkdir(parents=True,exist_ok=True)
    print('开始编译',b,k,flush=True)
    cmd=['tectonic','--untrusted','--keep-logs','--keep-intermediates','--outdir',str(dest),fn+'.tex']
    r=subprocess.run(cmd,cwd=src,capture_output=True)
    t=(r.stdout+r.stderr).decode('utf8',errors='replace')
    (dest/'编译记录.txt').write_text(t,encoding='utf8')
    if r.returncode or not (dest/(fn+'.pdf')).is_file():
        print(t[-1800:])
        raise RuntimeError('未能完成编译 '+b+' '+k)
    log=(dest/(fn+'.log')).read_text(encoding='utf8',errors='replace')
    issues=[l for l in log.splitlines() if re.search(r'undefined (references|citations)|Missing character:|multiply defined|(?:reference|citation) .+undefined|duplicate destination|destination with the same identifier',l,re.I)]
    if issues:raise RuntimeError('有未解决的引用或命名冲突 '+str(issues[:12]))
    print('已编译',b,k,flush=True)
def run():
    bs=[s for s in sys.argv[1:] if s in BOOKS] or BOOKS
    ks=[s for s in sys.argv[1:] if s in KINDS] or list(KINDS)
    for k in ks:
        for b in bs:generate(b,k)
    from navigation import finish
    for k in ks:
        for b in bs:finish(b,k)
if __name__=='__main__':run()
