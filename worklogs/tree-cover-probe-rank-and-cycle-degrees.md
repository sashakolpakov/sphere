# Tree-cover probe cycles from an intersection matrix

Let $T$ be a forest on $d\ge1$ sheets, with proper edge colours: edges
of the same colour have disjoint endpoints.  Colour $c$ acts by the
commuting product $\rho_c$ of its edge transpositions.  Apply the letters
of a word $w$ in chronological order.  Isolated sheets count as fixed
points.  Colours without edges act trivially.

If every used colour occurs twice, define a binary matrix $A$ indexed by
the used edges.  Its diagonal is zero.  For distinct edges $e,f$, put
$A_{ef}=1$ precisely when they share a vertex and their two pairs of
occurrences alternate in the cyclic word.  Then

\[
             c(\rho(w))=d-\operatorname{rank}_{\mathbb F_2} A.       \tag{1}
\]

This holds for every forest, not only for stars or connected trees.
The matrix gives the number of lifted probe components.  It does not,
by itself, give their covering degrees.

## Ribbon proof and arbitrary multiplicities

Put one oriented disk at each sheet.  For each occurrence of an edge
transposition attach an untwisted oriented band between its two disks.
At every disk put the incident band feet in chronological cyclic order.
Equal-coloured occurrences have no common disk, so their expansion order
is immaterial.  Following the boundary follows the successive sheet
transpositions.  In particular its boundary components correspond to the
cycles of $\rho(w)$, including the isolated disks.

Write $r_e$ for the number of occurrences of an edge.  Retain just the
edge-support forest, those edges with $r_e>0$, and let $\kappa$ be its
number of components, including isolated sheets.  Choose the first
occurrence band of every used edge.  These bands form a spanning forest
of the ribbon graph.  For each later occurrence $j$ of $e$, the union of
its band, the first band of $e$, and joining arcs in the two endpoint
disks is a homology cycle $z_{e,j}$.  These are a basis of $H_1$ over
$\mathbb F_2$, of size

\[
             h=\sum_{e:r_e>0}(r_e-1).
\]

Their intersection matrix $M$ has the following explicit entries.

* $M_{zz}=0$.
* Two different basis cycles belonging to the same edge have
  intersection one.  Restricting to their first and two later bands
  gives the orientable three-band theta surface: the cyclic orders at
  its two vertices are the same, its boundary is connected, and the
  two fundamental cycles intersect once.
* Cycles belonging to distinct nonincident edges have intersection zero.
* For distinct incident edges, the entry is one exactly when the two
  selected first/later endpoint pairs alternate on their common disk.
  The cycles have no other common disk or band, since the support is
  a forest.

Thus $M$ is alternating, and its rank is twice the sum of the genera of
the ribbon components.  Equivalently the radical of the intersection
form has dimension $b-\kappa$, where $b$ is the total number of boundary
components.  Consequently the full multiplicity formula is

\[
        \boxed{\ c(\rho(w))=\kappa+\operatorname{nullity} M\ }.     \tag{2}
\]

When every used edge occurs twice, $h$ is the number of support edges,
$M=A$, and $\kappa+h=d$, giving (1).  A cyclic change of the word origin
conjugates its product; reversal inverts it.  These changes preserve the
cycle degrees as well as the cycle count.  For more than two occurrences,
the first/later basis can change, but (2) is basis independent.

This is a forest-band form of the classical circuit-nullity principle;
the proof above supplies the particular matrix and the fixed-point
convention needed here.  [Traldi, *Binary nullity, Euler circuits and
interlace polynomials*](https://arxiv.org/abs/0903.4405)

## Boundary walks recover the individual degrees

Retain two darts for every occurrence band.  Let $\alpha$ exchange its
two endpoint darts, and let $\sigma$ advance to the next chronological
dart on the same sheet disk.  The boundary walks are the orbits of
$\sigma\alpha$.  Mark the gap from the last to the first dart of every
nonisolated disk.  Give an isolated disk its own mark and boundary walk.

Every marked gap is the lift of one fixed cut of the probe's time circle.
The sheet marks encountered on a boundary walk form exactly one orbit
of the monodromy permutation.  Therefore its covering degree is its
number of marks.  This gives both the degree multiset and the actual
sheet partition, using the supplied chronological ribbon data.  It
requires no matrix inversion or choice of a homology basis.

Here is a counterexample to recovering the degrees from $A$.  Take the
star on sheets $0,1,\ldots,5$, with colour $i$ on edge $0(i+1)$ for
$0\le i\le4$.  The two words

```text
0 3 2 1 0 1 4 2 4 3
2 4 1 3 0 3 1 2 0 4
```

both have interlacement edges $\{01,02,03,24\}$.  Their matrix rows,
encoded as binary integers in colour order, are $[14,1,17,1,4]$, and
their common rank is four.  Both products have two cycles, but their
degree multisets are respectively $(3,3)$ and $(1,5)$.

For a simple higher-probe check, two colours restrict a properly coloured
forest to disjoint alternating paths.  On a path with $\ell$ edges,
$\rho_a\rho_b$ is an $(\ell+1)$-cycle.  Its $s$-th power gives
$\gcd(s,\ell+1)$ cycles of degree $(\ell+1)/\gcd(s,\ell+1)$.  These
are exact component tests; no reconstruction claim for a whole coloured
tree from only these pairwise degree multisets is implied.

## Geometric scope and verification

The ribbon surface has linear incidence size in the number of sheet
disks and occurrence bands.  This does not supply a linear triangulation
of a marked embedding in $S^3$.  For a star with distinct colours, the
leaf disks join paired feet on the central disk in an arbitrary chord
diagram.  A cheap marked sphere embedding of all those diagrams is the
original matching-port problem.  The rank identity does not remove it.

The standard-library [verifier](verify_tree_cover_probe_rank.py) computes
the permutation directly, constructs the matrix separately, and then
constructs and traces all ribbon boundary darts independently.  It
checks equality of the actual sheet partitions, not just cycle counts.
Its default suite exhausts doubled words on every labelled tree through
four sheets and all words of length at most six on those same trees;
it also tests properly coloured forests with repeated colours and
arbitrary multiplicities, the degree counterexample, and invalid-input
controls.  The larger doubled-word check through five sheets is optional:

```sh
python3 -B worklogs/verify_tree_cover_probe_rank.py
python3 -B worklogs/verify_tree_cover_probe_rank.py --max-tree-size 5
```

These are exact finite regressions supporting the all-size proof above.
They do not test a native three-dimensional covering mesh.
