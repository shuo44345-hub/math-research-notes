#!/usr/bin/env python3
"""Finite exact tests of the strict-cycle shape constructions."""
from bisect import bisect_left
from functools import cmp_to_key
from itertools import product
from math import lcm


def strict_parts(n, lo=1):
    if n == 0:
        yield ()
    else:
        for a in range(lo, n+1):
            for rest in strict_parts(n-a, a+1):
                yield (a,)+rest


def parts(n, hi=None):
    if n == 0:
        yield ()
    else:
        if hi is None:
            hi = n
        for a in range(min(hi,n),0,-1):
            for rest in parts(n-a,a):
                yield (a,)+rest


def shape(p):
    rows=[]
    for x in p:
        for row in rows:
            j=bisect_left(row,x)
            if j==len(row):
                row.append(x)
                break
            row[j],x=x,row[j]
        else:
            rows.append([x])
    return tuple(map(len,rows))


def transpose(a):
    return tuple(sum(x>=j for x in a) for j in range(1,max(a,default=0)+1))


def cycle_type(p):
    assert sorted(p)==list(range(1,len(p)+1))
    seen=set()
    a=[]
    for i in range(1,len(p)+1):
        if i in seen:
            continue
        j=i
        k=0
        while j not in seen:
            seen.add(j)
            k+=1
            j=p[j-1]
        assert j==i
        a.append(k)
    return tuple(sorted(a))


def allocate(bounds,want):
    """Choose a point with the prescribed sum in a product of integer intervals."""
    z=[lo for lo,hi in bounds]
    assert all(lo<=hi for lo,hi in bounds)
    delta=want-sum(z)
    assert delta>=0
    for i,(lo,hi) in enumerate(bounds):
        t=min(delta,hi-lo)
        z[i]+=t
        delta-=t
    assert delta==0
    return z


def ranked_shift(words,mode):
    """Sort circular rotations, then take the ranks of their successors.

    mode 'plus': ordinary lex; 'zero': flip after 0; 'both': flip after every symbol.
    Equal infinite rotations only occur for constant 2-cycle / singleton.
    """
    sites=[(i,j) for i,w in enumerate(words) for j in range(len(w))]
    def cmp(x,y):
        if x==y:
            return 0
        i,j=x
        k,l=y
        flip=False
        for t in range(lcm(len(words[i]),len(words[k]))):
            a=words[i][(j+t)%len(words[i])]
            b=words[k][(l+t)%len(words[k])]
            if a!=b:
                return (b-a) if flip else (a-b)
            if mode=='both' or (mode=='zero' and a==0):
                flip=not flip
        assert len(set(words[i]+words[k]))==1
        assert len(words[i])<=2 and len(words[k])<=2
        # Order the two indistinguishable 2-cycle sites around a singleton.
        xkey=2*j if len(words[i])==2 else 1
        ykey=2*l if len(words[k])==2 else 1
        assert xkey!=ykey
        return xkey-ykey
    sites.sort(key=cmp_to_key(cmp))
    rank={x:j for j,x in enumerate(sites,1)}
    return tuple(rank[(i,(j+1)%len(words[i]))] for i,j in sites)


def runs(a,z):
    return [(0,)*u+(1,)*(v-u) for v,u in zip(a,z)]


def hook(alpha,b):
    f=int(1 in alpha)
    a=[x for x in alpha if x>1]
    s,N=len(a),sum(a)
    e=int(2 in a)
    high=N-s+e-1
    assert s<=b<=high+f
    add_zero=f and b>high
    b-=int(add_zero)
    if e and b==high:
        words=[(0,0) if x==2 else (0,)*(x-1)+(1,) for x in a]
    elif b<=N-max(a)-s+2:
        bounds=[(1,1) if x==max(a) else (1,x-1) for x in a]
        words=runs(a,allocate(bounds,b))
    else:
        bounds=[(1,1) if x==2 else (2,x-1) for x in a]
        words=runs(a,allocate(bounds,b+1))
    if f:
        words.append((0,) if add_zero else (1,))
    return ranked_shift(words,'zero')


def two_col(alpha,k):
    n=sum(alpha)
    e=int(2 in alpha)
    f=int(1 in alpha)
    a=[x for x in alpha if x>=3]
    m=len(a)
    assert n>=16 and m<=k<=n//2
    if alpha==(1,2,3,4,6) and k==8:
        z=[1,2,2]
        small=[(0,0),(0,)]
        opens=sum(z)+3
    else:
        q3=int(3 in a)
        if k<=2*m-q3:
            bounds=[(1,min(2,x-2)) for x in a]
        else:
            bounds=[(1,1) if x==3 else (2,x-2) for x in a]
            if q3 and 2*k==n:
                bounds[-1]=(4,a[-1]-2)
        z=allocate(bounds,k)
        small=([(1,1)] if e else [])+([(1,)] if f else [])
        opens=sum(z)
    assert opens==k
    p=ranked_shift(runs(a,z)+small,'both')
    assert all(x>y for x,y in zip(p[:opens],p[1:opens]))
    assert all(x>y for x,y in zip(p[opens:],p[opens+1:]))
    # Greedy matching in increasing value ranks, A=images of first block.
    A=set(p[:opens])
    available=matched=0
    for i in range(1,n+1):
        if i in A:
            available+=1
        elif available:
            matched+=1
            available-=1
    assert matched==k
    return p


def old_two_cols(alpha):
    """Explicit finite witnesses for the already verified n<=15 range."""
    n=sum(alpha)
    e=int(2 in alpha)
    f=int(1 in alpha)
    a=[x for x in alpha if x>=3]
    m=len(a)
    wanted=set(range(m,n//2+1))
    found={}
    for z in product(*(range(1,x) for x in a)):
        for bits in product((0,1),repeat=e+f):
            small=[]
            if e:small.append((bits[0],)*2)
            if f:small.append((bits[e],))
            p=ranked_shift(runs(a,z)+small,'both')
            lam=shape(p)
            assert lam[0]<=2 and cycle_type(p)==alpha
            found.setdefault(lam.count(2),p)
        if wanted<=found.keys():break
    # Single exceptional small witness not needed by the large-n proof.
    if alpha==(1,2,3):
        p=(4,2,6,5,1,3)
        assert cycle_type(p)==alpha and shape(p)==(2,2,2)
        found[3]=p
    assert wanted<=found.keys()
    return len(wanted)


def two_row_interval(alpha):
    """Use the old single-cycle and distinct two-cycle shape theorems."""
    f=int(1 in alpha)
    a=[x for x in alpha if x>1]
    odd=[x for x in a if x%2]
    even=[x for x in a if x%2==0]
    blocks=[(x,) for x in even]
    blocks += [tuple(odd[i:i+2]) for i in range(0,len(odd),2)]
    attainable={0}
    for block in blocks:
        attainable={x+y for x in attainable
                    for y in range(len(block),sum(block)//2+1)}
    assert attainable==set(range(len(a),(sum(alpha)-f)//2+1))
    return len(attainable)


def permutation_with_shape(mu):
    """Direct sum of decreasing columns of the specified partition."""
    w=[]
    for h in transpose(mu):
        w.extend(range(len(w)+h,len(w),-1))
    assert shape(w)==mu
    return tuple(w)


def segment_shift(alpha,groups,mode,mu):
    f=int(1 in alpha)
    e=int(2 in alpha)
    items=[(i,j,l) for i,a in enumerate(groups) for j,l in enumerate(a)]
    lengths=[x[2] for x in items]
    assert len(set(lengths))==len(items)
    t=len(items)
    assert sum(mu)==t
    after={(i,j):groups[i][(j+1)%len(groups[i])] for i,j,l in items}
    # Relative rank of bad images depends only on the NEXT segment length.
    def key(x):
        l=after[x[:2]]-1
        if mode=='plus':
            return -l
        return (0,l) if l%2 else (1,-l)
    order=sorted(items,key=key)
    beta=permutation_with_shape(mu if mode=='plus' else transpose(mu))
    tags={order[x-1][:2]:j for j,x in enumerate(beta,1)}
    words=[tuple(v for j,l in enumerate(a) for v in (0,)*(l-1)+(tags[i,j],))
           for i,a in enumerate(groups)]
    if mode=='zero':
        if e:words.append((0,0))
        if f:words.append((0,))
    p=ranked_shift(words,mode)
    if mode=='plus' and f:
        p+=(len(p)+1,)
    assert cycle_type(p)==alpha
    actual=shape(p) if mode=='plus' else transpose(shape(p))
    assert actual==(sum(alpha)-t,)+mu
    return p


def segment_groups(alpha,g):
    elig=[x for x in alpha if x>=g]
    groups=[(x,) for x in elig]
    yield tuple(groups)
    # Every single split whose lengths remain globally distinct.
    for i,a in enumerate(elig):
        for u in range(g,(a-1)//2+1):
            v=a-u
            gs=groups[:i]+[(u,v)]+groups[i+1:]
            flat=[l for x in gs for l in x]
            if len(flat)==len(set(flat)):
                yield tuple(gs)


def threshold_split(a,g,d):
    """Construct the arithmetic sufficient-strip splitting."""
    q=len(a)
    largest=max(a)
    B=g+d+2*q-3
    assert largest>(d+1)*B
    rest=set(a)-{largest}
    selected=[]
    for x in range(g,B+1):
        if x not in rest and len(selected)<d-1:
            selected.append(x)
    assert len(selected)==d-1
    x=next(x for x in range(g,B+1)
           if x not in rest and x not in selected
           and largest-sum(selected)-x not in rest)
    selected.append(x)
    remaining=largest-sum(selected)
    assert remaining>B
    result=selected+[remaining]+list(rest)
    assert len(set(result))==q+d and min(result)>=g and sum(result)==sum(a)
    return selected+[remaining]


def main():
    oldcols=newcols=rows=hooks=rowlayers=collayers=0
    strict_count=0
    for n in range(6,29):
        for a in strict_parts(n):
            if len(a)<3:continue
            strict_count+=1
            f=int(1 in a)
            e=int(2 in a)
            m=len(a)-e-f
            rows+=two_row_interval(a)
            if n<=15:
                oldcols+=old_two_cols(a)
            else:
                for k in range(m,n//2+1):
                    p=two_col(a,k)
                    assert cycle_type(p)==a and shape(p)==(2,)*k+(1,)*(n-2*k)
                    newcols+=1
            if n<=24:
                for b in range(len(a)-f,n-len(a)+e+f):
                    p=hook(a,b)
                    assert cycle_type(p)==a and shape(p)==(n-b,)+(1,)*b
                    hooks+=1
            if n<=22:
                for g,mode in [(2,'plus'),(3,'zero')]:
                    for gs in segment_groups(a,g):
                        for mu in parts(sum(map(len,gs))):
                            segment_shift(a,gs,mode,mu)
                            if mode=='plus':rowlayers+=1
                            else:collayers+=1
    threshold_cases=0
    for g in (2,3):
        for q in range(1,8):
            for d in range(1,6):
                B=g+d+2*q-3
                for add in range(1,5):
                    # Distinct old lengths, intentionally within the forbidden interval.
                    old=list(range(g,g+q-1))
                    a=old+[(d+1)*B+add]
                    threshold_split(a,g,d)
                    threshold_cases+=1
    print("Strict cycle types n=6..28:",strict_count)
    print("Two-row interval targets n=6..28:",rows)
    print("Old n<=15 two-column actual witnesses:",oldcols)
    print("New n=16..28 two-column actual witnesses:",newcols)
    print("Auxiliary hook actual witnesses n<=24:",hooks)
    print("Distinct ordinary segment row-layer witnesses n<=22:",rowlayers)
    print("Distinct signed segment column-layer witnesses n<=22:",collayers)
    print("Arithmetic strip split checks:",threshold_cases)
    print("All exact checks passed.")


if __name__=='__main__':
    main()
