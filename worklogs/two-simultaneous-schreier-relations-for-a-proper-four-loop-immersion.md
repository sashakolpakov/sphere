# Two simultaneous Schreier relations for a proper four-loop immersion

Let the target be the rose with four oriented loops labelled \(a,b,c,d\). The source has four vertices \(U_0,U_1,U_2,U_3\). At \(U_i\) place a positively oriented loop with label \(x_i\), where \((x_0,x_1,x_2,x_3)=(a,b,c,d)\). From \(U_i\) to \(U_{i+1}\) place the oriented connector with label \(x_{i+2}\); subscripts in this description are modulo four. Pair the two occurrences of each label, matching their starting and ending darts. The oriented edge map is an immersion: at each source vertex the two loop directions and the two connector directions have distinct directed labels. It is proper. For example the reduced one-letter target loop \(b\) has no closed lift based at \(U_0\). The four source loops nevertheless normally generate the target group, since the image contains a conjugate of each rose generator.

Give the loop at \(U_i\) darts \(2i,2i+1\), and the connector out of \(U_i\) darts \(8+2i,9+2i\), with the even dart first. Source edge reversal \(e\) exchanges consecutive even and odd darts. The mate involution \(h\) pairs equal labels and signs. One rotation simultaneously planar for both involutions is
\[
 R=(0,1,15,8)(2,10,9,3)(4,5,11,12)(6,14,13,7).
\]
For a check without a rotation search, the cycles of \(Re\) and \(Rh\), with the rightmost permutation acting first, are respectively
\[
\begin{split}
 &(0,15,13,4,11,9),(1),(2),(3,10,12,7,14,8),(5),(6),\\
 &(0,4),(1,7,12),(2,13,15),(3,8,5),(6,9,11),(10,14).
\end{split}
\]
Both maps are connected and have four vertices, eight edges and six faces. The vertex set of the edge quotient is therefore the single component of the track map, as required for the target rose.

## Group of an arbitrary sheet action

Take four permutations \(A,B,C,D\) on a sheet set \(I\), in the order of the four labels. The positive lift of an edge labelled \(a\), for example, starts at sheet \(i\) and ends at \(Ai\). Compositions of permutations on subscripts are ordinary function compositions, so \(ACi=A(Ci)\). Words in oriented edge labels below are printed in traversal order. Give each lifted source vertex its base rotation. The lifted track map consists of one copy of \((R,h)\) at each target sheet. The mate of a starting dart is the starting dart with the same sheet, and likewise at the ending sheet. Assume the lifted source graph is connected.

With one generator \(u_i\) per sheet set \(v_i=u_{Bi}^{-1}u_i\). The exact mapping-cone group has the following two families and no other relations:
\[
                 u_{Ci}=v_{Ai}^{-1}v_{ACi},\qquad
                 v_i^{-1}v_{Di}=u_i^{-1}v_{ADi}
                 \quad(i\in I).
\]
There is no commutativity assumption. When the lifted source is planar, the [normal-generation criterion](four-positive-comparisons-on-paired-doublets.md#normal-generation-on-a-graph-quotient) says that a trivial group gives a sphere.

To check the order of multiplication, use one variable \(g_{x,i}\) for a directed edge of the lifted target and a variable \(p_{t,i}\) for the radial spoke at \(U_t\) over sheet \(i\). Gauge \(p_{0,i}=1\) by the tree consisting of one cone spoke at each target vertex. The cone triangle over an oriented source edge from \((U_s,i)\) to \((U_t,Xi)\) reads \(p_{s,i}g_{x,i}p_{t,Xi}^{-1}=1\). Thus the two copies of each label give
\[
       p_{k,i}^{-1}p_{k,Xi}=g_{x_k,i}
                         =p_{k+2,i}^{-1}p_{k+3,Xi}.
\]
The \(a\)-loop gives \(g_{a,i}=1\), so \(p_{2,i}=p_{3,Ai}\). The \(b\)-connector ends at the gauged vertex; comparison to the \(b\)-loop gives \(p_{3,i}=p_{1,Bi}^{-1}p_{1,i}\). The remaining two cone comparisons are precisely the displayed families, with \(p_{1,i}=u_i\), \(p_{3,i}=v_i\).

Independently, assign arbitrary group elements \(u_i\) satisfying those two families. On the target edges use
\[
  (g_{a,i},g_{b,i},g_{c,i},g_{d,i})
     =(1,u_i^{-1}u_{Bi},u_{Ci},v_i^{-1}v_{Di}).
\]
Along the three successive connectors out of \(U_0,U_1,U_2\), path integration from the gauged vertices recovers the potentials \(u_i,v_{Ai},v_i\) on the three new layers. The fourth connector back to \(U_0\) has voltage \(v_i^{-1}=u_i^{-1}u_{Bi}\). The two remaining loop voltages at \(U_2,U_3\) give the same prescribed edge values. These constructions are inverse on every group of coefficients, checking also the opposite end and sheet of each comparison.

For the stated constant base rotations, the lifted source map has \(4|I|\) vertices and \(8|I|\) edges. Its face count is the sum of cycle counts of the permutations obtained by traversing the six words
\[
 a^{-1},\ b,\ c^{-1},\ d,\quad
 a b^{-1}a^{-1}c d^{-1}c^{-1},\quad b^{-1}d a d^{-1}b c .
\]
This follows from the first cycle list above. A connected lift with face count \(4|I|+2\) is planar. The [linear contour construction](realizing-any-directed-plane-edge-map-with-visible-guards.md) then realizes its paired graph with \(16|I|+2\) numerical doublets. The quotient graph recovers the original Schreier action up to simultaneous renumbering using the four oriented label marks. The base roles and orientations take a bounded number of bits per lifted dart.

## An involutive quotient with a free normal subgroup

Suppose all four target permutations are involutions, allowing fixed points, and the two long face words act trivially. The universal group given by these conditions is
\[
                      F(u,v)\rtimes\langle a,b\mid a^2=b^2=1\rangle,
\]
where the names \(u,v\) in this section are two group elements, independent of the sheet-indexed presentation above. Explicitly, put \(u=ac, v=bd\). The long words give \(d=u^{-1}bu\) and \(c=vav^{-1}\). Substituting \(c=au,d=bv\) yields
\[
  aua=u^{-1},\quad ava=uv,\qquad
  bvb=v^{-1},\quad bub=uv^{-1}.
\]
These transformations are involutive automorphisms of the free group on \(u,v\). Conversely, in their semidirect product the elements \(au,bv\) are involutions and the two long words vanish. This provides inverse homomorphisms on generators. The product of the two specified automorphisms acts on the free abelianization with determinant one and trace \(-3\).

The restricted source subgroup has a precise image here. Write \(w=uvu^{-1}v^{-1}\), \(b_0=ubu^{-1}\). Over \(U_0\) the four loop words based along the first three connectors, together with the connector cycle, give the first column below. The second column is the projection which kills \(u,v\) and keeps \(a,b\). Lift that column back using \(a,b_0\) in place of \(a,b\); the last column gives the left factor needed to recover the original word. The entries use the four conjugation identities above.

| Based word | Projection | Left factor |
|---|---|---|
| \(a\) | \(a\) | \(1\) |
| \(cbc\) | \(aba\) | \(1\) |
| \(cdcdc\) | \(ababa\) | \(w\) |
| \(cdadadc\) | \(abababa\) | \(w\) |
| \(cdab\) | \(abab\) | \(w\) |

In particular \(a(cbc)a=b_0\). Both \(a\) and \(b_0\) invert \(w\), so the image of the source subgroup is precisely
\[
       \langle w,t\rangle\rtimes\langle a\rangle
           \cong \mathbb Z^2\rtimes C_2,\qquad t=ab_0.
\]
Here \(a\) inverts both translations. The two translations are independent: \(w\) has infinite order in the normal free group, while \(t\) projects to the infinite rotation \(ab\) and centralizes \(w\).

For a connected source lift in this sector the face count is \(4|I|+\frac12\sum_{X=A,B,C,D}|\mathrm{Fix}(X)|\). Precisely four fixed points in total are required for its planarity in the specified rotations. A fixed point of any one of the four target generators gives a stabilizing reflection at some sheet of the restricted action, using the corresponding conjugate monogon word. The restriction is transitive by source connectedness. Its subgroup of translations is then transitive too, since the stabilizer meets the reflection coset. Being abelian and transitive, it acts regularly modulo its kernel. Thus the sheets, in this restricted action, are one finite quotient of the explicit lattice \(\langle w,t\rangle\). An extension still has to satisfy the two full sheet relations above to give a sphere. No unbounded rate of successful extensions is established here.
