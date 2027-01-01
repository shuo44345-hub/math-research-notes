"""Exact fixed-core certificates and arithmetic regression; no host enumeration."""
from functools import lru_cache
from itertools import combinations, product

def edges(*pairs):
    return {tuple(sorted(x)) for x in pairs}

def core(t):
    return set(combinations(range(t), 2)) | edges((0,t),(0,t+1),(1,t+1),(t,t+1))

def augment(E, v, ns):
    return E | edges(*((v,u) for u in ns))

def spectra(n,E):
    adj=[[] for _ in range(n)]
    for a,b in E:
        adj[a].append(b)
        adj[b].append(a)
    @lru_cache(None)
    def walk(v,b,mask):
        if v==b:
            return frozenset((0,))
        out=set()
        for u in adj[v]:
            if not (mask>>u)&1:
                out.update(1+l for l in walk(u,b,mask|(1<<u)))
        return frozenset(out)
    return {(a,b):walk(a,b,1<<a) for a,b in combinations(range(n),2)}

def pair(a,b):
    return tuple(sorted((a,b)))

def good(S,a,b,lengths):
    return set(lengths)<=S[pair(a,b)]

def codes(ps):
    return {"".join(map(str,p)) for p in ps}

def cycle(E,cyc):
    order=tuple(map(int,cyc))
    return len(order)==8 and set(order)==set(range(8)) and all(
        pair(a,b) in E for a,b in zip(order,order[1:]+order[:1]))

small=0
for t in (2,3,4,5):
    S=spectra(t+2,core(t))
    assert good(S,t,t+1,range(1,t+2))
    small+=1
    if t in (2,3):
        assert good(S,0,1,range(1,4))
        small+=1
    if t==3:
        for a in (0,1):
            assert good(S,a,2,range(1,5))
            small+=1
    if t==4:
        assert codes(p for p in S if not set(range(2,6))<=S[p])=={"01","05"}
        assert S[(0,1)]=={1,2,3}
        assert S[(0,5)]=={1,2,3,4}
        assert S[(1,5)]=={1,2,3,4,5}
        small+=len(S)+3
    if t==5:
        assert codes(p for p in core(t) if not set(range(1,7))<=S[p])=={"01","06"}
        assert S[(0,1)]==set(range(1,5))
        assert S[(0,6)]==set(range(1,6))
        for triple in combinations(range(7),3):
            assert any(good(S,*p,range(1,7)) for p in combinations(triple,2))
            small+=1

H=core(4)
rows={
    "0123":("01 05","01 14 24 25 34 35 46 56"),
    "0125":("05","14 24 25 34 35 36 46"),
    "0135":("05","14 24 25 26 34 35 46"),
    "0145":("01","01 14 24 25 26 34 35 36"),
    "0235":("05","14 16 24 25 34 35 46"),
    "1234":("46","06 14 24 25 34 35 56"),
    "1235":("05","06 14 24 25 34 35 46"),
}
fan_count=pair_count=0
for Z in combinations(range(6),4):
    key="".join(map(str,Z))
    S=spectra(7,augment(H,6,Z))
    eb={p for p in S if not {2,4,6}<=S[p]}
    ob={p for p in S if not {1,3,5}<=S[p]}
    assert codes(eb)==set(rows.get(key,("",""))[0].split())
    if key in rows:
        assert codes(ob)==set(rows[key][1].split())
    for a,b in eb:
        for c in set(range(7))-{a,b}:
            assert not (pair(a,c) in ob and pair(b,c) in ob)
    for triple in combinations(range(7),3):
        assert not all(p in eb for p in combinations(triple,2))
        for p1,p2 in product(range(2), repeat=2):
            labels=(0,p1,p2)
            assert any(
                pair(triple[i],triple[j]) not in
                (eb if labels[i]==labels[j] else ob)
                for i,j in combinations(range(3),2)
            )
            fan_count+=1
    pair_count+=len(S)

Hp=augment(H,6,(0,1,5))
S=spectra(7,Hp)
assert codes(p for p in S if not set(range(2,6))<=S[p])=={"01"}
assert S[(0,1)]=={1,2,3,4}
witnesses={
    "234":"01237456", "235":"02731654", "236":"01237654",
    "245":"01327456", "246":"01327456", "256":"01327654",
    "345":"01237456", "346":"01237456", "356":"01237654",
    "456":"02315476",
    "0123":"02371654", "0124":"01327456", "0125":"03271654",
    "0126":"01327654", "0134":"01237456", "0135":"02371654",
    "0136":"01237654", "0145":"02316547", "0146":"02315476",
    "0156":"02316754",
}
assert len(witnesses)==20
for W,cyc in witnesses.items():
    assert cycle(augment(Hp,7,tuple(map(int,W))),cyc)
coverage=0
for W in list(combinations(range(7),4))+list(combinations(range(2,7),3)):
    E=augment(Hp,7,W)
    assert any(cycle(E,cyc) for cyc in witnesses.values())
    coverage+=1
assert cycle(augment(augment(H,6,(2,3,4)),7,(2,3,4)),"01263745")

def L(s): return 10*s//3
def F5(s): return max(L(s),5*s-22)
def F45(s): return max(L(s),(9*s)//2-15)
def F(s): return max(7*s//2,(9*s)//2-15)
for s in range(2,14):
    assert 40*s>3*s*s+12
for m in range(2,8):
    b=m*(m-1)//2-(m==7)
    assert 3*b<=10*(m-1)
for m in range(8,201):
    assert max(2*m+3,3*m-5)==3*m-5
    assert 3*(3*m-5)<10*(m-1)
for s in range(15):
    assert F45(s)==F5(s)
for s in range(14,201):
    assert F5(s)-F5(s-1)==5
for s in range(15,201):
    assert F45(s)-F45(s-1)>=4
    assert F45(s)-F45(s-2)==9
count=0
for f in (F5,F45,F):
    assert f(0)==0
    for s in range(101):
        for t in range(101):
            assert f(s+t)>=f(s)+f(t)
            assert f(s+1)>=f(s)
            count+=1
assert F(6)==21

print("fixed core spectra: small checks =",small)
print("four-neighbor fan: 15 graphs,",pair_count,"pair spectra,",fan_count,"triple/parity checks")
print("enlarged core: 21 pair spectra, 20 explicit cycles,",coverage,"attachment cases; two B-type cycle")
print("arithmetic: small-order, increments,",count,"superadditivity pairs")
print("PASS: exact local certificates and finite arithmetic regression")
