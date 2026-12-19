# Six longitude letters on the cyclic periodic flag anchor

Write \(S_N\) for the number of unmarked \(N\)-tetrahedron sphere tables. Use left function composition. On \(\Omega_L=\mathbb Z/L\times\mathbb Z/6\), set
\[
 B=(1,-2,-3,-1,2,3),\qquad
 r(x,j)=(x+B_j,j+4),\qquad s(x,j)=(x,j+1).
\]
Take **one arbitrary permutation** \(D\) of the \(6L\) names. With \(W(P)\) denoting the positive word on the letters \(x_i\) around every cycle of \(P\), the three families are
\[
                         W(r^{-1}D),\qquad W(D),\qquad W(s^{-1}D).
\]
Let \(U_L\) count the \(D\) giving the trivial group on those \(6L\) letters. The following bound holds at an exact size:
\[
                  S_N\le 24\, U_{72N+48}.
\]
In particular an exponential upper bound on these positive systems would give the general exponential upper bound. The prescribed transitive coefficient group \(\langle r,s\rangle\) has an abelian normal subgroup of index six, of type
\[
                    C_L\times C_{L/\gcd(L,7)} .
\]
Its order is \(6L^2/\gcd(L,7)\). Relative to the [open periodic anchor](universal-periodic-sphere-anchor.md), there are no endpoint defects in either coefficient.

There is an exact sphere test with one extra generator \(u\). Three \(u\)'s and three \(u^{-1}\)'s are inserted across the last word family at six specified white ports. Denote by \(V_L\) the number of \(D\) passing this test. For \(L\ge7\),
\[
              S_N\le24 V_{72N+48},\qquad
              V_L\le U_L,\qquad
              V_L\le 576L\,2^{48L} S_{24L}.
\]
Thus \(V_L\), with its explicit six insertions, has an exponential bound if and only if the unmarked spheres do. No bound on \(U_L\) or \(V_L\) of this order is proved here.

## The exact cyclic coefficients

Index the successive ordered quadruples by \(i\bmod L\). Their vertices are \(i,i+1,i+2,i+3\), with the consecutive triples paired by the shift along the path of quadruples, including the final closing pair. The two side faces, oriented coherently as boundary faces, are
\[
                 F_+(i)=(i,i+1,i+3),\qquad F_-(i)=(i,i+3,i+2).
\]
The internal chart has one circuit of quadruples. Every raw edge belongs to a side face, and the raw vertices and edges agree with the cyclic lists for \(L\ge7\). The side chart is a torus. Equivalently it is obtained by joining the two distinct triangular ends of one strip of at least seven quadruples. Give the side chart its six flags per triangle. In the oriented face \((v_0,v_1,v_2)\), black flag \(h\) is \((v_h,v_{h+1},v_{h+2})\) and white flag \(h\) is \((v_h,v_{h-1},v_{h-2})\), with subscripts modulo three. The rank-one crossing is the identity between these label systems. Rank zero sends \(h\) to \(h+1\) at the same face.

For rank two follow the directed edge given by the first two vertices to its other incident face. Starting at \((+,0)\), the six successive face roles are
\[
                (+,0),\ (-,2),\ (+,2),\ (-,1),\ (+,1),\ (-,0)
\]
with successive changes \((-2,-1,0,2,1,0)\) in the raw index. These statements follow by matching the shared pair of raw vertices in the displayed faces. Write \(h_j=(0,-2,-3,-3,-1,0)_j\). Name role \(j\) at raw index \(i\) by \((x,j)\) with \(i=x+h_j\bmod L\). The rank-two map is then \(s\), and rank zero goes from role \(j\) to \(j+4\) at fixed raw index, giving \(r\).

The six shifts of \(B\) generate the translations of \(\langle r,s\rangle\), by composing \(r\) with a power of \(s\). Since \(B_{j+2}=B_{j+1}-B_j\), a translation vector is determined by its first two entries. The shift satisfies the same quadratic equation on these vectors, so \(B\) and its first shift suffice. Their first two columns are \((1,-2)\), \((-2,-3)\). The determinant is \(-7\), and a matrix entry is one. Reduction of its Smith form modulo \(L\) gives the asserted translation group. The rotation \(s\) splits the quotient of order six. A translated shift of \(B\) moves any chosen role by one, proving transitivity. In mother-group language this is a specified coset action of that semidirect product, with an additional free matching \(D\).

## One internal generator in the filled stabilizer

Take the barycentric flag subdivision of all \(L\) cyclic quadruples and pair their boundary flags by \(D\), respecting ranks. There are exactly \(24L\) tetrahedra. The internal chamber groupoid, after filling the internal dual polygons, has fundamental group generated freely by one longitude \(u\). One way to see this directly is to use a chamber base in each raw tetrahedron. All internal paths in one such subdivided tetrahedron collapse, since it is a ball and deleting vertex neighbourhoods adds no fundamental group. Crossings of each internal triangular interface agree in the groupoid: the six flag faces of that interface are connected by the rank-zero and rank-one turns. Thus the remaining internal graph is the one circuit of raw tetrahedra. No internal polygon winds around this circuit. A polygon visiting several raw tetrahedra follows a single raw edge, and every such edge reaches the boundary. Equivalently the partial dual retract with vertex neighbourhoods trimmed has the fundamental group of the cyclic stack.

Choose internal paths by cutting the circuit between raw indices \(L-1\) and zero. Take one further generator \(x_b\) for the moving edge from black \(b\) to \(Db\). After a moving edge, the next black flag in the rank-\(k\) word is \(c_k^{-1}Db\), where \(c_0=r,c_1=1,c_2=s\). For \(k=0,1\) the internal return path stays in the same raw face. For \(k=2\) it goes from the raw tetrahedron of white \(w=Db\) to that of black \(s^{-1}w\) around their common raw edge. Its signed number of raw steps is the unique \(\delta\in[-2,2]\) congruent to their raw-index difference. For instance the two faces at a raw edge of length one are two tetrahedra apart, and the internal path crosses both intervening interfaces. For the raw indices \(i_w,i_{s^{-1}w}\) chosen in \(\{0,\ldots,L-1\}\) insert immediately after \(x_b\) the letter
\[
                         u^{(\delta-i_{s^{-1}w}+i_w)/L}.
\]
A zero exponent contributes nothing. Summing the wraps over all sites gives three exponents \(+1\) and three exponents \(-1\), by the six displacements above. Each white site is encountered exactly once in the third family.

This reads all based first returns containing a moving edge. The other first returns have already been imposed internally. These are the full filled stabilizer relations of the four flag exchanges, so the usual [normal-generation criterion in the point stabilizer](universal-periodic-sphere-anchor.md#a-sphere-test-inside-the-chamber-stabilizer) applies. In particular the six signs refer to the **internal** direction from white to black. Killing \(u\) gives exactly the three positive families.

From an unmarked output of \(24L\) tetrahedra, mark the face pairs installed by \(D\) with at most \(2^{48L}\) choices. Cutting them restores the connected fixed chart. An isomorphism from the numbered chart to this cut table is determined by the image of one tetrahedron and a permutation of its four positions, at most \(576L\) choices. These marks recover \(D\), proving the upper estimate for \(V_L\) from \(S_{24L}\).

## Cancelling the positional permutation at a fixed cost

Begin with the \(t=24N\) rank-labelled chambers and the [Hamiltonian cycle of the barycentric input](../dual-hamiltonian-subdivision.md). Cut the cycle at one seam crossing of rank called zero, temporarily renaming the four ranks if necessary. Write \(c_0,\ldots,c_{t-1}\) here for the successive incoming ranks, with \(c_t=c_0=0\). At step \(i\) the entering triangle occupies three ordered slots and is missing \(c_i\). The slot containing \(c_{i+1}\) receives \(c_i\); the other slots retain their ranks. The resulting positional permutation on the other three ranks is even: on the four positions including the missing-rank position each step is a transposition, there are \(t\) steps, and the missing rank returns to zero. Thus the permutation is the identity or a three-cycle.

Use the same rank-coloured auxiliary sphere for all inputs. The 16 tetrahedra are the facets of the four-dimensional cross-polytope, whose sign bits give the dual four-cube with one bit flip of each rank. Either of the two following cyclic edge lists gives a Hamiltonian circuit, starting with the seam rank zero:
\[
\begin{split}
 &(0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,3),\\
 &(0,1,0,2,0,1,0,3,0,2,1,2,0,2,1,3).
\end{split}
\]
Starting from three slots with ranks \((1,2,3)\), the lists return \((1,2,3)\) and \((2,3,1)\) respectively by the preceding update rule. Interchanging rank names one and two in the second gives the inverse. Pick the auxiliary list cancelling the positional permutation.

Remove the seam crossing of each of the two inputs. Rejoin the last to the first tetrahedra crosswise using rank identity. The resulting cycle has exactly \(t+16\) steps and identity positional permutation. Here is the group check on this switch. In each original table keep the connected graph with the seam deleted and impose every return avoiding that seam. The three incident return disks give three open paths from one seam endpoint to the other. Each of these disks visits the seam once since the other crossing colour is fixed within the circuit. For each pair of the three paths, the corresponding three-colour residue through the seam is planar. Its two incident face disks are distinct, one for each return type. In the plane rotation graph, deleting the seam edge merges these two faces and leaves their concatenated boundary as a consequence of all the other faces. Indeed the edge lies on a cycle and its deletion leaves a connected plane graph; on a connected plane graph the boundary of any distinguished face is in the normal closure of all the other face boundaries. Thus all three open paths agree in the groupoid. Restoring one seam crossing eliminates one generator using their common path. The cut chart therefore already has trivial loop group because the original sphere does. In the exchanged union the two joining arrows give just one graph cycle between the two cut charts. Each of the three new returns goes around it once, as the other ranks are matched without a permutation. Hence the filled group is trivial. This verifies the repair using the original return relations.

## Reading the input on the cyclic chart

Use \(t+16\) successive three-step blocks of turn types \(1,2,3\), now cyclically. In each block retain the one turn dictated by its chamber and [fold the other two turns](universal-periodic-sphere-anchor.md#folding-away-a-step) using the prescribed reflection on each side face. The three slot positions come back in their original order because the auxiliary circuit cancelled their permutation. The side flags therefore form exactly the cyclic chart above with \(L=3(t+16)\). Pair the active sides by the two nonpath face gluings of the rank-labelled chamber per block. There are no exterior cap triangles. The local fold identity, applied on the cyclic sequence of embedded rank-labelled interfaces just as on the open sequence, retains the full native group. This gives a matching counted by \(V_L\).

On the numbered chart a folded side sends each flag into the same raw face, and an active side sends it into another raw face occurrence. Thus \(D\) recovers every active turn. Its action on the flags of each active side gives the whole affine pairing. The cyclic path gluings are already specified by the three positions. Starting with one assignment of original ranks propagates the ranks throughout the reconstructed table. Take the first \(t\) chambers, discard the last 16, and join the two exposed seam triangles by matching ranks. This restores the rank-labelled input. Grouping its first three flag exchanges and reading the fourth recovers the original uncoloured tetrahedral table. There were at most 24 initial rank assignments, as allowed in both inequalities.

The [verifier](verify_cyclic_periodic_anchor.py) computes all three coefficients independently from directed raw face flags, checks the translation lattice at lengths both divisible and indivisible by seven, and checks both cube-circuit transports. It constructs two sewn charts, including one whose uncorrected transport is a three-cycle, decodes their raw tables, and reduces both their positive and their six-insertion presentations to the trivial group by explicit Tietze eliminations.

## Eliminating the first two word systems on all universal representatives

Both inequalities from \(S_N\) to \(U_{72N+48}\) and \(V_{72N+48}\) still hold when the counts are restricted to
\[
                               D^2=1,\qquad DrD=r^{-1}.
\]
Indeed the flag matching of a raw affine triangle map commutes with the fixed exchange of the last two flag positions. In the coordinates identifying the two shores by that exchange, the resulting \(D\) is involutive. An orientation-reversing affine map reverses the order of the three starting vertices of the oriented face, giving the second equality. This applies to the reflected folds as well.

Both \(D\) and \(r^{-1}D\) are then involutions. Their positive words kill fixed letters and identify paired letters as inverses. Their product is \(r\) or its inverse, so every \(r\)-triple has a common letter. If \(D\) preserves that triple, its reflection fixes a site and the letter is trivial. Every other pair of \(r\)-triples exchanged by \(D\) supplies one free letter, with opposite exponents on the two triples. There are no more relations from these two families, since these assigned letters satisfy every involutive return. The remaining presentation uses only the cycles of the single permutation \(s^{-1}D\) with those substitutions, and \(u\) at its six indicated ports for the exact test. Thus the unrestricted upper question can be studied with one reversing involution on named triples over the fixed abelian-by-six coset action.

## Every large block quotient uses congruences on the longitudinal coordinate

The coefficient group \(E=\langle r,s\rangle\) is already transitive. Any block system for the completed permutation group \(\langle r,s,D\rangle\) is therefore one of the block systems for this same \(E\). If the quotient has more than fourteen blocks, **exactly the following two forms are possible**, with \(m\mid L\).

* Each block is a single phase \(j\) and a specified residue \(x\bmod m\). The quotient action is the same six-phase chart at length \(m\).
* A block on phases \(j,j+3\) has residue \(x\bmod m\) on the first and \(c-x\bmod m\) on the other. The same \(c\bmod m\) works for every pair of opposite phases.

To prove this, let \(T\) be the translation subgroup and \(H\) the stabilizer of \((0,0)\) in \(E\). Then \(H=\{v\in T:v_0=0\}\) and \(T/H=\mathbb Z/L\). A block containing this point has stabilizer \(H\le K\le E\). Thus \(H'=K\cap T=\{v\in T:v_0=0\bmod m\}\) for a unique \(m\mid L\). If the image of \(K\) on phases has order \(e\mid6\), then there are \(6m/e\) blocks. For \(e=3\) or \(6\), \(H'\) must be invariant under the two-step or one-step shift of the coordinates. The lattice contains \(2B+\operatorname{shift}(B)=(0,-7,-7,0,7,7)\), using \(\operatorname{shift}(B)_j=B_{j+1}\). Invariance forces \(m\mid7\). This gives at most fourteen blocks. For \(e=1\) the first displayed form follows. For \(e=2\) let \(c\) label the residue on phase three in the block through \((0,0)\). Every \(v\in T\) has \(v_{j+3}=-v_j\). Applying all translations and all powers of \(s\) gives exactly the second form. Conversely both displayed partitions are invariant under \(E\).

There are \(O(L\log(2L))\) coefficient block systems in total. For \(e=1,2\) use respectively one or \(m\) choices per divisor and \(\sum_{m\mid L}m\le L(1+\log L)\). For \(e=3,6\) there are at most two choices of \(m\) and at most \(m\) possible cosets above a prescribed generating phase rotation in \(K/H'\). This also prices every complete chain of nested block systems at \(\exp(O(\log^2(2L)))\), since the number of blocks at least doubles at each strict refinement.

For example, even ignoring the return tests, **at most \(\exp(O(L))\) named \(D\)'s have only affine primitive sections** along some maximal block chain of their completed group. This includes every solvable completed group. Fix the chain using the preceding cost. If there are \(a\) parent blocks with \(b\) children apiece at one step, the coefficient stabilizer of one parent is transitive on its children. It is generated by at most three elements: its translation part has at most two generators and its phase image is cyclic. In affine coordinates the action on the \(b=p^h\) children belongs to \(\mathrm{AGL}(h,p)\), of order at most \(b^{1+\log_2 b}\). Specifying the images of the at most three fixed coefficient generators and a basepoint specifies the entire coordinate assignment by transitivity. Move the coordinates to all other parents by fixed coefficient transports. Given the action of \(D\) on parents, each resulting permutation of their children lies in the same affine group, after composing with the source and inverse target transports. This costs \(O((a+1)\log^2(2b))=O(ab)\) bits. The successive child counts \(ab\) grow by factors of at least two and sum to at most \(12L\). For the solvable assertion, a minimal normal subgroup of a finite primitive solvable section is elementary abelian. Its orbits give an invariant partition, so it is transitive. A transitive abelian group acts regularly when the action is faithful. Its normalizer gives the claimed affine coordinates.

This local counting argument is the [primitive-section counting method](partial-holomorph-towers-in-the-universal-cubic-slice.md) with the fixed coefficient group supplying named coordinate transports. The congruence classification explicitly locates large imprimitive quotients in this anchor. Neither the affine count nor the classification prices arbitrary nonaffine primitive actions of \(D\).
