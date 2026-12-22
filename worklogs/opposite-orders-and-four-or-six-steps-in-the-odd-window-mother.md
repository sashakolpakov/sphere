# Four or six steps on paired triples in the odd window mother

Use the [singleton test](singletons-in-the-odd-window-test.md)
with $J$ having triples and singletons only. Assume $D,J$ are
transitive together on $d$ sites, with the cycle sum in that test,
and assume the abelianization over the integers is trivial. Use
rightmost-first products and write
$$
      R=J^{-1}D,\qquad L=R^{-1},\qquad M=DJ,\qquad H=MR=D^2 .
$$
Use $b$ for the number of even $D$ cycles disjoint from
$I=\operatorname{Fix}(J)$. Call these the variables. A variable
is a pair of equal-length $H$ cycles together with a cyclic
registration. Each of its two $H$ cycles will be called a half.

**Bound.** With $r$ opposite pairs as defined below, the number of
simultaneous classes is at most
$$
        C^d\big(\min\{r,\lfloor b/2\rfloor\}\big)!,
        \qquad b\le(d-|I|)/6 .                                  \tag{1}
$$
In particular the count is exponential when there are no opposite
pairs, with unrestricted half lengths and arbitrary cancellations.
The same is true when $r=O(d/\log(2d))$.

## The signed triples

For each variable give its two halves distinct signs $+$ and $-$.
Use one unit coordinate per variable. At each site of the variable
write its signed unit, and write zero at all other sites. The sum
on a $J$ cycle $T$ is $v_T$. The
[permutation on the relators](odd-positive-windows-and-a-square-root-in-the-mother.md#two-consequences-of-rank)
takes every sum to its negative. Indeed these are the projections
of the alternating vectors of the even cycles. The columns of
sums, one per variable, are independent, including modulo two.
The matrix used to prove this remains valid at singleton cycles
with $k=1$. Two consequences will be useful.

* Pair all $J$ triples of nonzero sum with triples of opposite sum.
  This is possible by alternating on each even orbit of the forced
  permutation. The two triples of a pair need not be consecutive
  in any particular numbering. This gives $2b\le cJ-|I|$.
* For every nonempty set of variables there is a $J$ triple with
  an odd number of sites in that set. Otherwise the sum of the
  corresponding columns vanishes modulo two.

When $v_T$ has three distinct nonzero coordinates, the paired
triple must visit the three opposite halves. Call it an **opposite
pair** if these occur in reverse cyclic order. Let $r$ count such
pairs, taking any one of the pairings above. The bound also holds
for the minimum $r$ among such pairings. No pairing has to be
transmitted in full.

## The common data and forced steps

As in the [open path inverse](reading-the-open-paths-in-the-odd-window-mother.md),
give $R,M,I$ at exponential cost. They specify all $D$ cycles
meeting $I$. Mark all other odd cycles, which are known as soon
as marked since the root there is a power of $H$. Hence the union
of all variables is known as a set of $H$ cycles.

Given one matched pair of halves of length $\ell$, a single phase
from $\ell$ possibilities recovers the variable. If a collection
of $s$ variables is disclosed directly, mark their halves and
give the matching at cost
$(2s-1)!!\le 2^s s!$ choices. All phases throughout the proof
cost only an exponential, since $\sum 2\ell\le d$.

When some variables have been read, mark their sites and all
nonvariable sites as known. The identity $J=DL$ gives the partial
permutation consisting of **all arrows with known target**.
An open path of two arrows on distinct sites must close by the
third arrow since $J^3=1$. This specifies an image of $D$ by
$D=JR$. It determines the entire variable, using $D^2=H$.
Thus every triple with just one unknown site forces its missing
variable. This closure is deterministic.

## Paying only for opposite pairs

Make a hypergraph of the opposite pairs, one three-element edge
per pair on the variables. Use the following fact for any such
hypergraph. Some set of at most half its nonisolated vertices,
and at most its number of edges, meets every edge **after** closing
under the rule that two known vertices of an edge imply the third.

In each connected component start with a single vertex and close.
While a wholly unknown edge remains, take an edge with one known
vertex whose two unknown vertices include one on a wholly unknown
edge. Such a choice exists by taking a shortest chain of intersecting
edges from a known vertex to a wholly unknown edge. Disclose this
shared vertex and close again. Each disclosure after the first
adds at least two known vertices and meets a new edge. If there
are $s$ disclosures then at least $2s-1$ vertices become known.
For $s=1$ the component has at least three vertices. Otherwise
there were at least three unknown vertices before the last step,
so the component has at least $(2s-3)+3=2s$ vertices. Summing
proves the fact.

Disclose this set by the matching code. The actual deterministic
closure includes the hypergraph closure even though the decoder
does not know the hypergraph. Thus no entirely unknown triple
belongs to an opposite pair. We now prove that no further
factorial cost is needed.

## Six steps without cancellation

Suppose there is an entirely unknown triple $T$ with
$\|v_T\|_1=3$. Its partner $T'$ necessarily has all three sites
unknown. The signed coordinates on $T'$ are the negatives of
those on $T$ in a cyclically matching order. Indeed distinct
variables have already been treated if the order was reversed,
and when a variable repeats with the same sign there is only
one cyclic order on that multiset.

On these six sites let $F$ be the involution interchanging the
triples by the indicated order-preserving correspondence.
It takes each site to the opposite half of its variable and
commutes with $J$ there. Thus $G=FJ$ is a six-cycle with
$G^3=F$. For each site $i$ on it,
$$
                         Gi\in [Li]_H .                           \tag{2}
$$
Indeed $Ji=DLi$ lies on the half opposite $Li$, and $F$ switches
back. An index within the known $H$ cycle therefore gives the
next step, without knowing any of the three variables. Reading
this walk gives $F$ and hence all the relevant pairs of halves.
Record their phases and close again.

Repeat while possible. The six-site walks use disjoint sets of
variables since each use determines all variables it visits.
It remains to handle pairs with cancellations.

## Four steps with cancellations

Run closure and the six-step rule to exhaustion. On the remaining
variables put a link between the two variables of each triple
having two unknown sites, allowing a loop. Knowledge of one
variable in a connected component gives all others there by
ordinary closure.

Every component $A$ has a triple with an odd number of its sites
by the binary test. This cannot be a triple with one or two unknown
sites, by closure and the definition of the components. It has
three unknown sites and signed sum of norm one. Its partner also
has three unknown sites. Indeed their common surviving variable
$x$ is in $A$, so its site on the partner is unknown. The other
two sites there must either cancel in one variable or both carry
zero. If they were known the surviving variable would already
have been read.

Write the paired triples in their cyclic orders as
$(i\,j\,k),(i'\,j'\,k')$, where $i,i'$ use the two halves of $x$,
$j,k$ the two halves of some $y$, and $j',k'$ the two halves of
some $z$. Repetitions among $x,y,z$ are permitted. Assign to $A$
two directed arrows to the components containing $y,z$, using one
such witness per component. If either destination becomes known,
ordinary closure gives $x$ and hence $A$ as well.

Choose one component in each sink strongly connected component
of this directed graph. For its witness put
$$
             F=(i\,i')(j\,k)(j'\,k').
$$
As before $G=FJ$ satisfies (2), but now its only nontrivial cycle
is
$$
                       (i\ k\ i'\ k').
$$
Mark $i$ as the starting point. Four local steps specify $i'$
and hence the other half of $x$. With the phase this gives the
variable $x$. Both destinations belong to the same sink set, so
the four-step walks for different sinks use disjoint variable
sets. After obtaining these variables, ordinary closure recovers
everything. Indeed each component has a directed path to a
chosen component, and knowledge propagates backwards along that
path.

## Counting the local information

The decoder need not reproduce the choices of the encoder or
the order of any of its closures. Mark one starting site per
walk and its length (four or six) with a bounded alphabet.
Process the walks in order of the marked sites, using only (2)
and the known $H,L$. In a six-step walk read all three opposite
pairs of sites. In a four-step walk read just the starting site
and the site two steps later. Record phases per pair of halves
in a fixed order. Install all the direct disclosures and these
pairs and run the deterministic closure once to exhaustion.
All earlier deductions still hold by monotonicity.

Each step has $\ell$ options when the next half has length
$\ell$. A variable is visited at most six times over the whole
list, including repeated visits within a walk. Hence the product
of all these costs is at most $\prod\ell^6\le 2^{3d}$, with one
factor per variable. This argument does not need a maximum
degree bound. The initial disclosures are the only factorial
factor, which proves (1).

[Checks of the deterministic inverse, both walks and the disclosure bound](verify_odd_window_opposite_orders.py).
