# Free reductions in the Schreier words cost a linear number of bits

Use the flag mother $\Gamma=A_4*_{C_3}S_3$. In the [two-matching presentation](free-words-at-any-full-minor-of-the-two-matching-test.md) choose $g$ independent circuits in one bank. The [dart cut](two-planar-cuts-of-the-relative-schreier-matchings.md) gives a plane rotation. In that rotation there are two vertices (poles) for each chosen circuit, with cyclic lists of ports. A registration pairs these vertices and identifies their ports in reverse cyclic order, with a possible shift. A passage from a pole to its partner reads the corresponding generator, with the opposite passage reading its inverse. The fixed edges between passages are known. This is a test on the point stabilizer, with the prescribed first-return words imposed.

Take any such record with $2n$ ports. Each port is used in one registration step and one fixed step, so the rows are alternating circuits. We may discard whole rows. We count registrations of the given record. The assertion also holds if the fixed pairing is given by paths in a larger plane rotation, with disjoint internal paths and with the same prescribed cyclic orders at their endpoints.

**Bound.** Choose any rows and freely reduce each cyclically in the original free group on the pole pairs. Allow $b$ exceptional generators. Suppose the other generators can be ordered so each has a different reduced row in which it occurs once, with all other letters exceptional or earlier in that order. Then the number of possible registrations is at most
$$
                          C^n(2n)^b .
$$
The constant is absolute, even when the maximum pole degree grows with $n$. In particular the bound is exponential for $b=O(n/\log(2n))$. Neither a list of row lengths nor the elimination order has to be specified. The argument allows the reduction to remove all but a small fraction of the original occurrences.

## A restriction on first returns in the free group

Retain the positions surviving in each chosen pivot row. Between consecutive retained positions the deleted subword is freely trivial. This follows directly from the cancellation sequence, since a surviving position never gets crossed by a deletion. If the row has a single survivor, the same assertion holds for the whole complementary interval.

Split each such interval at every return to the identity in the free group on the original generators. The resulting nonempty factors are first returns. The first passage of a factor goes from some pole $P$ to its partner $Q$, and its last passage goes from $Q$ to $P$. Record a pair on $P$ joining the starting port to the ending port. Only these outer pairs are recorded. All factors taken together have disjoint ports.

**Lemma.** At every $P$ the recorded pairs are noncrossing in the given cyclic order.

To check this, use the right Cayley tree of the free group. Put a copy of the fixed rotation at each group element. The edge $w\to wx$ of the tree is implemented by matching the positive pole of $x$ in copy $w$ with its negative pole in copy $wx$, using the given reversing correspondence. The reverse walk uses that same correspondence backwards.

Fix $P$ and start *all* its recorded factors in copy 1. Their first passages use the same tree edge, regardless of the position of a factor in its original row. Up to the final passage back, each lifted walk stays in the component of the far endpoint after deleting that edge, since an earlier traversal back would be an earlier return. On that side no interior passage uses the arrival pole $Q$ in the adjacent copy. The paths between their two visits to that pole are disjoint, since their projections already have disjoint ports and fixed steps.

Take the finite subtree on the far side spanned by the visits. For each of its edges delete the two corresponding vertices in separate copies and splice their incident darts in the given reverse cyclic order. The rotation stays plane. In dart terms one can first join the two stars with a single edge, contract it, and then join the two lists of loose ends by nested pairs, since the lists read in opposite orders. Components can split, and a circuit without a vertex can be ignored. Each unused pole retains its rotation. The arrival pole is unused for splicing. In the resulting plane rotation the paths give disjoint connections between its ports. Two interlaced connections are impossible, as suppressing their interior gives a one-vertex two-loop rotation with one face instead of three. Reversing the order from $Q$ back to $P$ preserves noninterlacing. This proves the lemma.

## Recovering the unknown permutation

At a pole of degree $d>0$, a partial noncrossing pairing has at most $3^d$ possibilities. Starting anywhere in its known order, write an opening bracket, closing bracket or blank. Use these local jumps in place of the deleted factors. A traversal entering the original first port of a factor now leaves by the last port, and the reverse traversal works as well. No internal port of that factor needs to be queried while tracing the reduced row.

Record the exceptional pairs by marking one port on each source pole and giving its destination by address, in source order. A single port correspondence determines the partner and the entire cyclic shift. Mark both ends of the pivot occurrence in each remaining chosen row, without telling which marks correspond. All marks and jumps together cost $O(n)$ bits in addition to the $b$ addresses. Every pole under consideration has at least one port.

Start at any unresolved pivot mark and take the fixed edge away from that pivot. On reaching a pivot mark, stop. Otherwise take the local jump if present, and use the known registration if there is no jump. Defer a trace that would require an unknown registration. Every completed trace ends at the other port of the same pivot occurrence. Indeed the jumps and the known registrations reproduce exactly the complementary arc of that reduced row, which contains no second pivot. The earliest unresolved generator in a witnessing order always admits such a trace. Thus one can use the first completed trace in any deterministic search, install that pair, and repeat. This recovers all the registrations and proves the bound.

A more general consequence of the lemma holds with **no** triangularity assumption. In $O(n)$ bits one can give the surviving ports of arbitrarily many simultaneously freely reduced rows and the fixed pairing on those ports between their surviving passages. Just mark the survivors and trace through the recorded jumps. The unknown registrations still restrict to cyclic reversals on the surviving lists. A pole with no survivors can lose its pairing entirely in this operation.

The bound concerns free reduction in the original basis. In a [pruning certificate](decoding-pruned-word-certificates-at-bounded-port-degree.md) one can also set some previously killed generators to 1 *before* making further free cancellations. Such an interval may leave its starting vertex in the original Cayley tree. The first-return lemma then gives no direct bound on that interval.

## A later deletion can create interlacing

Here is a plane record in which a staged certificate gives crossing pairs. Use poles with these rotations, in the order $x^+,x^-,a^+,a^-,b^+,b^-,c^+,c^-$,
$$
 (0,1,2,3,4,5,6),\quad(13,12,11,10,9,8,7),\quad
 (14),\quad(15),\quad(16,17),\quad(18,19),\quad(20),\quad(21).
$$
The fixed matching is
$$
 (0,14)(3,15)(1,5)(2,20)(4,21)(6,13)
 (7,10)(8,16)(9,17)(11,19)(12,18).
$$
It has one connected component and five face cycles, so $8-11+5=2$. Register $i$ with $i+7$ for $0\le i<7$, and add $(14,15)(16,18)(17,19)(20,21)$. The four rows read
$$
            xx^{-1}a^{-1},\quad xbx^{-1},\quad xbx^{-1}c^{-1},\quad x .
$$
Eliminate $a,b,c,x$ in that order. At the positive pole of $x$ the first row records $(0,3)$. In the third row, after deleting $b$, the new first return records $(2,4)$ at that same pole. These pairs interlace. This example concerns the jump data of a particular order. It also admits an easier order starting at $x$.

[Checks of free reduction, reconstruction and the interlacing example](verify_free_port_excursions.py)
