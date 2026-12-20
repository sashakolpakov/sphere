# Primitive choices and integral elimination in the positive mother

In the [positive extension](three-coefficients-for-a-positive-extension-in-the-mother.md)
the two powers of one permutation can be replaced by **any two commuting permutations**.
The group test uses one primitive lattice vector per orbit.
We also give an exact test for existence of such a choice with
trivial abelianization, without a length bound.

Use rightmost-first permutations on $m$ names. Require
$$
 \begin{gathered}
 [K,L]=1,\qquad \alpha=B^{-1}K\beta,\qquad K\alpha=AL,\\
 \langle A,B,\beta\rangle\ \text{transitive},\qquad
 c(A)+c(\beta)+c(BA^{-1})+c(B\beta)=2m+2                        \tag{1}
 \end{gathered}
$$
with $c$ counting cycles. Give the arrows of $K,L$ outgoing
labels $h_i,l_i$ in traversal order. Impose
$$
          h_i l_{Ki}=l_i h_{Li},\qquad
          l_i=h_{\beta i}h_{\alpha i}.                           \tag{2}
$$
For each orbit $O$ of the commuting pair choose a primitive element
$(a,b)$ in its stabilizer lattice
$$
                \Lambda_O=\{(u,v):K^u L^v i=i\},\qquad i\in O.
$$
Impose the label of $K^a L^b$ equal to one at one site in $O$.
Changing that site conjugates the product by (2). Here primitive
means indivisible in $\Lambda_O$. Write $s=\sum_O(|a|+|b|)$.
Let $F(m,s)$ count the simultaneous conjugacy classes of the
permutations admitting such a choice with trivial group. Then
$$
                    F(m,s)\le C^{m+s} S_{36m+4s}                 \tag{3}
$$
for an absolute $C$.

If $K=P^k,L=P^\ell$ on a cycle of $P$ with coprime $k,\ell$,
use the primitive element $(\ell,-k)$. These labelled powers
are equivalent to one labelled $P$. Indeed choose $u,v$ with
$ku+\ell v=1$ and form the commuting labelled product $K^u L^v$.
Its two powers recover both labelled permutations by the chosen
relation. Thus even the universal case $k=2,\ell=3$ is included.

## Reading the stabilizer

Use the [signed word transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
in the mother $F(t,p,q)$ with first returns of
$t,p,q,pt,qt,qp^{-1}$. Its input at a single vertex has three
letters $h_i,l_i,y_i$ per name. Before inserting lattice words
use the lists
$$
  e_i=h_i l_{Ki}h_{Li}^{-1} l_i^{-1},\qquad
  r_i=h_i y_i,\qquad s_i=l_i y_{\alpha i}y_{\beta i}.           \tag{4}
$$
Eliminating $y_i$ gives (2), including the indicated order of
the last two factors.

At name $i$ the four turns coming from the commutators join
the following four ends in cyclic order, with $+$ the target,
$$
                 h^+_{K^{-1}i},\
                 l^+_{L^{-1}i},\
                 h^-_i,\
                 l^-_i .
$$
At each of these ends take the link to the preceding end, the
external port from $r$ or $s$, then the link to the next end.
Thus the orders at opposite ends are reversed. At $y^+$ use
the order $r$, first $y$ of $s$, last $y$ of $s$, reversing at
$y^-$. Contract three edges of each four-cycle and discard the
remaining adjacent loop. At each contracted name we now have
the final $h$, final $l$, initial $h$, initial $l$ ports in
that order. Name the two $y$ ends at $i$ by $y_i^+,
y_{K^{-1}i}^-$. The five links out of the final ports and $y^+$
are precisely the table of the cited extension, since
$K\alpha L^{-1}=A$ and $K\beta\alpha^{-1}=B$. Accordingly the
contracted graph is connected, with the four return counts in
(1). This proves the plane equality including the four-cycles.

In each inside gap between the two commutator turns one can
insert the steps of the chosen lattice word. These gaps are
opposite under identification of the ends of each letter.
Use the [level ordering for a primitive vector](independent-lattice-words-on-the-two-commuting-pairs.md#a-word-for-any-primitive-vector)
after choosing the signs and order of the commuting steps.
It applies since the four gaps alternate the two letters, with
opposite directions opposite. At a repeated site the levels are
distinct by primitivity. The level order on arrivals, reversed
on departures, pairs the turns without crossing, so each new
link splits one circuit. Commutation makes this word equivalent
to the desired product.

The length is $9m+s$. In the inverse mark letter types, directions
and the roles of the steps of (4), distinguishing the lattice
walks. This costs at most exponentially many choices. The $r$
words match $h_i,y_i$, and the commutator starting at $h_i$
names $l_i$ by its last step. Its other two steps give $K,L$.
The $s$ words give $\alpha,\beta$, hence $A,B$. This proves (3)
using the 48 readings of the signed word transfer.

## When a choice kills the abelianization

Write $o$ for the number of commuting orbits, and $U$ for the
abelian group on the letters modulo (4), before choosing any
lattice words. For each orbit record the classes $p_j,q_j\in U$
of any positively oriented basis of $\Lambda_j$.

**Criterion.** Some choice of one primitive vector per orbit gives
zero abelianization if and only if both conditions hold.

1. $U$ is free abelian of rank $o$.
2. Together the $2o$ classes $p_j,q_j$ generate $U$ over the integers.

These conditions can be tested by integer row and column operations.
They impose no bound on the size of the primitive vectors obtained.
They concern only the abelianization of the stabilizer quotient.

For necessity, the commutation rows on each orbit sum to zero
in abelianization. This gives $o$ independent dependencies in
the square matrix of (4). The rank of $U$ is therefore at least
$o$. If $o$ elements generate it, it is necessarily free of rank
$o$. We prove sufficiency below.

## An alternating identity on the returns

Suppose the first condition holds. We claim
$$
                          \sum_{j=1}^o p_j\wedge q_j=0
                                    \quad\text{in }\bigwedge^2 U.   \tag{5}
$$
Here is a proof using just the two permutations on the ports of
(4). Write $G$ for the connected plane turn graph before inserting
lattice words. Its $6m$ vertices and $9m$ links give $3m+2$
rotation circuits. Form a new graph $T$ on these circuits. Each
gap between consecutive ports is on a circuit. Match it to
the reversed gap at the other end of its letter, making an
edge of $T$ labelled by the letter in the forward direction.
Each occurrence has a gap on either side. Following the gaps
on one side of a word gives a closed walk of $T$, because the
two gaps on a given side of a turn share a circuit. Orient the
walks to take the two sides of a word in opposite directions.
More precisely, follow the gap after the outgoing traversal
port in the rotation, arriving in the gap before the incoming
port. This rule applied to the word and its inverse gives the
two walks. Each edge of $T$ is used once in each direction.

The $m$ circuits on the insides of the four-cycles give the
commuting graph of $K,L$ in $T$, with $2m$ edges and one side
of every $e_i$. All take the same orientation, since $h_i$ in
the positive reading uses the gap after the positive commutator
port at its source. The inside gap there leads to the negative
commutator port. There are no edges from these circuits to the
others.

Give every component of $T$ a rational value. For each row
of (4) take as coefficient the difference of the values at
its forward and reverse walks. This is a row dependence since
every edge cancels with its opposite traversal. If all differences
are zero, successive gaps around each end have equal values,
and across each turn the values agree. Thus the value is constant
by connectivity of $G$. Since there are just $o$ independent
row dependencies, $T$ has at most $o+1$ components. The inside
already has $o$, so the remaining graph is connected.

This remaining graph has $2m+2$ vertices, $7m$ edges and $5m$
walks. The adjacency graph on its walks through shared edges is
connected. At any vertex of $T$ successive edges around the
corresponding circuit are consecutive in a walk, so they all
belong to one adjacency class. Therefore the only dependence on
the walks as signed edge vectors is their total sum, since
the coefficients across each edge must agree. Their rank is
$5m-1$, the cycle rank. As the sum of the $U$ labels on each
walk is zero, the edge labels on the remaining graph are
differences of vertex values in $U\otimes\mathbb Q$.

For a closed list of increments $a_i$ summing to zero use
the alternating sum $\sum_{i<j} a_i\wedge a_j$. It is invariant
under cyclic shifts and negated under inverse reading. It thus
sums to zero over the two walks per word. On a list of vertex
differences it equals the sum of initial value wedged with
final value over its edges. Consequently the sum on the remaining
graph is zero by cancellation, leaving zero on all inside walks
together.

On each commuting orbit extend the period homomorphism
$\Lambda_j\to U$ rationally to $\mathbb Q^2$. Write $h,l$
for its values on the two unit vectors. After subtracting these
constant labels on $K,L$, every closed walk on that orbit has
zero sum, by commutation. The remaining labels are vertex
differences. Replacing the original labels by $h,l$ preserves
the sum of alternating sums on that orbit. Indeed changing one
corner of a closed list by $b$ adds $b$ to the incoming increment
$a$ and subtracts it from the outgoing increment $a'$. The
change in the alternating sum is $b\wedge(a+a')$. Doing this
at a vertex on all walks gives total zero by opposite edge uses,
also for repeated visits, by changing the corners successively
(or summing the linear changes and using cancellation for the
pure differences). With constant labels each commutator
contributes $2h\wedge l$. The index of $\Lambda_j$ is the
orbit size, so the orbit contributes $2p_j\wedge q_j$.
This proves (5) since $U$ is free.

## Choosing primitive elements

Suppose now that both conditions hold. In a basis of $U$, the
rows of the $o$ by $2o$ column matrix of $p_j,q_j$ are isotropic
for the standard alternating form pairing successive coordinates,
by (5). They have rank $o$ modulo every prime by generation.
Thus no prime divides all entries of $p_1,q_1$. Otherwise an
isotropic space of dimension $o$ would fit in the nondegenerate
space of dimension $2o-2$, whereas its orthogonal complement
would have dimension only $o-2$.

Integer row and column operations on the two columns $p_1,q_1$
now give first Smith entry one. In particular a primitive
combination of these columns is a primitive element $u$ of $U$.
Pass to $U/\langle u\rangle$, free of rank $o-1$. The first
wedge vanishes there because the two columns are proportional.
The remaining pairs still satisfy (5).

They also generate the quotient. Complete $u$ to a determinant-one
change of columns on its pair. If generation failed, some nonzero
functional to a prime field would vanish on $u$ and all later
pairs. It would be nonzero on the other column of the first pair.
Pair it in (5) with a functional taking $u$ to one, possible by
primitivity. Only one nonzero term remains, a contradiction.
Induction now supplies the desired integral basis with one
primitive choice per orbit. For $o=1$ the first Smith step
already suffices.

## A short integral choice and a nonabelian test

The [checker](verify_positive_mother_lattice.py) gives an example
from the [two active copies](two-active-copies-in-the-antipodal-extension.md).
Its parameters start with eight triples and five fixed names on
29 indices. Three layers and the four copies give $m=348$ names
and $o=87$ commuting orbits. Here $K$ acts on each $L$ cycle
by the identity or a half-turn. On a cycle of length $d$ put
$e=1$ or $2$ respectively. Use the lattice basis
$$
                         (e,0),\quad (-d/e,d/e).
$$
The choices listed in the checker take the first column on
63 orbits and change the other 24, with total $s=221$. After
eliminating $y,l$ and omitting one dependent commutation row
per orbit **only in the integer matrix**, the absolute determinant
is one.

For these same choices the group surjects onto $A_5$.
The function `check_quotient` supplies the images of every $h_i$
as permutations, checks every commutation and primitive word
including the omitted rows, and generates the 60 distinct even
permutations. In contrast taking **both** basis words per orbit
allows elimination of all 348 letters using single occurrences
and cancellation. Thus even the combination of triviality with
both words and unimodularity with the chosen single words does
not certify that choice over groups.
