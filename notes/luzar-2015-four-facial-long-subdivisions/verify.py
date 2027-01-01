#!/usr/bin/env python3
"""Finite exact regressions on small oriented plane maps and thread expansions."""
from itertools import permutations, product, combinations
from collections import Counter


def cycles(p):
    unseen=set(range(len(p)))
    out=[]
    while unseen:
        x=min(unseen)
        c=[]
        while x in unseen:
            unseen.remove(x); c.append(x); x=p[x]
        out.append(tuple(c))
    return out


def face_walks(rotation):
    return cycles(tuple(rotation[d^1] for d in range(len(rotation))))


def connected(rotation):
    seen={0}; stack=[0]
    while stack:
        d=stack.pop()
        for w in (d^1,rotation[d]):
            if w not in seen:
                seen.add(w); stack.append(w)
    return len(seen)==len(rotation)


def canonical(rotation):
    # Pick a root dart; traverse sigma and alpha by assigning each new dart
    # pair its next two labels, starting with the root as 0.
    codes=[]
    for root in range(len(rotation)):
        labels={root:0,root^1:1}; order=[root,root^1]
        for d in order:
            w=rotation[d]
            if w not in labels:
                labels[w]=len(order);labels[w^1]=len(order)+1
                order.extend((w,w^1))
        assert len(order)==len(rotation)
        codes.append(tuple(labels[rotation[d]] for d in order))
    return min(codes)


def plane_maps(m):
    count=0; reps=set()
    for rot in permutations(range(2*m)):
        if len(cycles(rot))-m+len(face_walks(rot))!=2 or not connected(rot):
            continue
        count+=1
        reps.add(canonical(rot))
    return count,sorted(reps)


def partitions(n):
    if n==0:
        yield ()
        return
    def rec(seq):
        if len(seq)==n:
            yield tuple(seq);return
        for c in range(min(4,max(seq,default=-1)+2)):
            yield from rec(seq+[c])
    yield from rec([])


def base_proper(faces,col):
    return all(d//2==f[(i+1)%len(f)]//2 or
               col[d//2]!=col[f[(i+1)%len(f)]//2]
               for f in faces for i,d in enumerate(f))


def components(g, vertices):
    rem=set(vertices)
    while rem:
        start=rem.pop(); seen={start}; stack=[start]
        while stack:
            new=g[stack.pop()]&rem
            rem-=new; seen|=new;stack.extend(new)
        yield seen


def solve_lists(g, lists):
    colors={}
    def visit():
        if len(colors)==len(lists):
            return True
        choices=[]
        for u in lists:
            if u in colors:continue
            avail=lists[u]-{colors[v] for v in g[u] if v in colors}
            if not avail:return False
            choices.append((len(avail),-len(g[u]),u,avail))
        _,_,u,avail=min(choices,key=lambda x:x[:3])
        for c in sorted(avail):
            colors[u]=c
            if visit():return True
            del colors[u]
        return False
    assert visit()
    assert all(colors[u] in lists[u] for u in lists)
    assert all(colors[u]!=colors[v] for u in lists for v in g[u]&lists.keys())
    return colors


def ports(faces,col):
    # Port d denotes the start endpoint incidence of oriented dart d.
    H=[{d^1} for d in range(2*len(col))]
    for f in faces:
        for i,d in enumerate(f):
            z=f[(i+2)%len(f)]
            if d//2!=z//2 and col[d//2]==col[z//2]:
                H[d^1].add(z); H[z].add(d^1)
    assert all(len(x)<=3 for x in H)
    assert not any(len(c)==4 and all(len(H[u])==3 for u in c)
                   for c in components(H,range(len(H))))
    return H


def expand(faces,lengths):
    # Vertices of conflict graphs are ordered pairs (base edge, index from
    # its dart-0 port). A face walk uses each thread forward or reversed.
    out=[]
    for f in faces:
        walk=[]
        for d in f:
            e,b=divmod(d,2)
            inds=range(lengths[e]) if b==0 else range(lengths[e]-1,-1,-1)
            walk.extend((e,i) for i in inds)
        out.append(tuple(walk))
    return out


def conflict(walks,lengths):
    H={(e,i):set() for e,k in enumerate(lengths) for i in range(k)}
    slots={u:[] for u in H}
    for walk in walks:
        for j,u in enumerate(walk):
            for t in (-4,-3,-2,-1,1,2,3,4):
                v=walk[(j+t)%len(walk)]
                slots[u].append(v)
                if u!=v:H[u].add(v)
    assert all(len(x)==16 for x in slots.values())
    return H,slots


def contacts(faces):
    """Directed side/direction contacts, counted with multiplicity."""
    C=Counter()
    for f in faces:
        for i,d in enumerate(f):
            for t,b in ((1,1- (d&1)),(-1,d&1)):
                z=f[(i+t)%len(f)]
                if d//2!=z//2:
                    C[d//2,z//2,b]+=1
    return C


def assert_valid(g,color):
    assert set(color)==set(g)
    assert all(color[u]!=color[v] for u in g for v in g[u])


def uniform(faces,col):
    P=ports(faces,col)
    shade=solve_lists(P,{i:{0,1,2} for i in range(len(P))})
    full={}
    for e,b in enumerate(col):
        a,c=shade[2*e],shade[2*e+1]
        assert a!=c
        middle=({0,1,2}-{a,c}).pop()
        for i,x in enumerate((a,middle,c)):
            full[e,i]=3*b+x+1
    lengths=(3,)*len(col)
    g,_=conflict(expand(faces,lengths),lengths)
    assert_valid(g,full)
    return full


def mixed(faces,col,lengths,uniform_colors):
    g,slots=conflict(expand(faces,lengths),lengths)
    colored={u:c for u,c in uniform_colors.items() if lengths[u[0]]==3}
    assert all(colored[u]!=colored[v] for u in colored for v in g[u]&colored.keys())
    U=set(g)-set(colored)
    H={u:g[u]&U for u in U}
    lists={u:set(range(1,14))-{colored[v] for v in g[u]&colored.keys()} for u in U}
    assert all(len(g[u])<=13 and len(lists[u])>=len(H[u]) for u in U)
    C=contacts(faces)
    stats=Counter()
    for comp in components(H,U):
        stats["components"]+=1
        eids=sorted({u[0] for u in comp})
        found=False
        for e,f in permutations(eids,2):
            c0,c1=C[e,f,0],C[e,f,1]
            if c0+c1==0:continue
            found=True
            if c0+c1==1:
                # Recover the unique corner and index each thread from it.
                for a in faces:
                    for j,d in enumerate(a):
                        if d//2!=e:continue
                        z=a[(j+1)%len(a)]
                        if z//2==f: eb=1-(d&1);fb=z&1
                        else:
                            z=a[(j-1)%len(a)]
                            if z//2!=f:continue
                            eb=d&1;fb=1-(z&1)
                        def ix(h,b,i):return h,i if b==0 else 3-i
                        v=[ix(e,eb,0),ix(e,eb,1),ix(f,fb,0),ix(f,fb,3)]
                        ed={tuple(sorted((x,y))) for x,y in combinations(v,2) if y in H[x]}
                        assert len(ed)==5 and tuple(sorted((v[1],v[3]))) not in ed
                stats["diamond"]+=1
            else:
                b=0 if c0 else 1
                u=(e,1 if b==0 else 2)
                # Count the f occurrences in all sixteen offset slots.
                assert sum(v[0]==f for v in slots[u])>=5
                assert len(g[u])<=12 and len(lists[u])>len(H[u])
                stats["duplicate"]+=1
            break
        if not found:
            e=eids[0];u=(e,1)
            assert len(H[u])==3 and set(range(3*col[e]+1,3*col[e]+4))|{13}<=lists[u]
            assert len(lists[u])>len(H[u])
            stats["isolated-palettes"]+=1
    colored.update(solve_lists(H,lists))
    assert_valid(g,colored)
    return colored,stats


def restore_length(faces,lengths,short_colors):
    """Lift a capped coloring one insertion at a time, checking old conflicts."""
    target=tuple(lengths);cur=list(map(lambda t:min(t,4),target))
    color=dict(short_colors);steps=0
    for e,t in enumerate(target):
        while cur[e]<t:
            # Insert an edge at an internal position of this thread.
            j=2; cur[e]+=1
            color={(f,i+(f==e and i>=j)):c for (f,i),c in color.items()}
            g,_=conflict(expand(faces,tuple(cur)),tuple(cur))
            new=(e,j)
            assert len(g[new])<=12
            assert all(color[u]!=color[v] for u in color for v in g[u]&color.keys())
            color[new]=min(set(range(1,14))-{color[v] for v in g[new]})
            assert_valid(g,color)
            steps+=1
    return steps


def cyclic3(faces,col):
    return max(col,default=-1)<=2 and all(
        len({col[e] for e in {d//2 for d in f}})==len({d//2 for d in f})
        for f in faces)


def cap4(faces,col,lengths):
    cap=tuple(min(k,4) for k in lengths)
    color={(e,i):4*col[e]+i+1 for e,k in enumerate(cap) for i in range(k)}
    assert_valid(conflict(expand(faces,cap),cap)[0],color)
    return restore_length(faces,lengths,color)


def main():
    print("Exact finite regressions of the constructions (not a proof by enumeration).")
    totals=Counter();categories=Counter()
    for m in range(1,5):
        count,reps=plane_maps(m)
        uniform_count=mixed_count=cyclic_count=restores=cyclic_restores=0
        for rot in reps:
            faces=face_walks(rot)
            for col in partitions(m):
                if not base_proper(faces,col):continue
                c=uniform(faces,col);uniform_count+=1
                for lengths in product((3,4),repeat=m):
                    if all(k==3 for k in lengths):continue
                    cc,stat=mixed(faces,col,lengths,c);mixed_count+=1
                    categories.update(stat)
                    # Restore one length in each mixed capped example with a 4-thread.
                    e=lengths.index(4);target=list(lengths);target[e]=6
                    restores+=restore_length(faces,tuple(target),cc)
                if cyclic3(faces,col):
                    # Mixed short threads and arbitrarily long threads (finite test).
                    for lengths in product((1,2,4,6),repeat=m):
                        cyclic_restores+=cap4(faces,col,lengths);cyclic_count+=1
        print(f"m={m}: labelled plane rotations={count}, canonical maps={len(reps)}, base palettes/uniform3={uniform_count}, mixed34={mixed_count}, long restore steps={restores}, cyclic3 cases={cyclic_count}, cyclic restore steps={cyclic_restores}")
        totals.update({"rotations":count,"maps":len(reps),"uniform3":uniform_count,
                       "mixed34":mixed_count,"restores":restores,
                       "cyclic3":cyclic_count,"cyclic_restores":cyclic_restores})
    print("totals:",", ".join(f"{k}={v}" for k,v in totals.items()))
    print("mixed component cases:",", ".join(f"{k}={categories[k]}" for k in
          ("components","diamond","duplicate","isolated-palettes")))
    assert categories["diamond"] and categories["duplicate"] and categories["isolated-palettes"]
    print("PASS exact face-walk, port, corner-slot, list and restoration checks.")


if __name__=="__main__":
    main()
