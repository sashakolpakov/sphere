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
