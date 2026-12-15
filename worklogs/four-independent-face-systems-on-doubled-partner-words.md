# Two independent sets of filling curves for a matched surface

Let \(M\) be any fixed-point-free involution on the cyclic set \(I=\{0,\ldots,2n-1\}\) interchanging evens and odds. Take the two consecutive matchings
\[
     c=(0\ 1)(2\ 3)\cdots,qquad b=(1\ 2)(3\ 4)\cdots(2n-1\ 0).
\]
Choose any permutation \(w\) noncrossing in the forward cyclic order of \(I\), with cycles oriented forward, and any \(z\) noncrossing in the reverse order, with cycles oriented backward. There is an explicit row of the native doubled construction with \(O(n)\) tetrahedra having the full truncated fundamental group
\[
 \left\langle g_i\ (i\in I)\ \middle|\
     g_{M i}=g_i^{-1},\quad
     \prod_{i\in U}^{\text{cycle order}} g_i=1
     \quad(U\text{ a cycle of }v^{-1}M,\ v\in\{b,c,w,z\})\right\rangle.
\]
The choices of \(w,z\) are independent, even when their chords intersect in the original numerical disk. The interior retains the full numbered \(M\) with a fixed palette. If this presentation is trivial, every boundary component of the orientable compact truncation is spherical, by the boundary-genus bound for first homology. Filling those boundaries therefore produces \(S^3\). The size and the reading follow from the [native three-table construction](a-second-cusp-and-prefix-words-in-its-chord-faces.md) and [encoding finite marks](puncturing-the-vertex-and-retaining-every-cubic-partner-in-a-sphere.md#reading-the-unmarked-output).

## Realization of the four systems

Replace index \(i\) by five consecutive packets \((i,u)\), \(0\le u\le4\), and take the actual packet partner to be \(\mu(i,u)=(M i,4-u)\). Begin with the [three-transposition row and its four exposed ports](four-exposed-ports-for-an-involutive-partner-order.md). Abbreviate a packet by \(j\). The exposed ports are \(A_j,B_j\) in forward physical order on the second sweep and \(C_j,D_j\) in reverse physical order on the fourth. The unexposed relations already give \(g_{\mu j}=g_j^{-1}\). Before additional gates the exposed returns and their weights are
\[
   A_j\to D_{\mu j}:g_j,\qquad D_j\to A_{\mu j}:g_j,\qquad
   C_j\to B_{\mu j}:g_j,\qquad B_j\to C_j:1 .
\]
All the new gates below are supported on exposed sites. They postcompose these returns by their inverse and preserve the unexposed relations.

On the five \(A\) sites inside every block use \(a=(0\ 1)(2\ 3)\), and on its \(D\) sites use \(d=(1\ 2)(3\ 4)\). Reflection \(u\mapsto4-u\) interchanges these permutations, so \(\mu d\mu=a\). The return from \(A_j\) takes two steps back to itself, passing through \(D_{d\mu j}\). Its word is \(g_jg_{d\mu j}=g_jg_{a j}^{-1}\). This gives every \(a\)-identification. Inverting the same identities at partner sites gives the \(d\)-identifications. The combined adjacent pairs connect all five positions. The complete contribution from \(A,D\) therefore identifies one common letter \(g_i\) per block, with \(g_{M i}=g_i^{-1}\).

The \(A\) chords leave the middle \(B\) sites at positions 1 and 3 of each block accessible in the same exterior region of the second sweep. The \(D\) chords leave \(C\) sites 0, 2 and 4 accessible on the fourth sweep. Choose the indices used for each further gate as follows.

| Permutation | Port | Even block | Odd block |
|---|---|---:|---:|
| \(b\) | \(B\) | 1 | 3 |
| \(w\) | \(B\) | 3 | 1 |
| \(c\) | \(C\) | 4 | 0 |
| \(z\) | \(C\) | 0 | 4 |

On the second sweep the \(b\)-chords join the facing extremities of consecutive odd-even block pairs, including the cyclic end pair. Consequently the entire \(w\)-set lies in a single complementary region. On the fourth sweep an odd block precedes its even partner, in decreasing physical order. The \(c\)-chord joins position 0 at its trailing end to position 4 at its partner's leading end. Again all the \(z\)-sites are in one complementary region. The \(a,d\) pockets are disjoint from these new paths. The forward and reverse sweep intervals are disjoint and each lies on one side of every original first-to-third-sweep chord, so the entire row is noncrossing.

The four selected packet-index sets are pairwise disjoint and invariant under \(\mu\). Indeed \(M\) reverses parity and \(u\mapsto4-u\) exchanges the two positions in each line of the table. On one such set a gate acts only at its \(B\) ports or only at its \(C\) ports. Start at \(C_j\); the return to the next \(C\) after two steps reads \(g_j\) and moves to \(v^{-1}\mu j\), in either case. In packet-block coordinates this is \(v^{-1}M i\). The only remaining packet position is 2. Its uncontrolled returns read \(g_i g_{M i}=1\). This proves the full presentation.

## The two independent curves on a closed surface

The \(b,c\) face words alone form the surface presentation of the one-vertex orientable polygon map with cyclic dart order \((0,1,\ldots,2n-1)\) and edge pairing \(M\). Its facial return is \(tM\) for \(t(i)=i+1\pmod{2n}\). It preserves parity. On one parity its face cycles agree with one of the adjacent matchings, and on the other they agree with the other matching. For each matching the discarded parity gives inverse copies of the same words, since \(M\) exchanges the parity and conjugates the two returns to their inverses. There are \(n\) edges and \(c(tM)\) faces. Its genus is \((n+1-c(tM))/2\).

Inside the original vertex disk consider any collection of disjoint chords pairing some darts directly to their \(M\)-mates. A matcher consisting of those transpositions and fixing all other darts has only singleton words for the selected edges and cancelling words on every other edge. Thus a prescribed such subset can be killed in one of the two independently chosen systems. More generally each system gives all the boundary words of a subsurface formed from the original edge bands and disjoint vertex disks following its noncrossing partition. The choice of orientation of the whole cyclic disk does not change the normal subgroup: for any permutation \(v\), \(M(vM)^{-1}M=v^{-1}M\) and the paired letters have opposite signs. This supplies two independently selectable sides for imposing surface relations in the same linear-size three-dimensional chart.

The [verifier](verify_four_return_systems.py) builds the uncompressed material row, checks the noncrossing condition through the native prefix-presentation routine, and compares the resulting group abelianization with the four systems. It also checks the free rank when the four-system presentation simplifies to a free group. The optional native run assembles the complete triangulation for the smallest input and checks sphere recognition. Counting a factorial stock with trivial four-system presentation remains the required step to obtain the requested sublogarithmic cost per packet.

## Four positive systems with independent noncrossing permutations

Fix the numerical cycle \(K=(0\,\ldots\,n-1)\). For \(U,V\in S_n\) require independently
\[
 c(U)+c(U^{-1}K)=n+1,\qquad c(V)+c(V^{-1}K)=n+1 .
\]
These are the two independent noncrossing conditions. For arbitrary \(T\in S_n\), let \(\mathcal W(P)\) supply one positive word in letters \(y_j\) per cycle of \(P\), in its cycle order. A linear-size sphere retaining \(T\) results whenever
\[
   \langle y_0,\ldots,y_{n-1}\mid
       \mathcal W(T),\ \mathcal W(KT),\ \mathcal W(UT),\ \mathcal W(VT)\rangle=1 .
\]

Indeed, for each \(X\in S_n\) define the bipartite matching \(J_X\) by \(e_i\leftrightarrow o_{Xi}\), where the numerical circle reads \(e_i,o_i,e_{i+1},o_{i+1},\ldots\). Use \(M=J_T\), so \(g_{e_i}=y_i\) and \(g_{o_{Ti}}=y_i^{-1}\). The even return of \(J_X J_T\) is \(X^{-1}T\). The odd cycles give inverse words, since \(J_T\) conjugates the return to its inverse. The matching \(J_X\) is noncrossing exactly when \(c(X)+c(KX)=n+1\). To check this formula, attach the \(n\) untwisted pairing bands to a disk. Its orientable thickened ribbon has \(c(X)+c(KX)\) boundary components, by its full-circle face return on each parity. Euler characteristic gives genus zero exactly in the displayed case. A genus-zero pairing consists of noncrossing chords, since alternating chord ends would already supply a punctured torus. For \(X=U^{-1}\) this is the stated test; the two permutations \(KU^{-1}\) and \(U^{-1}K\) have the same cycle count. The matches \(c,b,w,z\) can consequently be taken as \(J_1,J_{K^{-1}},J_{U^{-1}},J_{V^{-1}}\), respectively, giving exactly these four positive families.

This recovers the earlier [universal plane-tree presentation](a-universal-tree-presentation-for-the-sphere-count.md) while permitting independent choices of \(U,V\). In its notation set \(K=V_0 R^{-1}\), \(U=V_0\), \(V=R^{-1}\). The tree gives a full \(K\) and \(c(V_0)+c(R)=n+1\), so both independent noncrossing tests hold. Simultaneously conjugating its four permutations by \(T\) in the direction \(P\mapsto T^{-1}PT\) changes right products to left products, a common renaming of generators. Rename \(K\) to the numerical cycle once and conjugate all permutations accordingly. The earlier encoding supplies the converse rate comparison. Thus it suffices, and is necessary up to exponential factors, to find pairs of independently noncrossing \(U,V\) with an unbounded logarithmic number per letter of successful \(T\)'s. There are only exponentially many choices of the pair \(U,V\) themselves.

## What a local gate can read when a chord has two copies

The unexposed relations of the native four-port table give \(g_{\mu i}=g_i^{-1}\). Assign a class \(q(i)\) to each packet. Suppose every supplementary permutation on exposed ports sends a port over \(i\) to a port over a packet of the same class. Introduce a free symbol \(h_q\) for each class, and set

\[
    g_i \longmapsto h_{q(i)}^{-1} h_{q(\mu i)} .
\]

This defines a homomorphism from the whole gated group. Indeed the \(A,C,D\) returns in the table go from \(i\) to \(\mu i\) and read \(g_i\); the \(B\) return stays at \(i\) and reads the identity. Every additional gate preserves the class. Every closed return word therefore telescopes. The image is generated by the differences on the edges of the graph of \(\mu\) on the class set. It is free of rank \(v-k\) for \(v\) classes and \(k\) graph components: choose a root in each component, use paths to obtain every difference from that component root, and apply the free-basis changes \(h_s\mapsto h_{\rm root}^{-1}h_s\) at all nonroots. In particular, gates confined to the two shores of a crossing matching leave an infinite cyclic quotient, even with arbitrary internal guard chords. The conclusion applies to gate permutations mixing port types.

For the suggested duplication of a single crossing chord, write \(H,A\) at its left end and \(u,h,a,v\) at its right, in the displayed orders. Pair \(H\) with \(h\), \(A\) with \(a\), and \(u\) with \(v\). The face return for the full numerical cycle followed after the partner is \(K\mu\) in right-to-left composition. It has the cycle \((A,v,h)\) whenever these named positions are consecutive as specified within each end. Its signed word is \(g_A g_v g_H^{-1}\). Killing the private guard makes this face equate the duplicates. The additional native \(A\)-port swap of the two left copies and its reflected \(D\)-port swap at their right partners impose precisely the same equality. Moving the second copy next to its left mate using the guard has thus not supplied a one-letter relation. The potential above lets one check spare internal guards without testing individual sign conventions.
