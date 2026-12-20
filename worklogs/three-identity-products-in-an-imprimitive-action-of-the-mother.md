# Three identity products in an imprimitive action of the mother

Use **right actions throughout this note**, including in permutation
products. Let $k,d\ge1$. Choose two lists $a,b$ of permutations of
$d$ letters, each of length $k+1$. Require each list separately to
generate a transitive group. With $\ell(x)=d-c(x)$ impose
$$
 \prod a_i=\prod b_i=1,\qquad
 \sum\ell(a_i)=\sum\ell(b_i)=2d-2.
$$
The last entry in each list is determined. There is a third identity
and a group test. For each initial letter $s$ put
$$
 s_0=s,\qquad r_i=s_{i-1}a_i,\qquad s_i=r_i b_i.
$$
Require
$$
 \prod_{i=1}^{k+1}(a_i b_i)=1,\qquad
 \left\langle h_s\ (1\le s\le d)\ \bigg|\
 h_1=1,\ \prod_{i=1}^{k+1}h_{r_i}^{-1} h_{s_i}=1\ (1\le s\le d)
 \right\rangle=1.                                                   \tag{1}
$$
Here the last equality means triviality as a group.

Let $J_{k,d}$ count successful pairs up to simultaneous conjugacy.
For any two fixed lists let $M(a,b)$ count $\pi\in S_d$ making
$a,\pi b\pi^{-1}$ successful. Then
$$
              M(a,b)\le d^2 J_{k,d}\le192k d^2 S_{8kd}.             \tag{2}
$$
In particular one can work entirely with relative conjugators.
It suffices that $\log M(a,b)/(kd)$ be unbounded. This allows $k$
to grow slowly with $d$.

## Action on the cosets

Take $4k$ positions, in the following cyclic order $W$.
$$
 (A_1,B_1,\ldots,A_k,B_k,\bar A_k,\ldots,\bar A_1,
                              \bar B_k,\ldots,\bar B_1)
$$
Let $A_0,B_0$ exchange the corresponding unbarred and barred
positions, respecting the two types. Put $P_0=A_0 B_0 W$.
It is a full cycle. Indeed for $j>1$ the run from $B_j$ is
$\bar B_{j-1},A_j,\bar A_{j-1},B_{j-1}$, and the run from $B_1$
is $A_1,\bar B_k,\bar A_k,B_k$.

On positions times letters let $P$ lift $P_0$ without changing the
letter. Lift $A_0,B_0$ to $A,B$ by applying $a_i,b_i$ respectively
on the unbarred-to-barred moves and the inverses on the reverse
moves. Fixed positions have identity transport. Use the free mother
$F(t,p,q)$ with $t=A,\ p=P,\ q=BP$. The six first returns use
$t,p,q,tp,tq,p^{-1}q$ in this convention. Equivalently use the
[four layers](four-layers-of-the-matching-mother-with-arbitrary-endpoints.md)
$P,AP,ABP,BP$ and the two pure matchings. The action respects the
position blocks and is transitive because $P_0$ is full and the
$a_i$ act transitively.

## Based quotient

There is one $P$ cycle for each letter. In $A_0P_0=B_0W$, the
unbarred $A_i$ occur in separate cycles and the barred $A_i$ in
one cycle in descending order. These account for all cycles.
Indeed deleting $B$ positions gives precisely that permutation,
and each intervening string leads to an $A$ position. The analogous
deletion for $B_0P_0$ gives the same pattern on $B$ positions.
Thus $c(AP)=\sum_i c(a_i)= (k-1)d+2$ and likewise for $BP$.
The $kd$ pairs of either type on $d$ vertices therefore attain the
connected Euler equality. By the tree argument in the four-layer
proof we can set the $A$ labels to one. The $B$ labels must be
$h_u^{-1}h_v$ on moves from letter $u$ to letter $v$, with $h_1=1$.

On $ABP$ the projected walk is $W$. Its last two runs have
transports $a_{k+1},b_{k+1}$, and the consecutive $B$ differences
in the final run telescope. Thus the transport for one circuit
is $\prod(a_i b_i)$ and the product of labels is exactly (1).
If the transport is nonidentity we have fewer than $d$ cycle
relations on $d-1$ letters. Their sum on abelianizing is zero
since each pair is used once in either direction. This prevents
triviality. Otherwise there is one row per initial letter as stated.

## Recovery and a two-generator form

In an unlabelled triple $P,A,B$ choose the position of one fixed site
in $4k$ ways. Equivariance determines all positions by transitivity.
Identify letters along $P$ and read the transports at every unbarred
position. This leaves only simultaneous conjugacy. The four-layer
bound $L_n\le48 S_{2n}$ proves the second inequality in (2). The
first follows because each transitive list has centralizer order at
most $d$ and equivalence of relative conjugators is exactly membership
in one double coset of the two centralizers.

For $k=2$ write $X=a_2^{-1},Y=a_3,Z=b_1,H=b_3^{-1}$, so that
$a_1=Y^{-1}X$ and $b_2=Z^{-1}H$. The third identity is just
$$
                      [X,Z]=[Y,H],\qquad [u,v]=uvu^{-1}v^{-1}.
$$
Indeed the alternating product is $Y^{-1}[X,Z]H Y H^{-1}$.
The independent length tests are
$\ell(X)+\ell(Y)+\ell(Y^{-1}X)=2d-2$ and the same for $Z,H$.
These conditions alone leave the noncommutative word test in (1).

[Direct six-return comparison](verify_alternating_transport_products.py)
