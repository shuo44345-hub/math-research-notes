"""Exact finite regressions for the HKV partial results. Python 3, stdlib only.

The tests are not the proofs of the continuous cut theorem or the conjecture.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def integer_intervals(total, bounds):
    x = [l for l, u in bounds]
    assert all(l <= u for l, u in bounds)
    rem = total - sum(x)
    assert 0 <= rem <= sum(u-l for l, u in bounds)
    for i, (l, u) in enumerate(bounds):
        delta = min(rem, u-l)
        x[i] += delta
        rem -= delta
    assert rem == 0
    return x


def check_segments():
    cases = rounds = 0
    for n in range(2, 25, 2):
        h = n//2
        for e in range(1, h+1):
            for b in range(n-e, n+1):
                c = 2*n-b-e
                assert h <= b <= n and h <= c <= n
                cases += 1
                p, q = (h, h, 0), (b-h, c-h, e)
                totals = (b, c, e)
                for denominator in range(1, 7):
                    for numerator in range(denominator+1):
                        lam = Q(numerator, denominator)
                        f = [(1-lam)*x+lam*y for x, y in zip(p, q)]
                        assert sum(f) == n
                        assert all(0 <= v <= h and 0 <= t-v <= h
                                   for t, v in zip(totals, f))
                        lo = [v.numerator//v.denominator for v in f]
                        hi = [-(-v.numerator//v.denominator) for v in f]
                        # Minimal boundary intervals, and the cap on ambiguity
                        # (three minority colors, each at most one fractional point).
                        assert sum(y-x for x,y in zip(lo,hi)) <= 3
                        intervals = [(max(l,t-h),min(u,h))
                                     for l,u,t in zip(lo,hi,totals)]
                        z = integer_intervals(n, intervals)
                        assert sum(z)==n
                        assert all(l<=v<=u and 0<=v<=h and 0<=t-v<=h
                                   for l,u,t,v in zip(lo,hi,totals,z))
                        rounds += 1
    return cases, rounds


def check_recursion():
    states = transitions = 0
    for n in (1,2,4,8,16,32):
        for b in range(n+1):
            for c in range(n+1):
                e = 2*n-b-c
                if not 0<=e<=n or min(b,c,e)>4:
                    continue
                states += 1
                if n==1 or n in (b,c,e):
                    continue
                h=n//2
                assert n>=4 and min(b,c,e)<=h
                e,b,c=sorted((b,c,e))
                for x in range(max(0,b-h),min(h,b)+1):
                    for y in range(max(0,c-h),min(h,c)+1):
                        z=n-x-y
                        if max(0,e-h)<=z<=min(h,e):
                            for child in ((x,y,z),(b-x,c-y,e-z)):
                                assert sum(child)==2*h
                                assert all(0<=v<=h for v in child)
                                assert min(child)<=4
                            transitions+=1
    return states,transitions


def hall_sizes(sizes,d,k,n):
    return sum(sizes)==n*k and all(
        sum(sorted(sizes,reverse=True)[:j])<=(k-d+j)*n
        for j in range(1,d))


def quota_lists(sizes,d,k,n):
    assert len(sizes)==d+1 and hall_sizes(sizes,d,k,n)
    big=[i for i,v in enumerate(sizes) if v>=n]
    small=[i for i,v in enumerate(sizes) if v<n]
    t,r=len(big),len(small)
    assert t>=1
    if t>=d-1:
        # The established m=d case after merging.
        if t==d-1:
            assert len(small)==2 and sum(sizes[i] for i in small)>=n
        return None
    s=sum(sizes[i] for i in small)
    extra=s-(r-1)*n
    assert 0<=extra<n
    e=integer_intervals(extra,[(0,sizes[i]//2) for i in small])
    deg=[sizes[i]-j for i,j in zip(small,e)]
    assert sum(deg)==(r-1)*n and all(0<=v<=n for v in deg)
    omitted=[i for i,v in zip(small,deg) for _ in range(n-v)]
    assert len(omitted)==n
    lists=[[i for i in small if i!=o] for o in omitted]

    # Ordinary augmenting-path matching; each object is one extra occurrence.
    objects=[i for i,v in zip(small,e) for _ in range(v)]
    match={}
    def augment(obj,used):
        for j,L in enumerate(lists):
            if objects[obj] not in L or j in used:
                continue
            used.add(j)
            if j not in match or augment(match[j],used):
                match[j]=obj
                return True
        return False
    for obj in range(len(objects)):
        assert augment(obj,set())
    for j,obj in match.items():
        lists[j].append(objects[obj])
    for L in lists:
        L.extend(big)
        assert len(set(L))==d and len(L)<=k
    unused=iter(i for i in big for _ in range(sizes[i]-n))
    for L in lists:
        while len(L)<k:
            L.append(next(unused))
    assert next(unused,None) is None
    assert [sum(L.count(i) for L in lists) for i in range(d+1)]==sizes
    assert all(len(L)==k and len(set(L))==d for L in lists)
    return lists


def compositions(s,r):
    if r==1:
        yield [s]
    else:
        for t in range(s+1):
            for y in compositions(s-t,r-1):
                yield [t]+y


def check_quotas():
    old=new=0
    for n in range(1,8):
        for k in range(4,7):
            for v in compositions(n*k,4):
                if v!=sorted(v,reverse=True) or not hall_sizes(v,3,k,n):
                    continue
                if quota_lists(v,3,k,n) is None:
                    old+=1
                else:
                    new+=1
    rng=Random(731)
    for d in range(4,9):
        for n in range(3,13):
            for k in (d+1,d+3):
                for trial in range(20):
                    # Random combinatorially feasible lists, hence feasible sizes.
                    v=[0]*(d+1)
                    for _ in range(n):
                        ids=rng.sample(range(d+1),d)
                        for i in ids:
                            v[i]+=1
                        for _ in range(k-d):
                            v[rng.randrange(d+1)]+=1
                    if quota_lists(v,d,k,n) is None:
                        old+=1
                    else:
                        new+=1
                # Explicit true residuals for any d and sufficient n.
                if n>=d:
                    v=[(k-d+1)*n]+[n-1]*(d-1)+[d-1]
                    # The last size also <n and sum small = (d-1)n.
                    assert hall_sizes(v,d,k,n)
                    assert quota_lists(v,d,k,n) is not None
                    new+=1
    return old,new


def sub(p,q):
    return tuple(x-y for x,y in zip(p,q))


def cross(p,q):
    a,b,c=p
    u,v,w=q
    return (b*w-c*v,c*u-a*w,a*v-b*u)


def dot(p,q):
    return sum(x*y for x,y in zip(p,q))


def split_test(points,k,n):
    """Find concrete strict-sign bisections via a finite plane/boundary search.
    The search only provides witnesses for these chosen instances.
    """
    assert len(points)==k*n
    counts=[sum(col==i for p,col in points) for i in range(4)]
    assert counts[0]==(k-2)*n and sum(counts[1:])==2*n
    assert all(v<=n for v in counts[1:]) and min(counts[1:])<=4
    if n==1:
        assert len(set(col for p,col in points))==3
        return 0
    h=n//2
    for tri in combinations(range(len(points)),3):
        pa,pb,pc=(points[i][0] for i in tri)
        norm=cross(sub(pb,pa),sub(pc,pa))
        assert norm!=(0,0,0)
        sign=[dot(norm,sub(p,pa)) for p,col in points]
        assert {i for i,v in enumerate(sign) if v==0}==set(tri)
        pos=[i for i,v in enumerate(sign) if v>0]
        lo=[sum(points[i][1]==j for i in pos) for j in range(4)]
        for bits in product((0,1),repeat=3):
            x=lo[:]
            for i,bit in zip(tri,bits):
                x[points[i][1]]+=bit
            if x[0]!=(k-2)*h or sum(x[1:])!=n:
                continue
            if not all(0<=x[i]<=h and 0<=counts[i]-x[i]<=h
                       for i in range(1,4)):
                continue
            chosen=set(pos)|{i for i,b in zip(tri,bits) if b}
            a=[p for i,p in enumerate(points) if i in chosen]
            b=[p for i,p in enumerate(points) if i not in chosen]
            assert len(a)==len(b)==k*h
            # General position allows arbitrary prescribed signs on the
            # three boundary points by the proved affine perturbation argument.
            return 1+split_test(a,k,h)+split_test(b,k,h)
    raise AssertionError("no witness found for the specified finite instance")


def gp3(points):
    for a,b,c,d in combinations(points,4):
        if dot(cross(sub(b,a),sub(c,a)),sub(d,a))==0:
            return False
    return True


def check_bisections():
    rng=Random(3031)
    cuts=0
    for k,n,minor in [(4,4,[3,3,2]),(4,8,[7,5,4]),(5,8,[7,6,3])]:
        pts=[tuple(rng.randrange(-100000,100001) for _ in range(3))
             for _ in range(k*n)]
        assert gp3(pts)
        cols=[0]*((k-2)*n)+[i for i,v in enumerate(minor,1) for _ in range(v)]
        rng.shuffle(cols)
        cuts+=split_test(list(zip(pts,cols)),k,n)
    return cuts


def determinant_sign_order(seq):
    """Sign of augmented-row determinant for points (s,s^2,...,s^d).
    Vandermonde: [1,s,...,s^d] in increasing s has positive determinant.
    Moving its first column to last multiplies by (-1)^d.
    """
    if len(set(seq))<len(seq):
        return 0
    inv=sum(seq[i]>seq[j] for i in range(len(seq)) for j in range(i+1,len(seq)))
    return (-1)**(inv+len(seq)-1)


def check_alpha_realizations():
    cuts=0
    for d,k,n in [(3,4,3),(3,5,4),(4,5,4),(5,6,6)]:
        # Distinct color classes are consecutive blocks on the moment curve,
        # hence all ordered transversals have nonzero constant determinant sign.
        s=[n-1]*d
        if sum(s)<(d-1)*n:
            raise AssertionError
        counts=[k*n-sum(s)]+s
        lists=quota_lists(counts,d,k,n)
        assert lists is not None
        offset=0
        colors=[]
        for count in counts:
            colors.append(list(range(offset+1,offset+count+1)))
            offset+=count
        for L in lists:
            active=sorted(set(L))
            omit=next(i for i in range(d+1) if i not in active)
            if colors[omit]:
                trans=[colors[i][0] for i in active]+[colors[omit][0]]
                if determinant_sign_order(trans)<0:
                    active[0],active[1]=active[1],active[0]
            quotas=[L.count(i) for i in active]
            for t in product(*(colors[i] for i in active)):
                if colors[omit]:
                    assert all(determinant_sign_order(t+(p,))>0
                               for p in colors[omit])
                extracted=[[p for p in colors[i]
                            if determinant_sign_order(t+(p,))<=0]
                           for i in active]
                if [len(y) for y in extracted]==quotas:
                    for i,y in zip(active,extracted):
                        assert sum(determinant_sign_order(t+(p,))==0 for p in y)==1
                        colors[i]=[p for p in colors[i] if p not in y]
                    cuts+=1
                    break
            else:
                raise AssertionError("no finite alpha-cut witness")
        assert not any(colors)
    return cuts


if __name__=="__main__":
    a,b=check_segments()
    print(f"balanced line endpoint triples: {a}; rational rounding checks: {b}")
    a,b=check_recursion()
    print(f"power-of-two numerical states: {a}; admissible bisection transitions: {b}")
    a,b=check_quotas()
    print(f"quota size cases: {a} old merge cases, {b} constructive residuals")
    print(f"exact integer-coordinate bisections: {check_bisections()}")
    print(f"exact ordered alpha-cut realizations: {check_alpha_realizations()}")
    print("PASS: finite regressions only; the proofs are in paper.md")
