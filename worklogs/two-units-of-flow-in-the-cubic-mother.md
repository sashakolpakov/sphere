# Two units of flow and independent square factors in the cubic mother

Use the [two cubic generator count](two-cubic-generators-with-one-fixed-site-each.md).
For $m\ge2$, $t\in\{1,2\}$ define $I_{m,t}$ as the number of
simultaneous classes of pairs $A,W$ on $n=3m-t$ slots with

1. Both permutations have type $2^t3^{m-t}$.
2. $A,W^{-1}AW$ are a connected plane pair.
3. With generators the $A$ cycles and words the positive products
   on $W$ cycles, the group is trivial.
4. Every nonempty proper set of words uses more generators
   than its size.

Equivalently these are actions of $C_6*C_6$ with the positive
return test and strict Hall condition, with at most two
transpositions in either generator and no fixed sites. Then
$$
      J_h\ \le\ C^h
             \max_{\sum m_i\le h-1}\ \prod_i I_{m_i,t_i},
       \qquad
      I_{m,t}\le576 S_{24(3m-t)}.                              \tag{1}
$$
The empty product is allowed. In particular
$$
      S_N\ \le\ C_1^N
             \max_{\sum m_i\le36N}\ \prod_i I_{m_i,t_i}.
$$
Every ordered product in (1) can itself be realized. More
precisely, for $n_*=1+\sum_i(3m_i-t_i+1)$ we have
$$
                       \prod_i I_{m_i,t_i}\le576 S_{24 n_*}.     \tag{2}
$$
Thus the unrestricted exponential upper bound is equivalent to
a uniform exponential bound in $m$ for these two counts, and
unbounded rate in either count gives the sphere lower bound.
The second assertion of (1) uses the
[positive return mother](free-mother-actions-with-one-list-of-positive-returns.md)
directly. We give the decomposition and (2) below.

## Square positive diagrams and their two plane pairs

First take permutations $A,W$ of arbitrary cycle lengths with
$c(A)=c(W)$, connected incidence of their cycles and a nonsingular
integer incidence matrix. Use rightmost-first products and write
$$
 B=W^{-1}A W,\qquad L=A W A^{-1},\qquad F=A B^{-1}.
$$
The two pairs $A,B$ and $W,L$ are both transitive. For example,
let $f$ be constant on joint orbits of $A,B$. Then $f(W^{-1}i)$
is also constant along $A$ cycles, since $W^{-1}A=B W^{-1}$.
The differences $f(i)-f(W^{-1}i)$ are values per $A$ cycle
which sum to zero on every $W$ cycle. Hence they vanish and
$f$ is constant by connected incidence. Interchanging $A$ and
$W$ gives transitivity of $W,A^{-1}WA$, equivalently of $W,L$
after conjugation and exchange. The cycle counts coincide
because $WFW^{-1}=WL^{-1}$. Thus if either pair is plane then
so is the other.

Match words to their incident names by a perfect matching, which
exists by the determinant expansion. Index both sides by this
matching. Put an arc from each name to every word in which it
occurs, with multiplicities. The strongly connected components
give square diagonal blocks, each nonsingular. Take them in any
order in which arcs between blocks go forward. A prefix contains
all names used by its words. Its system is obtained by keeping
the slots of those words and taking first returns. Thus $A,B$
restrict as a plane pair on each component, since $W$ preserves
the retained set. When the prefix incidence graph is connected,
the preceding argument gives both connected plane pairs on it.

To obtain one diagonal block, first take the prefix ending with
that block, then keep precisely the slots of its new names. Now
use the **other** plane pair $W,L$ on this prefix. It restricts
by first returns since the set retained this time is invariant
under the prefix $A$. This gives exactly the diagonal incidence
matrix, with external letters deleted from the words. Strong
connectivity ensures connected incidence. By the two-pair
argument the block has both connected plane pairs. If necessary,
in the prefix argument one can work separately on incidence
components, since every matching edge is present and each such
component is square. The block has strict Hall because a tight
proper set of words could use only their corresponding matched
names and hence admit no incoming arc from the rest of the block.

## A free product with no assumptions on the block groups

Take a connected prefix and its extension by one further block,
also connected. For this paragraph $A,W,B,L,F$ denote the **old**
prefix permutations. Let $f(i)$ be the $F$ cycle through slot $i$.
Write $x_i$ for the old generator at site $i$, so $x_{Ai}=x_i$.
In the old group there are elements $g$ indexed by the $F$ cycles
satisfying
$$
                        x_i=g_{f(W^{-1}i)}^{-1} g_{f(i)}.         \tag{3}
$$
Indeed the positive products of these site values $x_i$
around both $W$ and $L$ are trivial, the latter by $A$ invariance.
Use the [two-list substitution](one-bijection-between-a-tree-and-its-complement-in-the-free-mother.md#a-group-substitution-and-one-missing-equation)
on the connected plane pair $W,L$. Its potentials are indexed
by $LW^{-1}$ cycles, equivalently by $f(W^{-1}i)$ at site $i$.
They are words in the old generators after pinning one potential.

Use the incidence graph for the **first** plane pair. Each slot
$i$ joins the first copy of the name of $i$ to the second copy
of the name of $Wi$. The rotations on slot edges are $A$ and
$B^{-1}$. Its faces are the $F$ cycles. At a given name, the
gap just before occurrence $i$ in name order is incident on
the first copy to face $f(i)$ and on the second to face
$f(W^{-1}i)$. Indeed on the second copy the order is reversed
and the incident edge at that occurrence is $W^{-1}i$.
Equivalently face traversal from a first-side edge $j$ goes
through $B^{-1}j$ and next $AB^{-1}j$.

In the extended plane graph every new edge and each new
vertex lie in a single old face, with the old endpoints
interpreted by their insertion gaps. This follows by deleting
the new edges and vertices from its plane rotation, leaving
the connected old rotation. For a new name $v$ let $f_v^+$
and $f_v^-$ be the faces of its first and second copies.
Replace its generator by
$$
                     x_v=g_{f_v^-}^{-1}\, y_v\, g_{f_v^+}.       \tag{4}
$$
This is invertible over the old generators. Each occurrence
of an old letter in a new word has exactly the same form with
middle term one, by (3) at the old occurrence just after its
gap. Along the word a first-side face equals the next
second-side face, since they contain the same new edge.
Thus the $g$ terms cancel around the word up to conjugation.
The remaining products are exactly the positive words of
the diagonal block on the $y$ letters.

Consequently the extended group is the free product of the old
group and the diagonal group. No extension of an arbitrary
solution of equations is being assumed. The formulas give the
extension explicitly. Iteration proves the full splitting for
the connected prefixes used below.


## Exactly two units pass each cut

In the cubic problem $A$ and $W$ each have one fixed slot
and $h$ triples. They need not fix the same slot. The square
matrix is unimodular by abelianization. The word at the $W$
pin has only its matched incoming arc and hence is a singleton
component. Likewise the name at the $A$ pin has only its own
outgoing arc and gives a singleton component. They are distinct
for $h\ge1$, since otherwise a matching edge is isolated.

In the acyclic graph of components, use one directed edge per
slot outside the diagonal blocks. Everywhere except these two
components the incoming and outgoing edge counts agree. At
the first singleton the outflow exceeds the inflow by two,
and at the last the reverse holds. Indeed each matched index
has one outgoing arc per occurrence of its name and one incoming
arc per slot of its word. Connected incidence gives one source
and one sink, so the prefixes above are connected. This is
an integral flow of value two, or equivalently the union of
two directed paths with their multiplicities. In particular
each proper nonempty prefix in the chosen order has exactly
two outgoing slots.

A block of order $m>1$ has at least two slots remaining per
word and per name by strict Hall and its transpose. It has
therefore lost at most one slot at each. Its inflow equals
its outflow, a common $t$ with $1\le t\le2$. This gives
precisely the type $2^t3^{m-t}$ on both sides. The block
group is trivial by the free product splitting. The singleton
blocks have bounded size and need only a constant-size record.

To reconstruct the pair, send the ordered block sizes by a
composition, and record $t$ or the singleton type at each
block. Supply a simultaneous class for each block of order
greater than one, using the counts in (1). Take a canonical
representative in each case. On every shortened cycle indicate
the gaps for its missing slots, with their relative order.
There are at most three slots on a restored cycle. Sweep
through the order, maintaining at most two outgoing slots
pending from the prefix. Assign each incoming slot to one
of them, then add the new outgoing slots. This restores
both permutations and all cross-block incidences. No choices
of labels between different blocks are required. All data
besides the block classes cost $O(h)$ bits. The two endpoint
singletons leave total nonsingleton order at most $h-1$,
proving (1).

## Realizing arbitrary powers and ordered products

Start with a single slot $o$ fixed by both permutations. It
will stay fixed by $W$. Use disjoint copies of the selected
blocks in order. In each block choose one slot $i$ on a
two-cycle of $W$ and insert one new slot $z$ immediately after
$i$ on that cycle. Insert $z$ just before $o$ on the shared
$A$ cycle. All other cycles are unchanged.

This preserves the connected plane condition. In the incidence
graph of $A,W^{-1}AW$ the pin edge joins the two copies of the
shared name. Both gaps before $o$ are on the same face by
the face rule above. On the new block remove edge $i$, from
the first copy at $i$ to the second copy at the old $Wi$.
Connect those ends to the opposite copies of the shared name,
respectively. This is a plane insertion into the common face,
with the block opened along the selected edge. For example
place the block with that edge on its outside face, then
replace the edge by the two connecting segments. If it is a
bridge the two parts can be placed separately. The rotations
on the old ends are unchanged and the new incidences use
exactly the two indicated gaps. Connectivity persists even
for a bridge.

In the presentation the shared letter is killed by the pin,
so the group is the free product of the prescribed trivial
groups. The sole fixed site of $W$ recovers $o$. Its $A$ cycle
gives the sequence of inserted slots in order. On deleting
this cycle, taking first returns of $W$ and separating the
joint orbits, each inserted slot identifies its old block via
its $W$ successor. Thus the entire ordered input is recovered
up to simultaneous classes. The positive return comparison
at $n_*$ gives (2).


[Checks of diagonal first returns, flow, noncommuting potentials and products](verify_cubic_scc.py)
