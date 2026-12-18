# Independent permutation orders on leaf and stem cosets

Start with any complementary comparison tree whose black rotation \(S_0\) is an involution with a unique fixed halfedge. Suppress the paired black vertices to see a tree on \(k\) white vertices. Write \(P_0\) for a permutation of the old sites and \(F_0=S_0P_0\). At every old white vertex \(i\) add a stem site \(B_i\) in a chosen corner of its white rotation, and a new singleton white vertex with site \(L_i\). Extend the black involution by \((B_i\,L_i)\). The new incidence is still a tree. For bounded white valence one can start with degrees at most three, giving the universal four-valent bound after the addition.

Extend \(P_0\) by \(P(L_i)=L_{p i}\) and \(P(B_i)=B_{q i}\) for two arbitrary permutations of the \(k\) vertices. Then \(F=SP\) sends \(L_i\) to \(B_{p i}\) and \(B_i\) to \(L_{q i}\). Set \(d=pq\). The \(P,R\) marginal breaks into \(c(p)\) leaf-only components and \(\alpha\) components on the spine and stems. The \(F,R\) marginal has \(\eta\) components. Removing its pendant leaf sites shortcuts \(F\) to \(d\) on the stems, leaving \(F_0\) on the old sites and retaining the \(\eta\) components. Thus both free input orders enter actual return systems.

### The words left by the leaf vertices

Use the [white-vertex square presentation](the-white-vertex-square-presentation-for-the-universal-involutive-comparison.md) whenever both final marginal maps have planar components, a necessary condition for success. Label their extra white potentials \(Y_i\) at the leaves and \(X_i\) at old vertices. The old edge and halfedge rows give their original square presentation \(H_0(X)\); no new site is mapped into an old spine site. The new edge at \(i\) gives
\[
                 X_i^{-1}Y_{p^{-1}i}Y_i^{-1}X_{q^{-1}i}=1 .
\]
Equivalently \(Y_{p^{-1}i}Y_i^{-1}=X_iX_{q^{-1}i}^{-1}\). Integrate around each \(p\)-cycle. One free root remains per cycle, and its only new relation is the product of \(D_i=X_iX_{q^{-1}i}^{-1}\) in \(p\)-order. This is an exact nonabelian elimination. In particular for \(q=p^{-1}\) the new relations already telescope on every \(p\)-cycle. In that inverse-order case \(d=1\) and the dimension of binary first homology increases by exactly one per merged old \(P,R\) component when the old spine is successful and the final marginals are planar: the leaf roots cancel the extra \(c(p)\) marginal roots, the \(F\)-marginal component count stays fixed, and the \(P\)-marginal on the spine merges components along \(q\).

### Classification on a spine with tautological squares

Let \(P_0\) swap the two old halfedges on each selected tree edge and fix the sites on every remaining edge, fixing also the old distinguished halfedge. Every old square word is then tautological. The two old marginal actions see the two complementary subforests of the white tree. The following classification allows arbitrary choices of this coloring and arbitrary noncommuting \(p,q\).

Let \(o\) be the number of orbits of \(\langle p,q\rangle\). For their permutation map use the Euler defect \(2g=k+2o-c(q)-c(p)-c(d)\). After removal of the leaf potentials, introduce the \(D_i\) above as generators. They satisfy \(W(q^{-1};D)\) by telescoping; conversely these rows integrate to the \(X_i\), with one free root per \(q\)-cycle. Thus the remaining white group is
\[
 H\ \cong\ F_{c(p)+c(q)} *
     \left\langle D_i\ \middle|\ W(q^{-1};D),\,W(p;D)\right\rangle .
\]
Gluing the two families of row polygons with opposite signs gives an orientable closed surface in each joint orbit, with \(c(d)\) vertices in total. Identifying the vertices within each component gives the displayed two-row presentation, splitting off \(c(d)-o\) free generators. The other factors are the closed surface groups of total genus \(g\).

Form an incidence graph with the \(\alpha\) spine-and-stem components from the first marginal, the \(\eta\) components from the second, and the \(o\) joint orbits. Each \(q\)-cycle connects its joint orbit to its first-marginal component, and each \(d\)-cycle connects its joint orbit to its second-marginal component. These are genuine ports because the respective marginal systems read \(q,d\) on the marked stems. The graph is connected: vertices indexed by old \(i\) lie at all their respective ports, and each old edge connects its ends in one of the two marginal subforests. Its cycle rank is
\[
                      b=1+c(q)+c(d)-\alpha-\eta-o .
\]
The [stable white presentation](the-white-vertex-square-presentation-for-the-universal-involutive-comparison.md) gives
\[
                    \dim_{\mathbb F_2} H_1(G;\mathbb F_2)=2g+b .
\]
Indeed the stable roots in the coset group are \(c(p)+\alpha+\eta\) and the white group comes with its one further free root. If \(2g+b=0\), all the surface groups are trivial and the coset group embeds in a free group. Its vanishing abelian rank then makes it trivial. Thus, after checking the two marginal planarities, the exact sphere criterion is \(g=0\) and the displayed incidence graph being a tree.

This entire stock has exponential inventory. Record the rooted planar components of the two shortened marginal systems and the planar \((q,p)\)-maps, recording their types and ports. The latter give both \(q\) and \(d=pq\) on each joint orbit. Order and attach the components along the incidence tree; root each noninitial component at its parent port and order all child ports in their marked local map. The cost is linear in the total number of sites. Each shared cycle is matched in its native orientation by one origin choice, costing at most logarithmic in its length and hence linear over all ports. This identifies every marked stem and therefore every old white vertex in both marginals. There are boundedly many local rotation phases per old vertex. The recovered systems determine the old spine and restore the leaf sites, the order \(p\) being supplied by the intermediate planar maps. The argument also sums over initial plane trees with bounded valence and all colorings.

For a spine whose square words impose genuine relations on the \(X_i\), the first elimination still gives the exact new words \(W(p;D)\). The surface decomposition and the incidence-tree criterion in the second part use the freedom of the old \(X_i\).

The [direct check](verify_imprimitive_leaf_and_stem_returns.py) compares the native four-family binary matrix with (2g+b) on 5,350 registered planar examples on colored paths. The two calculations agree in all cases, including 530 with zero rank.
