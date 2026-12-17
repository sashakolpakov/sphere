# Three conjugate peripheral pages in the odd barbell cover

In the free group on \(x,y\), put
\[
 z_+=(yx^{-1})y(yx^{-1})^{-1},\qquad z_-=(y^{-1}x)y(y^{-1}x)^{-1},
 \qquad L_\pm=\langle x,z_\pm\rangle .
\]
For every full-cycle barbell reading, the two labelled page pairs \((X,Z_+)\) and \((X,Z_-)\) have the same genus: \(z_+,z_-\) are conjugate, and \(xz_-,xz_+\) are cyclic rotations of the same reduced six-letter word. In particular, recording both on the same named full circle costs only exponentially many choices on planar inputs. More precisely, \(xy^{-1}\) conjugates \(xz_+\) to \(xz_-\).

Consider the other index-two convention in the [involutive model](an-index-two-involutive-model-for-every-six-edge-barbell.md). In \(G=\langle A,B\mid B^2=1\rangle\) both generators are odd. The even kernel has the free basis \(A^2,AB\), and its registered subgroup has generators \(A^2,A z'\) for \(z'=BA^{-1}BAB\). Writing \(v=A^2, b=AB\) gives \(A z'=b v^{-1}b^2\). In the further three-sheet kernel \(v\mapsto0,b\mapsto1\pmod3\) use the basis \(v_j=b^j v b^{-j}\), \(j=0,1,2\), and \(t=b^3\). The three registered subgroups have generators \(v_j,w_j\) satisfying
\[
                    t=v_1w_0=v_2w_1=w_2v_0.
\]
Indeed this follows by conjugating \(v^{-1}_1t=bv^{-1}b^2\) by \(b^j\), with \(v_3=t v_0 t^{-1}\). For a reading, the involutive double of page \(j\) has cycle terms \(c(v_j),c(w_j),c(v_jw_j^{-1})\) after subtracting the cancelling involution term. These are the usual page terms on the even layer: \(A\) switches its two halves and squares to \(v_j\); \(A z'\) acts on them as \(w_j\) and a conjugate of \(v_j w_j^{-1}\).

**Word-level classification.** Substitute words from the original free group \(\langle x,y\rangle\) for \(v_0,v_1,v_2,t\). Assume each \(v_j\) is a conjugate of \(x^{\pm1}\) and the two remaining peripheral classes \(w_j,v_j w_j^{-1}\) are the classes of \(z_+,xz_+\) in either order, allowing independent inversion. Up to an overall conjugation, the four substituted words all belong to a single \(L_+\) or a single \(L_-\). Thus this construction can guarantee the same planar Euler sum on every original reading and just three full clocks, but the resulting action is determined completely by one of the two original labelled plane pages. In particular it does not recover the ambient free generator \(y\) as a word. This classifies universal substitutions with the stated peripheral classes; planarity on a particular permutation action can hold under weaker conditions.

Here is a finite certificate with an all-length bound. After conjugation at one page its possibilities \((v,w)\) are, for \(z=z_+\) or \(z_-\),
\[
         (x,z^{-1}),\ (x,xz),\ (x^{-1},z),\ (x^{-1},z^{-1}x^{-1}).
\]
To see this, normalize \(v=x^{\pm1}\). Of the other two boundary words one has cyclic length one (the \(y\)-class), the other length six. In the Cayley tree of the original free basis, the axes of the \(x\) and conjugate \(y\) letters must have distance two. A product of translations on disjoint axes has cyclic length the sum of the two translation lengths and twice their axis distance, by reading the reduced word across the shortest connector and back. Intersecting axes of these two letters give length at most two. Modulo translating along the two axes, a shortest connector has one signed \(y\) and one signed \(x\), in that order. Direct substitution gives exactly \(yx^{-1}\) and \(y^{-1}x\) for the required six-letter conjugacy class. The peripheral exponents determine the relative signs. Conjugating by a power of \(x\) permits either position of the \(x\)-factor in the long representative.

Fix one of the eight models \((v_0,w_0)\) on the first page. On the second use \(v_1=h u h^{-1},\ w_1=h w h^{-1}\) with \((u,w)\) one of the eight models. Now the seam determines
\[
           t=v_1 w_0,\qquad v_2=t w_1^{-1},\qquad w_2=t v_0^{-1}.
\]
Write \(D=w^{-1}u,\ E=w_0v_0^{-1}\). There are three axis pairs, displayed as a word on the first side and a word whose axis is translated by \(h\) on the second:
\[
                    (w_0,D),\qquad (E,u),\qquad(v_0,w^{-1}).
\]
The respective products, up to cyclic conjugation, are \(v_2,w_2,v_2w_2^{-1}\). For example \(v_2w_2^{-1}\) is conjugate to \(w_1^{-1}v_0\). Their required cyclic lengths are at most six. Therefore each pair of axes has distance at most two. The first pair intersects since its product must have length one.

Let \(M\) be the maximum distance from the identity to any of the six axes before translation. On either side every two of the three different axes have overlap of length less than six. Their cyclic label periods divide six; overlap for six consecutive edges would extend to the same periodic bi-infinite word in both directions. The three classes \(x,y,xz_+\) are distinct even up to nonzero powers and inversion, by abelianization.

On the segment from \(1\) to \(h\) choose a nearest vertex to its midpoint. If it lies more than \(M\) from both endpoints, each of the three axis pairs puts it within two of an axis. Indeed the walk from \(1\) onto the first axis, along it to the short connector, then back along the second axis to \(h\), contains the whole segment. Two of the resulting close axes belong to the same side. Both lie within \(M\) of that endpoint, so both contain the segment toward the midpoint after its first \(M\) edges and before its last two. The overlap bound gives
\[
                          |h|\le 2(M+2+6)+2.
\]
This inequality holds also when the midpoint is already within \(M\) of an endpoint.

In particular set \(R=2[2(M+8)+2]+M\). Since the first pair of axes intersects, \(h=pq^{-1}\) with \(p\) on the \(w_0\)-axis, \(q\) on the \(D\)-axis, and both lengths at most \(R\). For instance take the point of their translated intersection nearest to \(1\): its distance is at most the maximum of the distances to the two axes, hence at most \(M+|h|\), and translating back costs at most another \(|h|\). Enumerating these axis segments and freely reducing the three resulting words gives 24 normalized solutions. In 12 of them all four images read closed loops at the base of the \(L_+\) barbell, and in the other 12 they read closed loops at the \(L_-\) base. The certificate tests the actual subgroup memberships. [Exhaustive free-word and immersion check](verify_three_sheet_barbell_peripheral_words.py)

One may additionally allow elementary pages \(w_j=1\) or \(w_j=v_j\). Their \(y\)-exponent is zero, whereas it is \(\pm1\) for the genuine peripheral pages. All three \(w_j\) have the same \(y\)-exponent, that of \(t\). Therefore only an entirely elementary triple can occur alongside this additional option. A unit \(w_j\) fixes one clock to \(t\); the cyclic recurrences then express all clocks as powers of \(t\), including the seam conjugation by \(t\). If all \(w_j=v_j\), the three seam equations give \(v_0=v_1=v_2\).

## The second page gives an isomorphic triangulation

The equality of Euler sums has an exact native refinement. On an arbitrary input, simultaneously replacing both target permutations by their inverses produces an isomorphic unmarked native triangulation. In abstract word notation, this involution sends \((x,z_+)\) to \((x^{-1},z_-^{-1})\). Thus the second planar page above gives a sphere whenever the first does. This also holds at the level of the whole table when the components have links other than spheres.

To verify the isomorphism use the [six directed base roles](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md#the-actual-three-faces), numbered from zero. The four native permutations are \((1,\mathrm{mate},P,B)\), mapping positive roles to negative ones. At role \(e\) put \(u_e=(x,1,y,x,y,1)_e\). The directed edge voltage \(v(c,e)\) is the empty word on colours \(0,1,2\), and on colour 3 is \(u_e u_{B(e)}^{-1}\). Write \(\iota:x\mapsto x^{-1}, y\mapsto y^{-1}\). Apply the following base relabellings:
\[
 \phi=(0\ 1)(2\ 3)\quad\text{on colours},\qquad
 J_+=(1\ 5),\qquad J_-=(0\ 3)(2\ 4)\quad\text{on the two shores}.
\]
For every old directed colour-\(c\) edge \(e\to f\), its image is the colour-\(\phi(c)\) edge \(J_+(e)\to J_-(f)\), and the free words satisfy
\[
                   v(\phi(c),J_+(e))\,u_f=u_e\,\iota(v(c,e)).
\]
This is a table of 24 identities. For a right action, send a sheet \(s\) at either original role \(e\) of the inverted lift to the sheet \(s u_e^{-1}\) at its image role in the original lift. The displayed identity says that all face pairings commute with this bijection after applying the one global vertex-colour permutation. [Free-word certificate for every role and colour](verify_barbell_sign_reversal.py)

The two labelled pages still have an exponential common sphere fibre. In the [nine-site full symmetric construction](full-symmetric-fibres-of-the-six-edge-barbell.md), the second page on the numerical slots \(0,\ldots,8\) is \((2,1,0,7,3,4,5,6,8)\) in array notation for **both** hidden readings. It is the inverse of the registered permutation for the inverted generator pair. Only slots 1 through 7 move under either reading. In the formula for the second page, a conjugate of the hidden permutation by a single numerical shift is conjugated by the hidden permutation itself. Hence its support and the entire calculation stay within each nine-site interval, including when intervals are concatenated and padded with fixed sheets. The original \(2^{d/9-O(1)}\) successful readings therefore agree on both pages while the first registered pair generates \(S_d\).
