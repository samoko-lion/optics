"""局部合流的反例搜索。用有理 Taylor 系数检验低阶秩亏和可去分母。"""
from fractions import Fraction as Q
from math import comb

N = 32
zero = [Q(0)]*(N+1)
one = [Q(1)] + zero[1:]
log = [Q(0)] + [Q((-1)**(i+1),i) for i in range(1,N+1)]


def power(k):
    return [Q(comb(k,i)) for i in range(N+1)]


def add(a,b,k=1):
    return [x+k*y for x,y in zip(a,b)]


def scale(a,k):
    return [k*x for x in a]


def mul(a,b):
    return [sum((x*b[n-i] for i,x in enumerate(a[:n+1])),Q(0)) for n in range(N+1)]


def ratio(a,b):
    k=next(i for i,x in enumerate(b) if x)
    if any(a[:k]):
        raise ValueError("分母零点不可去")
    data=zero.copy()
    for n in range(N+1-k):
        data[n]=(a[n+k]-sum(data[i]*b[n+k-i] for i in range(n)))/b[k]
    return data, N-k


def rank(cols,last):
    pivots={}
    for c in cols:
        for i in sorted(pivots):
            c=add(c,pivots[i],-c[i])
        j=next((i for i,d in enumerate(c[:last+1]) if d),None)
        if j is not None:
            pivots[j]=scale(c,1/c[j])
    return len(pivots)


def base(a):
    return [sum(c*x for c,x in zip(a,row)) for row in zip(one,power(1),power(3),log)]


def shift(a,rho):
    # 分别代入三个光学分支相对于频率平方的一次系数。
    l,u=(1-rho)/2,(1+rho)/2
    return base_shift(a[1]*Q(-1,6),a[2]*Q(3,20)*(1+rho**-2),-a[3]*(u**-2+l**-2)/4)


def base_shift(x,y,z):
    return add(add(scale(power(3),x),scale(power(5),y)),scale(power(2),z))


def columns(h):
    V=[one,power(1),power(3),log]
    return V+[mul(h,f) for f in V]


def check(cond):
    if not cond:
        raise ArithmeticError("秩或系数不符合预期")


if __name__ == '__main__':
    cases=[
        ('可去一次零点',(0,0,0,1),(-1,1,0,0)),
        ('对数分母零点',(-1,1,0,0),(0,0,0,1)),
        ('三次分母零点',(0,0,0,1),(-1,0,1,0)),
        ('混合分子',(0,0,1,1),(1,1,0,0)),
        ('两边均有对数',(0,0,1,1),(1,1,0,2)),
        ('可去二次零点',(1,-1,0,1),(1,0,-1,3)),
    ]
    for title,a,b in cases:
        h,last=ratio(base(a),base(b))
        check(all(x==0 for x in add(mul(h,base(b)),base(a),-1)[:last+1]))
        before=rank(columns(h),last)
        check(before==7)
        for rho in (Q(1,3),Q(1,4),Q(1,2)):
            new=add(mul(h,shift(b,rho)),shift(a,rho),-1)
            check(rank(columns(h)+[new],last)==8)
        print(f'{title}：三种遮挡比下基秩均为七，加入修正列后均为八。')
    h=zero.copy()
    h[20]=Q(1)
    h=add(one,h)
    check(rank(columns(h),7)==4 and rank(columns(h),23)==8)
    print('高阶平坦标签：前八行秩为四，放宽到第二十三阶后秩为八。')
    # 纯幂比是排除样本，不能挪用只有一个关系的情形。
    check(rank(columns(power(1)),N)==7)
    check(rank(columns(one),N)==4)
    print('纯幂和常数对照完成。本检查没有替代任意标签的解析证明。')
