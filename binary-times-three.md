# Binary digit parity under multiplication by 3

Research note, 8 December 2026. Revised 11 December 2026.

**Current working paper.** [Read the five-page paper](binary-times-three.pdf) · [LaTeX source](binary-times-three.tex) · [Run the exact verifier](verify_binary_three.py).

The paper realizes the sharp constant as the maximum of a continuous normalized curve. Every maximizing mantissa avoids `11` and `000` in binary. For the spectral slope $\alpha=\pi^{-1}\arccos(1/(2\sqrt2))$, its first $N$ binary digits contain $N\alpha+O(1)$ ones and differ from a mechanical word of slope $\alpha$ in at most $O(\log(2N))$ positions. In particular, all maximizing mantissas are irrational. A 3,000-level exact search certifies 2,992 common initial digits. Exact rotation coding at every position and uniqueness remain open.

The sections below retain the original dyadic calculations and the short certificate for the sharp constant.

Let $s_2(n)$ count the ones in the binary expansion of $n$, put
$t(n)=(-1)^{s_2(n)}$, and define
$$
D(X)=\sum_{0\le n<X}t(n)t(3n).
$$
Thus $D(X)$ is the number of parity agreements minus the number of disagreements.

## Results

The discrepancy satisfies $D(X)=O(\sqrt X)$. Put
$\theta=\arccos(1/(2\sqrt2))$. For every integer $h\ge0$,
$$
D(2^h)=1-\frac{2}{\sqrt7}\,2^{h/2}\sin(h\theta),
\qquad
D(5\cdot 2^h)=2^{h/2}
\left(-\cos(h\theta)+\frac{5}{\sqrt7}\sin(h\theta)\right).
$$
In particular, the normalized absolute discrepancy has a larger limit
superior along $5\cdot 2^h$ than along $2^h$:
$$
\limsup_{h\to\infty}\frac{|D(5\cdot 2^h)|}{\sqrt{5\cdot 2^h}}
=\sqrt{\frac{32}{35}},
\qquad
\limsup_{h\to\infty}\frac{|D(2^h)|}{\sqrt{2^h}}
=\frac{2}{\sqrt7}.
$$

## Proof

Define the column vector $F(n)=(u(n),v(n),w(n))^\mathsf{T}$ by
$F(n)_j=t(n)t(3n+j)$ for $j=0,1,2$. The identities
$t(2n)=t(n)$ and $t(2n+1)=-t(n)$ give
$$
F(2n)=(u,-u,v)^\mathsf{T},\qquad
F(2n+1)=(v,-w,w)^\mathsf{T},
$$
so $F(2n)+F(2n+1)=MF(n)$, where
$$
M=\begin{pmatrix}1&1&0\\-1&0&-1\\0&1&1\end{pmatrix}.
$$
For an aligned interval $[q2^h,(q+1)2^h)$, its vector sum is
$M^hF(q)$. The eigenvalues of $M$ are $1$ and
$(1\pm i\sqrt7)/2=\sqrt2\,e^{\pm i\theta}$. They are distinct, so
$\|M^h\|=O(2^{h/2})$. Decomposing $[0,X)$ into aligned dyadic
intervals with at most one interval of each length bounds $|D(X)|$
by a geometric sum of order $\sqrt X$.

For $b=1,5$, write $G_b(h)=D(b2^h)$. It is the first component of
$M^h\sum_{q=0}^{b-1}F(q)$. The starting vectors for $b=1$ and $b=5$
are $(1,-1,-1)^\mathsf{T}$ and $(-1,3,-1)^\mathsf{T}$, respectively.
They give initial triples $(1,0,0)$ and $(-1,2,4)$ for $G_b$.
The characteristic polynomial $(z-1)(z^2-z+2)$ gives the displayed
formulas from these initial values. If $\theta/\pi$ were rational,
$2\cos\theta$ would be an algebraic integer as a sum of roots of unity.
Its square is $1/2$, a rational noninteger. Hence $\theta/\pi$ is
irrational, and density of the rotation gives the two limit superiors.

## A certified enclosure for the sharp constant

Update, 9 December 2026. Let $C_*=\limsup_{X\to\infty}|D(X)|/\sqrt X$.
An integer-arithmetic search through binary prefixes of length at most 115 gives

$
1.136562539928320975 < C_* < 1.136562539928320994.
$

This improves the lower bound from $X=5\cdot 2^h$ by about 19%. The exact
value of $C_*$ remains open in this note.

### Reduction to finite prefixes

Write $P(b)=\sum_{n<b}F(n)=(u,v,w)^\mathsf{T}$ and introduce the linear map
$z(P)=a+i(a+2v)/\sqrt7$, with $a=(u+w)/2$. Then
$z(MP)=\lambda z(P)$ for $\lambda=(1-i\sqrt7)/2$, and
$c(P)=(u-w)/2$ satisfies $c(MP)=c(P)$. Since
$P(2b+d)=MP(b)+dF(2b)$ for $d\in\{0,1\}$, each appended binary digit
changes $c$ by at most 1. Thus $D(b)=\operatorname{Re}z(P(b))+O(\log(2b))$.
For fixed $b$, iterating the zero digit and using the irrational rotation
proved above gives $\limsup_h |D(b2^h)|/\sqrt{b2^h}=|z(P(b))|/\sqrt b$.
Combining these two observations yields

$
C_*=\sup_{b\ge1}R(b),\qquad
R(b)=\frac{|z(P(b))|}{\sqrt b}.
$

If $B$ extends the binary prefix $b$ by $j$ digits, then $B\ge 2^j b$.
The digit recursion and $|z(F(2b))|\le\sqrt{8/7}$ give

$
R(B)\le R(b)+\frac{\sqrt{8/7}}{(\sqrt2-1)\sqrt b}
       < R(b)+\frac{3}{\sqrt b}.
$

The verifier keeps the largest exact $R(b)^2$ seen and discards a prefix
once its whole subtree lies below that lower bound. It checks the stated
upper bound on the prefixes still present at depth 115 and the lower bound
on the largest value already seen. The square-root comparisons reduce to
integer inequalities using
$28bR(b)^2=7(u+w)^2+(u+w+4v)^2$.

### The 13-bit periodic candidate

The periodic candidate here repeats the block **1010010100100**, starting
with its leading 1. Applying the same subtree bound at its 160-bit prefix
shows that all longer prefixes of this periodic expansion have
$R(b)<1.136562539928319$. The explicit 99-bit witness in the verifier
has $R(b)>1.136562539928320$. Thus this particular periodic candidate
cannot attain the sharp constant.

<details>
<summary>Reproduce both bounds with Python 3</summary>

```python
from fractions import Fraction

initial = (1, -1, -1)

def children(node):
    b, (u, v, w), (x, y, z) = node
    base = (u + v, -u - w, v + w)
    yield (2*b, base, (x, -x, y))
    yield (2*b+1, (base[0]+x, base[1]-x, base[2]+y), (y, -z, z))

def numerator(node):
    _, (u, v, w), _ = node
    return 7*(u+w)**2 + (u+w+4*v)**2

def squared(node):
    return Fraction(numerator(node), 28*node[0])

def below(node, target_squared):
    # Tests (sqrt(N/28)+3)^2 / b < target_squared.
    N = numerator(node)
    d = target_squared.denominator
    T = 28*target_squared.numerator*node[0] - d*(N+252)
    return T > 0 and T*T > 1008*N*d*d

def from_bits(bits):
    node = (0, (0, 0, 0), initial)
    for bit in bits:
        node = tuple(children(node))[int(bit)]
    return node

lo = Fraction("1.136562539928320975")
hi = Fraction("1.136562539928320994")
frontier = [from_bits("1")]
best = max(map(squared, frontier))
for depth in range(1, 116):
    best = max(best, max(map(squared, frontier)))
    frontier = [node for node in frontier if not below(node, best)]
    if depth < 115:
        frontier = [child for node in frontier for child in children(node)]
assert best > lo*lo
assert best < hi*hi
assert all(below(node, hi*hi) for node in frontier)

witness = "101001010010010100101001001010010100100101001010010010100101001001010010100101001001010010100100101"
period = "1010010100100"
period_prefix = (period*13)[:160]
w = from_bits(witness)
assert len(witness) == 99 and below(from_bits(period_prefix), squared(w))
assert squared(w) > Fraction("1.136562539928320")**2
assert below(from_bits(period_prefix), Fraction("1.136562539928319")**2)
print("Verified", lo, hi, len(frontier), "surviving prefixes at depth 115")
print("Periodic candidate excluded by the 99-bit witness")
```

</details>

This exploratory note was developed with ChatGPT assistance. The
recurrences and the first thirteen values on each displayed subsequence
were checked by direct integer evaluation.
