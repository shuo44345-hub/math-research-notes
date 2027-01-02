"""Exact degree-three counterexamples and finite Hermite illustrations."""
from fractions import Fraction as F
from math import factorial


def trim(p):
    p = list(p)
    while p and not p[-1]:
        p.pop()
    return p


def plus(a,b):
    c = [F(0)]*max(len(a),len(b))
    for i,x in enumerate(a):
        c[i] += x
    for i,x in enumerate(b):
        c[i] += x
    return trim(c)


def mul(p, a):
    return trim([a*x for x in p])


def dx(p):
    return trim([i*p[i] for i in range(1,len(p))])


def shift(p):
    return [F(0)]+list(p) if p else []


def monic_ops(b,c):
    p = [[F(1)]]
    for j,bj in enumerate(b):
        cand = plus(shift(p[-1]),mul(p[-1],-bj))
        if j:
            cand = plus(cand,mul(p[-2],-c[j-1]))
        p.append(cand)
    return p


def scaled_cubic(t, p, alpha):
    # q3(y/t;t): the coefficient of y^j in alpha_n t^n p_n(y/t)
    return [sum(alpha[n]*t**(n-j)*p[n][j]
                for n in range(j,4)) for j in range(4)]


def discr(p):
    assert len(p)==4 and p[3]==1
    c,b,a,_=p
    d=a*a*b*b-4*b**3-4*a**3*c-27*c*c+18*a*b*c
    P=b-a*a/3
    Q=2*a**3/27-a*b/3+c
    assert d==-4*P**3-27*Q**2
    return d


def check_cubics():
    p=monic_ops([0,0,0],[F(1,2),F(1,4)])
    assert p==[[1],[0,1],[-F(1,2),0,1],[0,-F(3,4),0,1]]
    alpha=[F(1),F(297,100),F(3),F(1)]
    t1=list(map(F,["1/10","1/5","2/5","4"]))
    d1=list(map(F,["-8613/640000","27/31250","-513/2500","48365397/15625"]))
    for t, d in zip(t1,d1):
        q=scaled_cubic(t,p,alpha)
        assert q==[1-F(3,2)*t*t,F(297,100)-F(3,4)*t*t,3,1]
        assert discr(q)==d
        assert 4*(F(3,100)+F(3,4)*t*t)**3-27*(F(3,100)-F(3,4)*t*t)**2==d
    assert [x>0 for x in d1]==[False,True,False,True]
    p=monic_ops([0,-2,-2],[2,1])
    assert p==[[1],[0,1],[-2,2,1],[-4,1,4,1]]
    t2=list(map(F,["1/4","2/5","3/5","2/3"]))
    d2=list(map(F,["-3701/1024","1264/15625","-3751/15625","1264/729"]))
    for t,d in zip(t2,d2):
        q=scaled_cubic(t,p,[F(1)]*4)
        assert q==[1-2*t*t-4*t**3,1+2*t+t*t,1+4*t,1]
        assert discr(q)==d
    assert [x>0 for x in d2]==[False,True,False,True]
    return d1,d2


def badd(*terms):
    out={}
    for term in terms:
        for k,v in term.items():
            out[k]=out.get(k,F(0))+v
    return {k:v for k,v in out.items() if v}


def bshift(p,i=0,j=0,c=1):
    return {(a+i,b+j):c*v for (a,b),v in p.items() if c*v}


def bdiff(p,var):
    return {(i-1,j):i*v for (i,j),v in p.items() if i} if var==0 else {
        (i,j-1):j*v for (i,j),v in p.items() if j}


def hermite(nmax):
    H=[[F(1)],[F(0),F(2)]]
    for n in range(1,nmax):
        H.append(plus(mul(shift(H[n]),2),mul(H[n-1],-2*n)))
    return H


def hbiv(h,n):
    return {(i,n):x/factorial(n) for i,x in enumerate(h) if x}


def beval(p,t):
    q=[F(0)]*(max(i for i,j in p)+1)
    for (i,j),v in p.items():
        q[i]+=v*t**j
    return trim(q)


def prem(a,b):
    a=trim(a)
    assert b
    while a and len(a)>=len(b):
        c=a[-1]/b[-1]
        a=plus(a,[F(0)]*(len(a)-len(b))+mul(b,-c))
    return a


def sturm_real_count(p):
    s=[p,dx(p)]
    assert s[-1]
    while True:
        r=mul(prem(s[-2],s[-1]),-1)
        if not r:
            break
        s.append(r)
    assert len(s[-1])==1, "sample has a repeated root"
    def variation(positive):
        signs=[(1 if q[-1]>0 else -1)*
               (1 if positive else (-1)**(len(q)-1)) for q in s]
        return sum(a!=b for a,b in zip(signs,signs[1:]))
    return variation(False)-variation(True)


def check_hermite():
    H=hermite(16)
    Q=[]
    q={}
    for n,h in enumerate(H):
        q=badd(q,hbiv(h,n))
        Q.append(q)
    identities=counts=0
    for n in range(2,17):
        q=Q[n]
        assert dx(H[n])==mul(H[n-1],2*n)
        assert plus(dx(dx(H[n])),plus(mul(shift(dx(H[n])),-2),mul(H[n],2*n)))==[]
        assert bdiff(q,0)==bshift(Q[n-1],j=1,c=2)
        assert bdiff(q,1)==badd(bshift(Q[n-1],i=1,c=2),
                                 bshift(Q[n-2],j=1,c=-2))
        assert bshift(bdiff(q,1),j=1)==badd(
            bshift(bdiff(q,0),i=1),bshift(bdiff(bdiff(q,0),0),c=-F(1,2)))
        assert badd(q,bshift(Q[n-1],c=-1))==hbiv(H[n],n)
        identities+=6
        if n<=12:
            assert sturm_real_count(beval(q,F(1,20)))==n%2
            assert sturm_real_count(beval(q,F(10)))==n
            counts+=2
    return identities,counts


def main():
    d1,d2=check_cubics()
    print("PASS: Chebyshev cubic discriminants "+", ".join(map(str,d1)))
    print("PASS: all-normalizations-one cubic discriminants "+", ".join(map(str,d2)))
    identities,counts=check_hermite()
    print(f"PASS: {identities} exact Hermite recurrence/derivative/differential/difference identities (N=2..16)")
    print(f"PASS: {counts} exact Sturm real-root counts at t=1/20 and t=10 (N=2..12)")
    print("Finite illustrations only; see proof.md for all-degree and asymptotic proofs.")


if __name__=="__main__":
    main()
