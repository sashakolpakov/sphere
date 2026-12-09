# Problem 2. Exact completion of prescribed vertex links

The input is the complete list of oriented vertex links, with all rotations and side adjacencies prescribed. For a proposed triangulation with \(N\) tetrahedra this gives \(d=12N\) darts. Write \(b\) for the rotation of each triple of darts, \(t\) for the side-pairing involution of the link triangles, and \(p=b^{-1}t\) for the cusp permutation. Products here act from right to left. Every orbit of \(\langle b,t\rangle\) must be spherical after adjoining a point at each cusp.

## Relation to DS-diagrams

The planar cubic map dual to the link of the unique vertex is the spherical graph of a cellular DS-diagram. The boundary sphere maps onto the dual special spine. Its polygon interiors occur twice over a spine face, open graph edges three times over a spine edge, and graph vertices four times over a spine vertex. The input is the graph with its oriented embedding. Ikeda and Inoue already imposed even multiplicity of each polygon width as necessary for a good embedding. Their census lists three completed diagrams at four graph vertices and twelve at eight, corresponding to \(N=1,2\) with both orientabilities included and mirrors identified. Their boundary-word rules describe face identifications using labels of the quotient spine. Gaifullin also considers orientation-reversing matches of links in a realization theorem that allows multiplicities and changes to the supplied link collection. [Ikeda–Inoue, §§1–2 and pp. 183–186](https://da.lib.kobe-u.ac.jp/da/kernel/E0034623/E0034623.pdf) · [Ikeda, Definitions 1–2 and Theorem 1](https://da.lib.kobe-u.ac.jp/da/kernel/E0034622/E0034622.pdf) · [Gaifullin, Theorems 1.1, 1.2 and 2.3](https://arxiv.org/pdf/0801.4741#page=3)

## Polynomial-size Boolean encoding

Use one variable per choice \(i=(C,D,s)\) of two distinct equal-width cusp cycles and one reversing offset. A selected variable prescribes \(u(C[j])=D[s-j]\) and the inverse pairing. At each cusp require exactly one of its incident variables. This makes \(u\) an involution satisfying \(upu=p^{-1}\) and forces both \(u\) and \(up\) to have no fixed points.

For a given ordered pair of darts \(x,y\), at most one option can give \(a(x)=y\) for \(a=u b^{-1}\). It fixes the cusps containing \(b^{-1}(x)\) and \(y\), as well as their offset. For each pair of possible steps \(x\xrightarrow{i}y\xrightarrow{j}z\), impose the implication
\[
 i\land j\ \Longrightarrow\ k,\qquad k\text{ is the option that gives }a(z)=x .
\]
When \(k\) does not exist, forbid \(i\land j\). When it equals an antecedent, the implication holds automatically. These constraints hold precisely when the chosen total permutation satisfies \(a^3=1\). They have at most three literals. Together the permutations satisfy
\[
 a^3=b^3=(ab)^2=t^2=(at)^2=1 .
\]
The finite factors act freely. On \(A_4\) it suffices to test \(b,ab=u\) as representatives of cyclic subgroups of prime order. On \(S_3\) it suffices to test \(a,t\). The original side-pairing data and the equal-width reversing matches supply all these tests except for \(a\). This element is conjugate in \(A_4\) to \(b\) or \(b^{-1}\), so it also acts without fixed points. This gives the torsion-free flag action. One can remove individual options that fail the oriented tetrahedral embedding check, since every full extension embeds each partial tetrahedron.

For several supplied links, connect two \(\langle b,t\rangle\)-orbits when a selected option joins them. The full flag action is transitive precisely when this graph is connected. Mark the components reached after \(0,1,\ldots,V-1\) steps from one starting component, where \(V\) is the number of links. Requiring that all are reached enforces connectivity. Presence of a crossing and reachability at each layer are functions of the selected choices, so auxiliary variables add no multiplicity. For one link connectivity is automatic.

There are at most \(O(d^2)\) pairing variables. For a selected cusp and chosen first dart, any possible image determines both the partner and the offset. There are at most \(O(d^3)\) ordered two-step paths. A disjunction and running-prefix variables encode exactly-one with \(O(d^2)\) total additional clauses. Reachability has size \(O(Vd^2+V^2)\). The formulation is polynomial in the explicit input and gives a bijection between solutions on pairing variables and completions on fixed darts. The later [covering theorem](cover-forcing-subgroups.md#complexity-for-the-exact-complete-list) proves NP-completeness of existence and parsimonious #P-completeness of ordinary counting for unrestricted complete lists. Complexity for a single prescribed link remains open.

## Using and checking the solver

The [implementation](link_completion_sat.py) uses Python with Z3. It reads a JSON array on standard input. Triangles are consecutive triples of darts ordered cyclically. Each entry is the index of the paired dart under \(t\). The program prints one completion as \(u\), or reports that the list cannot extend. With \(\texttt{--count}\) it enumerates solutions and reports the number of realizations on the prescribed labelled link and ordinary oriented count. The latter uses a canonical traversal of the connected action, so it also quotients permutations of isomorphic link components. For example, \(\texttt{--bipyramid 12 --count}\) gives 24 completions on fixed darts and eight oriented isomorphism classes.

The solver independently matched both counts for every parity-admissible one-vertex link through three tetrahedra, and reproduced the counts on all 692 four-tetrahedron survivors of the polynomial pairwise test, including the three with no realizations. [Counterexamples and reproduction](link-counterexamples.md)

In a separate forward census at \(N=1,2,3\), there are respectively 4, 17 and 113 distinct realizable complete link lists. Of these, 1, 5 and 27 have several vertices. Counting connected completions of each list reproduced its forward multiplicity, totaling 6, 27 and 140 ordinary oriented manifolds. A second check combines two disjoint one-tetrahedron links whose width sets are disjoint. Both links extend individually, and the connected count for the pair is zero. [Profile verifier](verify_link_profiles.py)
