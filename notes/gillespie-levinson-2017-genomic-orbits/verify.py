# Exact illustrative checks. Python 3 standard library only.
from itertools import combinations, product
from collections import Counter
from math import comb

def read_order(cells):
    return tuple(sorted(cells, key=lambda p: (-p[0], p[1])))

def inner(cells,p):
    r,c=p
    return (r-1,c) not in cells and (r,c-1) not in cells

def outer(cells,p):
    r,c=p
    return (r+1,c) not in cells and (r,c+1) not in cells

def ballot(w):
    n=max(w, default=0)
    h=[0]*(n+1)
    for x in reversed(w):
        if x:
            h[x]+=1
            if x>1 and h[x]>h[x-1]:
                return False
    return True

def admissible(cells,w):
    f=dict(zip(cells,w))
    if w.count(0)!=1 or not inner(f,cells[w.index(0)]) or not ballot(w):
        return False
    for (r,c),v in f.items():
        if not v:
            continue
        a=f.get((r,c+1),0)
        b=f.get((r+1,c),0)
        if (a and v>a) or (b and v>=b):
            return False
    return True

def omega(cells,w):
    a=list(w); p=a.index(0); M=max(a); k1=k2=0; i=1
    def gap(p,q):
        return sum(abs(x-y) for x,y in zip(cells[p],cells[q]))!=1
    while i<=M:
        old=next((q for q in range(p-1,-1,-1) if a[q]==i),None)
        if old is None:
            break
        k1+=gap(p,old); a[p],a[old]=a[old],0; p=old; i+=1
    while i<=M:
        while a[p+1:].count(i)!=a[p+1:].count(i+1):
            old=a.index(i,p+1)
            k2+=gap(p,old); a[p],a[old]=a[old],0; p=old
        i+=1
    assert outer(set(cells),cells[p])
    ind={c:j for j,c in enumerate(cells)}
    while not inner(ind,cells[p]):
        r,c=cells[p]; up=ind.get((r-1,c)); left=ind.get((r,c-1))
        if left is None or (up is not None and a[up]>=a[left]):
            q=up
        else:
            q=left
        a[p],a[q]=a[q],0; p=q
    z=tuple(a)
    assert admissible(cells,z)
    return z,k1,k2

def diag(n):
    return read_order((r,n-1-r) for r in range(n))

def unhook(s):
    a=[];j=2
    for x in s:
        if x=='X':
            a.append(j);j+=1
        else:
            a.append(int(x) if x!='.' else 0)
    return tuple(reversed(a))

def hook(w):
    return ''.join('.' if x==0 else '1' if x==1 else 'X' for x in reversed(w))

hook_words=hook_steps=hook_orbits=0
for a in range(2,9):
    for b in range(2,9):
        N=a+b+1; cells=diag(N); first=[]
        for ix in combinations(range(a+b-1),b):
            v=['1']*(a+b-1)
            for q in ix:
                v[q]='X'
            first.append('.1'+''.join(v))
        assert len(first)==comb(a+b-1,b)
        trans={}
        for start in first:
            w=unhook(start); totals=Counter(); k2=L=0
            while True:
                z,k,l=omega(cells,w)
                totals[k]+=1; k2+=l;L+=1;w=z
                if w[-1]==0:
                    break
            if start[-1]=='X':
                g=[len(x) for x in start[2:-1].split('1')]
                pred='.1'+'1'.join('X'*v for v in g[1:]+g[:1])+'X'
                expects=(a*(g[0]+1)+2,g[0]+2,1)
            else:
                h=[len(x) for x in start[1:].split('X')]
                t=h[-1];pred='.'+'X'.join('1'*v for v in [t,h[0]-1]+h[1:-2]+[h[-2]+1])
                expects=(t*(b+1)+2,1,t+1)
            assert (hook(w),L,totals[0],totals[b+1])==(pred,*expects)
            assert set(totals)<= {0,1,b+1}
            assert k2==a*totals[0]+totals[1]
            trans[start]=(pred,L,totals[1]+(b+1)*totals[b+1],k2)
        assert sum(v[1] for v in trans.values())==N*len(first)
        todo=set(first); hook_words+=len(first)
        while todo:
            s=min(todo);w=s;L=c1=c2=0
            while w in todo:
                todo.remove(w);w,l,u,v=trans[w];L+=l;c1+=u;c2+=v
            assert w==s and min(c1,c2)>=L-1
            hook_orbits+=1; hook_steps+=L

def partitions(n,k):
    return (p for p in product(range(k+1),repeat=n) if all(x>=y for x,y in zip(p,p[1:])))

def lower_states(cells,h):
    inds={p:j for j,p in enumerate(cells)}
    for marker in range(len(cells)):
        if not inner(inds,cells[marker]):
            continue
        w=[0]*len(cells);cnt=[0]*(h+1)
        def rec(j):
            if j<0:
                yield tuple(w)
                return
            if j==marker:
                yield from rec(j-1)
                return
            r,c=cells[j]
            up=inds.get((r-1,c));right=inds.get((r,c+1))
            for x in range(1,h+1):
                if up is not None and up!=marker and x<=w[up]:
                    continue
                if right is not None and right!=marker and x>w[right]:
                    continue
                if x>1 and cnt[x]>=cnt[x-1]:
                    continue
                w[j]=x;cnt[x]+=1
                yield from rec(j-1)
                cnt[x]-=1
        yield from rec(len(cells)-1)

top_shapes=top_states=top_cases=top_equal_yes=top_equal_no=top_strict=0
for lam in partitions(4,4):
    for mu in partitions(4,4):
        if any(x<y for x,y in zip(lam,mu)):
            continue
        cells=read_order((r,c) for r in range(4) for c in range(mu[r],lam[r]))
        if not 2<=len(cells)<=10:
            continue
        valid=list(lower_states(cells,4))
        if not valid:continue
        top_shapes+=1
        for w in valid:
            assert admissible(cells,w)
            z,k1,k2=omega(cells,w);top_states+=1
            b=w.count(1)
            for A in (b,b+1):
                top_cases+=1
                up=tuple((-1,5+j) for j in range(A)); big=cells+up
                def lift(x):return tuple(v+1 if v else 0 for v in x)+(1,)*A
                L=lift(w);U=tuple(v+1 for v in w)+(0,)+(1,)*(A-1)
                eligible=A>b or 1 in w[:w.index(0)]
                assert admissible(big,L)
                assert admissible(big,U)==eligible
                if A>b:top_strict+=1
                elif eligible:top_equal_yes+=1
                else:top_equal_no+=1
                if eligible:
                    assert omega(big,L)==(U,0,1)
                    assert omega(big,U)==(lift(z),k1+1,k2)
                else:
                    assert omega(big,L)==(lift(z),k1,k2)

rows=[
    ('0211','1210',0,2),
    ('1210','1021',2,0),
    ('1021','2101',1,1),
    ('2101','0211',2,0),
    ('2011','2110',0,2),
    ('2110','0121',2,0),
    ('0121','1201',0,2),
    ('1201','2011',1,1),
]
cells=diag(4)
assert len({x[0] for x in rows})==8
assert set(tuple(map(int,x[0])) for x in rows)=={
    w for w in lower_states(cells,2) if Counter(w)=={0:1,1:2,2:1}
}
for start,end,u,v in rows:
    assert omega(cells,tuple(map(int,start)))==(tuple(map(int,end)),u,v)
assert [tuple(sum(x[j] for x in rows[i:i+4]) for j in (2,3)) for i in (0,4)]==[(5,3),(3,5)]
assert (hook_words,hook_steps,hook_orbits)==(24258,369143,3421)
assert (top_shapes,top_states,top_cases,top_equal_yes,top_equal_no,top_strict)==(1484,6372,12744,4209,2163,6372)
print(f"Isolated hooks a,b=2..8: marker-first states={hook_words}, literal return steps={hook_steps}, complete orbits={hook_orbits}")
print("Both phase inequalities, first-return rotations, lengths and exact costs: PASS")
print(f"Detached rows: lower partition pairs={top_shapes}, states={top_states}, transition tests={top_cases}")
print(f"Equal leading part: eligible={top_equal_yes}, ineligible={top_equal_no}; strict leading part={top_strict}; both costs: PASS")
print("Four-singleton base: all eight states; two 4-cycles, costs (5,3), (3,5): PASS")
