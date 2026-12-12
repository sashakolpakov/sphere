# Every suitable five-vertex sphere supplies a binary joining template

Let \(L\) be a five-vertex sphere whose closed dual graph is four-edge-connected. Choose an unordered pair of embedded physical triangle faces \(F_1,F_2\) whose vertex triples have exactly one common vertex and use all five true vertices. Open both faces and retain all the original tetrahedra. This is a binary template of cost \(|L|\) for joining two arbitrary one-vertex spheres. The choice \(L=\partial\Delta^4\) is the [five-cell wheel](repairing-a-four-cell-join-to-return-primitive-spheres.md).

To perform the join, open \(F_1\) alone and insert the resulting triangular ball into a raw parameter face of the first donor. The three boundary vertices are now the old single vertex of that donor. The other two vertices of \(L\) remain distinct, and \(F_2\) still has three distinct vertices. Open \(F_2\) and insert this triangular ball into the second donor. It has exactly its three boundary vertices. Both gluings are relative sphere operations even when an old raw face folds. The result is a one-vertex sphere. The same reasoning allows either entrance first.

The template is one intrinsic class of chambers which cannot be separated from one another by deleting two dual edges. Indeed every edge of the closed dual remains or is represented by a path through its corresponding donor body between its two ends. The two donor paths have disjoint interiors and share no edge. Each cut separating two template chambers in the assembled dual must therefore cost at least as many edges as its restriction to the closed template dual, hence at least four. Each donor is attached by just two edges, so no exterior chamber belongs to the template class. For this proof an opened donor is connected because a closed even dual has no bridges. It is not necessary for the dual of \(L\) with the two edges deleted to be three-edge-connected on its own.

Consequently different genuine template supports of this kind are chamber-disjoint across all sizes. In fact a given class and its induced face table also determine its type. The cut template still has five distinct true vertices: at a shared vertex, the link of the closed table is a sphere and the two slit faces cut along disjoint embedded arcs in that sphere. At a vertex on just one portal there is only one such arc. These cuts preserve connected links. Its four boundary faces consequently have two different vertex triples of multiplicity two. Regroup each equal pair and glue by matching their three distinct true vertices. This uniquely restores \(L\) and its unordered pair of portals. Its automorphisms are precisely the automorphisms of \(L\) preserving that pair.

A genuine old four-cell collar is disjoint from each of these supports: its two individual twin pairs are each isolated from every third chamber by a cut of two edges. Its dual therefore has no inseparability class of more than two through a collar chamber. The survival proof for old assemblies in the [wheel note](repairing-a-four-cell-join-to-return-primitive-spheres.md) now applies word for word. Opening an internal face destroys that support; a support away from the opening is retained. In the reverse direction take the actual triangular ball consisting of the other support and its wing avoiding the new connected template. The empty remaining donor would close its three distinct boundary vertices by a three-cycle and give fundamental group \(\mathbb Z/3\). Thus each unplanted support genuinely comes from one of the old bodies.

## Weights for a reproducible catalogue

Write \(w_L=1/|\operatorname{Aut}(L,\{F_1,F_2\})|\) for each isomorphism type with its unordered portal pair. Give the holes and their banks and corner positions one reference framing for attachments, then vary the two full donor flags. Forgetting this reference divides the automorphism mass by the order of the cut template group. Thus one marked occurrence supplies \(w_L z^{|L|}G^2\), where \(G\) counts full donor openings with the appropriate surviving marks. Equivalently, for each fixed unmarked \(L\), sum over all its eligible unordered pairs, and divide their number by \(|\operatorname{Aut}L|\). This avoids a separate automorphism computation on every cut table.

For any finite library put \(K(z)=z^4/4+\sum_L w_Lz^{|L|}\), including the preceding four-cell collar. A template of \(j\) tetrahedra has \(2j-2\) internal physical pairings, since it exposes four faces. Its opening derivative coefficient is thus \(j-1\). If \(H_*(x)\) is the flag series of spheres with none of the chosen visible supports, the exact characteristic calculation gives

$$
 \begin{aligned}
  B_*(x)&= H_*(x)+24\bigl(xK'(x)-K(x)\bigr)B_*(x)^2,\\
  T&=z\bigl(1+24K(T)B_*(T)\bigr)^2,\\
  A(z)&=B_*(T)\bigl(1+24K(T)B_*(T)\bigr).
 \end{aligned}
$$

The proof sets all individual mark variables equal after taking each marker derivative \(w_L z^{|L|}G^2\). The resulting two-variable equations have the same characteristic \(r=(\tau-1)K(z)/z,\ s=z^{-1/2}\) as in the five-cell case. Existing small primitive floors can be reduced by an upper bound on the weights meeting one of the extra marked templates. Conversely, at the first positive root an infinite library may be treated by finite exhaustion, using consistent avoider inventories.

The [Regina catalogue](verify_binary_sphere_template_catalogue.py) starts from the actual boundary of a four-simplex and exhausts finite sequences of \(2\to3\) moves up to the stated size. It identifies closed intermediate states by their isomorphism signatures, including when they fail the connectivity test. Only the contributor at the current size must pass that test. These are certified contributions to the full possible library; no downward moves are needed for this lower count.

| Tetrahedra | Distinct closed inputs reached | Qualifying unordered face pairs in their chosen representatives | Weight |
| ---: | ---: | ---: | ---: |
| 5 | 1 | 15 | \(1/8\) |
| 6 | 1 | 18 | \(3/4\) |
| 7 | 2 | 27 | \(27/8\) |
| 8 | 9 | 118 | \(115/4\) |
| 9 | 41 | 341 | \(1255/8\) |
| 10 | 251 | 2,259 | \(5391/4\) |
| 11 | 1,759 | 10,962 | \(74585/8\) |
| 12 | 14,007 | 89,303 | \(80389\) |
| 13 | 119,416 | 655,100 | \(5086523/8\) |

An optimal choice of five-vertex inputs is not required for extending this table. For example, take any four-edge-connected one-vertex sphere on at least two tetrahedra. In each of two different original tetrahedra apply \(1\to4\) and apply \(1\to4\) again to a child. Inside each patch there is a face consisting of the old vertex and the two freshly created vertices. These two faces qualify, and the total cost increases by twelve tetrahedra. Each stellar subdivision replaces a dual vertex with a copy of \(K_4\); a cut splitting this clique crosses at least three internal edges and has even total size. All other cuts project to the old graph. Thus the four-edge-connectivity test persists, including for generalized old identifications. The original unflagged sphere is recoverable up to constant ambiguity: the common vertex of the portal triples is the old vertex, and the four other vertices name all centres to remove, with at most \(4!\) inverse orders.

## One portal, several portals, and the same template used again

More generally take a closed \(L\) with \(2d+1\) true vertices and four-edge-connected dual. Specify \(d\ge1\) rainbow triangles with a common true vertex, having \(2d\) other distinct vertices. At \(d=1\) a single rainbow triangle is the entire specification, with no choice of its common vertex. Require at least three tetrahedra in the template so its class cannot be an old collar twin pair. Insert the chosen one-vertex spheres at these triangle openings successively. At each step only the three vertices of the current portal are merged, while every remaining portal stays rainbow. Before inserting into the last donor, the filled template opened at that last triangle is a triangular ball with exactly its three boundary vertices. The final space is a one-vertex sphere, at the native size \(|L|\) plus the donor sizes. For \(d=1\) this simply inserts the opened relative three-vertex ball in a raw face of the single donor.

The template remains one entire dual inseparability class by the independent donor paths above. The \(2d\) exposed faces of this class group intrinsically by their vertex triples into the original portals. In the reverse proof for a different support take all its donor wings except the one containing the new connected support. Their union with the template is an actual three-vertex triangular ball. For a unary support this is just the opened template itself. It survives as an equal subtable of the old donor, and the empty donor case again gives \(\mathbb Z/3\). In particular, successive placements of one unary template at different old-donor faces give distinct marked occurrences. Placing that same template in an internal face of the preceding copy destroys the preceding occurrence and leaves one new occurrence. This distinguishes the self-use cases without any tags. The [native unary fixture](verify_unary_sphere_template_reuse.py) tests 24 first insertions in a one-tetrahedron sphere and then all external and internal openings for the second copy.

The same [enumerator](verify_binary_sphere_template_catalogue.py) accepts \(\texttt{--arity 1}\). It starts from the three-vertex sphere with Regina signature \(\texttt{eLPkbcdddacbff}\), checked by direct sphere recognition. The full automorphism group acts on eligible physical faces. Dividing their number by the order of the group gives the unary weight. For degrees \(4,\ldots,11\) the resulting weights are

$$
             \tfrac12,\quad 2,\quad 18,\quad 98,\quad
             \tfrac{1593}{2},\quad \tfrac{11297}{2},\quad \tfrac{94677}{2},\quad 385013.
$$

The optional `--extra-unary` inventory includes four additional three-vertex sphere seeds at six tetrahedra and thirteen at seven. The signatures are recorded in the enumerator, which checks them with Regina sphere recognition and deduplicates their descendants. The weights for sizes four through ten become

$$
       \tfrac12,\quad 2,\quad \tfrac{51}{2},\quad 170,\quad
       \tfrac{2621}{2},\quad 9695,\quad 81221.
$$

For mixed arities label the templates by \(i\), of size \(n_i\), arity \(d_i\) and weight \(w_i\). Retain the special four-cell join as \(n_i=4,d_i=2,w_i=1/4\). There are \(2n_i-d_i\) internal face pairings. The marked equations are

$$
 U_{y_i}=w_i z^{n_i}G^{d_i},\qquad
 G=24\left(zU_z+\sum_i(n_i-d_i/2)(1-y_i)U_{y_i}\right).
$$

Put \(s=z^{-1/2}\) and \(r_i=(y_i-1)z^{n_i-d_i/2}\). Holding all the \(r_i\) fixed gives \(U_s=-G/(12s)\), and holding \(s\) and the other \(r_j\) fixed gives \(U_{r_i}=w_i(-12U_s)^{d_i}\). On the simultaneous characteristics \(U_s\) remains constant since all these Hamiltonians depend on \(U_s\) alone. Integrating \(ds/dr_i=12d_iw_i(-12U_s)^{d_i-1}\) from the zero-mark point \(z=x\) to all marks equal to one gives

$$
\begin{aligned}
 B_*(x)&=H_*(x)+12\sum_i(2n_i-d_i)w_i x^{n_i}B_*(x)^{d_i},\\
 J(x)&=1+12\sum_i d_iw_i x^{n_i}B_*(x)^{d_i-1},\\
 T&=zJ(T)^2,\qquad A(z)=B_*(T)J(T).
\end{aligned}
$$

At a fixed native size the coefficient of \(H_*\) is recovered from \(A\) with leading coefficient one: every additional template has positive size. Thus the census through seven still gives exact avoider counts there for the enlarged library. If the first uncertain primitive coefficient is at size eight, any term involving two uncertain primitive entries has size at least \(8+8+4=20\). Joining two different primitive components needs a template of arity at least two, and the four-cell collar is the least expensive such choice in this catalogue. Unary operations alone introduce one fixed ball but never join two primitive inputs. Hence the through-19 coefficients are linear in the primitive uncertainties.

## Multi-input templates grown inside one-vertex spheres

Let \(q_n\) be the number of fully flagged one-vertex spheres on \(n\ge2\) tetrahedra with four-edge-connected dual. In a fixed such sphere \(P\), choose \(d\) distinct tetrahedra. Subdivide each by a stellar \(1\to4\) move and then choose one of its four children for a second stellar subdivision. Of the six interior triangles in that child, three contain both new vertices and one old corner. Choose any one. These really are three physical triangles even when the old true vertices agree, since the open interiors of the triangles lie inside the child. In every chosen patch its two new vertices and the old global vertex are all distinct. The resulting \(d\) marked triangles meet just at the old vertex, and every stellar subdivision preserves the four-edge-connectivity of the dual by the clique argument above.

An unflagged marked output recovers the unflagged input, the selected tetrahedra, the second children and the marked triangles. The old vertex has degree \(4n+14d\). The new vertices in each portal have degrees six and four in the order of creation. Remove the degree-four vertex first and then the other vertex by their original stellar inverses. This can be done independently in the distinct old tetrahedra. Consequently automorphisms of a marked output correspond exactly to automorphisms of the old sphere preserving all its choices. A complete tetrahedron flag has trivial stabilizer, so \(q_n/(24n)\) is the automorphism mass of the old stock. Hence the available weight at template size \(n+6d\) and arity \(d\) is at least

$$
       \frac{q_n}{24n}{n\choose d}12^d,\qquad 1\le d\le n.
$$

These terms over all \(n,d\) form a single library by the intrinsic inverse. In the equation for \(J\), the contribution in addition to one is at least

$$
         6x^6\sum_{n\ge2}q_n x^n(1+12x^6 B_*(x))^{n-1}.
$$

The inequality is coefficientwise for an assembly library containing these marked spheres. If other families were counted separately, coincident marked types would have to be counted once. Every coefficient follows by finite exhaustion.

There is a cheaper option at a degree-two primal edge in an old sphere on \(n\ge3\) tetrahedra. The two incident tetrahedra are distinct, since a dual loop would leave its chamber with at most two exterior edges. These tetrahedra meet across exactly two faces, since three mutual pairings would disconnect their union from all other chambers by a two-edge cut. The remainder of the dual is connected: each of its components would need at least four of the four outgoing stubs.

Subdivide the edge twice to replace it by a path of three edges, with two new interior vertices. Stellar subdivision of a degree-two edge replaces two tetrahedra by four. This subdivision preserves four-edge-connectivity. The four dual vertices consist of a pair joined by two parallel edges on each side of the new vertex, with a matching between the two pairs and one outgoing stub per dual vertex. Any cut of size two dividing either pair spends both edges there. It then separates the other pair as well, since neither matching edge can cross, a contradiction. If the pairs are on opposite sides, the two matching edges already cross and the connected exterior cannot meet the stubs of both sides without another crossing. If the four vertices stay together, the cut projects to the old dual. Apply this twice. It also applies when the original edge was a loop in the triangulation, since the two subintervals at its two ends retain separate incidences.

The central subedge has two physically distinct incident triangles, each with the old vertex as its third vertex. Mark either. The new vertices both have degree four. Their degree-two incident subedges identify the replaced chain uniquely: at either interior vertex the link is the suspension of the two-edge cycle, so the two longitudinal edges have degree two and the two transverse edges degree four. Suppressing the two subdivisions reconstructs the old edge and both incident tetrahedra. Its two marked-triangle choices are counted with automorphism weight even when an old symmetry exchanges them.

For a sphere \(P\) with four-edge-connected dual, let \(c_h(P)\) count the ways to select \(h\) degree-two edges with pairwise disjoint incident tetrahedron sets. Combine these edge patches with \(t\) double-stellar patches in untouched tetrahedra. The two kinds are recognized by the degrees \((4,4)\) and \((6,4)\) of their new portal vertices. The old vertex has degree \(4n+8h+14t\). The resulting arity is \(h+t\ge1\), the cost is \(n+4h+6t\), and the contribution of \(P\) is exactly

$$
      \frac{c_h(P)\,2^h}{|\operatorname{Aut}P|}
           {n-2h\choose t}12^t.
$$

The sum over old spheres and patch choices counts distinct marked types with their automorphism weights. In particular an old degree-two edge supplies a unary portal with two added vertices for four additional tetrahedra.

The [native degree-two verifier](verify_degree_two_sphere_template_source.py) implements one edge subdivision by \(1\to4\) on one incident tetrahedron followed by \(3\to2\) on the old edge, which now has degree three. The two remaining original children and the two tetrahedra on the far side are exactly the required subdivision. The verifier checks one- and two-edge patches on seven one-vertex spheres, recovers the input by native edge collapses, and measures the stabilizer of every portal set on the canonically relabelled output. The 54 physical choices give 38 marked isomorphism classes. Their summed weights at \((n,h)=(3,1),(4,1),(5,1),(5,2)\) are \(6,1,12,16\), respectively.
