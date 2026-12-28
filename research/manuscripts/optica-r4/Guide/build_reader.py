"""从三份正文和英文导读建立可独立分享的阅读册。保留每篇的公式与参考文献跳转。"""
from pathlib import Path
import fitz,subprocess,sys,shutil,re
ROOT=Path(__file__).resolve().parent
TEMP=ROOT/'rebuilt'
BOOKS=['I','II','III']
NAMES=['Can a pupil reveal','Which tilt belongs','Why keep two images']
TOPICS=[
    [('section.2','Two optical thresholds'),('subsection.2.3','Comparing pupils by mean energy'),('section.3','Finitely many positions'),('section.4','Photon counts and precision')],
    [('section.2','Which covariance?'),('section.3','Moments from the Airy cusp'),('section.5','A fixed instrument'),('subsection.5.5','Measuring the missing correlation'),('section.7','Full-plane photon sampling')],
    [('subsection.2.1','Equal totals, different images'),('section.3','Minimum numbers of hit types'),('section.5','Recovery of the full source'),('section.7','Finite designs'),('section.8','A fixed photon budget')]]
def number_table(offsets):
    t='\n'.join(r'\newcommand{\page'+b+'}{p.~'+str(n+1)+'}' for b,n in zip(BOOKS,offsets))
    (TEMP/'numbers.tex').write_text(t,encoding='utf8')
def front(offsets):
    number_table(offsets)
    shutil.copyfile(ROOT/'reader.tex',TEMP/'reader.tex')
    r=subprocess.run(['tectonic','--untrusted','--keep-logs','reader.tex'],cwd=TEMP,capture_output=True)
    if r.returncode:
        (TEMP/'编译记录.txt').write_bytes(r.stdout+r.stderr)
        raise RuntimeError('导读编译失败，请参阅编译记录。')
    return fitz.open(TEMP/'reader.pdf')
def grab(a,p):
    loc=fitz.Point(*p['to'])*a[p['page']].transformation_matrix
    return p['page'],loc
def main():
    TEMP.mkdir(parents=True,exist_ok=True)
    if '--rebuilt' in sys.argv:
        articles=[fitz.open(ROOT.parent/'rebuilt'/b/'Article'/'article.pdf') for b in BOOKS]
    else:
        articles=[fitz.open(ROOT.parent/b/f'Optics-{b}-R4-Article.pdf') for b in BOOKS]
    titles=[]
    for b in BOOKS:
        s=(ROOT.parent/b/'Article/article.tex').read_text(encoding='utf8')
        titles.append(re.search(r'\\title\{([^}]+)\}',s)[1])
    offsets=[1+sum(len(t) for t in articles[:j]) for j in range(3)]
    cover=front(offsets)
    if len(cover)!=1:
        offsets=[v+len(cover)-1 for v in offsets]
        cover.close()
        cover=front(offsets)
    result=fitz.open()
    result.insert_pdf(cover,links=False)
    marks=[[1,'What survives broadband diffraction?',1]]
    nlinks=0
    for i,(article,base) in enumerate(zip(articles,offsets)):
        result.insert_pdf(article,links=False)
        pos=article.resolve_names()
        marks.append([1,BOOKS[i]+'   '+titles[i],base+1])
        for label,title in TOPICS[i]:
            n,d=grab(article,pos[label])
            marks.append([2,title,base+1+n,max(0,d.y-6)])
        for p in article:
            new=result[base+p.number]
            for link in p.get_links():
                if link['kind']==fitz.LINK_URI:
                    spec=dict(kind=fitz.LINK_URI,uri=link['uri'])
                elif link['kind']==fitz.LINK_NAMED:
                    n,d=grab(article,pos[link['nameddest']])
                    spec=dict(kind=fitz.LINK_GOTO,page=base+n,to=d)
                elif link['kind']==fitz.LINK_GOTO:
                    spec=dict(kind=fitz.LINK_GOTO,page=base+link['page'],to=link['to'])
                else:
                    raise ValueError('正文存在未能定位的链接。')
                spec['from']=link['from']
                new.insert_link(spec)
                nlinks+=1
        # 导读主题跳转至相应文章的第一页。
        for p in cover:
            hits=p.search_for(NAMES[i])
            if not hits:continue
            hit=hits[0]
            result[p.number].insert_link({'kind':fitz.LINK_GOTO,'page':base,'to':fitz.Point(0,0),
                'from':fitz.Rect(62,hit.y0-2,p.rect.width-62,hit.y1+3)})
            nlinks+=1
            break
        else:
            raise ValueError('找不到导读中的文章标题 '+BOOKS[i])
    result.set_toc(marks,collapse=2)
    result.set_metadata(dict(title='What survives broadband diffraction? | Three articles, revision 4',author='Internal research draft',subject='Article texts with a short guide. Proof and computation supplements are in the individual volumes.'))
    content=result.tobytes(garbage=3,deflate=True)
    result.close()
    with fitz.open(stream=content,filetype='pdf') as again:
        for i,(article,base) in enumerate(zip(articles,offsets)):
            for p in article:
                if p.get_text()!=again[base+p.number].get_text():
                    raise ValueError('合订后论文文字不一致 '+BOOKS[i])
        jumps=[x for p in again for x in p.get_links()]
        if len(jumps)!=nlinks or any(x['kind']==fitz.LINK_GOTO and not 0<=x['page']<len(again) for x in jumps):
            raise ValueError('阅读册链接未能完整保留。')
        print('三篇正文阅读册已生成，页数',len(again),'正文起始页',[i+1 for i in offsets],'保留链接',nlinks)
    (TEMP/'Optics-R4-Reader.pdf').write_bytes(content)
    for doc in [cover,*articles]:doc.close()
if __name__=='__main__':main()
