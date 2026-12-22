# Two isotropic families in the full positive cycle

Use the [full-cycle test](a-full-numerical-cycle-for-two-positive-lists.md)
with perfect matchings $h,p$. We require only full binary rank of
the positive words. In particular all bounds apply to the full
group test. Write
$$
                    2g=d+1-c(A)-c(B_0).
$$
For fixed numerical data the number of permutations $A$ at this
value of $g$ is at most
$$
                         C_*^d g! .                               \tag{1}
$$
There is a rank bound on $g$ computable from the fixed data alone.
This gives an exponential estimate whenever the rank below is
$O(d/\log(2d))$, without a short-cycle assumption.

## Fixed and variable chords

Double each entry of the full order $D$, giving a cyclic permutation
$C$ with consecutive entries $H_i,P_i,H_{Di},P_{Di},\ldots$.
Let $E_j$ match the $H$ slots by $h_j$ and the $P$ slots by
$p_j$, for $j=0,1$. Call these two lists pages. Each page is
noncrossing. Indeed $c(E_j C)=c(p_j h_j D)$ by first return,
so every transposition of the page splits a cycle in any order.
Use the fixed matrix $T$ over the binary field whose rows are
$E_0$ chords and columns are $E_1$ chords. Its entries record
interlacing, meaning alternating endpoints in $C$.

The unknown matching $M$ pairs $P_i$ with $H_{Ai}$ for each $i$.
Each pair of a chord of $h_j$ with its preimage chord of $p_j$
gives a pair of $M$ chords, by the conjugation equation.
Let $Q$ take sums of coordinates on these pairs of $M$ chords.
Write $R$ for the binary matrix of interlacings among $M$ chords,
with zero diagonal.

On a single cycle with any partial matching $J$ of $m$ chords
the analogous crossing matrix has nullity $c(CJ)-1$.
Indeed to a binary vector $x$ on chords assign a function $f$
on the slots by $f(Ci)=f(i)+x_e$ at an end $i$ of chord $e$,
with zero increment elsewhere. This is consistent and determines
$f$ up to a constant. At the chord $(i,k)$ its matrix product
coordinate is $f(i)+f(k)+x_e$, the sum of increments strictly
between the ends. Thus the kernel consists exactly of increments
of functions constant on $CJ$ cycles. In the reverse direction
any such function has zero increment on free slots and the same
increment at both ends of each chord. This proves the formula
and describes the kernel by cycle incidences. All crossing ranks
are even since the forms are alternating.

In particular $\operatorname{rank}R=2g$. In fact $MC$ acts on
$H$ by $A$ and on $P$ by $A^{-1}D$. Its cycles give the two
word lists as binary rows on $M$ chords indexed by their $H$
ends. For the second list use $A(A^{-1}D)A^{-1}=B_0^{-1}$.
Using $MC$ in place of $CM$ conjugates by $M$, preserving every
chord's two ends as a set. Consequently the binary test says
$$
                         Q(\ker R)=\mathbb F_2^{d/2}.
$$
Equivalently the pair sums, regarded as vectors $e_i+e_k$ of the
chord space, span $V=\mathbb F_2^d/\ker R$ after projection.
Indeed a nonzero functional on $V$ annihilating all the sums
would lift to a nonzero vector constant on each pair and
orthogonal to $\ker R$, precisely a failed row rank test.
The form on $V$ is alternating and nondegenerate.

The pairing of two distinct summed vectors counts alternations
modulo two using their two sets of four endpoints. It depends
only on the sets, since a fixed chord crosses the other chords
with parity equal to the number of their ends strictly on one
side. Thus one can replace each pair within this computation
by its two $E_j$ chords. The pair sums on each page separately
span an isotropic space. Since the two spaces together span $V$,
they both have dimension $g$ and are their own orthogonal
complements. Their mutual pairing matrix is obtained from $T$
by adding the paired rows and the paired columns. Hence
$$
                            g\le\operatorname{rank} T.             \tag{2}
$$

## What supplying some chords buys

Suppose $I$ is a set of known chords in a larger list $J$
on the single cycle $C$. Use the quotient of the $J$ coordinates
by the kernel of their restricted crossing form. Write $W_I,W_J$
for their spans in this quotient and $2a,2b$ for their respective
crossing ranks. Write $M_I$
for the partial matching of $I$. If
$$
               W_J\cap W_I^\perp\ \subseteq\ W_I,                 \tag{3}
$$
then the rest of $J$ can be specified at cost $C_1^d(b-a)!$
once its terminal set is known.

Here are the details. On the cycles of $\rho=C M_I$ put one
edge per remaining chord of $J$, joining the cycles of its ends.
Use a spanning forest with $r$ edges. These edges merge cycles
when applied to $\rho$, and all further edges stay within the
resulting components. We claim that they only split.

For any binary flow $y$ on the remaining edges, that is, with
even incidence at each $\rho$ cycle, integrate $y$ around those
cycles. This gives $f(\rho i)=f(i)+y_e$ at ends of remaining
edges and zero increment elsewhere. On a chord $(i,k)$ of $I$
put $x_e=f(i)+f(k)$ and on the remaining chords put $x_e=y_e$.
Then $f(Ci)=f(i)+x_e$ at each end, since on the known pair
$Ci=\rho k$, $Ck=\rho i$. The matrix product coordinates
on $I$ vanish, so the class of $x$ belongs to $W_J\cap W_I^\perp$.
By (3) one can subtract a vector supported on $I$ to get an
element of the kernel of the crossing matrix restricted to $J$
whose remaining coordinates are $y$.

That restricted kernel has dimension $|J|-2b$. Its subspace
supported on $I$ has dimension at most $|I|-2a$. To count
precisely, the flow argument can be used directly after merging
the forest. Every remaining nonforest edge gives a fundamental
flow, so its vector in the restricted kernel has nonforest
coordinate one there and zero on every other nonforest edge.
Thus the images of $I$ and the forest span the entire quotient
of the $J$ coordinates by the restricted kernel. The crossing
rank on $I$ plus the forest is therefore $2b$. But adding these
$r$ merging edges increased the rank from $2a$ to $2a+2r$ by
the single-cycle nullity formula. This proves $r=b-a$ and all
further edges split, as asserted.

Record the $2r$ terminals of the forest and their matching at
cost at most $2^{2d}2^r r!$. The decoder applies these edges
to $\rho$. The remaining matching is noncrossing in each
resulting cycle, since every subsequent edge splits in any order.
All these matchings use only linearly many bits in total. This
proves the claimed price. The same proof works with isolated
cycles and multigraph loops.

## A page as a connected graph of plane maps

Fix either page, with $m$ pairs of $M$ chords and crossing
rank $2a$ on its $2m$ chords. Its span $W$ in $V$ contains
the corresponding space $L$ of paired sums, so
$W^\perp\subseteq L=L^\perp\subseteq W$. The image of $L$
in $W/W^\perp$ is again its own orthogonal complement.
Consequently in the nondegenerate quotient of the restricted
crossing form the paired sums have rank $a$.

We claim that the whole page costs at most $C_2^m a!$ once
its terminals are given. For $m=0$ there is nothing to supply.
Otherwise restrict the cyclic order by first return to those
$4m$ terminals, writing $C'$ for the resulting cycle.
Interlacings within the page are unchanged. Write $E$ for
the fixed noncrossing matching on those terminals and $M'$
for the unknown one. They commute, with each joint orbit a
four-set carrying two chords of each. Form
$$
                      S=C'E,\qquad P=E M'.
$$
Thus $P$ is the third matching on each four-set, and
$$
                    c(S)=2m+1,\qquad c(SP)=2m+1-2a .
$$

In fact $o(S,P)=1+m-a$. To see this, assign binary values
$f$ to the terminals, constant on the $S,P$ orbits. This
is equivalent to constancy on both $C'E$ and $C'M'$ cycles.
The increments along $C'$ are therefore equal on ends of
each $E$ chord and each $M'$ chord, hence constant on each
four-set. Conversely assign one increment per four-set and
integrate around $C'$, possible since each occurs four times.
The function is automatically constant on $C'E$, because
$E$ is noncrossing so its crossing matrix vanishes. It is
constant on $C'M'$ precisely when this combination of the
paired sums belongs to the kernel of the restricted crossing
form. This leaves $m-a$ dimensions for the increments and
one more for the initial value, proving the orbit formula.

It follows that
$$
                  c(S)+c(SP)=2m+2o(S,P).
$$
This is the plane equality on every component of the rotation
$S$ with matching $P$. Each such connected map, rooted at a
slot and up to names, costs exponentially many possibilities
in its number of slots. For example take a rooted ordered
spanning tree and distribute the remaining slots in its
corners using unary counts, with one corner for a single
vertex. Applying the tree transpositions to the rotation
gives one cycle. The equality means every remaining edge
splits it or a descendant, so noncrossing parentheses recover
all these edges. A root marker costs at most the number of slots.

To record how the components fit together, make one vertex
per component and take the $P$ edges in that component as its
darts. Give these darts a cyclic order determined by the rooted
map, for example by first encounter in a search from the root
using $S,P$ in that order. The two $P$ edges in each four-set
are paired to give one graph edge. Loops are allowed. The
resulting graph is connected since the four-sets restore $E$
and $SE=C'$ is full. It has $m$ edges on $1+m-a$ vertices,
hence just $a$ edges outside a spanning tree.

Record this graph with its cyclic orders up to names by the same
rooted ordered tree and slot counts. Here arbitrary matching
of the $2a$ remaining darts costs at most $2^a a!$. Attach
the rooted maps at the vertices in tree order, specifying their
sizes in unary. One can mark at each vertex where the canonical
dart list starts, since the product of the positive degrees is
at most $2^{2m}$. Thus all $P$ edges are identified with the
appropriate graph darts. For each graph edge one bit tells how
$E$ matches the ends of the two $P$ edges across that edge.
Recover $M'=E P$ and restore all terminal names via the full
cycle $SE=C'$ and one starting slot. This proves the claimed
page price, including repeated isomorphic components without
any need to prelabel them.

## Completing the bound

Let $2a_0,2a_1$ be the two separate crossing ranks of the page
matchings. After supplying either whole page $j$, condition (3)
holds in $V$ since its span contains its own orthogonal
complement. The rest therefore costs $C_1^d(g-a_j)!$.
Alternatively encode the two pages independently. For fixed
ranks we obtain the more precise price
$$
   C_3^d\min\{a_0!a_1!,\ a_0!(g-a_0)!,\ a_1!(g-a_1)!\}.
$$
Either of the last two products is at most $g!$. Summing over
the two ranks proves (1).

[Checks of the binary forms, page maps and forests](verify_positive_cycle_forms.py)
