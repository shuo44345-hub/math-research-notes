"""Exact auxiliary regressions for the cap-truncated ball construction.

All computations use rational half-angle parameters and unnormalized normals.
The proof supplies the all-parameter and arbitrary-size conclusions.
"""
from fractions import Fraction as F


def cs(t):
    return (1-t*t)/(1+t*t), 2*t/(1+t*t)


def dot(n,u):
    return n[0]*u[0]+n[1]*u[1]


def det(n,u):
    return n[0]*u[1]-n[1]*u[0]


def sqnorm(n):
    return n[0]**2+n[1]**2


def active_support(n,u,a,b):
    t=dot(n,u)
    assert t>0 and t*t>a*a*sqnorm(n)
    # For cap-active normals the support formula remains rational
    # for rational unnormalized normals and unit orientations.
    return a*t+b*abs(det(n,u))


def run(z,N):
    a,b=cs(z)
    assert 0<a<1 and 0<b<1 and a*a+b*b==1
    c=10/b  # cot(phi); use lower normal (c,-1)
    assert c>a/b
    assert a*c+b+(1-a)*c>0
    assert (c+b)**2>c*c+1  # strict limiting mirror margin
    p=b*b/F(1000)  # tan(delta/2)
    csd,snd=cs(p)
    assert 0<p<F(1,10)
    delta=a*csd+b*snd  # right edge h(delta angle)
    du=2*p/(N-1)
    rp=F(3,4)*du  # rational half-angle radius
    cr,_=cs(rp)

    # On [-p,p], derivative of 2 arctan(t) is between
    # 2/(1+p^2) and 2. Also x/(1+x^2)<=arctan(x)<=x for x>=0.
    # Therefore the chosen open arcs cover the right arc, and each
    # center lies only in its own interval.
    assert 2*rp/(1+rp*rp)>du
    assert 2*rp<2*du/(1+p*p)

    low=(c,-F(1))
    B0=a*c+b
    data=[]
    for i in range(N):
        ti=-p+i*du
        u=cs(ti)
        t=u[1]/u[0]
        # Invert B/A=tan(eta) exactly, with q=cot(psi).
        q=(b*c-t*(a*c+2*b))/(b+a*t)
        assert q>0
        A=a*(q+c)+2*b
        B=b*(c-q)
        assert B*u[0]==A*u[1]
        R=A/u[0]
        n=(q,F(1))
        bp=R*cr-B0  # unnormalized upper halfspace offset
        assert bp>0
        data.append((u,n,bp))

    upper_checks=mirror_checks=strip_checks=angle_checks=0
    for i,(u,n_i,b_i) in enumerate(data):
        # Lower constraint n=(cot(phi),-1); center (0,y)
        # places this lower constraint at equality.
        hlow=active_support(low,u,a,b)
        assert det(low,u)>0  # lower normal angle < orientation
        y=hlow-B0
        assert -y+hlow==B0
        assert 0<=delta<1
        hright=active_support((F(1),F(0)),u,a,b)
        assert hright<=delta
        assert dot((-F(1),F(0)),u)<0
        strip_checks+=2
        for j,(_,n,bp) in enumerate(data):
            h=active_support(n,u,a,b)
            assert det(n,u)<0  # upper normal angle > orientation
            assert (h+y>bp)==(j==i)
            upper_checks+=1
            angle_checks+=1
        for n,bp in [(low,B0)]+[(n,bp) for _,n,bp in data]:
            nx,ny=n
            rn=(-nx,ny)
            assert dot(rn,u)<0
            rb=bp+(1-delta)*nx
            # The cap is inactive for the mirror normal; support is
            # its Euclidean norm. Check the inequality by squaring.
            remaining=rb-ny*y
            assert remaining>0 and remaining**2>sqnorm(rn)
            mirror_checks+=1
    return upper_checks,mirror_checks,strip_checks,angle_checks


def main():
    totals=[0,0,0,0]
    cases=0
    for z in map(F,["1/100","1/10","1/3","1/2","3/4","9/10","99/100"]):
        for N in [2,3,5,10,25]:
            totals=[x+y for x,y in zip(totals,run(z,N))]
            cases+=1
    print(f"Exact rational cap/circular-interval families: {cases} PASS")
    print(f"Intended witness upper-constraint checks (exactly one excluded): {totals[0]} PASS")
    print(f"Strict mirror-slack witness checks: {totals[1]} PASS")
    print(f"Strip checks: {totals[2]}; upper cap-active angle order checks: {totals[3]} PASS")


if __name__=="__main__":
    main()
