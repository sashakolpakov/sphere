# Factorial fibres after the exposed sentinel handle switches

The exposed rho3 moves do produce spheres, but their endpoint need
not retain the original matching. There is an explicit (s-1)!-element
family with ONE colour-preserving endpoint isomorphism type, even
with all eight local slot types, the root, the two halves and the
switched-slot subsets marked. This is an all-size inverse obstruction
for the particular consecutive-cut construction, not for all possible
choices of spanning tree or additional geometric records.

## Literal table and the lost successor link

Put m=2s. For each index i modulo m use the eight typed slots

    S_i,X_i,Y_i, barS_i,barX_i,barY_i, Z_i,W_i.

Numerically these are i, m+2i, m+2i+1, 3m+i, 4m+2i,
4m+2i+1, 6m+i, 7m+i. Z is the O-bank auxiliary and W is
the auxiliary from performing the joint E cut at EVERY sentinel.
The resulting fully compressed table has identity colour 0 and

    A: (S_i,barS_i), (X_i,barX_i,W_i), (Y_i,Z_i,barY_i);
    B: (S_i,barX_T(i)), (X_i,barY_(T(i)-1)),
       (Y_i,Z_i,barS_i,W_T(i));
    D: (X_i,Z_i,barS_i), (Y_i,barX_i),
       (S_i,barY_(i-1),W_i).

These cycles are checked directly against the native insertions in
[the verifier](verify_sentinel_rho3_factorial_fibre.py).

Cancel the proper colour-0 dipole at barY_0. In these normalized
permutations this deletes barY_0 from every cycle. At an exposed
site k!=0, switching A at barY_k and Z_k replaces

    (Y_k,Z_k,barY_k)  by  (Y_k,Z_k) and (barY_k).

The other rows remain literal. Seven types form an identifiable
connected local i-block. The remaining barY_k is attached through
B and D to block k+1: it need not remember its former origin k once
its A triple is split. Both rows identify that SAME target block;
they are not two independent registrations of its old source.

## A connected consecutive-cut family

Number the first half 0,...,s-1 and the second half s,...,2s-1.
For sigma in S_s satisfying sigma(0)=0, use

    T_sigma(i)=s+sigma(i),
    T_sigma(s+sigma(i))=i.

After the cancellation at barY_0, switch every second-half site
k=s,...,2s-1. Each remains a rho3 pair under the preceding switches.
Connectivity is the connectivity of the graph H consisting of T_sigma
and the surviving successor edges 1->2->...->s. This is a tree:
0 is matched to s, while each other second-half vertex is a leaf
at its first-half mate. Thus all s switches have connected endpoints
and remove the s handles. The final table is S^3 and has 16m-2=32s-2
tetrahedra. The geometric all-size rho3 and connectivity proof is
given in [the rim-deletion theorem](rho-three-switches-are-rim-deletions-in-the-closed-star.md)
and is independent of the inverse calculation below.

## An explicit conjugacy that forgets sigma

For two such permutations sigma,sigma', let f fix every first-half
index and map s+sigma(i) to s+sigma'(i). It also fixes s. On the
seven ordinary local types apply f to their block index. On the
remaining type use a DIFFERENT formula:

    barY_k -> barY_(f(k+1)-1),

with indices modulo m. The deleted barY_0 maps to itself because
f(1)=1. This bijection conjugates every endpoint permutation.

Indeed f T_sigma=T_sigma' f, which checks the B cycles not involving
barY. The barY in the B cycle of X_i is indexed by T(i)-1, so the
special formula maps it exactly to barY_(T_sigma'(f(i))-1). The D
cycle at S_i is mapped to the D cycle at S_f(i). On the uncut A
triples, k=1,...,s-1, both f(k)=k and f(k+1)=k+1, so their barY
corner stays fixed. At every cut site A has only the pair (Y_k,Z_k)
and a barY singleton; these are respected separately. The cancelled
site k=0 is fixed as well. All other A cycles are wholly local.

This is the same relabelling on black and white slots, so it preserves
colour 0 and all four native face colours. It preserves all eight
types and the switched subsets, but it deliberately does not supply
a pairing between a detached barY corner and its old Z corner.
That absent pairing is exactly the source successor information.

The rooted original sentinel circle distinguishes all (s-1)! choices
of sigma. Thus the output has factorial fibres on this family. Even
arbitrary additional marks from a fixed finite palette on O(s) output
flags have only exp(O(s)) possibilities. Such marks alone cannot
restore the whole family; they leave fibres of size at least
(s-1)!/exp(O(s)). A new physical record could change the conclusion,
but must carry the missing nonlocal pairing and have its cost proved.

## Every spanning-tree endpoint factors through a finite-role tree

The same table gives a stronger limitation on the entire construction,
not only the consecutive example. Put I_i=barY_(i-1), viewed as part
of its TARGET block i. This slot is absent only at the block following
the cancelled rim edge. Forget the original cyclic numbering and keep
only the tree H_C, the matching/rim edge roles, the directions of rim
edges, the vertex with missing I, and any fixed root/cancellation roles.

These data reconstruct all three endpoint permutations. Give vertex i
the seven slots S,X,Y,barS,barX,Z,W and, when present, I. Put

    D: (X_i,Z_i,barS_i), (Y_i,barX_i), (S_i,I_i,W_i);
    B: (S_i,barX_T(i)), (X_i,I_T(i)),
       (Y_i,Z_i,barS_i,W_T(i));
    A: (S_i,barS_i), (X_i,barX_i,W_i).

Omit the missing I from its displayed cycles. For each surviving
directed rim edge i->j, add A cycle (Y_i,Z_i,I_j). If i has no
outgoing rim edge, use (Y_i,Z_i). Every I_j not used by an incoming
rim edge is an A singleton. This is exactly the actual endpoint table.
There is no remaining argument of a permutation involving a removed
rim edge's original source-target association.

Rooted plane trees have at most 4^m shapes. Assigning two edge roles
and their possible directions costs at most another 4^m; marking
boundedly many vertices costs a polynomial. Therefore ALL these
spanning-tree endpoints have exp(O(m)) isomorphism types, even with
any further fixed palette on O(m) flags. Choosing a different spanning
tree for each input cannot by itself recover a factorial sphere count.
This statement is confined to the displayed switch construction and
does not bound general sphere triangulations or new physical repairs.

The words agent independently verified this full endpoint factorization:
all D cycles are local, B uses only the matching, and the only nonlocal
A triple belongs to a surviving directed rim edge. No hidden cyclic
ordering remains in another return cycle.

## Verification and canonical-site caveat

The permanent verifier compares the typed cycles with the actual O/E
insertion table, checks the proper dipole predicate, all selected rho3
conditions and every prefix's connectivity, and checks the explicit
conjugacy. With Regina it verifies sphere endpoints. The s=2,3,4,5
cases give fibres 1,2,6,24 and sphere sizes 62,94,126,158, respectively,
each simplifying to one tetrahedron. The initial s<=4 check also
compared the uncoloured isomorphism signatures directly.

The globally first proper dipole in the raw numerical enumeration is
(0,0,0), not barY_0. In the checked examples cancelling that globally
first dipole exposes no rho3 pair. The construction here uses the
specified barY_0 dipole (equivalently the first one in that typed class).
It must not be described as an arbitrary or globally first proper
dipole cancellation.
