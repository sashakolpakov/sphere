# Subgroups of numerical realignments on residual flags

Use the [residual flag actions](two-permutation-actions-on-the-residual-flags.md)
on $n=6(N+1)$ names, with rightmost-first composition. Fix one
alignment and identify both sets of names by it. The permutations
are now $R,T,C$ with $T^3=C^2=TCTC=1$. Assume that the binary
solutions of
$$
               f_i=f_{Ri},\qquad
               f_i+f_{Ci}=f_{Ti}+f_{CTi}                       \tag{1}
$$
are exactly the functions constant on the orbits of $\langle R,C\rangle$.
This is the rank condition on the **one fixed alignment**, implied by
normal generation of the first returns in the flag mother.

Let $H\le C_{S_n}(R)$ be any subgroup with
$$
         C_h=h^{-1}Ch,\qquad TC_hTC_h=1 \quad(h\in H).           \tag{2}
$$
There is no hypothesis on the ranks or stabilizer quotients of the
other alignments. Let $v$ be the number of $\langle R,C\rangle$
orbits. Then for an absolute constant $K$,
$$
                    |H|\le K^n\frac{n!}{(n-v)!}
                          \le (2K)^n v! .                       \tag{3}
$$
In particular **every contained coset of numerical alignments
meeting the rank test at one point has exponential size for $v=1$**.
More generally the pointwise stabilizer of one landmark in every
orbit has order at most $K^n$. No restrictions on systems of blocks,
the number of block levels, or the lengths of the $R$-cycles are
needed. To handle a coset use the passing member as the fixed
alignment, conjugating the subgroup to the first set of names
if necessary. This counts named identifications before any
division by simultaneous relabelling.

## A constraint on one cyclic permutation of sets

Make a fixed simple graph $G$ on the $n$ names. Join $i$ to
$Ri$ and make the positions of each word $T,C,T,C$ into a clique,
omitting loops. A word read in traversal order starting at $i$
visits $i,Ti,CTi,Ci$ and returns to $i$. There are at most
$7n$ edges. In particular, two positions visited on any segment
of length at most four alternating $T,C$ steps are equal or
adjacent, even if the first step is $C$.

Suppose $h$ commutes with $R$ and cycles disjoint nonempty sets
$U_0,\ldots,U_{p-1}$ in order, $p\ge3$, fixing their complement
pointwise. Suppose there is no edge of $G$ between different
sets in that list. If $h$ satisfies (2), **each $U_j$ is a union
of entire $\langle R,C\rangle$ orbits**.

First, the union is the support of $h$ and is $R$-invariant,
so the individual sets are $R$-invariant by the edges of $G$.
Read a new closed word $T,C_h,T,C_h$ by the following steps:
$$
              T,\ h,\ C,\ h^{-1},\ T,\ h,\ C,\ h^{-1}.          \tag{4}
$$
Ignore the $h^{\pm1}$ steps where they fix the current name.
Between consecutive surviving steps, cyclically, the old
$T,C$ steps follow a segment of an old word. Hence the exit
set of one surviving step is the entry set of the next.
The sum of the signs of the surviving steps is zero modulo
$p$. There are at most two positive and two negative steps,
so the sum is zero over the integers.

It follows that every new word meets the support in zero,
two or four positions counted with multiplicity. The four
potential switches in (4) correspond respectively to its
second, third, fourth and first positions. At an inverse
switch use its output to name the new position, and at a
forward switch use its input. In the two-switch case the
signs are opposite, so both new positions lie in the same
$U_j$. In the four-switch case the signs alternate, so again
all the changed positions lie in one $U_j$. Thus the new graph
defined using $C_h$ also has no edge between distinct sets.

Apply this same word calculation in reverse, with $C_h$ as
reference and $h^{-1}$ as change. Every **old** word has an
even number of positions in each $U_j$. The indicator of
$U_j$ now satisfies (1), proving the claim. Using both
directions is what removes the rank assumption at $C_h$.

## From one permutation to an arbitrary subgroup

The following weaker hypothesis suffices in the
[permutation order theorem](exponential-order-of-subgroups-preserving-support-components.md).
For a simple graph on $n$ points with $e$ edges, forbid in a
subgroup only the following elements. An element cycles $p\ge3$
nonempty sets with no graph edge between distinct sets, fixing
their complement pointwise. Under just this prohibition the order
is $\exp(O(n+e))$.

Here are details of why that proof applies. Use the same forest
of maximal block systems and its normal-kernel filtration. Each
internal degree $a$ contributes a primitive group. Degrees of
bounded size and primitive groups not containing $A_a$ together
cost $O(n)$ in the logarithm, since the degrees sum to at most
$2n$ and the latter groups have order at most
$a^{\max(\sqrt a,25)}$ by
[Halasi, Liebeck and Maróti, Corollary 1.3](https://arxiv.org/pdf/1802.06972#page=2).
At all other nodes the factors of order two contribute $O(n)$
as well.

For the alternating factors at dyadic degrees $t\le a<2t$,
the [scale isolation](exponential-order-of-subgroups-preserving-support-components.md#isolating-a-scale)
charges $O(n\log(t)/\sqrt t)$ for nodes with more than
$2t^{3/2}$ leaves. Below that cutoff the active alternating
groups are diagonal copies on disjoint sets of coordinates
in a single antichain. In each copy put corresponding children
together into $a$ sets of leaves. Choose a prime
$2\sqrt t<p\le2\lceil2\sqrt t\rceil$. If $p$ of these sets
have no edges between them, lift a $p$-cycle of their indices
acting trivially on the other coordinates. The lift can fix
the outside of all selected nodes, as in the
[short-cycle argument](exponential-order-of-subgroups-preserving-support-components.md#a-short-cycle-supported-on-separate-child-sets).
Taking its $\lfloor2\sqrt t\rfloor!$ power fixes every stationary
child pointwise and still permutes the chosen sets in one cycle.
**This is the only step using the graph hypothesis**, and it
produces precisely the forbidden permutation above.

Consequently the graph on these $a$ sets has independence
number less than $p$. It uses $\Omega(t^{3/2})$ actual graph
edges by the bound $\alpha\ge a^2/(a+2e)$ applied to that
graph. The charges are disjoint at this scale, so the remaining
alternating factors cost $O(e\log(t)/\sqrt t)$. Summation over
dyadic $t$ proves the stated weaker version.

Now fix one point in every $\langle R,C\rangle$ orbit and
apply this estimate to their pointwise stabilizer in $H$.
The forbidden element cannot occur, since any nonempty set
in its list would contain a fixed point by the word calculation.
The index is at most the number of ordered lists of $v$ distinct
names. This proves (3).

## Scope

The one-orbit case is a universal growth problem by the
[one-vertex reduction](../sphere-reduction.md#the-reduction-with-size-control).
The estimate controls all subgroups contained in the numerical
solution set around one passing point, even when most of their
members do not pass. Arbitrary lists of admissible alignments
are not assumed to be cosets. Bounding their total size requires
another argument.

[Local word checks and tests with actual residual actions](verify_residual_realignments.py)
