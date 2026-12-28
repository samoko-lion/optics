"""按 TeX 实际锚点建立卷内导航。只加入 PDF 大纲，保留正文、附录、公式和参考文献原有跳转。"""
import re
from pathlib import Path
import fitz
ROOT=Path(__file__).resolve().parent
DATA={'Integrated':('paper','Unified'),'Article':('article','Article'),'Supplement':('supplement','Supplement-1')}
# 按对应的正文、附录 A、附录 B 和附录 C 编排。
THEMES={
'I':[
('正文　环形孔径的两条光谱阈值','问题与测量条件|连续观测能确定哪些量|有限探测位置与歧义直径|误差怎样随光子数变化|讨论'),
('附录 A　光学分离与两条阈值','方窗与光学零场|同一观测的两种延拓|截断传递函数的伴随算子|两圆盘截止恰好相接|混合交叠的 Mellin 构造|完整分类与端点消失阶|分离谱段与点源对照|证明的适用边界'),
('附录 B　有限探测与光子风险','两种测量资源|有限个精确均值|已知点源|统计逼近与对偶|允许自适应策略的风险界|固定有界扫描下的慢收敛|谱带端点接近阈值|统计结果的适用范围'),
('附录 C　正源、数值核算与孔径选择','同场源与光谱差距|窗口传播和空间模板|从阈值向窄带移动|已知点源与有限位置表|空间支撑半径的影响|固定波段和支撑时选择孔径')],
'II':[
('正文　Airy 成像中的源协方差','校正倾角需要什么信息|源、观测和目标|从 Airy 尖点读取矩|相同观测的光源|固定仪器能隐藏多大差异|外部观测能改变什么|全焦面入射协方差估计|讨论'),
('附录 A　外部信息与谱隙闭合','可以从图像中去掉什么|完整外部轮廓|任意固定阶外部矩|已知谱带收窄时的光子数|自适应观测下界'),
('附录 B　相容协方差的取值范围','固定谱边缘的极值问题|由弦线得到显式上界|共同相位的偶极扰动|两组正源的谱函数|单位圆盘内的均匀中点|随颜色变化的中点|小支撑怎样限制原反例|不等式的核验'),
('附录 C　严格界、光子抽样与附加端口','目标量与两条计算路径|所有平移圆盘内的正源对|连续源域上的上界|三组源的光学传播|全焦面坐标估计|一个额外标签恢复协方差')],
'III':[
('正文　宽带成像的最少光谱标签数','为什么保留两幅端口图像|一个标签测量了什么|三类分光的精确最低代价|解析分光与双阈值重合|一个不规则标签与全源辨识|有限截断以后|固定光子数下的有限设计|指定测试集上的误差比较|讨论'),
('附录 A　最少标签数与双阈值例外','分离解析概率与光学分支|有限幂和之比|有限分段的确定性分配|相反端点的平坦性'),
('附录 B　全源辨识与有限光谱分辨率','两端口场与两个例子|有限测度的 Abel 唯一性|固定截断的不可见扰动|截断误差与统计行为|指定目标误差的充分预算|线性目标的双侧风险界|需要多少谱层级和空间位置|有限解析标签的精确阈值'),
('附录 C　端口对照与光子计数','两种指定设计|方窗场与特殊概率|谐波误差的离网核算|有限预算的固定估计器|标定误差敏感性|同一图像、相同端口总量的正源对')]}
DETAILS={
'I':{'2.1':'光谱信息从哪里进入','2.3':'两种孔径的平均能量歧义','2.4':'两组同场正源','C.6.1':'窄带四次方上界','C.6.2':'两倍波段的严格排序'},
'II':{'5.2':'正源与反向倾角','5.4':'物理拉伸的含义','5.5':'用第二端口补回缺失项','C.6.1':'矩阵恢复公式','C.6.2':'端点弦线和校准容差','C.6.3':'均匀中点正源对核算'},
'III':{'2.1':'同总量端口的空间差异','4.2':'两组相反的分光排序','A.1.2':'移动分母的消去','A.1.3':'从分离到正源对','A.2.2':'保持支撑宽度','B.2.2':'奇异测度的处理','C.6.1':'混合权重和光学比较','C.6.2':'中央方窗的两源判别'}}
ITEMS={
'I':{'st-M-Theorem-1':'定理 1　两条阈值','st-M-Theorem-2':'定理 2　有限读出','st-M-Theorem-3':'定理 3　允许选择方窗位置','mechanism':'图 1　同一方窗的两种光谱成分','phase':'图 2　两条阈值与开区间','contactimages':'图 3　同图光源的光谱与端口变化','pointgrid':'图 4　已知点源的两组光谱'},
'II':{'st-M-Theorem-1':'定理 1　协方差的充要条件','st-M-Corollary-1':'推论 1　全部可恢复权重','st-M-Theorem-2':'定理 2　固定仪器的初等界','st-M-Proposition-1':'命题 1　严格的双侧界','st-M-Theorem-3':'定理 3　外部信息','mechanism':'图 1　衍射、透过与色散','shape':'图 2　仿射权重与位移残差','airypair':'图 3　同图光源与标记对照','airyrecover':'图 4　全焦面光子估计'},
'III':{'st-M-Theorem-1':'定理 1　新增命中类型的最低数量','st-M-Theorem-2':'定理 2　全源辨识与不可辨识','st-M-Theorem-3':'定理 3　风险与有限设计','mechanism':'图 1　一枚光子的三种记录','equalports':'图 2　同一分光器的两源判别','counts':'图 3　两种分光的优势区域','examples':'图 4　珠子与花朵的读数差','empiricalrisk':'图 5　固定预算的误差比较'}}
def finish(b,k):
    fn,version=DATA[k]
    dest=ROOT/'rebuilt'/b/k
    t=(ROOT/b/k/(fn+'.tex')).read_text('utf8').replace(r'\phantomsection','')
    s=(dest/(fn+'.aux')).read_text('utf8')
    pdf=fitz.open(dest/(fn+'.pdf'))
    anchors=pdf.resolve_names()
    label={a:(int(n),key) for a,n,key in re.findall(r'\\newlabel\{([^}]+)\}\{\{.*?\}\{(\d+)\}\{.*?\}\{([^{}]+)\}\{\}\}',s)}
    source=set(re.findall(r'\\label\{([^}]+)\}',t))
    if not source<=label.keys():raise ValueError('章节定位不完整 '+str(source-label.keys()))
    def point(tag):
        number,key=label[tag]
        loc=anchors.get(key)
        if loc is None:raise ValueError('没有目标锚点 '+tag)
        idx=loc['page']
        if idx+1!=number:raise ValueError('页号与锚点指向不一致 '+tag)
        xy=fitz.Point(*loc['to'])*pdf[idx].transformation_matrix
        return [number,max(0,xy.y-6)]
    toc=[]
    title=re.search(r'\\(?:hypersetup)\{pdftitle=\{([^}]+)\}',t)[1]
    for i,(topic,targets) in enumerate(THEMES[b]):
        if (not i and k=='Supplement') or (i and k=='Article'):continue
        a='MABC'[i]
        prefix=a+'.' if i else ''
        first=[1,0] if not i else point('sec-'+a)
        if k!='Integrated':
            topic=title if not i else 'Appendix '+a+'   '+re.search(r'\\section\{(.+?)\}\\label\{sec-'+a+r'\}',t)[1]
        toc.append([1,topic,*first])
        entries=[]
        for n,labeltext in enumerate(targets.split('|'),1):
            num=prefix+str(n)
            if k!='Integrated':
                labeltext=re.search(r'\\(?:sub)?section\{(.+?)\}\\label\{sec-'+re.escape(num)+r'\}',t)[1]
            entries.append([2,num+'   '+labeltext,*point('sec-'+num)])
        if k=='Integrated':
            for num,detail in DETAILS[b].items():
                if (i and num.startswith(prefix)) or (not i and num[0].isdigit()):
                    entries.append([2,num+'   '+detail,*point('sec-'+num)])
            if not i:
                for tag,head in ITEMS[b].items():entries.append([2,head,*point(tag)])
        entries.sort(key=lambda x:(x[2],x[3]))
        toc.extend(entries)
    found=[(p.number+1,r.y0) for p in pdf for r in p.search_for('References') if p.number>=len(pdf)//2]
    if not found:raise ValueError('未检索到文献表。')
    toc.append([1,'参考文献' if k=='Integrated' else 'References',found[-1][0],max(0,found[-1][1]-10)])
    pdf.set_toc(toc,collapse=1)
    raw=pdf.tobytes(garbage=3,deflate=True)
    with fitz.open(stream=raw,filetype='pdf') as d:
        if len(d)!=len(pdf) or d.get_toc()!=[x[:3] for x in toc]:raise RuntimeError('大纲重建失败')
        for a,z in zip(pdf,d):
            if a.get_text()!=z.get_text():raise RuntimeError('原文内容不一致')
        names=d.resolve_names()
        keys=[x.get('nameddest') for p in d for x in p.get_links() if x['kind']==fitz.LINK_NAMED]
        if set(keys)-names.keys():raise RuntimeError('未能解析的跳转 '+str(set(keys)-names.keys()))
        print('卷内导航完成',b,k,'共',len(d),'页，内部跳转',len(keys),'处。')
    pdf.close()
    target=ROOT/'rebuilt'/('Optics-'+b+'-R4-'+version+'.pdf')
    target.write_bytes(raw)
if __name__=='__main__':
    for book in THEMES:
        for kind in DATA:finish(book,kind)
