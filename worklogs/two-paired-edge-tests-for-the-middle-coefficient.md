# Paired edges in the middle-coefficient cube

Use the [three-coefficient reduction in the flag mother](cube-middle-coefficient.md)
with fixed $P,Q,R$ on $n$ names, rightmost-first products, and
$$
    E^2 Q E=R^{-1} E P,\qquad
    J_E=\langle x_i\mid x_i x_{F i} x_{E F i}=x_{P i}\rangle,
       \qquad F=QE .
$$
We want many $E$ with $J_E=C_2$. Below are a way to generate the
candidates by a single conjugate, a binary test of reduced size
and a sufficient test using just signed identifications. None
requires a search through group words.

## Recovering the unknown from a conjugate

Put $T=(QR)^{-1}$ and vary
$$
   \pi=F P F^{-1},\qquad V=T\pi,\qquad B=Q^{-1}\pi Q .
$$
The numerical equation is precisely $E^2=V$ together with
$E P E^{-1}=B$. The exponent matrix has row and column sums two.
For a pass its determinant has absolute value two, hence its
binary nullity is one and $n$ is odd by the
[adjugate argument](three-letter-square-root.md#checks-and-an-oddness-restriction).

Make two bipartite graphs. Each has the cycles of $P$ and the
cycles of $E$ as its two vertex sets. For each $i$ join its
$P$ cycle to the $E$ cycle of

* $i$ in the first graph,
* $F i$ in the second graph.

Both are connected. Functions constant on components of the
first graph give right kernel vectors over the binary field.
For the second, adding all rows belonging to a component gives
zero since the visits from each of its two types of cycles
occur in pairs. Use the left nullity.

In particular $\langle P,E\rangle$ is transitive. The subgroup
$\langle P,B,V\rangle$ is normal of index at most two in it,
so odd $n$ forces this subgroup to be transitive as well. The
conjugation by $E$ sends
$$
                    (P,B,V)\mapsto (B,V P V^{-1},V).
$$
One image determines $E$ by propagation along these three
Schreier generators. Thus for each proposed $\pi$ there are at
most $n$ candidates. Check the square and conjugation after
propagation. Each accepted $E$ gives exactly one $\pi$.

## The relevant factorial

Write $p=cP,\ e=cE,\ q=o(V,\pi)$, and let $r$ count the even
cycles of $E$. The two graphs above have the same cycle rank
$s=n+1-p-e$. The second graph gives $o(E,\pi)=1$. Splitting
the $E$ cycles under squaring therefore gives $q\le r+1$.
Put
$$
        g=n+q-cV-p=s-(r+1-q).
$$
This nonnegative number is the cycle rank of the bipartite
incidence graph of $V,\pi$ with $q$ components. For fixed
coefficients and $g$, the number of passes is at most
$$
                             C^n g! .                            \tag{1}
$$
To see this use the
[cycle-list code](two-orbit-counts-for-the-unrestricted-twisted-cube.md#counting-a-pair-of-permutations-and-their-roots)
for $(\pi,V)$ up to relabelling. The exponent of $n$ beyond the
exponential factor is $n+2q-cV-p-cT=g-(cT-q)$.
To use the prescribed names, each component needs a set of
cycles of $T=V\pi^{-1}$. Order components by the least named
cycle of $T$ they use, in any fixed ordering of these cycles.
Mark in the abstract component the cycle going to that least
cycle. This costs at most exponentially many markings. The least
remaining named cycle is forced at the start of each component.
Assign all other cycles using at most $n^{cT-q}$ choices.
Align origins in at most $2^n$ ways by multiplying cycle lengths.
This gives the full labelled $\pi$, and one more image suffices
as above. Now use $n^g\le\exp(n)g!$.

In particular a superexponential construction via this test must
have $g\log(2n)/n$ unbounded. Mere freedom to pair cycles when
taking the square root of $V$ cannot contribute a factorial.

## The exact words and the smaller binary test

Give each index the same increment on two directed edges,
$$
  d_i=x_i^{-1}x_{Pi}=x_{Fi}x_{EFi}.
$$
Choose a spanning tree in the **second** bipartite graph.
The exact group admits a presentation on the $s$ increments
outside the tree and one letter per cycle of $E$. Here is an
explicit elimination, valid when the original test is still
undecided and the two graphs are connected.

Root the tree at an $E$ cycle. At a nonroot $P$ cycle the
product of its increments in cycle order is one. Use this
equation to solve for the increment of the parent edge. At a
nonroot $E$ cycle keep the letter at the target of the parent
edge $Fi\to EFi$. Starting there use
$x_{Ej}=x_j^{-1}d_{F^{-1}j}$ around the other edges. Now both
endpoints of the parent edge are known and give its increment.
These substitutions are made from the leaves upwards. At the
root keep one letter, propagate around the cycle and impose
the one closing equation. On each $P$ cycle impose the original
$x_{Pi}=x_i d_i$ except at its edge to the parent, where this
follows by the product already imposed. This leaves exactly
$1+n-p=e+s$ equations. The kept letters at $E$ cycles matter
in noncommuting groups.

Over the binary field **only an $s$ by $s$ test is needed**.
The increments form a binary cycle in the second graph, so
choose its $s$ fundamental cycles as a basis. On the $n$ sites
use all the directed edges
$$
                     (i,Pi),\qquad (Fi,EFi)
$$
with the same edge value $d_i$. These $2n$ edges form a connected
graph by the first bipartite graph. They already sum to zero
around every $P$ and $E$ cycle. Omit one edge per such cycle,
retaining the two edge types separately. This leaves a connected
graph of $2n-p-e$ edges with cycle rank $s$. Take the sums on
its fundamental cycles as a linear map on the $s$ input bits.
For any input, zero output is equivalent to integration to site
labels $x$ by summation along paths. Each omitted edge is then
correct as well. The integration has just one free constant.
Hence the original binary nullity is **one plus** the nullity
of this smaller map.

## A sufficient test using identifications

Start with one unknown letter at each site. When the current
identifications imply either $x_i=x_{Pi}$ or
$x_{Fi}=x_{EFi}^{-1}$, impose both. Each step is a consequence
of the original equations. The data to maintain are equivalence
up to inversion, including whether a class has become equal
to its inverse. If this process deals with all indices, the
two edge types give identifications everywhere. The first
graph gives connectedness and odd $n$ gives an odd $E$ cycle.
Thus one involution remains, and the assignment of the same
nonidentity involution at every site is a quotient. This proves
$J_E=C_2$.

In particular if $s=0$ and $E$ has exactly one odd cycle, root
the second tree at that cycle. At each $P$ cycle with just the
parent unresolved, the other identifications give equality
on that last edge. At each even $E$ cycle the other edges give
inversion on the last edge. The process therefore succeeds.
Bound (1) shows why a lower construction needs to allow cycles
in the second graph, even if many individual variables still
admit this elimination.

[Checks of propagation, the reduced binary matrix and the noncommuting words](verify_middle_coefficient_edges.py)
