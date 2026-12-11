"""Verify the finite rotation-word observation for binary digit parity at 3n.

Run with Python 3, without -O. No dependencies. Bits include the leading 1.
The search uses the R(b)+3/sqrt(b) subtree bound proved in the research note:
https://github.com/frankhufh-byte/math/blob/main/binary-times-three.md
The finite checks support the proofs in the companion paper.
The exact infinite formula and uniqueness remain open.
"""
from fractions import Fraction as Q

def children(node):
    b, (u,v,w), (x,y,z) = node
    base = (u+v,-u-w,v+w)
    yield 2*b, base, (x,-x,y)
    yield 2*b+1, (base[0]+x,base[1]-x,base[2]+y), (y,-z,z)

def numerator(node):
    u,v,w = node[1]
    return 7*(u+w)**2 + (u+w+4*v)**2  # 28*b*R(b)^2

def discarded(N, b, bestN, bestB):
    # Equivalent to (sqrt(N/28)+3)/sqrt(b) < sqrt(bestN/(28*bestB)).
    T = b*bestN - bestB*(N+252)
    return T > 0 and T*T > 1008*N*bestB*bestB

def certified_prefix(depth):
    initial = (0, (0,0,0), (1,-1,-1))
    frontier = [list(children(initial))[1]]
    bestN, bestB = 0, 1
    for level in range(1,depth+1):
        vals = [(node,numerator(node)) for node in frontier]
        for node,N in vals:
            b = node[0]
            if N*bestB > bestN*b:
                bestN,bestB = N,b
        frontier = [node for node,N in vals if not discarded(N,node[0],bestN,bestB)]
        if level == 115:
            lo, hi = Q('1.136562539928320975'), Q('1.136562539928320994')
            assert lo**2 < Q(bestN,28*bestB) < hi**2
            assert all(discarded(numerator(node),node[0],28*(hi**2).numerator,
                                 (hi**2).denominator) for node in frontier)
        if level != depth:
            frontier = [child for node in frontier for child in children(node)]
    l = min(node[0] for node in frontier)
    r = max(node[0] for node in frontier)
    return format(l,'b')[:depth-(l^r).bit_length()],len(frontier)

def atan_recip(q):
    # Alternating bounds on atan(1/q).
    S = sum(Q((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(12))
    return S,S+Q(1,25*q**25)

def cos_bounds(x):
    # For 0 <= x <= 1.3 the alternating terms decrease from the start.
    assert 0 <= x <= Q(13,10)
    t = S = Q(1)
    for k in range(1,8):
        t *= -x*x/Q((2*k-1)*(2*k))
        S += t
    return S,S-t*x*x/Q(15*16)

def alpha_bounds():
    a,b = atan_recip(5)
    c,d = atan_recip(239)
    pi_lo,pi_hi = 16*a-4*d,16*b-4*c  # Machin's identity
    lo,hi = Q('0.3849732719'),Q('0.3849732720')
    L = cos_bounds(pi_hi*lo)[0]
    U = cos_bounds(pi_lo*hi)[1]
    assert L > U > 0 and 8*L*L > 1 > 8*U*U
    return lo,hi  # cos decreases, cos(pi*alpha)=1/(2*sqrt(2))

def check():
    s,survivors = certified_prefix(3000)
    assert (survivors,len(s)) == (28,2992)
    assert '11' not in s and '000' not in s
    phase_check(s)
    period = '1010010100100'
    first = next(i+1 for i,bit in enumerate(s) if bit!=period[i%13])
    assert first == 78
    lo,hi = alpha_bounds()
    # A rational phase for this finite test, not an asserted exact intercept.
    beta = Q('0.97245')
    ones = 0
    for n,bit in enumerate(s,1):
        ones += int(bit)
        # Certify floor(n*alpha+beta) for every admissible alpha.
        assert ones <= n*lo+beta and n*hi+beta < ones+1
    print(f'Depth 3000: {survivors} surviving prefixes, {len(s)} common bits.')
    print(f'First difference from the 13-bit periodic word: position {first}.')
    print(f'All {len(s)} common bits agree with the rotation word (beta={float(beta)}).')

def phase_check(bits):
    # Exact arithmetic in Q(sqrt(-7)), encoded as a+b*sqrt(-7).
    def mul(v,w):
        a,b=v; c,d=w
        return (a*c-7*b*d,a*d+b*c)
    rho=(Q(1,4),Q(1,4)); H=(Q(1,4),Q(3,28)); A=(0,Q(-2,7))
    power=(1,0); Z=(0,0); sign=1
    for k,bit in enumerate(bits[:20]):
        if bit=='1':
            c,d=mul(A,power); Z=(Z[0]+sign*c,Z[1]+sign*d); sign=-sign
        if k<19: power=mul(power,rho)
    overlap=mul((Z[0],-Z[1]),mul(H,power))[0]
    assert bits[19]=='0' and sign==1 and sign*overlap*2**19 == Q(2120,7)

def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])

def convex_hull(points):
    pts=sorted(set(points))
    def chain(points):
        h=[]
        for p in points:
            while len(h)>=2 and cross(h[-2],h[-1],p)<=0:
                h.pop()
            h.append(p)
        return h[:-1]
    return chain(pts)+chain(reversed(pts))

def hull_certificate(f,previous):
    # At depth 16 enumerate all state increments in their natural order.
    states=[f]
    for _ in range(16):
        states=[v for a,b,c in states for v in ((a,-a,b),(b,-c,c))]
    x=y=0; points=[(x,y)]
    for u,v,w in states:
        du=(u+w)//2; x+=du; y+=du+2*v
        points.append((x,y))
    hull=convex_hull(points[::16])
    assert len(hull)==22
    edges=list(zip(hull,hull[1:]+hull[:1]))
    checked=[]; worst=None
    for i in range(64):
        w=previous+format(i,'06b')
        if '11' in w[:-1] or '000' in w[:-1]: continue
        if not (w.endswith('11') or w.endswith('000')): continue
        checked.append(w)
        for a,b in edges:
            dx,dy=b[0]-a[0],b[1]-a[1]
            den=7*dx*dx+dy*dy
            det=min(cross(a,b,p) for p in points[i<<10:(i+1)<<10])
            assert det>0 and det*det>25*den
            sq=Q(det*det,den)
            worst=sq if worst is None else min(worst,sq)
    assert len(checked)==3 and worst==Q(47,8)**2
    print(f"Previous digit {previous}: {', '.join(checked)}. Minimum depth-16 clearance 47/8.")

def direct_checks():
    def t(n): return (-1)**(n.bit_count()%2)
    P=(0,0,0); nodes=[(0,(0,0,0),(1,-1,-1))]
    for _ in range(9): nodes=[c for q in nodes for c in children(q)]
    for b,computed,f in nodes:
        assert P==computed and f==tuple(t(b)*t(3*b+i) for i in range(3))
        P=tuple(a+c for a,c in zip(P,f))
    # The dyadic anchor formulas satisfy the same order-three recurrence.
    for b,target in [(1,[1,0,0]),(5,[-1,2,4])]:
        assert [sum(t(n)*t(3*n) for n in range(b<<h)) for h in range(3)]==target

if __name__=='__main__':
    if not __debug__: raise SystemExit('Run without -O: the certificate uses assertions.')
    direct_checks()
    for f,p in [((1,-1,-1),'0'),((-1,1,-1),'1')]: hull_certificate(f,p)
    check()
