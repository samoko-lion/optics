"""按逆截止频率直接建立稳定的多项式逼近，避免先近似多项式再乘以高次幂。"""
import numpy as np
from scipy import fft
import mpmath as mp
from fractions import Fraction
from numpy.polynomial.chebyshev import chebval
from functools import lru_cache
import sys
sys.set_int_max_str_digits(50000)
def mpfraction(a):
    q=Fraction(a)
    return mp.mpf(q.numerator)/q.denominator
@lru_cache(36)
def coeffs(kind,B,rows,offset,n):
    with mp.workdps(92):
        C=[[mpfraction(x) for x in row] for row in rows]
        samples=np.empty((len(rows),n))
        for i in range(n):
            s=1+(mp.mpf(str(B))-1)*(1+mp.cos(mp.pi*(i+mp.mpf('.5'))/n))/2
            x=s if kind=='disk' else (mp.mpf(3)/4/s)**2
            for j,c in enumerate(C):
                u=mp.polyval(c[::-1],x)*s**(2*j)
                if kind=='log':u*=x**(-offset)*4/mp.pi/s
                samples[j,i]=float(u)
    result=fft.dct(samples,type=2,axis=1)/n
    result[:,0]/=2
    return result

@lru_cache(8)
def double_coeff(kind,rows,n):
    with mp.workdps(135):
        def from_pair(t):return mpfraction(t[0])+mp.sqrt(2)*mpfraction(t[1])
        C=[[from_pair(x) for x in row] for row in rows]
        samples=np.empty((len(rows),n))
        for i in range(n):
            s=1+mp.sqrt(2)*(1+mp.cos(mp.pi*(i+mp.mpf('.5'))/n))/2
            v=s if kind=='disk' else 1/(2*s*s)
            for j,c in enumerate(C):
                y=mp.polyval(c[::-1],v)*s**(2*j)
                if kind=='log':y*=4/mp.pi/s
                samples[j,i]=float(y)
    result=fft.dct(samples,type=2,axis=1)/n
    result[:,0]/=2
    return result
def build(d,n=224):
    if 'exact_pair' in d:
        return double_coeff(d['kind'],tuple(tuple(tuple(c) for c in row) for row in d['exact_pair']),n)
    return coeffs(d['kind'],d['B'],tuple(tuple(row) for row in d['exact_coeff']),d.get('offset',0),n)
def evaluate(d,s,n=224,mat=None):
    t=np.asarray(s)
    arr=mat if mat is not None else build(d,n)
    z=2*(t-1)/(d['B']-1)-1
    out=chebval(z,arr.T)
    if d['kind']=='log':
        # 用 s 的端点差形式避免求平方根前两个相近值相减。
        w=np.sqrt(np.maximum(0.,(3-t)*(3+t)*(t-1)*(t+1)))*3/(16*t*t)
        if 'exact_pair' in d:
            b=d['B']
            w=(1-d['rho']**2)/4*np.sqrt(np.maximum(0.,(b-t)*(b+t)*(t-1)*(t+1)))/(t*t)
        out*=w
    return out
