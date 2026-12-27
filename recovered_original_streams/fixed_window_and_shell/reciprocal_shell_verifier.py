from fractions import Fraction as F
from itertools import product, permutations

ax1={(1,0),(-1,0),(0,1),(0,-1)}
dg={(a,b) for a,b in product((-1,1),repeat=2)}
ax2={(2,0),(-2,0),(0,2),(0,-2)}
shells=(ax1, ax1|dg, ax1|dg|ax2)
cliques=(((0,0),(1,0)),
         ((0,0),(1,0),(0,1),(1,1)),
         ((0,0),(1,0),(-1,0),(0,1),(0,-1)))
for active,J in zip(shells,cliques):
    assert {(a-c,b-d) for a,b in J for c,d in J if (a,b)!=(c,d)} <= active

def residues(points,n,m):
    a,b=m
    return tuple(sum((a*x+b*y)%n==j for x,y in points) for j in range(n))
def prime_zero(points,n,m):
    counts=residues(points,n,m)
    return len(set(counts))==1
quinc=((0,0),(1,1))
half=tuple(product((0,1),repeat=2))
pent=tuple((l,(2*l)%5) for l in range(5))
assert all(prime_zero(quinc,2,m) for m in ax1)
assert not all(prime_zero(quinc,2,m) for m in dg)
assert all(prime_zero(half,2,m) for m in ax1|dg)
assert all(not prime_zero(half,2,m) for m in ax2)
assert all(prime_zero(pent,5,m) for m in ax1|dg|ax2)
tri=((0,0),(1,1),(2,2))
assert all(prime_zero(tri,3,m) for m in ax1|ax2) and not prime_zero(tri,3,(1,-1))
sols=[p for p in permutations(range(5)) if
      all(len({(p[i]+sgn*i)%5 for i in range(5)})==5 for sgn in (-1,1))]
assert set(sols)=={tuple((a*i+b)%5 for i in range(5)) for a,b in product((2,-2),range(5))}

# cos(theta) encoded as (a+b sqrt(3))/2 at integer theta/2pi in twelfths
cs=((2,0),(0,1),(1,0),(0,0),(-1,0),(0,-1),(-2,0),(0,-1),(-1,0),(0,0),(1,0),(0,1))
def realzero(points,m):
    a,b=m
    vals=[cs[(a*x+b*y)%12] for x,y in points]
    return tuple(map(sum,zip(*vals)))==(0,0)
even_cases=(((3,3),),((3,0),(3,6)),((0,3),(4,1),(8,5)))
assert all(all(realzero(pts,m) for m in active) for pts,active in zip(even_cases,shells))

N=60000; P=225; var=F(81,4)
ledger=tuple((K,N//K,K*P,F(1,N),K*P*var/N**2) for K in (1,2,4,5))
assert ledger[0][-1]==F(81,64000000)
print("Minimum all-tensor phase counts by strict active shells:",(1,2,4,5))
print("All equal-dose minimum five-node permutations after phase origin:",len(sols))
print("Three diagonal thirds kill both axial harmonics, not (1,-1).")
print("Real-only centrally symmetric example counts:",tuple(map(len,even_cases)))
print("Ledger K, dose each, raw values, ideal photon phasor noise, finite raw phasor electronics noise:")
for row in ledger: print(*(str(x) for x in row))
