# First returns at fixed sites in the commutator mother

Use the [right-action comparison](generation-and-folding-in-the-commutator-mother.md) in the free mother $F(T,B)$ with $L=v^{-1}p$, $q=Dp$, $w=Dv$.
Keep $p,v$ fixed and count passing $D$, including arbitrary cycle lengths.
The three reductions below allow both $D$ and $L$ to be fixed-point-free
with $p,D$ and $v,D$ separately transitive at a cost of at most $C^n$
on $n$ sites. They can end at the empty comparison.

## The first return on the support of $L$

Let $T$ be the nonfixed sites of L. If $T$ is empty, then $p=v$ is
full by transitivity, so the rank equalities force $D=1$. Otherwise
pass to first returns on T, denoted by primes. Then
$$
 L'=v'^{-1}p'=L|_T,\qquad D'=q'p'^{-1}=w'v'^{-1},
$$
and the smaller comparison passes. There are at most $C^n$ lifts of
each passing $D'$ at fixed p,v. In particular the exponential count
when L is one cycle also holds when L has at most one nontrivial
cycle.

## Removing one site

Suppose $jL=j$, and write $i=jv^{-1}$, so $ip=iv=j$. If $i=j$ then
transitivity leaves only one site. Otherwise i,j belong to distinct D
cycles since a list supported on i,j with opposite nonzero values
would have zero sums on all p,v,D cycles. Write these cycles as
$$
 I=(i_0=i,\ldots,i_{a-1}=k),\qquad
 J=(j_0=j,\ldots,j_{b-1}).
$$
The indices a,b may each be one. In the first returns omitting j,
the new D concatenates I followed by J without its initial j.
Equivalently take the first return of $D(i\,j)$. Indeed p and v
are $(i\,j)$ followed by the extended first returns fixing j. The
same computation shows that first return commutes with passing from
p,v to q,w as claimed. For L the two transpositions cancel.

The original admissible comparison assignments correspond bijectively
to the new ones plus an arbitrary group element, which can be either
$x_j$ or $y_j$. For the first returns replace $x_i$ by $x_i x_j$ and
$y_k$ by $y_k y_j$, leaving all other retained entries as before.
This preserves the four sets of purity conditions in both directions
since both p,v enter j from i, and both q,w enter it from k. The two
old comparison conditions read $A=x_i,\ B=x_j$ with
$$
 A=y_{i_0}\prod_{s=1}^{a-1}x_{i_s}^{-1} y_{i_s},
 \qquad
 B=y_{j_0}\prod_{s=1}^{b-1}x_{j_s}^{-1} y_{j_s}.
$$
Their replacement is $AB=x_i x_j$, exactly the new comparison
condition. Given $x_j$ the equation $B=x_j$ determines $y_j$ and
conversely. Then $A=x_i$ follows automatically. Thus for fixed y
every lift uses the same $y_j$, and for fixed x every lift uses
the same $x_j$. In particular both comparison tests are equivalent
on the original and smaller lists.

## The inverse over all removed sites

The sites form runs, starting at each $t\in T$ and continuing along
the common p,v arrows through the consecutive fixed sites of L.
These partition all sites. Indeed a p cycle avoiding T would also be
a v cycle, impossible by transitivity. The arrows may differ on exit,
and the first-return pair is transitive since contraction of runs
preserves connectivity. Let $\rho$ be the cycles of these runs in
their given orders. Then p,v equal $\rho$ followed by their respective
extended first returns fixing the other sites. The comparison $D'$
is the first return of $D\rho$ on T.

Make a bipartite graph with vertices the runs and the original D
cycles, and one edge per site connecting its two containing vertices.
This is a forest. Indeed an alternating cycle in this graph would
give a nonzero list summing to zero on every D cycle and every run,
hence on every p and v cycle. This violates the first linear test.

At a run vertex use rotation $\rho$ and mark its first edge. At
a D vertex use rotation D. Thus each tree has one cycle of $D\rho$
on its edge set. For example deleting a leaf bypasses its single edge
in that cycle, proving this by induction. Each component meets T, and
$D'$ reads the first edges of the runs in the resulting cyclic order.
Give the abstract ordered trees, one per $D'$ cycle, rooting at the
run of its least named site and starting the root rotation at that
marked site. The choices of tree shapes, vertex sorts, and edge marks
cost exponentially many choices in total. Indeed use ordinary plane
tree words and one bit per edge for the marks. Now the $D'$ order
identifies every marked edge with its run, and the known $\rho$
identifies every remaining site in that run. This recovers D.


## Splitting longer cycles before removing sites

While two sites a,b in one L cycle belong to different $(p,D)$
components, replace $p,q$ by $p(a\,b),q(a\,b)$. This multiplies L
on the right by $(a\,b)$ and splits its cycle. It joins distinct p
cycles and distinct q cycles and merges exactly the same components
in the first bank. Allow the symmetric step on v,w if the sites
belong to different $(v,D)$ components. Then $L$ is multiplied on
the left. The permutation D is unchanged throughout.

These moves preserve both group tests. Indeed use the three walk
groups of the generation and folding proof. In each of $X,Y,\Gamma$
the operation identifies two distinct vertices. On the first bank
cut the chosen walk immediately before its positive occurrences of
a and b. On the other bank cut at the two-step starts indexed by
a and b. In either case write the walk as two paths A and B between
the distinct vertices in opposite directions. In the quotient graph
A and B are the two new walks. All remaining walks are unchanged.
To see the group maps explicitly, instead of identifying the vertices
add an edge e between them and use relations $Ae^{-1},eB$ in place
of $AB$. Eliminating e recovers exactly the original relations, and
contracting e gives the new groups. The construction commutes with
the projections of X and Y to Γ, so both induced isomorphisms are
preserved. The linear component equalities persist by the cycle
changes. Hence the description of the comparison group as the
free product of the walk group with the free letters for L cycles
applies in the new chart. Both maps in that description remain
isomorphisms. This proves the assertion.

If neither step is available, every $(p,D)$ component is preserved
by L and p, hence by v. Thus there is just one such component, and
similarly for the other bank. Starting with
$a=o(p,D), b=o(v,D)$, precisely $a+b-2$ splits are made.
The changes cost exponentially many choices **in total** on the
known p,v. Indeed write the final pair as $p\mu,v\nu$, so its
difference is $\nu^{-1}L\mu$. Transposition length drops by the
total number of steps. The triangle inequality gives
$$
 |L|=|\nu|+|\nu^{-1}L\mu|+|\mu^{-1}|,
$$
so $\nu$ and $\mu^{-1}$ are noncrossing prefixes of the original
L, costing at most $4^{2n}$ choices.

For a two-cycle of L, either step exposes two singletons, to which
the previous reduction applies. More generally after all splits,
there are at least $2(\ell+a+b-2)-n$ singletons by counting sites.
Every common-run contraction preserves both component counts on
the nonempty residue, by contracting along the common p,v chains
and joining the two D blocks at each step. The reduced instance
therefore has both banks transitive, no singleton L cycles, and
at most $2(n-\ell-a-b+2)$ sites unless it is already empty.


## Removing all fixed sites of D

Suppose both banks are transitive separately, so Γ has two vertices.
Unless D is a single cycle, any D-fixed site d gives a nonbridge
edge e of Γ. Its unique lifts in X and Y are nonbridges as well by
the graph cycle-space isomorphisms. In particular neither endpoint is
a singleton vertex. Delete d and take first returns on p,v,q,w.
These are related by the restricted D since d was fixed. On the three
graphs this just removes e and its unique lifts. Both bank actions
are still transitive since d occurs in a nonsingleton p and v cycle.
Each linear equality persists (the D length is unchanged).

At the level of the common walks, erase the two traversals of e
and splice the adjacent parts. This follows either from the first
returns on the two vertex orders or by listing turns. If the two
occurrences lie on different walks, their words are $eA,e^{-1}B$
up to cyclic start. Eliminate e to obtain the spliced word $AB$.
If they lie on the same walk, write it $eAe^{-1}B$. The new walks
are A and B separately. In all three old groups quotient by the
normal closure of A. The projections intertwine these quotients,
since the paths marked A project to the same path up to change of
base. The old isomorphisms therefore remain isomorphisms. This
quotient has also killed B. It is the free product of the new
walk group with one free generator e. More precisely use a tree
avoiding e in each graph. The extra free generator traverses e
between tree paths to its ends. Under projection it maps to the
analogous generator with fixed words on the two sides represented
in the smaller graph. Absorb these
factors by changing the extra free generator **in the target**,
fixing the smaller target group pointwise. Now the map is the free
product of the smaller map with the identity. Its being an
isomorphism implies the same for the smaller map, by taking
quotients by the normal closure of the extra generator. This gives the smaller
isomorphisms in both cases.

In the second case A and B are nonempty since immediate reversal
would require a singleton endpoint. Thus the parameter $h$ drops by
one in the same-walk case and stays unchanged in the different-walk
case. Both cases lower n. Deleting the fixed
sites of D does not create new such sites and recording the deleted
set suffices for inversion at fixed p,v. Now remove singleton L
cycles again. This contraction does not create a D singleton since
merged lengths are $a+b-1$ with $a,b\ge2$. Consequently one can
reduce at exponential cost to two transitive banks and no singleton
cycles of either D or L, apart from trivial terminal cases. In that
case $c(D)=\ell+2h$ and
$$
             n-2\ell=(n-2c(D))+4h.
$$
If $L$ is a perfect matching then $h$ must vanish and $D$ must be
a perfect matching. For the stated reduction perform all splits
first, then remove fixed sites of $D$, then contract common runs.
The single-cycle terminal case with a fixed point of $D$ has
only one site.

[Checks](verify_common_runs.py) test first returns, the split length,
the forest identity and the comparison equations.
