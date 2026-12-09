# Canonical B/C sphere atoms and an exact recursive lower bound

For rooted native sphere tables, splicing whole spheres at B or C edges has an unambiguous canonical description. The allowed two-edge cuts form monochromatic cactus cycles. Closing their sides gives smaller sphere tables with no B/C two-edge cuts. These are the atoms. If A(z) counts a chosen atom stock by black sheets and F(x) counts its complete splicing closure, then

\[
                 F(x)=A\bigl(x(1+F(x))^2\bigr).             \tag{1}
\]

The stock of all Hamiltonian-I/A atoms together with all atoms of A=I plane-map spheres gives an unconditional generalized-sphere rate

\[
 \liminf_{N\to\infty} S_N^{1/N}
 \ \ge\ 4.38858500129195\ldots .                            \tag{2}
\]

This is a finite exponential improvement. For any exponentially bounded atom stock, its complete splicing closure is still exponentially bounded. Treating already composite spheres as fresh atomic choices would count the same output repeatedly. The discussion is B/C-relative throughout: Hamiltonian I/A cores need not be irreducible under cuts of colours I or A.

## The native splice and the sphere seam

Work with a connected bipartite four-coloured graph, with matchings I,A,B,C from black to white, representing a closed oriented native triangulation. A root is one black chamber. For two disjoint tables and c in {B,C}, replace

    c(p)=q, c(r)=s    by    c(p)=s, c(r)=q.

This is edge connected sum and preserves the total number of chambers. A colour-c face is an embedded triangle: its three vertices, and the colour pairs of its three edges, are distinct. Cut each sphere along that triangle, equivalently remove a regular ball neighbourhood of the disk and suppress the product collar. Each result is a ball with two triangular banks. The crossed pairings join their boundary spheres. Hence the new table represents S3#S3=S3 with additive sheet count. The root of an inserted child is the black chamber r; its cut c-edge may already enter a descendant.

Conversely, suppose removing two dual edges separates a native sphere graph. The two cut edges have the same colour. Indeed choose one shore of the cut. Any colour absent from the cut forces equally many black and white vertices on that shore. For each other colour the outgoing black and outgoing white incidences must then balance, ruling out one cut edge of each of two colours.

The two corresponding triangular faces form an embedded two-triangle sphere. Around every affected primal edge, the cyclic tetrahedral link changes shores an even number of times. Since there are only two cut faces and each has one edge of each relevant colour pair, those two edge occurrences must be the same primal edge. Thus the faces have the same three boundary edges and vertices. Their intersection with each vertex link is an embedded digon, so the resulting sphere is locally flat as well as abstractly spherical. PL Schoenflies gives a ball on each side. Closing the two banks on either side restores a sphere table. This is the inverse of the disk slit used above; it adds no tetrahedra.

Every graph edge is nonbridging, since it lies in a bicoloured circuit. In particular an arbitrary child remains connected after its chosen root edge is removed. No root slot needs to be reserved from recursive use.

## Canonical B/C atoms

In a bridgeless graph, two distinct edges form a two-edge cut exactly when their coordinate functions on the binary cycle space agree. Consequently equality, together with being a cut pair, is an equivalence relation on the edges. Its nonsingleton equivalence classes are the series classes. The preceding colour balance shows that each series class has one colour.

For a class E of r>=2 edges, deleting E leaves exactly r connected pieces, cyclically joined by E. To see this, delete one edge e first. The remaining r-1 class edges are bridges, and each separates the two ends of e. In the bridge tree they therefore lie on one path. Restoring e closes that path to the required cycle.

Distinct series classes sit inside one another's deleted-edge components. Otherwise a class would use edges in two different components after deleting another class. Internal cycles in either component would have to avoid these edges, so such edges would be bridges between its two attachment sites. Every cycle through the first class would then contain the second, and conversely, making the two classes equal.

Declare vertices equivalent when no B/C two-edge cut separates them. This is the intersection of the equivalence relations given by all those cuts. **These vertex classes are not defined as connected components after deleting all series edges.** A class can be disconnected before its virtual edges are restored; a subdivided theta graph demonstrates why the distinction matters.

Contract these vertex classes. Every edge not in a B/C series class becomes a loop and can be suppressed in the quotient: if its ends were separated by an allowed cut, that edge itself would belong to the cut. A B/C series class E gives one cycle in the quotient. Indeed its two attachment vertices in any component of G-E are not separated by another class T. If T is outside that component, an internal path avoids it; if T lies inside, the route around the other components of G-E avoids it. Distinct components of G-E remain distinct under the vertex relation because a suitable pair of E-edges separates them. Distinct quotient cycles meet in at most one vertex, since a second meeting would supply a bypass of a separating pair of edges of either cycle. The quotient is therefore a canonical cactus, with one cycle per allowed series class.

At each vertex class, every incident cactus cycle supplies two exposed ends of one colour. They have opposite shores; close them by one virtual edge of that colour. The closed graph is connected: an original path between two of its vertices may leave the class, but every outside excursion returns through the same incident cactus cycle and can be replaced by that virtual edge. Leaf-first splitting of the cactus, using the two-triangle sphere seam, gives precisely these closed graphs. Each is therefore a native sphere. The ignored I/A series cycles remain inside the B/C-relative vertex classes.

The closed pieces have no B/C two-edge cut. Such a cut would lift back to a two-edge cut of the original graph, choosing one actual edge on the external series path for each virtual edge it uses. A real edge in that cut would therefore have belonged to a deleted series class. A cut between two virtual edges from different classes would identify those classes. Both are contradictions. Thus these are exactly the B/C-relative atoms, with their actual virtual ports. The construction is canonical; choosing a binary order of cuts is unnecessary.

Conversely any cactus assembly of these atoms along the indicated same-colour virtual edges is a sequence of the native splices. Hence every such assembly is spherical. Taking the stock of *all* native B/C atoms describes every rooted native sphere; this universal statement does not evaluate the size of that unknown stock.

## Exact counting, including cyclic chains of blocks

Let a_n be the number of allowed atoms with n black chambers rooted at one black chamber. The outgoing edge of a prescribed colour c determines a root port, so the number of c-rooted atoms is also a_n. There are n B-edges and n C-edges in every atom. Rooted colour-preserving automorphisms are trivial, because all chamber adjacencies propagate from the root.

First let P_c count an atom with a distinguished c-port, with arbitrary cactus descendants on all its other B/C ports. Each such other port supports an ordered sequence of rooted atoms around its monochromatic cactus cycle; the empty sequence leaves the edge unchanged. The direction is fixed by the black/white shores. The two port colours obey the same recurrence and hence P_B=P_C=P.

A general table rooted at its outgoing c-edge is a nonempty sequence of these objects: if the root edge is not in a series class, the sequence has length one; otherwise cut the rooted cactus cycle at that actual edge and read its atoms in order. Thus

\[
 F=\frac{P}{1-P},\qquad
 P=\sum_{n\ge1}a_nx^n(1-P)^{-(2n-1)}.
\]

Eliminating P gives (1). The sequence rule accounts for the apparent nonuniqueness of successive insertions along the same cut slot. It counts the final cactus, not its many binary construction histories.

For a stock whose atoms all have one Hamiltonian I/A circuit, a simpler inverse suffices. The root's I/A circuit is its core. Delete it; each remaining component is a child with its single root edge removed, and is connected because that edge was nonbridging. Each component has precisely two attachments of one colour. They recover its root black chamber and missing edge; first returns to the core recover the original core table. This directly allows all 2n slots in (1). The cactus description additionally permits atoms with several I/A circuits.

## Combining Hamiltonian cores with plane-map atoms

Let

\[
 D(z)=\sum_{n\ge0}\operatorname{Cat}(n)^2z^n,\qquad
 H(z)=D(z)-1-z.
\]

There are exactly Cat(n)^2 rooted sphere cores on a single I/A circuit of n black sheets, by the [two-planar-bank theorem](two-planar-permutation-maps-and-the-remaining-sphere-relators.md). They have no B/C cut because that circuit alone connects all chambers. For n>=2 they contain a nontrivial A-cycle.

The sphere blocks with A=I are rooted connected plane bipartite maps. Their generating series, including the empty term, is

\[
 M(x)=1+\sum_{n\ge1}
 \frac{3\,2^{n-1}(2n)!}{n!(n+2)!}x^n
 =\frac{t^2+10t+5}{4(1+t)^2},\qquad t=\sqrt{1-8x}.
\]

The [plane-map block construction and count](recursive-plane-map-block-enrichment-of-native-spheres.md) supply these actual native spheres. Splicing and splitting at B/C edges preserve A=I. Therefore their atom series A_P satisfies, as an exact formal identity,

\[
                    M(x)-1=A_P\bigl(xM(x)^2\bigr).          \tag{3}
\]

The first A_P coefficients are

    1, 1, 1, 2, 6, 19, 64, 230, 865, 3364, 13443, 54938.

Its atoms are disjoint from the Hamiltonian stock of size n>=2, since all their A-sites are fixed. Use the combined stock

\[
                     A_*(z)=A_P(z)+H(z).                   \tag{4}
\]

Equations (1), (3), and (4) count a genuinely unambiguous common closure. They allow plane-map atoms to have nontrivial descendants; they do not restrict whole plane maps to be terminal leaves.

## Radius and the numerical constant

The radius of H is R=1/16. Its boundary value and first weighted derivative are

\[
 H(R)=\frac{16}{\pi}-\frac{81}{16},\qquad
 RH'(R)=\frac{63}{16}-\frac{12}{\pi}.
\]

For completeness, put d_n=Cat(n)^2/16^n. The integral for central binomial coefficients and the Catalan generating function give

\[
 \sum_{n\ge0}(n+1)d_n
 =\frac1\pi\int_0^\pi\frac{2}{1+|\cos\theta|}\,d\theta
 =\frac4\pi.
\]

The recurrence 4(n+2)^2d_(n+1)=(2n+1)^2d_n telescopes to
4 sum(n d_n)+3 sum(d_n)=4; its endpoint term tends to zero. Hence D(R)=16/pi-4 and RD'(R)=4-12/pi, giving the values above.

The map x -> z=xM(x)^2 is strictly increasing for 0<=x<1/8. Equation (3) therefore defines A_P analytically past z=R: its inverse x there is at most R, strictly before the plane-map singularity. Nonnegative atom coefficients exclude an earlier positive-radius obstruction.

There is no earlier branching singularity in (1). Write z=x(1+F)^2. The derivative in F is 2z A_*'(z)/(1+A_*(z)). Under the inverse relation (3),

\[
 zA_P'(z)=\frac{xM(x)M'(x)}{M(x)+2xM'(x)}\le xM'(x),
 \qquad M'(x)=\frac8{(1+\sqrt{1-8x})^3}.
\]

For z<=R, x<=R and M'(x)<2, so zA_P'(z)<1/8. Also zH'(z)<=RH'(R)<1/8. Thus the implicit derivative is less than 1/2 throughout this interval. The actual F radius is consequently

\[
 \rho=\frac{R}{(1+A_*(R))^2}.
\]

Indeed the positive branch is analytic below rho. Analyticity through rho would, by locally inverting z=x(1+F)^2, continue A_* through its positive singularity R, which is impossible.

Let x0 be the unique positive solution of 16x0M(x0)^2=1. Then

\[
 \rho^{-1/2}=4\left(M(x0)+\frac{16}{\pi}-\frac{81}{16}\right)
             =4.3885850012919585\ldots .
\]

Numerically x0=0.05492943607357871 and rho=0.05192194717477147. The implicit derivative at the boundary is about 0.344505.

The coefficient exponential rate is a limit, not just a limsup. The one-sheet atom with two selected child slots injectively joins ordered rooted blocks of sizes a,b into size a+b+1. Its root I/A circuit and differently coloured slots recover the two inputs. Thus f_(a+b+1)>=f_a f_b; one-sheet padding supplies all sufficiently large residual sizes. Shifted supermultiplicativity gives lim f_n^(1/n)=rho^(-1). Forgetting the colours, shore and root loses at most 48n descriptions of an uncoloured table with 2n tetrahedra. A single 1-to-4 stellar insertion adds three tetrahedra, with polynomial inverse ambiguity, and gives the same limiting lower rate at odd sizes. This proves (2).

## What recursion alone does and does not amplify

If a_n<=C^n, then coefficientwise A(z)<=Cz/(1-Cz). Equation (1) is dominated by

    F_bar = Cx(1+F_bar)^3,

whose positive radius is 4/(27C). Thus the splicing closure has finite exponential rate. Conversely a_n<=f_n, so a stock with zero radius already has superexponential growth before splicing. Equivalently the universal B/C decomposition isolates the unknown superexponential supply in its irreducible atom stock.

The operation is idempotent on its complete closure: every composite block has atoms from the same stock, and its subsequent insertion changes only their final cactus assembly. Repeatedly declaring all earlier composites to be new interchangeable atomic types violates the unique inverse and cannot prove diverging rates. Formula (2) is a real constant improvement precisely because the two atom stocks are disjoint and independently decoded.

## Verification

[verify_bc_atom_recursion.py](verify_bc_atom_recursion.py) computes A_P by exact integer coefficient extraction from (3), then independently enumerates all rooted planar permutation pairs through five sheets and tests every B/C cut pair. The native counts agree: 1,3,12,56,288 plane-map blocks and 1,1,1,2,6 atoms. On each enumerated table it also performs the vertex-nonseparation decomposition, closes every virtual port, checks connectivity, planarity and B/C irreducibility of every atom, verifies the cactus rank identity, and reconstructs the exact original matching pair. A separate six-sheet regression has a two-sheet atom that is disconnected before its virtual edges are closed; it verifies the distinction from deletion components. The same script computes the displayed boundary constant and derivative. These checks supplement the all-size cut, inverse, and analytic arguments; they do not serve as the proof of those arguments.

## Independent words audit

The corrected nonseparation definition gives the needed cactus. An allowed class is monochromatic; its two attachment ends at each closed piece have opposite shores. Virtual edges restore connectivity even when a vertex class was disconnected before closure. Splitting along the two-triangle spheres preserves the native sphere condition, and a remaining allowed cut in a closed piece would lift to a cut contradicting the defining classes. This audit concerns B/C-relative atoms only; I/A cuts remain inside them.

The port-sequence calculation is consistent with a black root: cutting the rooted monochromatic cactus cycle fixes its initial position and direction, so it introduces no cyclic-offset factor. Eliminating P from the two displayed sequence equations gives F=A(x(1+F)^2) exactly. The plane-map inversion, the disjointness of its A-fixed atoms from nontrivial Hamiltonian I/A atoms, and the positive-radius calculation pass. The fixed one-sheet two-slot join supplies the stated shifted supermultiplicativity. Thus the numerical rate is an actual count of the specified native sphere family, with only the displayed polynomial unmarking loss.
