# A doubled matching between two fixed cubic actions

Use rightmost-first products in $\Gamma=\langle a,b\mid b^3=1\rangle$.
Fix the action of $\langle b,aba^{-1}\rangle$.
A single perfect matching determines the remaining generator,
and just one cycle count varies.

Take $2q$ indices and three copies $z_i,u_i,v_i$. Put
$$
          X=\prod_i (z_i\,u_i\,v_i),\qquad Y=F X F^{-1},
$$
where $F$ is a **fixed permutation** of the $4q$ slots $u_i,v_i$
extended by the identity on the $z_i$. Call $u,v$ the positive
slots and $z$ the negative slots. Require

* $\langle X,Y\rangle$ transitive and $c(XY^{-1})=2q$ on $6q$ sites,
* some positive slot $j$ has $j,Xj$ in the same $XY^{-1}$ cycle.

Choose a perfect matching $\pi$ of the indices. Write $\Pi$ for
the permutation on positive slots which applies $\pi$ in each copy,
and put $M=F\Pi$ on these $4q$ sites. The two tests are
$$
 \begin{aligned}
                      c(M)&=q+1,\\
 x_s=x_{M s},\qquad x_{u_i}x_{v_i}&=x_{u_{\pi i}}x_{v_{\pi i}}
              \quad\Longrightarrow\quad x\text{ constant}
                         \quad\text{in every group}.             \tag{1}
 \end{aligned}
$$
The first family of equations in the second line is indexed by
positive slots and the second by indices. Equivalently take one
letter per $M$ cycle. There are $q+1$ letters and $q$ equations.
The latter equations can also be written
$$
            x_{u_i}x_{v_i}=x_{F u_i}x_{F v_i}.                  \tag{2}
$$
Thus even that list of words can be fixed before specifying the
matching. In fact $x_{F s}=x_{\Pi s}$ follows from $M$ invariance.

Let $J_q$ be the maximum number of passing $\pi$ at one $F$.
For some absolute $C$,
$$
  J_q\le C^q S_{8(6q+1)},\qquad
  S_{N,w}\le C^N J_{6N+1-w},                                    \tag{3}
$$
where $w$ counts the original vertices. In particular
$\sup_q q^{-1}\log(1+J_q)=\infty$ is equivalent to the requested
unbounded rate.

## From the matching to the other subgroup

Give $a$ the permutation $K$ which is $\pi$ on the $z$ sites and
$M$ on the positive sites. Give $b$ the permutation $X$. Then
$$
        K X K^{-1}=Y,\qquad V=X K X^{-1},\qquad
        VK^{-1}=XY^{-1}.
$$
Indeed $K=F(\pi\oplus\Pi)$ and the last factor commutes with $X$.
Thus $c(K)=c(V)=2q+1$ and $c(KV^{-1})=2q$.
In the [free cubic presentation](free-cubic-actions-and-two-transversal-trees.md)
the letter for a negative pair $z_i,z_{\pi i}$ occurs exactly
twice. Eliminating it gives precisely (1). Consequently the
positive group is infinite cyclic, with $u,v$ letters equal to
a generator and $z$ letters its inverse square. The marked site
condition holds since taking the inverse preserves cycles.
Joint transitivity of $K,V$ follows from the ternary rank
argument there with all triples retained.

The pair $K,V$ can vary. Its cycle equality gives at most
$16^{6q}$ choices up to simultaneous renaming by taking two
noncrossing prefixes of a common full order. At each such
pair the free cubic bound applies. Finally, to read a simultaneous
class back on the prescribed $X,Y$ there are at most $6q$ choices,
since $X,Y$ are transitive together. Restriction of $K$ to the
negative sites then gives $\pi$. This proves the first bound
of (3).

## The upper estimate needs only one exchange between the copies

Start with the [balanced matching](balancing-the-free-involution-by-erasing-a-tree.md)
on $2q$ indices. Write $A,B$ for its two permutations, $\pi$
for the matching, and choose an index $s$. Put
$$
    P=A\pi,\qquad Q=B\pi,\qquad
    F=(u_s\,v_s)(P\oplus Q).
$$
The pair $P,Q$ is jointly transitive. Indeed its orbits agree
after conjugation by $\pi$ with those of $A^{-1}\pi,B^{-1}\pi$
by inversion. These are the difference orbits in the erasure
proof, since $(A^{-1}\pi)(B^{-1}\pi)^{-1}=A^{-1}B$.
There is exactly one orbit in the balanced case.
Also $c(P)=c(B),c(Q)=c(A),c(PQ^{-1})=q$, so this pair too has
the cycle equality. There are at most $16^{2q}$ choices up to
naming, with $2q$ options for $s$.

Now $M=(u_s\,v_s)(A\oplus B)$, so $c(M)=q+1$.
The two positive letters at $s$ are identified. The group test
on $A,B,\pi$ forces all positive letters equal. In the free cubic
construction take the cyclic order of copies $u,v,z$ and join
at $s$. That proof gives the coefficient equality for $K,V$
and the common cycle of $u_s,v_s$ in $KV^{-1}$. These give the
required tests on $XY^{-1}$.

For transitivity, a function $f$ invariant under $X,Y$ has
$f$ and $f\circ K$ constant on $X$ triples. Their difference
has sum zero on each $K$ cycle. The matrix of triple incidences
with $K$ cycles has independent rows over $\mathbf F_3$ by the
infinite cyclic group and the counts. Hence the difference
is zero over this field. An orbit indicator is therefore also
$K$-invariant and must be constant by transitivity of $K,V$.

After simultaneous naming of $P,Q$, the matching recovers
$A=P\pi,B=Q\pi$. At most $2q$ simultaneous relabellings carry
them to the originally fixed pair. This proves the second
bound of (3). For a lower construction the two positive lists
may be mixed by $F$ without restriction beyond the displayed
fixed tests.

## A second cycle count on the positive slots

Every pass has $\langle F,\Pi\rangle$ transitive. Assigning one
value per orbit automatically satisfies (1). The cycle inequality
on the positive slots then gives
$$
           2g=q+1-c(F)\ \ge0 ,
$$
an even integer since $c(\Pi)=2q$. Thus no solution is possible
when $c(F)>q+1$ or the parity differs. The one-exchange upper
inputs all have $g=0$.

Positive values occur. For example take $q=2$, number $u$ slots
$0,\ldots,3$ and $v$ slots $4,\ldots,7$ in order. Take
$\pi=(0\,1)(2\,3)$ and give $F$ by its image list
$(3,6,4,2,7,0,5,1)$. Here $c(F)=1$ and $g=1$.
The two product comparisons successively identify the three
$M$ letters by cancellation.

In fact let $J$ interchange corresponding slots $u_i,v_i$.
Both $\langle M,J\rangle$ and $\langle M,J\Pi\rangle$ are
transitive as well. Over the additive group of order two an
orbit-constant assignment for either action solves (1). Using
$M J\Pi=F J$, this gives $c(FJ),c(MJ)\le q+1$ by the cycle
inequality. The matching $\Pi$ commutes with $J$ and acts
without exchanging the two copies.

[Checks of the two subgroup actions, the one-exchange transfer and mixed examples](verify_doubled_cubic_matching.py).
