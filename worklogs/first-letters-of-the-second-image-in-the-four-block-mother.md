# First letters of the second image in the four-block mother

Use the full-cycle [four-block action](a-universal-four-block-quotient-with-one-full-return.md)
with permutations multiplying left to right. Keep the notation of
the [first-return calculation](first-returns-for-square-zero-tree-substitutions.md).
The following restriction on a lower bound holds **before** the
normal generation test, with arbitrary overlaps of the supports
of $Q$ and $Q'=PQP^{-1}$.

As there, $S=QX$ is full, $Q'$ is noncrossing in $S$, and
$c(Q)+c(X)=d+1$. Write $v(i)$ for the $X$ cycle of $i$ and
$a(i)=v(iP^{-1})$. Take the free group $F$ of differences
$z_o^{-1}z_V$ inside the free group on all $z_V$, including $z_o$.
Use the tree substitution
$$
       \Phi(z_{v(i)}^{-1}z_{v(iQ)})=z_{a(i)}^{-1}z_{a(iQ)} .
$$
Put $H=\Phi^2(F)$, and let $B$ consist of those vertices $V$
such that some reduced word of $H$ starts with $z_V^{-1}$.
Write $b=\sum_{V\in B}|V|$.

For fixed $P,X$ and **fixed** $B$, the number of possible $Q$ is at most
$$
                      4^d\,b!\prod_{V\notin B}|V|!.                \tag{1}
$$
It costs at most another $2^d$ to allow the set $B$ to vary.
If $t$ is the free rank of $H$, then $|B|\le2t$.
In particular at bounded vertex degrees a superexponential
registration count requires unbounded $b\log(d+1)/d$ and hence
unbounded $t\log(d+1)/d$. A large first image alone does not suffice.

## Reading the cosets

Let $F_V=\Phi(z_o^{-1}z_V)$ and partition darts by the **left
cosets** $F_{v(i)}H$. Every $Q'$ cycle is internal to a class.
Indeed $F_{a(i)}^{-1}F_{a(iQ)}\in H$ by applying $\Phi$ to the
displayed equation. This step does not require normality of $H$.

Take first return $T$ of $S$ within these classes and put
$\tau=TX^{-1}$. Starting at $i_0=i$, write $i_j=iS^j$ until
$i_\ell=iT$. The product
$$
  \prod_{j=0}^{\ell-1} z_{a(i_j)}^{-1} z_{a(i_jQ)}
                 =F_{v(i)}^{-1}F_{v(iT)}
$$
belongs to $H$. No proper nonempty prefix consisting of whole
factors belongs to $H$, by first return. If the word is trivial,
its first and last letters cancel with each other. If it is
nontrivial both letters survive. Indeed cancellation of the first
letter would give a trivial prefix of even length. Cancellation of
the last letter would give a trivial suffix of even length, leaving
a prefix in $H$. It follows, also reading the inverse, that
$$
         a(i)=a(i\tau)\quad\text{or}\quad
                      a(i),a(i\tau)\in B .
$$
Thus $\tau$ costs at most the factorial part of (1). Recover
$T=\tau X$ and record $Q'$ by its noncrossing partition on each
$T$ cycle. These partitions cost at most $4^d$ and give
$Q=P^{-1}Q'P$.

## Reading the first letters

Take the Schreier graph of the right cosets $Hw$ in the ambient
free group, with right multiplication by letters. Keep the union
of based reduced loops. This is a finite connected graph since
$H$ is finitely generated. Indeed retain loops for a finite
generating list. Their concatenations and reversals use only
those edges, and so do their reductions. Every reduced loop at
the root reads a reduced word of $H$, and conversely, so a
spanning tree leaves $t$ edges. Each nonroot vertex has degree
at least two. The degree sum gives root degree at most $2t$.
It is exactly $|B|$ since all nonempty reduced differences start
negative. This proves the rank estimate, including the trivial
subgroup case.

[Checks using folded loops, coset tests and cycle readback](verify_second_image_returns.py)
