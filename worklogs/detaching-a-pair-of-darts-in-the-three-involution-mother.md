# Joining the two long Schreier orbits by detaching one pair of darts

Use right cosets of the fixed mother
\[
 M=\langle e,r,t\mid e^2=t^2=1,\ trt=r^{-1}\rangle
   =\langle e,t,rt\rangle\cong C_2*C_2*C_2.
\]
For the point stabilizer \(H\), write \(Q\) for its quotient by the normal closure of all based first returns of \(r,er,te\). When \(e,r\) are transitive, \(e\) is fixed-point-free, \(c(e)+c(r)+c(re)=d+2\), and \(t\) exchanges distinct \(r\)-orbits in pairs, the signed words around the cycles of \(te\) present \(Q\) on those pairs. [Mother and first-return calculation](adding-corner-returns-in-the-modular-schreier-action.md)

For every \(\pi\in S_k\), detaching two darts in the two-phase sextuple action gives degree \(168k\) and \(Q=F_{3k}\). Imposing the labels of **all** circuits on the auxiliary Schreier graph at this stage gives the trivial group. An explicit simultaneous extension on \(182k\) darts has **actual** group \(F_k\), with one specified free generator per owner. Its longest \(re\)-orbit has length at most 30. Both tables retain the registration up to an exponential marking factor.

## Detachment and the new generator

Use the [capped registration with two positive phases per owner](ports-in-the-colour-kernel-of-a-phased-sextuple.md). Let \(j=rt, b=re\). The vertices of the auxiliary graph \(J\) are the cycles of \(b\), its edge reversal is \(j\), and its label \(L(d)\) is the signed name of the paired \(r\)-orbits. Number left darts by \(3s+c\), where \(s\) is the site and \(c\) its colour. Take \(a=2\), the colour-2 dart of the exterior site \(D_0\). For each \(z\in\{a,at\}\), set its old predecessor's new successor to its old successor, and set \(zr'=z\). Keep \(e,t\). These changes correspond under reversal by \(t\), so \(tr't=(r')^{-1}\). Label the new pair of singleton rotations by \(Z,Z^{-1}\).

Detaching \(z\) interchanges the old \(b\)-successors of \(z\) and \(zr^{-1}\). At \(a\) these are on the long type-2 and type-1 orbits of lengths \(12k,18k\). The type-1 orbit follows the exterior order and the type-2 orbit follows the long \(x^{-1}\)-tour. At \(at\) the two orbits are private to owner 0, of lengths 6 and 4. The paired right site is \(M_{\bar B_{\pi(0)}}\), with colour 2, incident to the interior three-site cusp and the two-site \(M\)-orbit of \(x\). Both transpositions therefore join distinct cycles and the joins involve disjoint old cycles. Connectivity of \(e,r'\) persists. In the graph of \(r\)-cycles and \(e\)-pairs an edge with different incident face orbits lies on a cycle, since a bridge has both sides in the same orbit. Redirecting its endpoint to a new leaf preserves connectivity. This applies successively to the two detaches. The increase of two in \(c(r)\) cancels the decrease of two in \(c(b)\).

In the alternating \(e,t\) circuits choose the traversal on left darts. The row through \(a\) contains \(Z\) exactly once, and the right traversal gives its inverse up to cyclic permutation. Eliminating \(Z\) deletes this row. Number the local roles from 0 to 23 in four rows (exterior, L, R, M), each in order \(D,\bar D,B,\bar B,C,\bar C\), with cap roles 24 to 27. An owner's pivot is at \(i\) and its packed visit at \(\pi(i)\). In a left \(te\)-orbit the only transitions between physical visits **through a native edge** use the two exceptional \(x\)-edges at their boundaries. Substitution in the three colour matchings gives the following two segments as (role, colour).

    (0,2) (20,2) (17,2) (7,0) (17,0) (1,1)
    (23,2) (14,2) (1,2) (22,0) (1,0) (17,1)

    (2,2) (22,2) (13,2)

The first list starts at pivot \(i\) and switches after its last dart to the second list of the owner packed at physical position \(i\). That list switches to the first list at pivot \(i+1\) modulo \(k\). This gives one row of length \(15k\). Every other positive row belongs to a copy of the same one-owner list, on disjoint alphabets. Eliminating unit rows and two-letter rows on distinct names leaves no relator. The images of the 28 local roles are

    A B 1 A⁻¹ A⁻¹ 1     A A 1 A⁻¹ A⁻¹ 1
    A A A⁻¹ 1 1 C       A A 1 A⁻¹ A⁻¹ 1       1 1 1 1.

The finite calculation in the verifier uses substitutions in the full noncommutative presentation. It leaves three free names per owner, proving \(Q=F_{3k}\).

## What all individually available return words generate

The [one-owner calculation](bounded-schreier-words-for-every-capped-sextuple-matching.md) describes the original \(J\) as one 84-edge copy per owner, sharing only the two long orbit vertices. In an ordinary copy, imposing all its closed-walk words gives \(C_3\), and the label of a path between those vertices generates \(C_3\). Detachment identifies those vertices. Such a path is now closed, so the ordinary copy has trivial quotient. In the exceptional copy only the two orbit identifications and the \(j\)-incidences at the detached rotations change. All changed \(j\)-pairs belong to owner 0. Thus this copy with its labels agrees with the one-owner detached table.

A finite certificate for the exceptional copy uses a spanning forest. Read each edge preceded by its tail's root path and followed by the inverse of its head's root path. Unit and two-letter substitutions leave at most one generator. Its remaining exponent sums have gcd one (the verifier's ordering gives both 2 and 3 in absolute value). Hence the exceptional group is trivial as well. The copies meet only at the joined orbit and their alphabets are disjoint. This proves the trivial quotient for every registration. Each copy needs at most 84 fundamental simple circuits of length at most 84. This establishes their joint normal closure. To realize several circuits in the same action, their turns must also have compatible cyclic orders.

## Two actual relators per owner

Use the roles at pivot \(i\) and packed position \(\pi(i)\). Each signed entry traverses the edge at the given left role and colour, backwards for a negative sign.

| Walk | Signed (role, colour) list | Word after the local eliminations |
|---|---|---|
| \(P_i\) | −(14,1), +(8,1), +(17,1) | \(A_i C_i\) |
| \(Q_i\) | −(17,0), +(22,0), +(1,0), +(17,1) | \(C_i^{-1} A_i^{-1} B_i C_i\) |

Both walks start and end at the joined orbit. They share their last edge. Use consecutive slots there, with \(Q_i\) first at its positive end and \(P_i\) first at its negative end. At the private six-dart orbit leading onto that edge, the two incoming positions and their common outgoing position occur cyclically in the order \(P_i,Q_i,\text{out}\). This order follows from the six successors in the one-owner table. The prescribed slots therefore nest. All other private turns of these walks use distinct vertices. The private orbit joined in the exceptional copy lengthens one such singly used turn.

For the joined orbit, start its numbering at left dart 1. The common negative corner is at \(12i+5\). The start of \(Q_i\) is at \(30k-18i-3\), and the start of \(P_i\) at \(30k-18i-1\). These positions follow by concatenating the old two orbit lists at the two swapped successors. The first part visits the length-12 physical blocks in increasing order by the \(x^{-1}\)-tour, the second the length-18 blocks in decreasing order by the exterior tour. The offsets within a block agree with \(k=1\) because the physical pivot corners on both sides are fixed by role and colour. Hence the chords of successive owners nest. At each common end the prescribed slot order nests the two chords of the same owner. This proves simultaneous admissibility for arbitrary \(\pi\).

Insert two darts per traversed edge. This costs \(2(3+4)k=14k\) darts. The new \(te\)-cycles read exactly these two words per owner and their inverse traversals. Thus \(C_i=A_i^{-1}\) and \(B_i=A_i\), leaving the free basis \((A_0,\ldots,A_{k-1})\). The cut-up long orbit gives one orbit of length 7, one of length 23, \(k\) of length 4, and \(k-1\) of length 30. These counts follow from the spacings above with one new dart at each chord end. The private orbits have length at most 14 by the ordinary and exceptional role tables.

Mark the original darts and skip inserted positions in the new rotations. Marking the two detached darts and their old predecessors then undoes both detaches. The original [registration inverse](factorial-registrations-at-three-interior-corners.md) reads \(\pi\) after choosing the fixed local roles and a root. The marks, choices of local colours and root together cost at most \(\exp(O(k))\) readings. Consequently the factorial count survives passing to simultaneous conjugacy at this stage. The computed \(F_k\) is the group that a further extension must address.

[Permutation and presentation verifier](verify_detached_sextuple_returns.py)
