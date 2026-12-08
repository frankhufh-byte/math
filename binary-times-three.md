# Binary digit parity under multiplication by 3

Research note, 8 December 2026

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

## Question

Determine $\limsup_{X\to\infty}|D(X)|/\sqrt X$ over all positive
integers $X$. The subsequence $X=5\cdot 2^h$ supplies the lower bound
$\sqrt{32/35}$.

This exploratory note was developed with ChatGPT assistance. The
recurrences and the first thirteen values on each displayed subsequence
were checked by direct integer evaluation.
