# Local names for the return quotient of the commutator mother

In the free mother $F(T,B)$ with returns $B,T^e B^{-1},[T,B]$,
use the [comparison group and the two generation conditions](generation-and-folding-in-the-commutator-mother.md).
Fix $p,v$ transitive together on $n$ sites, write products as right
actions, and put
$$
        L=v^{-1}p,\qquad \ell=c(L),\qquad q=Dp,\quad w=Dv.
$$
Here $c$ counts cycles. Count passing $D$ for which $(p,D)$ and
$(v,D)$ are each transitive. This is the form after the
[first-return reduction](first-returns-at-fixed-sites-in-the-commutator-mother.md).
The parameter $\ell$ in this statement is measured **after** that
reduction. No restriction on the cycle lengths of $D$ is needed.

For each integer $J\ge1$ with $2^J(\ell+1)\le n$, the number of
choices is at most
$$
      \exp\left(O\left(nJ+\frac{n\log(2n)}{J}\right)\right).       \tag{1}
$$
The constant is absolute. Thus $\ell=o(n)$ gives $\exp(o(n\log n))$.
For $\ell\le n^{1-\epsilon}$ with fixed $\epsilon>0$ the bound is
$\exp(O(n\sqrt{\log n}))$ for all sufficiently large $n$. More
generally choose $J$ as the smaller of the integer parts of
$\sqrt{\log_2(2n)}$ and $\log_2(n/(\ell+1))$ when positive.

In particular a family with a fixed positive coefficient on $n\log n$
must use linearly many $L$ cycles along the indices attaining that
coefficient. This constraint allows unbounded normalized logarithms
growing more slowly. The strict matching problem at $\ell=n/2$ is
outside the estimate.

Recall the comparison graphs. $X$ has the cycles of $p$ and $v$
as its two sets of vertices, with an edge $i$ between the cycles
containing $i$. Use $q,w$ for $Y$. Both project to the graph
$\Gamma$ with two vertices and a parallel edge per $D$ cycle,
called a label. The comparison theorem gives isomorphisms on
circulation spaces. It also gives surjections of the based walk
groups after imposing the $\ell$ common projected words. A word
reads $jv^{-1}$ backwards then $jL$ forwards at each step along
an $L$ cycle in $X$, using $w$ in place of $v$ in $Y$. Denote the
three quotients by $H_X,H_Y,H_\Gamma$.

## Suppressing the large labels

Set a cutoff $b\ge1$. Take all labels of size greater than $b$.
If there are none, take any one label. Call these the erased labels.
Use one erased label as the tree edge of $\Gamma$ and set the
remaining erased generators to one in $H_\Gamma$.
The quotient group Q has a presentation on the remaining g edge
names with at most $\ell$ relations, the walk words. By
[Romanovskii’s theorem, in the form proved by Romanovskii and Wilson](https://www.sciencedirect.com/science/article/pii/S0021869306005278)
all but at most $\ell$ of these names may be reserved so that
the reserved names freely generate their subgroup of Q.
Call the nonreserved names among the g small labels the exceptions.

Let F consist of the erased and exceptional labels, $f=|F|$,
and let t be the total size of the exceptions. Thus
$$
                   f\le 1+n/(b+1)+\ell,\qquad t\le b\ell.
$$

Start in X. Identify the two ends of each erased edge occurrence.
This joins the *opposite* shores at that occurrence. For each
exceptional label identify all its first endpoints together and all
its second endpoints together. Then, whenever two lifts of a reserved
label have equal first endpoints, identify their second endpoints,
and conversely. Retain the original designation of first and second
endpoints throughout the process, even after identifications across
shores. At the end all vertices are identified.

Indeed give every surviving vertex class a distinct basis vector in
a rational vector space V. If a reserved label e has distinct
endpoint lists $(a_j,b_j)$ after dropping duplicates, both lists
are separately without repetition. Hence there is an invertible
linear operator $z_e$ on V with
$$
                z_e(b_j-b_1)=a_j-a_1\qquad(j>1).
$$
These choices define a linear representation of the free subgroup H
on the reserved names. Extend it by induction to a representation
on a possibly larger space for Q. Explicitly take the direct sum of
one copy per left coset $gH$, using representatives g with 1 for H.
An element x carries the g copy to the r copy by acting by t when
$xg=rt$ with $t\in H$. The initial V in the H copy is invariant
under H with the prescribed operators. Use this representation for
every label. In particular the erased ones act by the identity.

Assign to the *backwards* traversal of e the affine map
$z_e(\cdot)+a_j-z_e b_j$. This assignment is independent of the
chosen lift by construction on the reserved labels, by equality
of both endpoints on the exceptions, and by opposite-shore
identification on the erased labels. Every projected walk has
linear part one since Q imposes the walk relations. (The backwards
convention reverses and inverts the product when acting by ordinary
function composition.) It fixes the initial potential of its lift
in X and hence acts identically. All based X loops fix the base
potential. Since $H_X\to H_\Gamma$ is onto, all based Γ loops
fix that potential. Thus the potentials descend to Γ. They are
constant on each shore, and the erased tree label equates the
two constants. This proves the assertion.

## The two contours

Write S for all sites with labels in F and R for the rest.
Put $n_0=|R|$, $D_0=D|_R$, $d=|D_0|$ in transposition length.
Assume $n_0>0$. Use a plus and a minus copy of every site.
Let A act by p on plus sites and by $v^{-1}$ on minus sites,
and let I exchange the two copies at every site of S only.
Define C as the first return of AI to both copies of R.
Use $A'$ from q and $w^{-1}$ in the same way to form $C'$.
Let $\delta_+,\delta_-$ apply $D_0$ just on the indicated copy,
and put $\Delta=\delta_+\delta_-^{-1}$. Then
$$
                   C'=\delta_+ C\delta_-^{-1},
                   \qquad c(C')=c(\Delta C).
$$
Indeed in $A'I$ the factor D on plus sites is on the left of A,
and the inverse on minus sites just before I. The latter on S
passes through I to become the inverse on plus sites. It cancels
the first factor on plus S by conjugation, fixing the return set
pointwise.

We have
$$
         d-f+2\le c(C),c(C')\le d+f,\qquad o(C,\Delta)\le f .
$$
Indeed let $X_S$ retain all vertices and only S edges in X.
Its cycle rank $\beta$ is at most $f-1$, by injectivity of the
graph circulation map into Γ, where the f labels support a
cycle space of dimension $f-1$. Thus its component count is
$$
                 a=c(p)+c(v)-|S|+\beta=d-f+2+\beta .
$$
Each component meets a dart from R by connectedness of X.
Applying the swaps of I along a spanning forest gives one
cycle per component, and each of the remaining $\beta$ swaps can
add at most one cycle. Thus $a\le c(C)\le a+\beta$.
Use Y in place of X for the second estimate.

If all contours per $X_S$ component are identified, the
remaining joins by $\Delta$ identify all same-shore ends of
each residual label. These identifications leave only one
class. Indeed a function constant on the resulting classes has
differences on X constant per D label, zero on F. These descend
to differences on Γ since they sum to zero on every circulation
in X and the cycle-space map onto Γ is surjective. Since Γ has
two vertices and F is nonempty, such differences must vanish.
Connectedness proves the claim. Thus $o(C,\Delta)\le1+\beta\le f$.

The contour defect satisfies
$$
    0\le 2d+2o(C,\Delta)-c(C)-c(\Delta C)\le 4(f-1).
$$
Also the initial identifications needed for folding on C require at
most $(f-1)+2t$ extra joins. Indeed take all joins between contours
of the same $X_S$ component, then the same-shore endpoint joins for
the exceptional labels. The graph $X_S$ already joined opposite ends of all S
sites. This is at least as coarse as the required initial
identification, so the reserved folds conclude as before.

## Recovering the erased and exceptional labels

Suppose $D_0$ has been recovered in the fixed p,v coordinates.
Record the two plane charts $(p,D),(v,D)$ separately up to names,
at exponential cost by their cycle equalities. For each chart,
retain the ordered shape of a rooted spanning tree on the incidence
graph, including the positions of the unused darts between successive
tree darts. Contract the tree. The remaining edge pairs are noncrossing
in the resulting cycle by equality in the cycle bound. The tree,
positions and noncrossing pairing all have linear bit cost. Mark sites of S in
each. Match the D cycles on S in the two charts and specify a cyclic
offset in each, at cost at most $2^n f!$. This aligns their S sites.
On the resulting double chart the following permutations are known:
A, I and $\delta_+,\delta_-$ (extended as the identity on S).
They are also known in the fixed coordinates. Their joint orbit count
is at most $o(C,\Delta)$ since every $X_S$ component meets R.
Thus the renaming between double charts costs at most $C^n f!$
by matching orbits and giving the image of one site in each.
This recovers D on S as well. If R is empty the same argument uses
one joint orbit by connectedness of X, without forming a contour.

## Recording local label names

Call the two signed occurrences of one site opposite darts.
There are $N=2n_0$ darts. Let
$$
          M=\sum_{Z\text{ cycle of }\Delta}|Z|^2\le bN.
$$
Use the graph on cycles of $\Delta$ with one link between the
labels of $i$ and $iC$ per dart $i$. A vertex of weight $|Z|$
has degree $2|Z|$. Its rotation lists can be chosen with total
cycle-count genus at most $2(f-1)$. Indeed start with the incidence
graph of $C$ and $\Delta$ with one edge per dart, using their
cycle orders. Its face permutation on one bank is $\Delta C$, so
its genus is half the contour defect. Replace each $C$ vertex by
a cycle in its prescribed order, placing its incidences successively
on that cycle. This adds one face and one to the graph rank. Contract
the original incidence edges, which form a forest of stars after
replacement. The rotations concatenate at each contraction, leaving
genus unchanged. The new edges are precisely the links just specified.
Loops and two-edge cycles are allowed throughout.

Take $U\ge b$. The [weighted cut lemma](weighted-cuts-in-permutation-charts.md#cutting-links)
partitions these signed labels into parts of weight at most $U$
with at most
$$
                   O(\sqrt{fM}+\sqrt{MN/U})                    \tag{2}
$$
links crossing between parts. The parts are hidden from the decoder.
Number the labels locally in each part, reusing the same integers
in all parts. Give the following data.

* Give the set $S$, hence the known contour $C$, and the additional
  joins from the two-contour argument as pairs of darts.
* At every dart give its local label number in $[1,U]$ and its
  position in the cyclic list of that label, in $[1,b]$.
* Specify the crossing links of $C$ and, among the additional joins,
  which cross. Give both endpoint part names of every crossing,
  consistently across the whole record. At most $N$ names suffice.

Here is why these data recover $D_0$. Begin with single darts
and join along all $C$ links and all additional joins. Keep track
within each resulting class of which darts belong to the same
part. A class with no crossing lies in a single part, possibly
anonymous. In a class with crossings, every component obtained by
deleting its crossing links has a named endpoint. Its name thus
propagates to the entire component. Equal names in that class give
exactly the desired part equality.

Now whenever two darts in a class have the same sign, same part
and same local number, merge the classes of their opposite darts.
The new link is internal to a part, since these opposite darts have
the same signed label. Mark it internal and repeat the preceding
rule for part names. Thus recognition of the allowed folds is exact
at every step, including folds involving previously anonymous parts.
No global name for an anonymous part is guessed. Exhaust all such
folds in any deterministic order. The affine argument gives a
single final class. Equality of labels on the plus darts is now
known everywhere, and the recorded positions give $D_0$ in order.
This argument needs neither a schedule of folds nor any choice of
a transposition order on a label.

Together with recovery on $S$ the bit cost is
$$
 O\left(n\log(2U)+
    (f+t+\sqrt{fM}+\sqrt{MN/U})\log(2n)\right).                 \tag{3}
$$
When there are no residual darts, use only recovery on $S$. The
encoder may give the chosen cutoff in $O(\log(2n))$ bits.

## Choosing the cutoff

Try $b=2^j$ for $0\le j<J$, choosing the exceptional labels separately
at each cutoff. Write $f_j,t_j,M_j$ for the resulting quantities.
Then
$$
 \sum_j 2^j f_j=O(n),\qquad
 \sum_j t_j=O(n),\qquad
 \sum_j 2^{-j}M_j=O(n).
$$
For the first estimate a cycle of size $k$ contributes less than
$2k$ over cutoffs strictly below $k$. The allowance of $1+\ell$
more labels contributes at most $2^J(1+\ell)$. The second estimate
uses $t_j\le 2^j\ell$. In the third, each cycle of size $k$ contributes
at most $2k^2\sum_{2^j\ge k}2^{-j}\le4k$.

By Cauchy–Schwarz $\sum_j\sqrt{f_jM_j}=O(n)$. Hence some cutoff has
$f+t+\sqrt{fM}=O(n/J)$. Use $U=2^J J^2$ at that cutoff. We have
$\sqrt{MN/U}\le N/J$ and $\log(2U)=O(J)$, which proves (1).

[Checks](verify_local_return_names.py) test first returns, both
cycle counts, the contour defect, and reconstruction with reused
local numbers and initially unnamed parts.
