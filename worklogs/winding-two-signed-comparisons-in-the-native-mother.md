# Winding-two signed comparisons in the native mother

Let \(T,S\) be full cycles of an \(n\)-element set and \(J\) a partial matching. Write \(x_{Jd}=x_d^{-1}\) and \(x_d=1\) on fixed sites. Choose a linear reading of each clock, with first sites \(t,s\). Partition the \(J\)-orbits into two classes. Require the two linear readings on the sites of each class to be reverses. This is an explicit test on both chosen origins.

Place two disjoint copies of the sites consecutively in these orders, with numerical cycle \(N\) on all \(2n\) positions. Take \(\pi\) to be \(J\) on each bank. For the first page \(P_1\), match corresponding sites of the first class across the banks, fixing the others. Define \(P_2\) by the second class. Both are noncrossing in \(N\) by the order test. Consequently the [registered three-involution mother action](independent-positive-systems-on-packed-and-tree-transports.md) realizes
\[
       W(\pi),\quad W(P_1\pi),\quad W(P_2\pi),\quad W(N\pi)
\]
in degree at most \(262(2n+2)-8\).

The first three systems identify the copies of each signed letter exactly. For a matched pair \(u,Ju\) in class \(i\), \(P_i\pi\) has the two cycles \((u^+,(Ju)^-)\) and \(((Ju)^+,u^-)\). The other page repeats its two original matching rows. Fixed sites already have trivial letters. For the last system start with the disjoint numerical cycles \(T,S\). The global numerical cycle exchanges their two wrap destinations \(t^+,s^-\). On multiplying by \(\pi\), this joins precisely the \(TJ\)-row through \(t\) and the \(SJ\)-row through \(s\). Start those two words at \(t,s\), respectively, and call them \(U,V\). The fourth system retains all their other rows and supplies the single word \(UV\). Thus the native filled stabilizer is exactly
\[
 \langle x\mid W(TJ;x)\setminus\{U\},\ W(SJ;x)\setminus\{V\},\ UV\rangle ,
\]
where the deletions remove the specified cycles. Its abelianization agrees with that of both complete systems, integrally: each system uses every pair of opposite letters once, so its total row is zero and each removed row already follows additively from the other rows of its own system.

Any nonabelian elimination using just the retained rows proves a genuine sphere; the joined row can also be used directly. If a full-system proof eliminates all matched-pair names in succession by freely reducing a row to a single remaining letter, it always leaves some unused cycle in each of the two systems. The pivot rows are independent in abelianization by triangularity, whereas the exponent vectors in one entire system sum to zero. To apply that proof unchanged, its unused cycles must admit the stated aligned cuts. The transfer by itself does not assert this for arbitrary choices of \(T,S,J\). The origin of the full numerical cycle fixes all names of the first-bank matching. The original chart markings and the two bank/colour bits have at most exponential cost even with varying orders.

## The two face systems at winding two

In the notation of the [edge-group change of generators](reading-two-matching-comparisons-in-one-schreier-edge-group.md), put \(A=TJ,\ F=A^{-1}J,\ L=JSTJ\). Suppose that all nontrivial cycles of \(L\) are two subsets \(B_1,B_2\), each rotated in its induced \(F\)-order. Suppose also that no \(A\)-cycle meets both subsets. The forward intervals from \(d\) to \(Ld\) then cover every \(F\)-step exactly twice. On each lane \(i\) let \(K_i\) act on \(B_i\) by the first return of \(A^{-1}\), and fix its complement. Its face successor is
\[
                              K_i A^{-1}J .
\]
To see this, follow the \(F\)-intervals of the lane. At a terminal mark \(b\), the next interval starts at \(A^{-1}b\) if this is marked; otherwise the intermediate intervals are empty and successive starts follow \(A^{-1}\) until the next mark. All those starts stay on the same \(A\)-vertex, so the next mark is in the same lane. The new starting point is \(K_i b\). Away from the marks the original \(F\)-successor applies. Thus the *complete* signed \(SJ\)-system gives both indicated facial systems on the edge group of the first comparison. The preceding native transfer specifies exactly how the two cut rows are treated before this change of generators.

## A ten-site instance with both comparisons needed

Take \(T=(0,1,\ldots,9)\), and use the indicated first sites in
\[
  S=(9,6,8,4,7,5,3,2,1,0),\qquad
  J=(0\,7)(1\,6)(2\,8)(3\,4)(5\,9).
\]
One synchronization class is \(\{1,3,4,6\}\), and the other contains the remaining sites. The induced orders on each class are reversed. The two nontrivial \(L\)-cycles are \((0,3,4)\) and \((1,9,2)\). Each stays disjoint in original vertex set from the other, and each follows \(F\). The first comparison alone leaves abelian rank two. The two compressed face systems each supply one new independent edge equation over \(\mathbb F_2\): their face vectors are respectively the vectors of the dart triples \((0,1,9)\) and \((0,1,2)\), together with their negatives. These vectors differ in the matched-pair coordinate of site 9 versus that of site 2.

Denote the positive endpoint letters at \(0,1,2,3,5\) by \(a,b,c,d,e\), respectively. With the indicated cuts, the retained \(TJ\)-rows include \(ba^{-1},\ ce^{-1}b^{-1},\ d^{-1}\). The retained \(SJ\)-rows include \(aeb^{-1},\ bc^{-1},\ cd^{-1}\). The single-letter row kills \(d\), after which the displayed rows successively kill \(c,b,a,e\). This proves the native quotient is trivial, with both separate unspliced comparisons individually having abelian rank two. This gives a realized interacting pair of first returns; an unbounded-rate stock still requires a count of distinct registrations passing the nonabelian test.

[Literal native signed rows, split face permutations and cut check](verify_native_winding_two_banks.py)

## Both lanes can supply unbounded independent rank

For any \(m\ge1\), give the first bank the order
\[
  l_A,\ A_0,\ldots,A_{4m},\ r_A,\ l_B,\ B_0,\ldots,B_{4m},\ r_B .
\]
Call this clock \(T\). Let \(D\) reverse-step separately through the two internal blocks of \(4m+1\) sites, fixing the four separators. Put \(S=DT^{-1}\). Its full cycle starts at \(r_B\), visits the odd \(B\)-indices in descending order and then the even \(B\)-indices in descending order, then visits \(l_B,r_A\), the analogous odd and even \(A\)-indices and finally \(l_A\). Indeed an internal index \(j\ge2\) goes to \(j-2\), index 1 goes to \(4m\), index 0 to the left separator, and the right separator to \(4m-1\).

Match \(l_X\) with \(r_X\) in each block \(X=A,B\). For \(0\le i<m\), pair \(X_{4i}\) with \(X_{4i+2}\) and \(X_{4i+1}\) with \(X_{4i+3}\). Fix \(X_{4m}\). Use one synchronization class for the even indices and the separators, the other for the odd indices. The two indicated bank orders satisfy the reversal test. In \(SJ\), \(X_{4i}\) and \(X_{4i+1}\) are singleton returns, killing all \(4m\) internal names. The omitted \(SJ\)-row is the separator cycle \((r_B,r_A)\), so all these singletons survive the native seam. In \(TJ\) the omitted row is \((l_A,l_B)\). In each block the other row traverses \(r_X\) and all its internal sites. On a quartet it visits its sites in order \(4i,4i+3,4i+2,4i+1\) before advancing to the next quartet. Once the internal names are killed, each retained block row therefore kills its separator. This proves triviality of the actual mother quotient.

The support of \(JSTJ=JDJ\) consists of the two whole internal blocks, one forward lap in \(F=JT^{-1}J\) each. They belong to different vertices of \(TJ\). The first comparison has residual abelian rank \(4m\): the two separator edges form a tree on its three vertices and the other \(4m\) edges are loops. In the first lane all turns in the \(B\) block stay on the original rotation. The \(B\) block is joined to the rest by a single separator edge. The original full \(F\)-walk enters and exits across that bridge exactly once, traversing all internal \(B\)-darts in between. The same excursion therefore lies in just one face of the first lane and has zero signed homology on every internal \(B\)-edge. Thus the first lane contributes only to the \(2m\)-dimensional \(A\) sector. The second contributes only to the \(B\) sector by the same argument. Since together they leave zero rational rank, each supplies exactly \(2m\) independent relations. The rank increase in the ten-site test can therefore be made arbitrarily large at linear native degree.

More generally there are \(\operatorname{Cat}_m^4\) named successful choices here if each parity track on its first \(2m\) sites receives any noncrossing perfect matching. All these matchings are noncrossing on the displayed \(S\)-clock, where the four tracks form disjoint intervals inside their separator pairs. In a noncrossing signed matching all face words except any prescribed one already kill every matched name. The dual of its one-vertex plane map is a tree after removing fixed neutral darts, and pruning toward the omitted face kills the edge names successively. Thus each such input passes the native seam test. The exact rank statement above uses the specified quartet matching; the Catalan inventory is exponential.
