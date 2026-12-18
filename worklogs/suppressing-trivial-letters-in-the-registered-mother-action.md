# Suppressing trivial letters in the registered mother action

Consider the degree-\(182k\) coset action of \(M=\langle e,t,rt\rangle=C_2*C_2*C_2\) indexed by \(\pi\in S_k\). Write permutations as right actions, \(b=re\) and \(j=rt\). The signed name of a pair of \(r\)-orbits has an image in the native first-return quotient \(Q=F(A_0,\ldots,A_{k-1})\). Give each dart that signed image. The vertices of the auxiliary graph \(J\) are the \(b\)-orbits, and a dart and its \(j\)-mate define opposite directions of an edge. [Original action and free-basis calculation](detaching-a-pair-of-darts-in-the-three-involution-mother.md)

**Proposition.** In this action, suppress any set of \(t\)-pairs with identity image in \(Q\). Every resulting \(re\)-orbit has length at most 144 and meets at most one physical packed visit. Every auxiliary path whose individual edge labels are identities stays within the vertices incident to a single packed visit. Every nonidentity-labelled edge retains its two original darts. These assertions hold whether or not the suppressed table satisfies the planar cycle count.

### First returns after suppression

Let \(S\) be the union of the deleted pairs. Restrict \(t\) to the surviving darts. Use the first return of \(r\) there as \(r'\). To compute \(de'\), start at \(de\), and traverse \(te\) until the first surviving dart. The alternating \(e,t\)-path through \(S\) reverses under exchange of its ends. Thus \(e'\) is an involution, \(t r't=(r')^{-1}\), and \(te'\) is exactly the first return of \(te\) on the survivors. Entire alternating circuits inside \(S\) disappear. This describes simultaneous suppression and successive suppression of the same pairs.

In particular, when the deleted names follow from unaffected rows in the native presentation, all shortened rows represent the same words modulo those names. If a whole generator pair disappears from the table, retaining it temporarily and setting it to the identity gives the same presentation. For a sequence preserving the original signed images in the native quotient, the proposition applies whenever each suppression uses a name already trivial at that step.

### Where the identity labels lie

At physical position \(i\) call the sites with offsets \(D,\bar D\) in each of the four rows the pivot. The sites with offsets \(B,\bar B,C,\bar C\) and the four appended cap sites make up the packed visit there. Give both physical shores of a site the same position and assign an inserted dart to the visit of its \(r\)-orbit. Owner \(i\) occupies pivot \(i\) and packed position \(\pi(i)\). The pivot has 48 original and six inserted darts. The packed visit has 120 original and eight inserted darts.

The free-basis table in the original calculation gives the following complete set of ordinary identity-labelled left roles. The second column gives the physical right role of their \(t\)-mates at the same packed position. Phases occur only at roles 1 and 17. The matching at the four cap roles interchanges 24 with 27 and 25 with 26.

| Left roles | Corresponding right roles |
|---|---|
| 2, 5, 8, 11 | 23, 20, 16, 15 |
| 15, 16, 20, 23 | 11, 8, 5, 2 |
| 24, 25, 26, 27 | 27, 26, 25, 24 |

For the exceptional detached letter \(Z\), substitute \(B_i=A_i, C_i=A_i^{-1}\) in the displayed native row of length \(15k\) in the original calculation. The twelve entries per pivot multiply to the identity at ordinary pivots and to \(ZA_0^{-1}\) at pivot zero. The three entries per packed visit also multiply to the identity. Hence \(Z=A_0\). Of the fourteen added darts \(z_u=168k+14i+u\) per owner, exactly \(z_2,z_3\) carry the identity. They lie on the two paired rotations for role 8 in the same packed visit. Thus \(S\) is contained in packed visits, and each deleted pair is internal to one such visit.

### First returns at a pivot

Use \(L(h,c),R(h,c)\) for physical left and right roles \(h\) and colour \(c\). Every \(r\)-orbit lies in a visit. The two original \(e\)-ends leaving a pivot are \(L(0,2)\) and \(R(7,2)\). Indeed colours 0 and 1 use the identity and \(p\), internal to the visits. For colour 2 the matching is \(p u^{-1}\). The only transitions between these visits in the exterior \(u\)-order are \(\bar D_i\to B_i\) and \(\bar B_i\to D_{i+1}\). The \(P_i,Q_i\) turn pairings of the fourteen inserted darts are internal to their respective visits. It follows in particular that each packed visit has two external ends, one to each adjacent pivot, with the usual cyclic reading for \(k=1\). [Three matching permutations](verify_factorial_three_corner_registrations.py) · [Insertion slots and turn pairings](verify_detached_sextuple_returns.py)

Start a \(b\)-walk just inside a pivot at one of its external ends and stop immediately before it exits. The successive darts inside the pivot follow directly by taking the next \(r\)-slot and applying its \(e\)-matching. The last column is the external end through which it exits.

| Start | Darts visited, including the start | Exit |
|---|---|---|
| \(L(0,2)\), ordinary | \(L(0,2),R(0,0),L(12,2),R(12,0),L(7,2),R(7,0),z_0,L(0,1)\) | \(L(0,2)\) |
| \(L(0,2)\), pivot zero | \(L(0,2)\) | \(L(0,2)\) |
| \(R(7,2)\), every pivot | \(R(7,2),z_{13}\) | \(R(7,2)\) |

Suppression preserves every pivot rotation and every internal \(e\)-pair at a pivot. A new \(e'\)-pair through deleted darts lies in a single old packed visit together with its two adjoining pivot ends, since the walk defining \(e'\) stops at its first surviving dart. In particular, if the two pivot ends are directly paired through deleted darts, regard that pair as belonging to the old packed interval through which it passes. The displayed first returns still exit through their entry ends. No \(b'\)-orbit can cross a pivot from one interval to another. A \(b'\)-orbit using an interval therefore visits at most 128 of its original darts and at most eight darts at each of its two pivot ends. An orbit internal to a pivot is unchanged and has length at most 30. This proves the asserted length bound.

On a nonidentity-labelled rotation no dart has been removed, so \(r't\) agrees with \(rt\) there. An identity-labelled \(r'\)-rotation lies in a single packed visit, and its \(t\)-mate lies at that same visit by the table above. Its \(j'\)-edge therefore joins two \(b'\)-vertices incident to the same interval. Since such a vertex is incident to only one interval, induction over the edges proves the path assertion. Paths whose nonidentity letters freely cancel can still use more than one interval.
