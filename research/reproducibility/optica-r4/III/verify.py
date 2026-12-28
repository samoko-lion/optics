"""验证本包文件、数学证书和成像读数。输出只写入 rebuilt，原始记录保持只读。"""
from pathlib import Path
import subprocess,sys,hashlib,os,argparse
ROOT=Path(__file__).resolve().parent
BOOK='III'
def verify_hashes():
    n=0
    for line in (ROOT/'SHA256SUMS.txt').read_text('utf-8-sig').splitlines():
        digest,name=line.split('  ',1)
        p=(ROOT/name).resolve()
        if not p.is_relative_to(ROOT) or hashlib.sha256(p.read_bytes()).hexdigest()!=digest:
            raise RuntimeError('原始文件摘要不一致，请检查是否有意修改了 '+name)
        n+=1
    print('随包文件摘要通过，数量',n,flush=True)
def run(script,args=()):
    out=ROOT/'rebuilt'/'checks'
    out.mkdir(parents=True,exist_ok=True)
    print('开始核对',script,flush=True)
    env=os.environ.copy()
    for key in ['MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','NUMEXPR_NUM_THREADS']:env[key]='1'
    proc=subprocess.run([sys.executable,'-B','-X','utf8',str(ROOT/'verification'/(script+'.py')),*args],
                         env=env,cwd=ROOT,capture_output=True)
    (out/(script.replace('/','_')+'.txt')).write_bytes(proc.stdout+proc.stderr)
    if proc.returncode:
        print((proc.stdout+proc.stderr).decode('utf-8',errors='replace'))
        raise RuntimeError('核对未通过，请参阅分项日志 '+script)
    print('通过',script,flush=True)
def main():
    q=argparse.ArgumentParser(description='Optics 单篇论文复算')
    q.add_argument('mode',choices=['archive','core','full'],default='core',nargs='?',help='文件清单、核心证书或完整读数')
    if BOOK!='II':q.add_argument('--cave',type=Path,help='可选的 CAVE 完整压缩包路径')
    else:q.add_argument('--photons',action='store_true',help='从随机种子再次生成 1.8 亿个入射事件')
    cfg=q.parse_args()
    if cfg.mode=='archive':return verify_hashes()
    if sys.flags.optimize:raise RuntimeError('请使用默认解释模式，核查依赖断言。')
    if cfg.mode!='full' and (getattr(cfg,'photons',False) or getattr(cfg,'cave',None)):q.error('附加选项仅在 full 模式下生效')
    core={'I':['exact_checks','radii','fixed_check'],'II':['exact_checks','positive_pair','upper_certificate'],'III':['exact_checks','contact_check','double_check','harmonic_check']}
    core['I']+=['narrow','energy_bound']
    core['II']+=['mark_identity']
    for script in core[BOOK]:run(script)
    if cfg.mode=='full':
        if BOOK=='II':
            run('new/airy_mark')
            run('propagate')
            run('readout',['--photons'] if cfg.photons else [])
        else:
            run('fields',['--cave',str(cfg.cave.resolve())] if cfg.cave else [])
        if BOOK=='III':
            run('new/total_vs_field',['--real','--profile'])
            run('new/photon_test')
            run('new/other_count')
            run('mixtures')
            run('refit')
    if cfg.mode=='full' or BOOK=='I':
        import json,csv,math
        # 在不同数学库版本上仅比较数值，而非末位序列化格式。
        def same(a,b):
            if isinstance(b,dict):
                return a.keys()==b.keys() and all(same(a[k],v) for k,v in b.items())
            if isinstance(b,list):
                return len(a)==len(b) and all(same(u,v) for u,v in zip(a,b))
            if a==b:return True
            try:
                def num(x):return float(str(x).lstrip('[').split()[0].rstrip(']'))
                return math.isclose(num(a),num(b),rel_tol=1.e-8,abs_tol=1.e-11)
            except (ValueError,TypeError,IndexError):return False
        def read_table(p):
            if p.suffix=='.json':return json.loads(p.read_text(encoding='utf8'))
            with p.open(encoding='utf-8-sig') as src:return list(csv.reader(src))
        for sample in (ROOT/'evidence'/'R4').glob('*'):
            dest=ROOT/'rebuilt'/'checks'
            if BOOK!='I':dest=dest/'R4'
            if not same(read_table(dest/sample.name),read_table(sample)):
                raise ArithmeticError('第四版计算与归档不一致 '+sample.name)
            print('第四版数据复核通过',sample.name,flush=True)
    print('全部所选复算通过。分项记录在 rebuilt/checks 目录。')
if __name__=='__main__':main()
