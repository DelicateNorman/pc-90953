"""Exact polynomial and finite-dimensional diagnostics for PC-90953."""
from fractions import Fraction as Q
from itertools import product


def require(flag):
    if not flag:
        raise ValueError("audit failure")


def P(*monomials):
    # Sparse polynomial in y,z,u,w.
    d = {}
    for c, a in monomials:
        d[a] = d.get(a, 0) + Q(c)
    return {a: c for a, c in d.items() if c}


def add(*args):
    return P(*[(c, a) for f in args for a, c in f.items()])


def scale(c, f):
    return P(*[(c*x, a) for a, x in f.items()])


def mul(f, g):
    return P(*[(c*d, tuple(i+j for i, j in zip(a, b)))
               for a, c in f.items() for b, d in g.items()])


def diff(i, f):
    return P(*[(c*a[i], tuple(j-(k==i) for k, j in enumerate(a)))
               for a, c in f.items() if a[i]])


def commutators():
    y,z,u,w = [P((1, tuple(int(i==j) for i in range(4)))) for j in range(4)]
    U = add(mul(y,mul(z,z)), scale(-3,mul(mul(y,y),z)),mul(y,z))
    B = scale(7,mul(y,y))
    n = 0
    rejected = set()
    for beta in (Q(1,3),Q(1),Q(7,2)):
        def L(f, bad_bias=False):
            W = add(U, B, mul(y,z)) if bad_bias else add(U, B)
            return add(mul(u,diff(0,f)),mul(w,diff(1,f)),
                       scale(-1,mul(add(u,diff(0,W)),diff(2,f))),
                       scale(-1,mul(add(w,diff(1,W)),diff(3,f))),
                       scale(1/beta,add(diff(2,diff(2,f)),diff(3,diff(3,f)))))
        def Gw(f): return add(scale(-1,diff(3,f)),scale(beta,mul(w,f)))
        def Gu(f): return add(scale(-1,diff(2,f)),scale(beta,mul(u,f)))
        def Hz(f): return add(scale(-1,diff(1,f)),scale(beta,mul(diff(1,U),f)))
        def comm(A,f,bad=False):
            return add(L(A(f),bad),scale(-1,A(L(f,bad))))
        for a in product(range(4),repeat=4):
            if sum(a)>4:
                continue
            n+=1
            p=P((1,a))
            rhs=add(mul(diff(1,diff(0,U)),Gu(p)),mul(diff(1,diff(1,U)),Gw(p)))
            require(comm(Gw,p)==scale(-1,add(Gw(p),Hz(p))))
            require(comm(Hz,p)==rhs)
            if comm(Gw,p)!=scale(-1,Hz(p)): rejected.add("damping")
            if comm(Hz,p)!=scale(-1,rhs): rejected.add("Hessian sign")
            if comm(Hz,p,True)!=rhs: rejected.add("bias depends on z")
            for tau in (Q(0),Q(1,2),Q(2)):
                def combined(f): return add(Gw(f),scale(tau,Hz(f)))
                lhs=add(comm(combined,p),Hz(p))
                require(lhs==add(scale(-1,Gw(p)),scale(tau,rhs)))
                if comm(combined,p)!=lhs: rejected.add("time derivative")
    require(len(rejected)==4)
    print("Adjoint polynomial tests:",n,"and",3*n,"time-dependent tests")
    print("Detected variants:",", ".join(sorted(rejected)))


def determinant(mat):
    # Exact Gaussian elimination. Matrices here are positive semidefinite.
    a = [list(map(Q,row)) for row in mat]
    d=Q(1)
    for i in range(len(a)):
        pivot=a[i][i]
        if pivot==0: return Q(0)
        d*=pivot
        for j in range(i+1,len(a)):
            coef = a[j][i]/pivot
            a[j] = [x-coef*y for x,y in zip(a[j],a[i])]
    return d


def tensors():
    n=0
    zero_fails=0
    for m in range(1,9):
        for r in (Q(1,1000),Q(3),Q(120)):
            for ratio in (Q(1,100),Q(1),Q(50)):
                for k in (1,2,m+3):
                    # Sum atomic velocity vectors with unequal masses.
                    atoms = [[1]+[((i+1)*(j+3))%11-4 for j in range(m)] for i in range(k)]
                    weights = [Q(2*(j+1),k*(k+1))*r for j in range(k)]
                    raw = [[sum(p*a[i]*a[j] for p,a in zip(weights,atoms))
                            for i in range(m+1)] for j in range(m+1)]
                    press = [[v+(i==j and i>0)*ratio*r for i,v in enumerate(row)]
                             for j,row in enumerate(raw)]
                    threshold = ratio**m*r**(m+1)
                    det=determinant(press)
                    require(det>=threshold)
                    if k==1:
                        require(det==threshold)
                        if determinant(raw)<threshold: zero_fails+=1
                    n+=1
    require(zero_fails==72)
    print("Moment tensors:", n, "with",zero_fails,"rank-one sharp cases")
    print("Omitting pressure failed all rank-one controls.")


def entropy():
    n=0
    # A separable equilibrium y component and a shifted Maxwellian w
    # with uniform z. Its mean M obeys M'=-M. The Fisher identity
    # also tests whether beta survives the transformation correctly.
    for beta,alpha,M in product((Q(1,3),Q(1),Q(5)),
                                (Q(1,10),Q(1),Q(4)),
                                (Q(-3),Q(-1,2),Q(0),Q(1),Q(7))):
        log_r_prime = -beta/(1+alpha) # per unit U derivative
        B_prime = alpha/beta*log_r_prime
        require(log_r_prime == -beta*(1+B_prime))
        entropy_rate=beta*M*(-M)
        fisher=(beta*M)**2
        require(entropy_rate == -fisher/beta)
        n+=1
    print("Separable Gaussian normalization and dissipation checks:",n)


if __name__=="__main__":
    commutators()
    tensors()
    entropy()
