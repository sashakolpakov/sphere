# Finite groups and disconnected pairs in the five-return mother

Use $\Phi=F(x,y,t)$ acting on $n$ cosets by $Q,P,E$, respectively.
Assume just joint transitivity for now. Products of permutations act
rightmost first and words are read in traversal order. Write $H$ for
a point stabilizer and $N$ for the normal closure in $H$ of all based
first returns of
$$
                 x,\quad y,\quad t,\quad xy^{-1},\quad xty^{-1}t^{-1}.
$$
Write $c$ for cycle count, $o$ for joint orbit count and put
$$
 \begin{aligned}
      Q'&=E Q E^{-1},& l&=o(P,Q),& r&=o(P,Q'),\\
      v&=c(P)+c(Q),& e&=c(E),& s&=v-l-r+1 .
 \end{aligned}
$$
Let $W$ have a letter per $E$ cycle and the positive products on
all $P,Q$ cycles in forward order as relations.

**Theorem.** For any finite group $G$, the condition $H/N\cong G$
is equivalent to the following two tests together.

1. Each of the two pairs $P,Q$ and $P,Q'$ is plane on each of its
   orbits. For the first pair this says
   $v+c(P Q^{-1})=n+2l$, and similarly for the second with $r$.
2. One can keep $s$ of the $e$ letters, setting the rest to one,
   and obtain a group isomorphic to $G$.

At a pass $W\cong G*F_{e-s}$ and the erased letters freely generate
the free factor. The possible erased sets are exactly the spanning
trees of a graph on $e-s+1$ vertices described below. In particular
the case of **no erasures** has the equivalent tests
$$
      2c(E)+c(P Q^{-1})+c(P E Q^{-1}E^{-1})=2n+2,\qquad
                         W\cong G.                                \tag{1}
$$
There is no additional planarity requirement in (1).

The number of passing simultaneous classes of $(P,Q,E)$, counting
all $e$ but without marking an erasure, is at most
$$
                   96 (nm)^d S_{4nm},                            \tag{2}
$$
where $m=|G|$ and $d$ is any bound on its number of generators.
This holds even for the union over all groups of order $m$ generated
by at most $d$ elements. At order two the bound improves to
$96(2n-1)S_{8n}$. For a fixed transitive pair $P,Q$ multiply by
at most $n$ to count numerical choices of $E$.

The proof extends [erasure at connected pairs](erasing-entire-letter-cycles-in-the-five-return-mother.md)
using rank over $\mathbb Q$ and both sets of orbit counts. The
[finite kernel calculation](finite-stabilizer-quotients-as-deck-groups-of-passing-cubic-actions.md)
applies here directly to the five words.

## Two graphs and the rank

Use the [four matchings](five-returns-for-directed-walks-in-the-free-mother.md#the-four-matchings)
on plus and minus copies, swapping the names of the two copies
relative to that construction. Thus the four matchings are
$1,J^{-1},A,D$ with
$$
 J=P_+\oplus Q^{-1}_-,\qquad
 A=\prod_i(+i\ -i),\qquad D=\prod_i(-i\ +E i).
$$
Their six-return quotient is $H/N$ by the arrow substitutions
there. If it is finite, all three-colour components are plane.
Here is the rational version of the rank check. The connected
two-shore graph has $4n$ vertices, $8n$ edges and cycle rank $4n+1$.
Write $b$ for the number of two-colour circuits and $h$ for the
total number of three-colour components. The cycle inequalities
on those components give $2b\le8n+2h$. Their $h$ signed sums of
circuit rows are dependencies. Indeed orient a colour pair by
using the first colour forward and the second backward. For three
colours take the cyclic sum of the three pairs, cancelling every
arrow. Give the four triples alternating signs in the boundary
of the ordered four colours so that the two appearances of any
one pair have opposite signs. A vanishing linear combination of
these dependencies has equal coefficients at both components
meeting each pair circuit. Hence all four coefficients agree at
each vertex and the agreement propagates over the graph. Thus
there are at least $h-1$ independent dependencies. Finiteness
gives $4n+1\le b-h+1$ over $\mathbb Q$, forcing every component
inequality to be tight. In particular test 1 holds, by using
$1,J^{-1},A$ and $1,J^{-1},D$.

For arbitrary triples, use the [directed graph](five-returns-for-directed-walks-in-the-free-mother.md#extracting-the-smaller-group)
on $l$ left and $r$ right vertices. These are the orbits of the
two pairs. Each $Q$ cycle gives an edge from the left vertex of
$i$ to the right vertex of $E i$, and each $P$ cycle one from
the right vertex of $i$ to the left vertex of $i$. The definitions
are constant along the respective cycles. Each $E$ cycle traverses
a closed walk, using first the $P$ edge and then the $Q$ edge at
every successive index. The graph is connected by joint
transitivity. For the $v$ by $e$ occurrence matrix $M$ of $W$,
these walk vectors are its columns. Hence
$$
                         \operatorname{rank}_{\mathbb Q} M\le s .
$$
This inequality uses no planarity. Under test 1 the directed
walk presentation is exactly $H/N$ by the cited calculation.
Consequently $H/N$ finite implies equality in rank. Test 2
alone also gives equality since the retained columns are
independent. For (1), finiteness of $W$ gives $e\le s$, so
$$
 2e+c(P Q^{-1})+c(P (Q')^{-1})
       \le 2n+2+2(e-s)\le 2n+2 .
$$
Equality gives both plane tests and $e=s$, as claimed.

Now assume test 1 and rank $s$. Put $u=J A,\ w=J D$ and
$a=o(u,w)$. The cycle counts are
$$
      c(u)=n+2l-v,\qquad c(w)=n+2r-v,\qquad c(u^{-1}w)=2e .
$$
The two first identities follow by squaring on the positive copy.
The third uses $A D$. Thus $a\ge e-s+1$. The second graph has
these $a$ orbits as vertices and an edge per $E$ cycle, from
the orbit of $+i$ to the orbit of $-i$ for any member $i$.
The endpoints are well defined by $A D$, and the graph is
connected since $u,w,A$ generate $J,A,D$. Indeed $J,A,D$ allow
$P,Q,E$ on the positive names by using $J,A J^{-1}A,D A$.
Each $J$ step crosses between the same vertices as the $A$
step at its source since $J A$ preserves vertices. Thus the
positive $P$ words and the reversed inverse $Q$ words are closed
walks here. Additive vertex differences lie in $\ker M$, giving
$a-1\le e-s$. Equality follows, and $u,w$ are plane on every orbit.

## Words and erasures

The [full-group normalization](erasing-entire-letter-cycles-in-the-five-return-mother.md#full-group-including-the-extra-generators)
now applies verbatim on the $a$ orbits. Its hypotheses are the
four matching substitutions and planarity of $u,w$ there.
Explicitly, make all composite $u,w$ arrow labels one using
their pure and mixed returns. The remaining labels on the
$J$ arrows obey $z_{A i}=z_{D i}=z_i^{-1}$. Hence they are
$E$-constant on the positive copy and their inverses on the
negative copy. The $J$ products give exactly $W$. The remaining
changes of coordinates are at the vertices of the second graph,
with one origin fixed. Normalizing any spanning tree $T$ gives
$$
       H/N\cong W/\langle\!\langle T\rangle\!\rangle,\qquad
       W\cong (H/N)*F(T).
$$
All changes are by words and the original tree labels are free.
Also $\ker M$ consists exactly of additive vertex differences.
Thus setting $e-s$ letters to one leaves independent columns
precisely when those edges connect the graph, equivalently when
they are a spanning tree. This proves both directions of the
theorem, since every erasure giving a finite group must leave
independent columns.

## Lifting once and recovering the input

For $|H/N|=m$ the subgroup $N$ has index $nm$ in $\Phi$ and
passes the trivial-group test. Indeed each first return at every
coset of $H$ closes at every coset over it, by the definition of
$N$. It cannot close earlier. Every $H$ conjugate of every such
return is therefore an upstairs return with a choice of access
path, so the upstairs returns normally generate $N$ in $N$.
By the [five-return bound](five-returns-for-directed-walks-in-the-free-mother.md)
there are at most $96S_{4nm}$ conjugacy classes of such $N$.

With a representative $N$ fixed, $H$ is the inverse image of a
subgroup of order $m$ of $N_\Phi(N)/N$. This last group has order
at most $nm$, since an equivariant permutation of the cosets
is determined by the image of one coset. Its subgroups generated
by at most $d$ elements number at most $(nm)^d$, giving (2).
For order two count the nonidentity element instead. At a fixed
transitive pair, the common centralizer has size at most $n$ by
the same one-image argument.

For example in the [arbitrary-width signed windows](arbitrary-width-signed-windows-in-the-three-bank-mother.md)
on $j$ residues, allow the signed presentation to give a fixed
finite group $G$. The two-list substitutions there give exactly
this group, and rational rank still forces both transitivity
claims. Apply (2) on $2j$ names. The recovery in that note needs
only two choices of bank per simultaneous class. Thus the count
of all $(r,T)$ over those residues is at most
$$
                       192(2jm)^d S_{8jm} .
$$
For the trivial group this is $192 S_{8j}$.

## All cyclic orders with nonempty erasures

For $h\mid k$ use $kh$ names $(i,j)$ modulo $(k,h)$ and take
$P=Q$ adding $(1,0)$ and $E$ adding $(1,1)$. Both pairs are plane
with $h$ components, $v=2h$, $s=1$ and $e=h$. In each $P$ or $Q$
word every $E$ letter occurs $k/h$ times. Keeping any one yields
exactly $C_{k/h}$. The kernel action on $k^2$ names is given by
the same formulas modulo $(k,k)$. Indeed it projects by reduction
in the second coordinate and has unchanged first-return lengths,
since the actions commute and $P=Q$. Thus the upstairs stabilizer
contains $N$, and the indices give equality. In particular every
cyclic order occurs for arbitrarily many erasures even with both
component counts unbounded.

[Checks of the two graphs, quotient, erasures and kernel lifts](verify_finite_five_returns.py).
