# Intrinsic 2+2 cores and the associative chamber grammar

This concerns a restricted but genuine family of proper two-dipole moves. It gives an intrinsic core and a sharp four-port patch count. It does not provide a recoding of all sphere tables at their old size.

## The move and its intrinsic inverse

In a properly four-coloured bipartite table, split one chamber using a partition P of its four colours into two pairs. Replace it by two chambers of its old shore and one opposite-shore centre. Each old-shore chamber carries one pair of old external ports; join it to the new centre by the other pair of colours. There are exactly three unordered partitions P. The move adds one black/white pair.

This is a proper two-dipole insertion on the two old edges in one pair, which met at the old chamber. In the inverse picture a centre v has exactly two distinct neighbours u,w, with two complementary colours to each. Its complementary two-colour residue is the double edge to the other neighbour, so either of its two dipoles is proper. Cancelling removes v and merges u,w, retaining their complementary external ports. Thus the move preserves the represented PL manifold.

The expansion is a vertex connected sum with a two-pair sphere atom. It preserves atomhood in both directions. Forward preservation follows from the [vertex-sum cut lemma](sphere-atomization-and-the-strict-radius-gap.md). Conversely any two-edge cut before expansion lifts by putting the entire three-chamber replacement on the old chamber's side, so expanding a non-atom cannot turn it into an atom.

Call the inverse operation a centre reduction. Every centre reduction decreases the pair count by one. The one-pair table has no centre with two distinct neighbours, so reduction always stops at a nonempty table.

## Confluence of centre reduction

The following critical pairs are complete. All statements retain the four colours and the correspondence to every external port.

* If two centres and their neighbour sets are disjoint, the operations commute. This includes opposite-shore nonadjacent centres; edges may run between the two supports without changing the conclusion.
* Adjacent centres lie in an alternating chain of three double edges. Reducing either centre leaves the same two-chamber chart with the same four external ports, up to its internal vertex names.
* Same-shore centres with one common neighbour lie on a chain of four alternating double edges. Reducing them in either order merges the three intervening same-shore chambers and gives the same chart.
* Same-shore centres with both neighbours common form the entire connected doubled four-cycle. Either reduction gives the one-pair table.

These overlap cases have the same colour-pair partition: a double edge determines its pair and hence its complementary pair. Different-partition centres have disjoint reduction supports. Termination and these local diamonds prove confluence, up to colour-preserving graph isomorphism. There is therefore an intrinsic, nonempty 2+2-irreducible core. If the input is a sphere atom, so is the core. This does not assert confluence for arbitrary proper two-dipoles whose insertion edges did not meet at one chamber.

The words agent independently checked every critical-pair type, proper dipole eligibility, and the shore conventions.

## Associativity improves the history bound

A crude expansion history is a ternary forest, one root for each core chamber, with three choices of partition at an internal node. Its series is `E=1+3z E^3`, giving fixed-core upper rate 81/4 per added pair. This is not sharp: same-partition expansions are associative.

A connected cluster of k expansion nodes with one partition P is literally an alternating double-edge path on 2k+1 remaining chambers, with four external ports. Its ternary bracketings give the same chart. Order its remaining chambers along the path from the end carrying the colour pair containing colour 0. The local middle-child convention can reverse a subpath, but this physical path order fixes the reversal; it adds no choice.

Flatten every maximal same-partition cluster. Its code is an ordered node with label P, arity 2k+1, and weight z^k. Each child is either empty or has a different partition at its root. Let Q count a nonempty patch whose root cluster has one specified partition. By symmetry the complete four-port series is F=1+3Q, and

```
Q = sum_{k>=1} z^k (1+2Q)^(2k+1)
  = z(1+2Q)^3 / (1-z(1+2Q)^2),

Q = z(1+2Q)^2(1+3Q).                       (1)
```

This already supplies an upper code for every descendant of a fixed core: if it has c pairs, the bound is the coefficient of `F(z)^(2c)`, up to a polynomial root factor. If c varies, the 2c attachment-site factor must be retained; the fixed-core rate cannot be applied uniformly while ignoring it.

The critical point of (1) is

```
q0=(sqrt(13)-1)/12,
lambda=(1+2q0)^2(1+3q0)/q0
      =15.645361096838645....               (2)
```

Thus fixed-core descendants have upper exponential rate 15.64537 per added pair, improving the crude 20.25 bound. This is already below the known all-sphere growth benchmark, so a fixed core with these moves cannot encode all sphere tables at the same asymptotic size with subexponential fibres.

## Exactness for four individually marked ports

For a patch descended from a single chamber, keep its four outside ports individually marked by their colours. The flattened grammar is intrinsic, not merely an upper bound.

Compare two reduction sequences from the same patch to its one-chamber core. The confluence proof compares them by commuting disjoint reductions and by the listed overlapping diamonds. Commutations do not alter the expansion forest. Every overlapping diamond has a single partition P and only changes the bracketing of its alternating double-edge chain, so it does not alter the flattened node or the physical order of its children.

For the adjacent-centre diamond, a P expansion appears to move across a pre-existing P double edge. Such a double edge in a four-port patch was itself born in a P expansion: splitting chambers can break old parallel pairs but cannot create a new parallel pair from previously nonparallel edges. There were no parallel edges in the initial four-port chamber. Consequently the move is inside the same maximal P cluster, not a relocation across an unrecorded base edge. This is why the statement fixes four outside ports rather than asserting the same decomposition across arbitrary parallel edges of a closed core.

Induction on the terminating reductions now shows that both sequences give the same flattened code. Conversely a code constructs its alternating paths and substitutes its child patches with the prescribed colour ports. Hence different codes give different four-port patches and (1) counts them exactly.

The first coefficients of F, by added pairs, are

```
1, 3, 21, 195, 2073, 23859.
```

[verify_two_two_chamber_patches.py](verify_two_two_chamber_patches.py) independently constructs all literal chamber expansions, canonically identifies graphs by propagation from the fixed colour-0 outside port, and checks these coefficients through five added pairs. It does not use the grammar for graph identification. These checks agree with the all-size critical-diamond proof.

## What this retains, and what it still loses

The abstract core is intrinsic, but a closed core with parallel edges need not retain which physical edges survived reduction. In the adjacent-centre diamond, either of two physical double edges can survive as the same double edge of the core. Nor does a raw ternary history give an injective code: associativity accounts for a substantial part of its multiplicity.

The simplest failed slit recorder is exact-size: start with the doubled-cycle core C_N, fuse ell melon slits, then make ell expansions of its own colour-pair partition. Every location gives the doubled cycle C_(N+ell). Thus this replacement has the old size and is atomic, but forgets all the binomial slit-position data from the [fusion obstruction](sphere-atomization-and-the-strict-radius-gap.md). Different adjacent partitions do supply the distinguishable four-port grammar above; that is genuine finite-rate information, not unbounded entropy per chamber.

What remains for global amplification is a way to preserve the old atom or core correspondence while placing enough distinguishable patch data at the available size. The normal form and exact patch grammar do not by themselves provide that correspondence for arbitrary input sphere tables.

## Simple cores make the attachment locations intrinsic

There is a useful stronger result when the terminal core C is a simple graph. Take any forward expansion history from C. It partitions the resulting chambers into connected patches, one for each old core chamber, and retains the old core edges as the only edges between patches.

No such edge belongs to a parallel pair. There is at most one core edge between any two patches, whereas all other edges stay inside a patch. Hence a centre reduction cannot use a core edge: all four edges at a reducible centre belong to parallel pairs. Every reduction therefore occurs inside one patch, preserves its external core edges, and preserves the separation into patches. The same assertion remains true inductively.

Consequently every complete reduction retains exactly the same physical core-edge set. If a second forward description used another simple core-edge set, both sets would be preserved by the same complete reduction; confluence gives the same core size, so the sets coincide. Delete these intrinsic surviving edges from the output. Its connected components are exactly the original vertex patches, with their four ports supplied by the core edges. Thus both their locations and their exact four-port grammar are recovered.

For a fixed rooted simple core this makes the independent product `F(z)^(2c)` an exact count of its rooted patch data, not only an upper code. Forgetting the root or allowing core automorphisms adds only the corresponding bounded or polynomial quotient. This statement is deliberately not extended to nonsimple cores, where adjacent-centre reductions can slide a patch across an original double edge.

## An exact-size injection retaining all melonic slit trees on a simple core

Let C be any rooted simple sphere atom on c pairs. Decorate each of its 4c edges by an arbitrary melonic two-terminal sphere table. The one-slot decoration series is

```
M(z)=1+z M(z)^4.
```

The core is not supplied by an unpriced external name. In the original rooted two-cut decomposition it is the unique atom with more than one pair; all other atoms are one-pair melons. Thus the core and its edge-decoration trees are intrinsic source data. The old core root chamber survives edge insertions.

Assign every colour-0 or colour-1 core edge to its black endpoint, and every colour-2 or colour-3 edge to its white endpoint. Each core chamber receives exactly two ordered edge slots. Replace the two melonic trees assigned to a chamber by a four-port patch with exactly the same number of added pairs. Such an injection exists at every size, because

```
[z^l] F(z) >= [z^l] M(z)^2.                (3)
```

For l=0 both sides equal one. For l>=1, Lagrange inversion gives

```
[z^l]F = (3/l)[u^(l-1)](1+2u)^(2l)(1+3u)^l
       >= 3*2^(l-1)/(2l+1) * binom(3l,l),

[z^l]M^2 = binom(4l+2,l)/(2l+1).
```

The ratio `binom(4l+2,l)/binom(3l,l)` is at most `2^l`: each factor `(4l+2-j)/(3l-j)`, for `0<=j<l`, is at most two. This proves (3), with room to spare. Fix lexicographic enumerations of the ordered tree pairs and of the intrinsic four-port grammar at each size. Map the former to the first equally many latter records by rank. This is a finite, computable injection; its running time is irrelevant to the tetrahedron budget.

Substitute those patches at the core chambers. Every substitution is a sequence of proper two-dipole expansions, so the output is a sphere atom. If the source has n pairs, so does the output: both add exactly the sum of the local tree sizes to c. The intrinsic simple core and patch decomposition recover the core locations. Invert each rank code, then reattach the two recovered melonic decorations to their assigned core edges. This recovers the full source table and every slit tree. A chosen core root can be carried by its surviving root edge.

This is a genuine all-size, zero-overhead recorder for melonic edge decorations on simple sphere-atom cores. It repairs the doubled-cycle failure by retaining an intrinsic core and using different adjacent partitions. It is still a restricted injection: arbitrary original atoms need not have simple 2+2 cores, and nonmelonic atom decorations are not supplied by the series M. Therefore it is not a global solution to the atom-amplification criterion.

The words agent independently audited exactness of the associative four-port grammar, intrinsic attachment locations for simple cores, the coefficient inequality, and this exact-size recorder. In particular the binomial-ratio estimate is termwise and supplies at least a factor 3/2 of spare patch count in every positive size.

## The recorder cannot be iterated within the same fixed-core grammar

There is a sharp scope test using only this construction. Fix a rooted simple core C on c pairs. Its atomic patch descendants have series

```
A(x)=x^c F(x)^(2c)
```

and exponential rate lambda from (2). Now place arbitrary melonic decorations on all edges of each such atom. The original atom is the unique nonmelon atom in the two-cut decomposition, so this larger source is still intrinsically recoverable. Its series is

```
A(x M(x)^4).
```

Put y=xM(x)^4. Since M=1+y, the relation is `x=y/(1+y)^4`. The first singularity of A occurs at `y=1/lambda<1/3`, before the melonic critical point. The larger source therefore has exponential rate

```
lambda(1+1/lambda)^4 = 20.04546385860567...,
```

strictly larger than lambda. It cannot be recoded, at the same asymptotic size and with subexponential fibres, into two-plus-two descendants of that same fixed C. Thus the successful exact-size recorder for melons on a bare simple core cannot simply be iterated on its already expanded outputs. A global amplification would require a larger recoverable core class or additional atom-producing operations; this fixed grammar has exhausted its capacity.
