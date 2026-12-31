"""Exact closed rational intervals, with no floating-point rounding."""
from fractions import Fraction as F
from ..invariant.polynomial import require
from ..lab.engine import exact

def iv(a):
    require(type(a) is list and len(a)==2,"interval must be [lo,hi]")
    lo,hi=map(exact,a);require(lo<=hi,"reversed interval")
    return lo,hi

def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    p=[x*y for x in a for y in b];return min(p),max(p)
def scale(a,c):return mul(a,(c,c))
def mid(a):return (a[0]+a[1])/2
def rad(a):return (a[1]-a[0])/2
def absmax(a):return max(abs(x) for x in a)
def hull(a,b):return min(a[0],b[0]),max(a[1],b[1])
def contains(a,b):return a[0]<=b[0]<=b[1]<=a[1]
def intersect(a,b):
    q=(max(a[0],b[0]),min(a[1],b[1]))
    require(q[0]<=q[1],"inconsistent intervals")
    return q
def power(a,n):
    if n==0:return F(1),F(1)
    lo,hi=a
    if n%2:return lo**n,hi**n
    return (F(0) if lo<=0<=hi else min(lo**n,hi**n)),max(lo**n,hi**n)
def total(seq):
    z=(F(0),F(0))
    for q in seq:z=add(z,q)
    return z
def polynomial(p,box):
    return total(scale(prod_interval(box,m),c) for m,c in p.items())
def prod_interval(box,m):
    z=(F(1),F(1))
    for a,n in zip(box,m,strict=True):z=mul(z,power(a,n))
    return z
def wire(a):return [str(x) for x in a]
