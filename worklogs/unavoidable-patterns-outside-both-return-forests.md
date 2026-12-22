# Every pattern can be unavoidable outside both return forests

Use the [one-strand records](one-strand-per-edge-outside-a-return-forest.md)
at $d$ names, with perfect $h,p$ and no bound on word lengths.
Fix a nonempty permutation pattern $\pi$. There are full group
passes at arbitrarily large sizes such that **every** one-strand
record has $\Omega_\pi(d)$ pairwise entry-disjoint copies of
$\pi$. This holds on either bank, for any cyclic origin and in
both readings, by inputs and outputs or by earlier and later
ends. The same examples can serve any prescribed finite family
of patterns. In particular, no uniform bound by a constant number
of noncrossing lists holds for these records.

The construction uses repetitions of fixed finite pieces once
the patterns are chosen. The statement concerns the minimum
over all choices of forest and strands on an input. It gives
no superexponential count of inputs.

## Two alternating matchings on a line

Given a pattern $\sigma$, choose an odd number $l$ and an order
of $1,\ldots,l$ beginning at $1$ and ending at $l$, in which
the following two matchings are separately noncrossing:
$$
             (1,2),(3,4),\ldots\qquad
             (2,3),(4,5),\ldots .
$$
We require that some increasing sequence of the names occurs
in positions whose relative ranks are $\sigma$.

Here is a direct existence proof. Reserve positions for the
desired subsequence in their required order along the line.
Start the chain at the left extreme. Successively extend it
to the next prescribed position, adding auxiliary positions
as needed, and finally to a fresh right extreme with the
correct parity. The following rule justifies each extension.

At the current stage take the gaps in the order of the chain
vertices, treating the two exterior intervals as one cyclic
gap and using its right representative for new insertions.
Reserved positions are still free in these gaps. On each
matching separately put two gaps in the same class if no chord
of that matching separates them. Make the bipartite graph with
the two lists of classes as vertices and each gap as an edge
joining its classes.

This graph is connected. Indeed a binary function on the gaps
constant on the classes of both matchings has identical increments
at the two ends of each chord. The gaps immediately before one
end and after the other are in one class, and likewise for the
other two neighbouring gaps, by noncrossing. At a vertex free
on one matching the increment is zero. Since the union of
the matchings is the chain, every increment vanishes.

Start at the class incident to the current chain end on its
free matching. Take a simple graph path to a class incident
to the target gap. At every transition insert one new chain
vertex in the gap traversed by that transition. Finish at the
target position. On each visited class we join just two ends
and they are in a common class, so no old chord crosses the
new chord. Two new chords on the same matching lie in distinct
classes and are separated by an old chord. One can also see
this directly from the separating chord for their gaps.
During the final extension choose the destination class on the
matching $(2,3),(4,5),\ldots$, giving odd final length. If
the destination gap was itself traversed, put the final position
after its auxiliary insertion. This proves the claim.

## A pair of unequal banks

Replace each name by a run of $L=4l+9$ consecutive names in
increasing local order, both in the natural and the chosen list.
This preserves noncrossing for both alternating matchings.
The old chords use the last and first slots of consecutive
runs along the chain, and the new internal chords are adjacent.
Put $n=lL$. On $2n+2$ names take numerical order $D$ given by
$$
                    s,\ U_1,\ldots,U_n,\ t,\ V_{\ast},
$$
where the $V$ list is in the inflated chosen order. In
particular $V_1$ starts that list and $V_n$ ends it.
Put
$$
\begin{aligned}
       B&=\prod_i(U_i\,V_i),& A&=BD,\\
       X&=(s\,U_1)(U_2\,U_3)\cdots(U_{n-1}\,U_n),\\
       Y&=(t\,V_n)(V_1\,V_2)(V_3\,V_4)\cdots(V_{n-2}\,V_{n-1}),\\
       h&=XY,& p&=A^{-1}h A.
\end{aligned}
$$
Use $X$ and its $A$ preimage as page zero, $Y$ and its preimage
as page one in the [full-cycle test](a-full-numerical-cycle-for-two-positive-lists.md).
On the doubled cycle the $H$ chords use the displayed names.
The $P$ ends at the preimages are immediately before the $H$
slots of the $B$ images of the names. Thus the $P$ chords of
page zero inside the $V$ list are the even-starting matching
in the chosen order. The remaining one, from immediately before
$V_1$ to immediately before $s$, encloses them all. The $H$
chords of this page are consecutive pairs among $s,U_1,\ldots,U_n$.
For page one the $H$ chords lie on $t,V_*$, with the outermost
one from $t$ to $V_n$. The $P$ chords end just before
$U_1,\ldots,U_n,t$ and use consecutive pairs there. Each page
is therefore noncrossing, as required.

The $B$ cycles alone kill all letters of the positive words.
In fact $h$ and the transpositions of $B$ form the alternating
path from $s$ to $t$ visiting the $U_i,V_i$ pairs successively
in increasing $i$, possibly reversing their order locally.
The singleton at $t$ starts the elimination, and we can even
omit the singleton at $s$.

On the other bank
$$
                             c(A)\le 2l+2 .                       \tag{1}
$$
Indeed on both copies of each run, $A=BD$ increases the local
index by one except at the final index. Every cycle therefore
contains a final index on some run or $s$ or $t$.

On the graph of $A$ cycles each $h$ pair represents the edge
of its preimage $p$ pair. In **every** run take the $X$ pairs
of $U$ names internal to it, excluding its first slot.
There are at least $(L-3)/2>2l+2$ such pairs. A forest can
use at most $c(A)-1$ edges, so among them is an omitted edge.
Either strand for that edge has the form
$$
                         P_{V_{i-1}},\ H_{U_i}
$$
for indices $i-1,i$ within the run. In particular its $U$ end
lies in that run in natural order, and its $V$ end in the
corresponding run of the chosen order. Taking one such strand
in each prescribed run witnesses the prescribed permutation of
the runs, up to the reading convention.

## Both banks and arbitrary origins

Number the positions from zero and let $\rho i=-i$ cyclically.
Make a reflected copy with
$$
           A'=\rho B\rho,\qquad B'=\rho A\rho,\qquad
           h'=\rho h\rho .
$$
Here $B'=A'D^{-1}$. The slots $H_i,P_i$ are taken respectively
to $H_{\rho i},P_{\rho Di}$. This reverses the doubled order
and preserves the paired and selected strands under transport.
The pages are transported too. This time $A'$ kills all letters,
and the graph with few vertices is on the $B'$ side.

Concatenate $q$ original and $q$ reflected copies in order,
with $A,h$ and page marks taken as disjoint unions. This is
concatenation at the level of numerical orders, so $D$ is
now one full cycle. The noncrossing conditions persist. The
other permutation $AD^{-1}$ has the cycles through the first
positions merged into one, with all other cycles unchanged.
Thus the positive group remains trivial, by the elimination
without the first singleton in the originals and the intact
first-bank words in the reflected copies. For a forest chosen
in the merged second graph, the edges in one copy still form
a forest there. Only one vertex per copy was identified.
Consequently the omitted-edge argument applies to the first
bank on every original copy and to the second on every
reflected copy.

Choose $\sigma$ at the start containing every requested pattern
and all variants obtained by inversion, reversal and complement,
for instance by concatenating copies on disjoint increasing
value intervals. Reading the selected strands by the other
end, reflecting, or interchanging the earlier and later classes
only uses these variants. Moving the cyclic origin interrupts
at most one copy. Thus at least $q-1$ disjoint pattern occurrences
are forced, as claimed. For the noncrossing-list statement use
a long increasing pattern in earlier/later order on the indicated
$U,V$ intervals. All the earlier ends then precede all the later
ends, so these strands pairwise interlace.

[Checks of the two orders, page equations and word elimination](verify_unavoidable_cotree_patterns.py)
