# Cyclic fibre differences in the braid mother

Use the [braid mother](matching-cycles-of-the-braid-word-in-the-free-mother.md)
$F(U,V)$ with first returns of $U,V,W$ for
$$
                   W=U V U (V U V)^{-1}.
$$
Permutations act rightmost first. Labels multiply in traversal order.
Use the two transitive tables there. On the base take $U$ to be
an $m$-cycle and $V=1$, so $W=U$. Lift to $d$ sites per block,
requiring only that the first return $U^m$ have identity transport.
Already $m=2$ contains every passing twisted square by an invertible
change of variables, with the very same group equations on $d$
letters.

## Arbitrary number of blocks

Number the blocks modulo $m$. By naming sites along $U$, every
such lift has the form
$$
             U(i,x)=(i+1,x),\qquad V(i,x)=(i,B_i x).
$$
The $B_i$ are arbitrary permutations of the same $d$ names.
Define
$$
 P_i=B_i B_{i-1} B_i^{-1},\quad
 S_i=P_0\cdots P_{i-1},\quad S_0=1,\quad \Pi=S_m.
$$
Use $|T|=d-\nu(T)$ where $\nu$ counts cycles.
The first table $(U,W^{-1})$ is transitive and plane exactly when
$$
           \langle P_0,\ldots,P_{m-1}\rangle\text{ transitive},
           \qquad \sum_i |P_i|+|\Pi|=2(d-1).                  \tag{1}
$$
In this case the lift passes exactly when the following group is
trivial. It has $d$ letters $z_x$, with no pin. For any vector $h$
of group elements write
$$
     (\Delta_T h)_x=h_x h_{Tx}^{-1}.
$$
Require
$$
             z=\Delta_{B_0}\Delta_{B_1}\cdots
                       \Delta_{B_{m-1}}z .                    \tag{2}
$$
As for permutations the rightmost operator acts first. The
second table is automatically transitive and plane on a pass.

To verify (1), direct traversal gives
$W(i,x)=(i+1,P_i^{-1}x)$. Thus $W^m$ has transport $\Pi^{-1}$
at block zero. The $U$ lifts contribute $d$ cycles and no
defect, the $m$ base $V$ cycles contribute $\sum_i\nu(B_i)$
cycles, and the one base $W$ cycle contributes $\nu(\Pi)$.
The first table needs $\nu(U)+\nu(V)+\nu(W)=md+2$ since
$W^{-1}U$ is conjugate to $V$. As $\nu(B_{i-1})=\nu(P_i)$ this
is the displayed defect equality. Moving between blocks along
$U$ incurs no permutation, proving the transitivity statement.
In particular the check is on exactly the indicated base
returns, including those that remain unramified.

Under (1) the [label calculation](matching-cycles-of-the-braid-word-in-the-free-mother.md#derivation-of-the-two-tables)
makes $U,W$ bare and gives the exact relations
$v_jv_{UVj}=v_{Uj}$ on the $V$ arrows. Writing these labels as
$b_i(x)$ at $j=(i,x)$ gives
$$
              b_i(x)b_{i+1}(B_i x)=b_{i+1}(x).
$$
Equivalently $b_i=\Delta_{B_i}b_{i+1}$. Eliminate successively
$b_{m-1},\ldots,b_1$ to get (2) with $z=b_0$. This uses group
substitution, including when some factors are identity
permutations. The second table assertion follows from
[the left kernel argument](matching-cycles-of-the-braid-word-in-the-free-mother.md#why-the-second-pair-must-be-transitive).

There is also a direct stabilizer description. The base
stabilizer at block zero is free on $U^m$ and the $m$ letters
$U^{-i}VU^i$, by taking the first $m-1$ edges of the base
$U$ cycle as tree. Killing $U^m$ leaves $F_m$ with generators
$B_i$, now viewed as words. All lifted translates of the killed
word are already first returns by the unramified hypothesis.
The remaining base peripheral words in $F_m$ are $B_i$ and
$\Pi^{-1}$, by the same traversal of $W$. Thus the residual
test is for the stabilizer in the $d$-point action of $F_m$
with these $m+1$ returns. This description requires no
additional presentation on the blocks.

## Both tables inside the fibre

Changing names in block $i$ by $S_i$ makes $W$ act trivially
on names except for the final transition $\Pi^{-1}$. The
$V$ permutations become
$$
 C_i=S_i B_i S_i^{-1},\qquad C_{m-1}\cdots C_0=\Pi.             \tag{3}
$$
Indeed $C_i=(S_{i+1}B_i)(S_i B_{i-1})^{-1}$ by
$P_i B_i=B_i B_{i-1}$, so the product telescopes.
The second table is transitive exactly when the $C_i$ are
jointly transitive, since their group already contains $\Pi$.

Fix the first tuple $(P_i)$ and an abstract second tuple
$(C_i^0)$ with $\Pi_0=C_{m-1}^0\cdots C_0^0$ of the right
cycle type. The block-preserving registrations are given by
one bijection $\sigma$ on $d$ names satisfying
$\sigma\Pi_0=\Pi\sigma$. Indeed the first $m-1$ transitions
of $W$ in these coordinates force the same bijection on all
blocks. The candidate is
$$
             B_i=S_i^{-1}\sigma C_i^0\sigma^{-1} S_i.
$$
Test $P_i=B_i B_{i-1}B_i^{-1}$ and (2). For a transitive
second table at most $d$ bijections yield the same tuple,
since a simultaneous automorphism is determined by one image.

Alternatively, for fixed $(P_i)$ one arbitrary $B_i$ determines
all other candidates by $B_{i-1}=B_i^{-1}P_i B_i$. It must
have the cycle type of $P_{i+1}$. In particular if any $P_i$
is the identity there is at most one candidate, and (2) then
kills all letters. More generally, setting $s=\min_i|P_i|$,
there are at most $d^{2s}$ candidates by listing $s$
transpositions for the corresponding $B$. This gives the
bound $2s\log d\le4(d-1)\log(d)/m$ on the log count with
the first table fixed.

## Two blocks give the unrestricted growth test

Take $B_0=B,\ B_1=C$, and write
$$
      P=P_1=C B C^{-1},\qquad Q=P_0=B C B^{-1},\qquad M=B C^{-1}.
$$
Then
$$
      P=C M,\qquad Q=M P M^{-2},\qquad M^2=Q^{-1} M P.         \tag{4}
$$
The inverse with $P,Q$ fixed and $M$ satisfying (4) is
$$
                         C=P M^{-1},\qquad B=M C .
$$
The two remaining conditions are exactly those of the
[universal twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md)
with $K=M,\ Y=Q^{-1},\ Z=P$. In fact (1) is transitivity of
$Y,Z$ and
$\nu(Y)+\nu(Z)+\nu(Y^{-1}Z)=d+2$ since $\Pi=QP$. For (2)
one has
$$
              z_x=z_x z_{Cx}^{-1}z_{CBx}z_{Bx}^{-1}
             \quad\Longleftrightarrow\quad
              z_{Cx}z_{Bx}=z_{CBx}.
$$
With $j=Cx$ the right equation becomes
$$
                          z_j z_{M j}=z_{P j}.                \tag{5}
$$
Thus the group itself agrees without any new free factor.
The correspondence and its inverse respect simultaneous
renaming.

Let $D_{m,d}$ maximize the number of passing tuples $(B_i)$ for
one **fixed ordered** tuple $(P_i)$ satisfying (1).
For a fixed $(P_i)$ the first braid table on $md$ sites is
fixed and different tuples give different $VU$. By the
[three-block count used for the braid word](matching-cycles-of-the-braid-word-in-the-free-mother.md#counting-matches-rather-than-relabelled-actions),
$$
             D_{m,d}\le48md\, S_{6md}.
$$
For two blocks the shorter inverse (4) gives
$$
 D_{2,d}\le48d\,S_{6d},\qquad
 S_N\le L^N\max_{360N\le d<420N} D_{2,d}                     \tag{6}
$$
for an absolute $L$. Indeed $D_{2,d}$ is exactly the maximum
number of passing roots for one fixed pair of transitive plane
coefficients. In the [universal braid comparison](matching-cycles-of-the-braid-word-in-the-free-mother.md)
each matching for a fixed pair of tables on $d$ names gives
one such root, with at most $d$ readings per root. This
polynomial factor is absorbed into $L^N$. The lower direction
of (6) uses a fixed full extension of the coefficients, just
as for the first table on $md$ sites.

The [verifier](verify_cyclic_braid_differences.py) compares the
base and fibre words, the two tables and their registrations,
the noncommutative differences, and the two-block inverse.
