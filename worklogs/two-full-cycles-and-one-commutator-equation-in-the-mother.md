# Two full cycles and one commutator equation in the mother

Use right actions and $[U,V]=UVU^{-1}V^{-1}$. Start with a full
cycle $H$ on $d$ names and a prefix $Z\preceq H$ in transposition
length. Independently take another full cycle $X$ and a prefix
$Y\preceq X$. Require
$$
                        |Y|+|Z|=d-1 .
$$
Thus each side is just a permutation tree. The count below fixes both
trees and varies their relative labelling. Write $X',Y'$ for $X,Y$
conjugated by the same unknown permutation. Impose
$$
 \begin{split}
                  [X',Z]&=[Y',H],\\
       \Pi&=(Y')^{-1}X',\qquad \langle Z,\Pi\rangle
                                    \text{ transitive}.             \tag{1}
 \end{split}
$$
Use one letter per $Z$ cycle. Read the letters around each $\Pi$
cycle as a positive cyclic word. Require that these words present
the trivial group, denoted $W(\Pi;Z)=1$. This is the only group test
on the relative permutation.

Let $M_d$ be the maximum number of passing relative permutations over
the two fixed input trees. Then
$$
  M_d\le384d^2 S_{16d},\qquad
  S_N\le C^N\max_{d\le c_0 N}M_d .                                \tag{2}
$$
One may in addition impose the following bounds on cycle lengths
in both directions of (2):
$$
     \begin{array}{c|cccc}
         \text{permutation}&Z&Y^{-1}X&Z^{-1}H&Y\\ \hline
         \text{maximum allowed cycle length}&12&18&3&6
     \end{array}
$$
Use the original $Y^{-1}X$ when fixing the second tree.
These are simultaneous restrictions on the fixed trees. In particular
a superexponential stock needs just one choice of the two trees per
size. Arbitrary relative permutations are counted, without a divisor
of order $d!$. The action is on eight blocks in the free mother
$F(t,p,q)$ with returns $t,p,q,tp,tq,p^{-1}q$.

## The automatic second presentation

Omit primes in the calculation, so that $X,Y$ are now on the same
names as $H,Z$. Put
$$
          P=Z,\quad B=Z^{-1}H,\qquad S=Y^{-1},\qquad \Pi=Y^{-1}X .
$$
Both $PB=H$ and $S^{-1}\Pi=X$ are shortest products, and
$|P|=|\Pi|$, $|B|=|S|$. By multiplication, the commutator identity
in (1) is equivalent to
$$
      PB=(\Pi P\Pi^{-1})(SBS^{-1}),\qquad
      F:=P^{-1}\Pi P\Pi^{-1}=BSB^{-1}S^{-1}.                       \tag{3}
$$
Write $q=c(P)=c(\Pi)$. We show that on every pass the orbits of
$B,S$ are exactly the cycles of $F$, and $W(S;B)=1$ is automatic.

The incidence matrix of $P$ cycles versus $\Pi$ cycles is invertible
since it is the abelian relation matrix. The pair $P,\Pi P\Pi^{-1}$
is transitive. Indeed a function invariant under both remains
$P$-invariant on translating its argument by $\Pi^{-1}$. Its sums
on $\Pi$ cycles are unchanged. Invertibility forces the original
function to be $\Pi$-invariant, hence constant. By the cycle inequality
$$
                2(q-1)\le |F|\le 2|B|=2(q-1).
$$
The upper bound uses the last expression in (3). Thus
$c(F)=d-2q+2$. A shortest transposition list for each of $B,S$
together gives $2q-2$ edges on the $d$ names. There must be at least
$d-2q+2$ components, each a union of $F$ cycles. This proves the orbit
assertion and shows that the graph is a forest.

On each component the incidence graph of the $B,S$ cycles is a
bipartite tree. Its edges are the names. The
[commutator matching identity](perfect-matchings-and-the-cubic-commutator-mother.md#the-matching-identity)
says that on a tree with $m$ edges and maximum matching size $\ell$
the commutator has $m+2-2\ell$ cycles. One can replace $S$ by
$S^{-1}$ in that identity. Here there is exactly one cycle, so
the tree has a perfect matching and $m$ is odd. Remove a leaf on
the $S$ side and its matched letter. The relator at that leaf kills
the letter. Every remaining nonempty tree still has a perfect matching
and a leaf on the $S$ side by the degree sum. This proves $W(S;B)=1$.

The [factorization of the based group](four-registrations-for-the-unrestricted-mother.md#a-converse-on-four-arbitrary-shortest-lists)
now applies to the two factors $P,B$ with conjugators $\Pi,S$.
Equivalently take
$$
            a=(\Pi,X^{-1},Y),\qquad b=(Z,Z^{-1}H,H^{-1})
$$
in the [three identity products](three-identity-products-in-an-imprimitive-action-of-the-mother.md).
The two full cycles give both transitivity requirements. Each
tree has at most $d$ automorphisms. The relative conjugator count
in that proof therefore gives the first bound in (2).

## Why the converse holds with fixed trees

Apply the [five-slot lift](two-registrations-for-the-unrestricted-mother.md)
to the [three-factor construction](three-registrations-for-the-unrestricted-mother.md).
There $P,\Pi$ are transitive together. Their first returns to slot
2 are the previous $p,\pi$, and each slot is reached from slot 2.
The earlier pair starts connected, and stays connected under insertions
and subdivision. In each insertion the two new names are linked,
one of them joining an old cycle. In the subdivision the alternating
path within each packet connects both old moves.

For the cycle bounds use the five-slot notation $B_0,S_0$.
The cycles of $B_0$ are triples or cycles of $b_1,b_2$.
Those two permutations have cycle lengths at most three by the marker,
reversal, sibling and reflection formulas. The cycles of $S_0$ are
singletons or doubled cycles of $s_1,s_2$. The latter $s_2$ is an
involution. For $s_1=s_U s_M$ each sibling transposition in $s_U$
is disjoint from $s_M$ except possibly at the root of its suffix.
Each affected root lies in a singleton or doublet of $s_M$, with
at most one such root per block. Thus the maximum length is three.
The [bounded ordinary pair](two-registrations-for-the-unrestricted-mother.md#uniform-cycle-lengths) also gives the bounds 12 and 18 on $P$ and $\Pi$.

By the [positive commutator reduction](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md)
and the recovery masks in the successive lifts it suffices to count
these outputs up to simultaneous conjugacy with an exponential allowance
and $d=O(N)$. A full cycle with a prefix has at most $4^d$ types by
numbering the cycle in order and using noncrossing partitions.
For any fixed two types choose representatives. Every relative position
is obtained by a conjugator in (1). Thus there are at most $16^d M_d$
classes, giving the second bound of (2).

## A count using just the first presentation

For $q=c(Z)$ the relative count in (1) satisfies
$$
       M_{d,q}\ \le\ C_1^d\min\{(q-1)!,\ (d+1-2q)!\}
                   \le C_1^d\lfloor(d-1)/3\rfloor! .               \tag{4}
$$
Here the maximum is restricted to $q$, and $2q>d+1$ is impossible.

In fact $P,\Pi$ form one connected positive input. Its incidence
graph has $d$ edges on $2q$ vertices. The
[excess incidence bound](four-registrations-for-the-unrestricted-mother.md#a-bound-by-excess-incidences)
counts it up to renaming with the first minimum in (4).
To recover $B,S$ on an $F$ cycle of length $m$, give a rooted
ordered bipartite tree with $m$ edges. Its two rotations specify
$B,S$ up to naming. Number its edges along the commutator, choosing
the initial edge in at most $m$ ways. This costs only exponentially
many choices over all the cycles. It recovers $H,X,Y,Z$, with at most
$d^2$ possible alignments to the two fixed trees.
The last bound follows since $2(q-1)+(d+1-2q)=d-1$.

[Checks of the commutator, orbits, bounds and automatic presentation](verify_two_full_cycle_commutators.py)
