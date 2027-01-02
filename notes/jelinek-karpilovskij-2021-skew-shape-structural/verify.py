#!/usr/bin/env python3
"""Exact illustrations of the local and unbounded skew-board theorems."""
from itertools import combinations
from functools import lru_cache

def transversals(board):
    n=len(board)
    mask=(1<<n)-1
    def rec(i,remain,p):
        if i==n:
            yield tuple(p)
            return
        L,U=board[i]
        avail=remain&(((1<<U)-1)^((1<<(L-1))-1))
        while avail:
            bit=avail&-avail;avail^=bit
            yield from rec(i+1,remain^bit,p+[bit.bit_length()])
    yield from rec(0,mask,[])

def count_avoid(board,k):
    n=len(board)
    sq=[]
    for I in combinations(range(n),k):
        lo=max(board[i][0] for i in I); hi=min(board[i][1] for i in I)
        if hi-lo+1>=k:sq.append((I,lo,hi))
    a=b=t=0;live=set()
    for p in transversals(board):
        t+=1
        live.update((i+1,j) for i,j in enumerate(p))
        inc=dec=False
        for I,lo,hi in sq:
            q=[p[i] for i in I]
            if all(lo<=x<=hi for x in q):
                if all(q[j]<q[j+1] for j in range(k-1)):inc=True
                if all(q[j]>q[j+1] for j in range(k-1)):dec=True
            if inc and dec:break
        a+=not inc;b+=not dec
    allcells={(i+1,j) for i,(L,U) in enumerate(board) for j in range(L,U+1)}
    return a,b,t,live==allcells

def pure(k,L,M):
    return [(1,L)]*(L-1)+[(L-1,L+1)]+[(L,L+M-1)]*(M-1)
def mixed(k,a,b):
    n=a+b+2
    return [(1,a+1)]*a+[(a,a+b+1),(a+1,a+b+1)]+[(a+2,a+b+1)]*(b-2)+[(a+2,n)]*2
def strict(k,m):
    n=k+1+m
    return [(1,k)]+[(1,k+1)]*(k-1)+[(2,k+2)]+[(k+1,n)]*m
@lru_cache(None)
def A(m,k):
    x,y,*_=count_avoid([(1,m)]*m,k)
    assert x==y
    return x
for k,L,M in [(3,4,4),(3,4,5),(4,5,5)]:
    a,b,t,live=count_avoid(pure(k,L,M),k);assert a==b and live and 0<a<t
    print('pure',k,L,M,'avoid',a,b,'total',t)
for k,a0,b0 in [(3,3,3),(3,3,4),(4,4,4)]:
    a,b,t,live=count_avoid(mixed(k,a0,b0),k);assert a==b and live and 0<a<t
    print('mixed',k,a0,b0,'avoid',a,b,'total',t)
for k,m in [(3,i) for i in range(1,6)]+[(4,i) for i in range(1,5)]+[(5,i) for i in range(1,4)]:
    a,b,t,live=count_avoid(strict(k,m),k);assert a-b==A(m,k)>0 and live and 0<b<a<=t
    print('strict',k,m,'avoid',a,b,'difference',a-b,'total',t)

def increasing_bounds(n,lower):
    def gen(i,last,a):
        if i==n:yield tuple(a);return
        lo,hi=(last,i+1) if lower else (max(last,i+1),n)
        for x in range(lo,hi+1):
            yield from gen(i+1,x,a+[x])
    yield from gen(0,1,[])
for n in range(4,7):
    k=n-1; total=unequal=0
    for L in increasing_bounds(n,True):
        for U in increasing_bounds(n,False):
            a,b,t,live=count_avoid(tuple(zip(L,U)),k)
            assert a>=b
            assert a-b==(1 if L==tuple([1]*(n-1)+[2]) and U==tuple([n-1]+[n]*(n-1)) else 0)
            total+=1;unequal+=a!=b
    print('all local boards',n,'count',total,'strict',unequal)
