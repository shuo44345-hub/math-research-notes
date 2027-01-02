#!/usr/bin/env python3
"""Exact polynomial certificates and direct rational Schur complements."""
from fractions import Fraction as F
from random import Random


class Poly:
    """Small sparse commutative polynomials with integer coefficients."""
    def __init__(self, terms):
        self.terms = {m: c for m,c in terms.items() if c}

    @staticmethod
    def lift(a):
        return a if isinstance(a,Poly) else Poly({"":a})

    def __add__(self, other):
        other=Poly.lift(other)
        t=dict(self.terms)
        for m,c in other.terms.items():
            t[m]=t.get(m,0)+c
        return Poly(t)

    __radd__=__add__

    def __neg__(self):
        return Poly({m:-c for m,c in self.terms.items()})

    def __sub__(self,other):
        return self+-Poly.lift(other)

    def __rsub__(self,other):
        return Poly.lift(other)+-self

    def __mul__(self,other):
        other=Poly.lift(other)
        t={}
        for m,a in self.terms.items():
            for n,b in other.terms.items():
                k="".join(sorted(m+n))
                t[k]=t.get(k,0)+a*b
        return Poly(t)

    __rmul__=__mul__

    def __eq__(self,other):
        return self.terms==Poly.lift(other).terms


def polynomials():
    a,b,d,e,g,h,i,j,k,l,m,n,o,p,q,z=(Poly({v:1}) for v in "abdeghijklmnopqz")
    checks=[]
    def eq(name,lhs,rhs):
        assert lhs==rhs, name
        checks.append(name)
    # Bottom parameters, with the Appendix A sums written explicitly.
    alpha=g*m*n+g*m*q+g*n*q+m*n*q
    beta=a*b*q+a*g*q+a*h*q+a*n*q+b*g*q+b*l*q+b*m*q+g*h*q+g*l*q+h*l*q+h*m*q+l*n*q
    Ub=b+h+n+g
    Vb=a+l+m+g
    Db=Ub*Vb-g*g
    S=alpha+beta
    X=alpha+b*m*q+h*m*q
    Y=alpha+a*n*q+l*n*q
    eq("S",S,g*m*n+q*Db)
    eq("X",X,g*m*n+q*(m*Ub+g*n))
    eq("Y",Y,g*m*n+q*(n*Vb+g*m))
    eq("bottom diagonal x",g*m*n*(b+h)+n*S+g*X,Ub*Y)
    eq("bottom diagonal y",g*m*n*(a+l)+m*S+g*Y,Vb*X)

    # Corrected and literal printed gamma, unchanged delta.
    gc=d*e*g*h*l*q+d*g*h*j*l*q+d*g*h*k*l*q+e*g*h*i*l*q+e*g*h*j*l*q+g*h*i*j*l*q+g*h*i*k*l*q+g*h*j*k*l*q
    gl=d*e*g*h*l*q+d*g*h*j*l*q+d*g*h*k*l*q+e*g*h*i*l*q+e*g*h*j*l*q+g*h*i*j*l*q+g*h*i*k*l*q+g*h*i*j*k*l*q
    delta=d*g*h*l*p*q+g*h*i*l*p*q+e*g*h*l*o*q+g*h*k*l*o*q+g*h*j*l*o*q+g*h*j*l*p*q+g*h*l*o*p*q
    W=g*h*l*q
    eq("gamma corrected factor",gc,W*((d+i)*(e+k)+j*(d+i+e+k)))
    eq("delta factor",delta,W*((d+i)*p+(e+k)*o+j*(o+p)+o*p))
    eq("literal defect",gl-gc,(i-1)*g*h*j*k*l*q)
    Ut=d+i+o+j
    Vt=e+k+p+j
    Dt=Ut*Vt-j*j
    rx=d*g*h*l*p*q+g*h*i*l*p*q
    ry=e*g*h*l*o*q+g*h*k*l*o*q
    eq("gamma+delta",gc+delta,W*Dt)
    eq("gamma+rx",gc+rx,W*(Vt*(d+i)+j*(e+k)))
    eq("gamma+ry",gc+ry,W*(Ut*(e+k)+j*(d+i)))
    B0=i*j*k*S
    Ns=B0+gc+delta
    Nx=B0+gc+rx
    Ny=B0+gc+ry
    eq("top diagonal x",Ut*Nx,Ns*(d+i)+o*B0+j*Ny)
    eq("top diagonal y",Vt*Ny,Ns*(e+k)+p*B0+j*Nx)
    # Numerators of the direct-edge corrections after common denominator.
    Cnum=h*j*k*(a*b*q+a*g*q+b*g*q+b*l*q+b*m*q)-d*e*g*h*l*q-d*g*h*j*l*q-d*g*h*k*l*q-d*g*h*l*p*q-e*g*h*j*l*q
    Fnum=i*j*l*(a*b*q+a*g*q+a*h*q+a*n*q+b*g*q)-d*e*g*h*l*q-d*g*h*j*l*q-e*g*h*i*l*q-e*g*h*j*l*q-e*g*h*l*o*q
    eq("C compensation",Cnum,h*q*(Vb*b+g*a)*j*k-W*(Vt*d+j*e))
    eq("F compensation",Fnum,l*q*(Ub*a+g*b)*i*j-W*(Ut*e+j*d))
    # Ratio obstruction: z is an arbitrary common shift in gamma.
    eq("common gamma shift",Vt*(Ny+z)-(Ns+z)*(e+k)-p*B0-j*(Nx+z),p*z)
    print("exact sparse polynomial identities:",len(checks))
    print("  "+", ".join(checks))


def appendix(vals,corrected=False,gamma_override=None):
    """Read Appendix A literally, except the explicitly selected change."""
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q=vals
    alpha=g*m*n+g*m*q+g*n*q+m*n*q
    beta=a*b*q+a*g*q+a*h*q+a*n*q+b*g*q+b*l*q+b*m*q+g*h*q+g*l*q+h*l*q+h*m*q+l*n*q
    gamma=d*e*g*h*l*q+d*g*h*j*l*q+d*g*h*k*l*q+e*g*h*i*l*q+e*g*h*j*l*q+g*h*i*j*l*q+g*h*i*k*l*q+g*h*j*k*l*q*(1 if corrected else i)
    if gamma_override is not None:
        gamma=gamma_override
    delta=d*g*h*l*p*q+g*h*i*l*p*q+e*g*h*l*o*q+g*h*k*l*o*q+g*h*j*l*o*q+g*h*j*l*p*q+g*h*l*o*p*q
    S=alpha+beta
    R=i*j*k*S+gamma+delta
    A=a*(alpha+b*m*q+h*m*q)/S
    B=b*(alpha+a*n*q+l*n*q)/S
    C=c+(h*j*k*(a*b*q+a*g*q+b*g*q+b*l*q+b*m*q)-d*e*g*h*l*q-d*g*h*j*l*q-d*g*h*k*l*q-d*g*h*l*p*q-e*g*h*j*l*q)/(j*k*S)
    D=d+d*(gamma+d*g*h*l*p*q+g*h*i*l*p*q)/(i*j*k*S)
    E=e+e*(gamma+e*g*h*l*o*q+g*h*k*l*o*q)/(i*j*k*S)
    FF=f+(i*j*l*(a*b*q+a*g*q+a*h*q+a*n*q+b*g*q)-d*e*g*h*l*q-d*g*h*j*l*q-e*g*h*i*l*q-e*g*h*j*l*q-e*g*h*l*o*q)/(i*j*S)
    G=(alpha+b*m*q+h*m*q)*(alpha+a*n*q+l*n*q)/(m*n*S)
    H=h*(alpha+a*n*q+l*n*q)/S
    I=i+(gamma+d*g*h*l*p*q+g*h*i*l*p*q)/(j*k*S)
    J=(i*j*k*S+gamma+d*g*h*l*p*q+g*h*i*l*p*q)*(i*j*k*S+gamma+e*g*h*l*o*q+g*h*k*l*o*q)/(i*k*S*R)
    K=k+k*(gamma+e*g*h*l*o*q+g*h*k*l*o*q)/(i*j*k*S)
    L=l*(alpha+b*m*q+h*m*q)/S
    M=(alpha+b*m*q+h*m*q)/(g*n)
    N=(alpha+a*n*q+l*n*q)/(g*m)
    O=o*(i*j*k*S+gamma+d*g*h*l*p*q+g*h*i*l*p*q)/R
    P=p*(i*j*k*S+gamma+e*g*h*l*o*q+g*h*k*l*o*q)/R
    Q=h*g*j*l*o*p*q/R
    return (A,B,C,D,E,FF,G,H,I,J,K,L,M,N,O,P,Q)


def paired(vals):
    """Independent factorized corrected move from the pair proof."""
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q=vals
    Ub,Vb=b+h+n+g,a+l+m+g
    S=g*m*n+q*(Ub*Vb-g*g)
    X=g*m*n+q*(m*Ub+g*n)
    Y=g*m*n+q*(n*Vb+g*m)
    w=q*g*h*l/S
    cb=q*h*(Vb*b+g*a)/S
    fb=q*l*(Ub*a+g*b)/S
    Ut,Vt=d+i+o+j,e+k+p+j
    Dt=Ut*Vt-j*j
    s=1+w*Dt/(i*j*k)
    lam=1+w*(Vt*(d+i)+j*(e+k))/(i*j*k)
    mu=1+w*(Ut*(e+k)+j*(d+i))/(i*j*k)
    ct=w*(Vt*d+j*e)/(j*k)
    ft=w*(Ut*e+j*d)/(i*j)
    return (a*X/S,b*Y/S,c+cb-ct,d*lam,e*mu,f+fb-ft,
            X*Y/(m*n*S),h*Y/S,i*lam,j*lam*mu/s,k*mu,l*X/S,
            X/(g*n),Y/(g*m),o*lam/s,p*mu/s,o*p*w/(i*k*s))


def response(vals,moved):
    """Negative Kirchhoff matrix, full four-internal-vertex elimination."""
    # 0=z, 1=L0, 2=R0, 3=bL, 4=bR, 5=tL, 6=tR,
    # 7=x, 8=y, 9=u, 10=v.
    edges=[(0,8),(0,7),(0,1),(0,9),(0,10),(0,2),(7,8),(1,7),
           (1,9),(9,10),(2,10),(2,8),(4,8),(3,7),(5,9),(6,10),
           (5,6) if moved else (3,4)]
    K=[[F(0) for _ in range(11)] for _ in range(11)]
    for (u,v),w in zip(edges,vals):
        K[u][u]-=w
        K[v][v]-=w
        K[u][v]+=w
        K[v][u]+=w
    for a in (7,8,9,10):
        assert K[a][a]<0
        for u in range(11):
            if u==a:
                continue
            for v in range(11):
                if v!=a:
                    K[u][v]-=K[u][a]*K[a][v]/K[a][a]
        for u in range(11):
            K[u][a]=K[a][u]=F(0)
    K=[row[:7] for row in K[:7]]
    assert all(sum(row)==0 for row in K)
    assert all(K[u][v]==K[v][u] for u in range(7) for v in range(7))
    return K


def frac_tuple(xs):
    return ", ".join(str(x) for x in xs)


def sample():
    x=(F(2),)*17
    before=response(x,False)
    literal=appendix(x)
    fixed=appendix(x,True)
    expected=tuple(map(F,("3/4","3/4","2","27/8","27/8","2","9/2","3/4","27/8",
                          "729/256","27/8","3/4","12","12","27/16","27/16","1/16")))
    expected_fixed=tuple(map(F,("3/4","3/4","2","13/4","13/4","2","9/2","3/4","13/4",
                                "169/62","13/4","3/4","12","12","52/31","52/31","2/31")))
    assert literal==expected and fixed==expected_fixed==paired(x)
    assert min(literal)>0 and min(fixed)>0
    after=response(literal,True)
    assert before[1][5]==F(8,15) and after[1][5]==F(2889,5360)
    assert after[1][5]-before[1][5]==F(91,16080)
    assert before[0][1]==F(10,3) and after[0][1]==F(407,120)
    assert before==response(fixed,True)
    print("all2 literal A..Q:",frac_tuple(literal))
    print("all2 corrected A..Q:",frac_tuple(fixed))
    print("all2 literal L0,tL:",before[1][5],"->",after[1][5],
          "difference",after[1][5]-before[1][5])
    print("all2 literal z,L0:",before[0][1],"->",after[0][1])
    print("all2 both output tuples strictly positive; corrected 49 entries agree")
    ones=(F(1),)*17
    assert appendix(ones)==appendix(ones,True)==paired(ones)
    assert response(ones,False)==response(appendix(ones),True)
    y=list(x);y[8]=F(1)
    y=tuple(y)
    assert appendix(y)==appendix(y,True)==paired(y)
    assert response(y,False)==response(appendix(y),True)
    print("all1 and all2 except i=1: literal and corrected responses agree")


def random_checks():
    rng=Random(181201517)
    same=diff=nonnegative=negative=0
    shift_checks=0
    for t in range(360):
        x=[F(rng.randrange(1,12),rng.randrange(1,9)) for _ in range(17)]
        if t%9==0:
            x[8]=F(1)  # input i
        # Alternate large c,f (admissible eventually) and arbitrary c,f.
        if t%2==0:
            x[2]=x[5]=F(10000)
        x=tuple(x)
        fix=appendix(x,True)
        assert fix==paired(x)
        assert all(v>0 for k,v in enumerate(fix) if k not in (2,5))
        before=response(x,False)
        assert before==response(fix,True)
        old=appendix(x)
        assert all(v>0 for k,v in enumerate(old) if k not in (2,5))
        assert old[2]==fix[2] and old[5]==fix[5]
        if min(fix)>=0:
            nonnegative+=1
        else:
            negative+=1
        if x[8]==1:
            same+=1
            assert old==fix and before==response(old,True)
        else:
            diff+=1
            assert before!=response(old,True)
        # An arbitrary positive common gamma shift remains well-defined;
        # if corrected c,f are nonnegative the perturbed tuple also is.
        if min(fix)>=0:
            a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q=x
            gamma=g*h*l*q*((d+i)*(e+k)+j*(d+i+e+k))
            perturbed=appendix(x,gamma_override=gamma+F(1,3))
            assert min(perturbed)>=0 and before!=response(perturbed,True)
            shift_checks+=1
    assert same+diff==nonnegative+negative==360
    print("deterministic rational inputs: 360")
    print("  corrected expanded vs paired and full responses: 360")
    print("  admissible physical outputs:",nonnegative)
    print("  signed direct-edge outputs, algebraic check only:",negative)
    print("  literal equal with i=1:",same)
    print("  literal unequal with i!=1:",diff)
    print("  admissible alternative common-gamma shifts unequal:",shift_checks)


if __name__=="__main__":
    polynomials()
    sample()
    random_checks()
    print("PASS: exact polynomial certificates and rational full-response checks.")
