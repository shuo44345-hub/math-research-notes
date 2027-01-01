"""Finite regressions for formulae in the note; not the large-n proof."""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial
from random import Random

rng = Random(20270101)

def des(w):
    return sum(a > b for a, b in zip(w, w[1:]))

def stack(w):
    output, st = [], []
    for a in w:
        while st and st[-1] < a:
            output.append(st.pop())
        st.append(a)
    return tuple(output + st[::-1])

def p(w):
    output, st = [], []
    for a in w:
        while st and st[-1] < a:
            output.append(st.pop())
        st.append(a)
    return tuple(output)

def depth(w):
    goal = tuple(sorted(w))
    i = 0
    while w != goal:
        w = stack(w)
        i += 1
    return i

def h(w):
    d = 0
    while w:
        w = p(w)
        d += 1
    return d

def prefix(w, b):
    return tuple(a for a in w[:w.index(b)] if a > b)

def witness(w, b):
    n = len(w)
    X = prefix(w, b)
    return h(X) >= n - 4

def round_budget(w, b):
    """Return first maximum-last round for successful witness, else None."""
    n = len(w)
    X = prefix(w, b)
    t = n-b-len(X)
    d = 4-b-t
    if d < 0:
        return None
    r = 0
    while X and max(X) != X[-1]:
        Y = p(X)
        d -= len(X)-len(Y)-1
        if d < 0:
            return None
        X = Y
        r += 1
    return r if X else None

def marks_gaps(w):
    n = len(w)
    marks, gaps = [], [[]]
    for a in w:
        if a <= 4 or a >= n-6:
            marks.append(a)
            gaps.append([])
        else:
            gaps[-1].append(a)
    return tuple(marks), tuple(tuple(g) for g in gaps)

def assemble(marks, gaps):
    return tuple(a for g, mark in zip(gaps, marks+(None,)) for a in (g if mark is None else g+(mark,)))

def symbolic_exposed(marks, b, r, n):
    """Opaque gap trace, ignoring low deletions; gap tokens are negative."""
    pos = marks.index(b)
    W = []
    for i in range(pos+1):
        W.append(-i-1)
        if i < pos and marks[i] > b:
            W.append(marks[i])
    def high(a):
        return a >= n-6
    def highsplit(w):
        H = [i for i,a in enumerate(w) if high(a)]
        if not H:
            return w
        i = max(H,key=lambda i:w[i])
        return highsplit(w[:i])+highsplit(w[i+1:])+[w[i]]
    E = set()
    for step in range(r+1):
        H = [i for i,a in enumerate(W) if high(a)]
        if not H:
            return None
        E.update(-a-1 for a in W[H[-1]+1:] if a < 0)
        if step == r:
            break
        high_records, maxsofar = set(), 0
        for a in reversed(W):
            if high(a) and a > maxsofar:
                maxsofar = a
                high_records.add(a)
        W = [a for a in highsplit(W) if a not in high_records]
    return E

def template_constraints(w, b, r):
    marks, gaps = marks_gaps(w)
    E = symbolic_exposed(marks,b,r,len(w))
    if E is None:
        return None
    return E | set(range(marks.index(b)+1,len(gaps)))

def test_prefix_and_labels():
    total, label_count = 0,0
    for n in range(2,9):
        good = [0]*n
        for w in permutations(range(1,n+1)):
            d = depth(w)
            assert d == max(h(prefix(w,b)) for b in w)
            for b in w:
                X=prefix(w,b)
                assert (h(X)>=n-4)==(b+(n-b-len(X))+(len(X)-h(X))<=4)
            if n>=6 and d<=n-5:
                good[des(w)]+=1
            total+=1
        if n>=6:
            assert good==good[::-1] and good[0]==good[-1]==1
            for m in range(1,4):
                count=0
                for f in product(range(m),repeat=n):
                    w=tuple(sorted(range(1,n+1),key=lambda a:(f[a-1],a)))
                    count += depth(w)<=n-5
                expected=sum(c*comb(m+n-1-i,n) for i,c in enumerate(good) if m+n-1-i>=n)
                assert count==expected
                label_count+=m**n
    print("Filtered-prefix, witness, symmetry: %d permutations; labels: %d assignments." % (total,label_count))

def test_exposure():
    tested, positive, variants = 0,0,0
    for n in range(11,22):
        data=[]
        for _ in range(120):
            w=list(range(1,n+1)); rng.shuffle(w); data.append(tuple(w))
        # Add genuinely bad families: max followed by the minimum at the end,
        # and closely related placements of other high and low letters.
        for b in range(1,5):
            for mode in range(4):
                for _ in range(8):
                    w=[a for a in range(1,n+1) if a not in (n,b)]
                    rng.shuffle(w)
                    w += [n,b]
                    if mode:
                        for _ in range(mode):
                            i=rng.randrange(n-2)
                            j=rng.randrange(n-4,n)
                            w[i],w[j]=w[j],w[i]
                    data.append(tuple(w))
        for w in data:
            marks,gaps=marks_gaps(w)
            assert assemble(marks,gaps)==w
            for b in range(1,5):
                r=round_budget(w,b)
                assert (r is not None)==witness(w,b)
                tested+=1
                if r is None:
                    continue
                E=template_constraints(w,b,r)
                assert E is not None and len(E)>=2
                assert sum(len(gaps[i]) for i in E)<=4-b
                positive+=1
                constrained={a for i in E for a in gaps[i]}
                free=[a for i in range(12) if i not in E for a in gaps[i]]
                if not free:
                    continue
                G=[i for i in range(12) if i not in E]
                for _ in range(3):
                    rng.shuffle(free)
                    fill=[list(g) if i in E else [] for i,g in enumerate(gaps)]
                    for a in free:
                        fill[rng.choice(G)].append(a)
                    w2=assemble(marks,tuple(tuple(g) for g in fill))
                    assert round_budget(w2,b)==r
                    variants+=1
    assert positive>0 and variants>0
    print("Opaque exposure: %d witness tests, %d successful, %d free-fill variants."%(tested,positive,variants))

def conv(a,b,L):
    return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(L+1)]

def expseries(a,L):
    return [a**i/factorial(i) for i in range(L+1)]

def invseries(a,L):
    b=[1/a[0]]
    for i in range(1,L+1):
        b.append(-sum(a[j]*b[i-j] for j in range(1,i+1))/a[0])
    return b

def compositions(N,g):
    if g==1:
        yield (N,)
    else:
        for i in range(N+1):
            for tail in compositions(N-i,g-1):
                yield (i,)+tail

def test_gap_formula():
    # Nonempty generic gaps are completely above low endpoints and below
    # high endpoints. Evaluate all equal/unequal endpoint types with exact x.
    gap_checks=0
    for x in (F(-1),F(-1,2),F(2,3),F(2)):
        beta=1-x
        L=5
        A=[sum(x**des(w) for w in permutations(range(m))) for m in range(L+1)]
        for lt,rt in product(range(2),repeat=2):
            for delta in ((0,1) if lt==rt else (int(lt>rt),)):
                a=delta+rt-lt
                et=expseries(F(a),L)
                ee=expseries(F(1),L)
                den=[1-x]+[-x*ee[i] for i in range(1,L+1)]
                right=conv(et,invseries(den,L),L)
                right=[beta**(i+1)*x**delta*right[i] for i in range(L+1)]
                left=[x**delta]+[x**(lt+1-rt)*A[i]/factorial(i) for i in range(1,L+1)]
                assert left==right
                gap_checks+=1
    # Whole templates: n up to 15, a few free gaps, including a completely
    # constrained suffix after a low mark; arbitrary constrained slot order.
    template_checks, completions=0,0
    for _ in range(32):
        n=rng.randrange(11,16); N=n-11
        marks=list(range(1,5))+list(range(n-6,n+1))
        rng.shuffle(marks); marks=tuple(marks)
        b=rng.randrange(1,5); pos=marks.index(b)
        free=tuple(sorted(rng.sample(range(pos+1),rng.randint(1,min(3,pos+1)))))
        constrained=[i for i in range(12) if i not in free]
        q=rng.randint(0,N); L=N-q
        # Record an arbitrary relative order (ranks 0..q-1).
        ranks=list(range(q)); rng.shuffle(ranks)
        slots=[[] for _ in range(12)]
        for a in ranks:
            slots[rng.choice(constrained)].append(a)
        # Reindex in positional order by preserving the relative ranks.
        # A canonical choice of q generic values determines every fixed descent.
        generic=tuple(range(5,n-6))
        fixed=tuple(tuple(generic[a] for a in s) for s in slots)
        skeleton=assemble(marks,fixed)
        D=des(skeleton)
        endpoints=(0,)+marks+(n+1,)
        gamma=sum(int(endpoints[i]>endpoints[i+1])+int(endpoints[i+1]>=n-6)-int(endpoints[i]>=n-6) for i in free)
        assert 0<=gamma<=len(free) and gamma<=D
        x=F(-1,2) if _%2 else F(2,3); beta=1-x
        den=[1-x]+[-x*expseries(F(1),L)[i] for i in range(1,L+1)]
        inverse=invseries(den,L)
        f=expseries(F(gamma),L)
        for i in free:
            f=conv(f,inverse,L)
        rhs=F(factorial(N),factorial(q))*beta**(L+len(free))*x**D*f[L]
        lhs=F(0)
        for w in permutations(generic):
            selected=w[:q]
            if tuple(sorted(selected))!=selected:
                continue
            remaining=w[q:]
            for lengths in compositions(L,len(free)):
                fill=[tuple(selected[a] for a in s) for s in slots]
                j=0
                for i,ell in zip(free,lengths):
                    fill[i]=remaining[j:j+ell]
                    j+=ell
                lhs += x**des(assemble(marks,tuple(fill)))
                completions+=1
        assert lhs==rhs
        template_checks+=1
    print("Exact descent EGFs: %d single gaps, %d whole templates, %d completions."%(gap_checks,template_checks,completions))

def test_constants():
    e=F(8,3)
    tail=e**-2/(1-e**-6)+e**-1/(1-e**-3)+e**-2/(1-e**-1)
    assert tail==F(1593363,2091320)<F(4,5)
    assert factorial(11)*120*7**12*factorial(6)<10**23
    assert 16*F(6,5)**10<100
    assert 100*4**9<10**8
    assert 6**6<10**5
    assert 4*10**8*2**11*10**5*50<10**19
    print("Exact rational and integer bounds: PASS (no huge-n direct test).")

if __name__=="__main__":
    test_prefix_and_labels()
    test_exposure()
    test_gap_formula()
    test_constants()
