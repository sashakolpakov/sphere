# Exponentially many extensions of one prescribed full symmetric action

For every \(d\ge 50\), there is a prescribed action of the barbell subgroup \(L\) on \(d\) sheets **whose image is the full natural \(S_d\)** and which has at least \(2^k\) inequivalent sphere extensions, where \(k\) is the largest odd integer with \(9k\le d-5\). All extensions also have image \(S_d\). Thus even for arbitrarily large prime degrees a single full symmetric restricted action leaves at least \(2^{d/9-O(1)}\) possibilities. Its unmarked sphere inventory at \(12d\) tetrahedra is at least \(2^k/576\).

The [nine-site choices](exponentially-many-sphere-extensions-of-one-barbell-action.md) previously gave imprimitive extensions by repeating a word. Here a bounded interval of fixed sites makes the prescribed restricted action generate the symmetric group. This separates the full symmetric and [prime affine](rigidity-and-sharp-growth-for-prime-affine-barbell-lifts.md) cases. The construction gives an exponential contribution to the sphere count.

## One restricted action

Use the right action of \(F=\langle x,y\rangle\) with \(L=\langle x,z\rangle\) and \(z=(yx^{-1})y(yx^{-1})^{-1}\). Write permutations as functions composed rightmost first, put \(X(i)=i+1\) on \(\mathbb Z/d\), and write \(T=X^{-1}Y\), \(Z=T^{-1}YT\). On the first \(9k\) sites cut consecutive intervals of length nine. Independently choose either relative list for \(Y\) on each interval,
\[
 (0,7,4,6,5,3,2,1,8),\qquad (0,7,5,4,6,3,2,1,8).
\]
Fix the remaining \(r=d-9k\) sites. The prescribed \(Z\) on each interval has relative list \((0,5,1,2,3,4,8,7,6)\), and it fixes the tail. Indeed, for each interval's first site, \(T\) lands on the fixed predecessor. On its other sites the calculation \(TZ=YT\) stays within the interval. For every tail site the predecessor is fixed too.

The cycles of \(Z\) form a reverse noncrossing partition in \(X\)-order. The [six-edge barbell presentation](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md) therefore gives the manifold group on heights \(h_i\) with relations \(h_{Z(i)}=h_i h_{T(i)}\). For a fixed point \(j\) of \(Y\), the equation at \(i=T^{-1}j\) has \(Z(i)=i\) and gives \(h_j=1\). This kills the tail and both endpoints of every interval. The remaining equations are independent between intervals, exactly the [nine-site eliminations](exponentially-many-sphere-extensions-of-one-barbell-action.md). Both alternatives kill all seven remaining heights. Consequently every choice gives a sphere.

## Generating the symmetric group on the prescribed sheets

The bounds \(5\le r\le22\) and \(d>2(r+2)\) hold by the choice of \(k\) and \(d\ge50\). The permutation
\[
 D=Z^5=\prod_{j=0}^{k-1}(9j+6,9j+8)
\]
retains just the transpositions of \(Z\). In \(E=D(X^9DX^{-9})\) all interior pairs cancel, leaving \((6,8)(6-r,8-r)\) modulo \(d\). The terminal translated pair is disjoint from all the old pairs, including if it wraps to the start. Put \(h=r+2\). The support of \(E\) lies in the interval \([6-r,8]\) of span \(h\). Its translate by \(h\) meets that interval only at \(8\) modulo \(d\). The two transpositions meeting there are \((6,8)\) and \((8,10)\), so the commutator of \(E\) and \(X^hEX^{-h}\) is a 3-cycle on \(\{6,8,10\}\). Conjugation by \(X\) supplies 3-cycles on every consecutive triple in step-two order.

For odd \(d\) there is one step-two cycle, and these adjacent triples generate \(A_d\). Indeed adjacent triples on four consecutive sites already generate \(A_4\), and thereafter \(A_j\) on the initial \(j\) sites conjugates the next triple to every triple using the new site and two old sites. Since \(k\) is odd, \(Z\) is odd and \(\langle X,Z\rangle=S_d\).

For even \(d\), the same argument gives the separate alternating groups on even and odd sites. The padding contains two distinct fixed even sites. Conjugating their 3-cycle with site 2 by \(Z\) yields a cycle on those two even sites and the odd site \(Z(2)=1\). All triples on two even sites and one odd site now occur by conjugation. Fixing one odd site \(o\), those triples together with the even alternating group generate the alternating group on all even sites plus \(o\). For each further odd site the same two-old-site induction enlarges this alternating group by that site. Again the odd \(Z\) gives the full \(S_d\).

Any relabelling conjugating two extensions centralizes their common \(X,Z\). The centralizer of the natural \(S_d\) in \(S_d\) is trivial, so all \(2^k\) extensions are inequivalent before triangulation. The [constant-fibre inverse](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md) recovers their covering actions from an unmarked triangulation with at most \(48\cdot12=576\) choices. It applies in either parity of \(d\).

The [checker](verify_full_symmetric_barbell_fibres.py) verifies the commutator and its parity bridge, the prescribed group action, the planar native tables and the nonabelian height eliminations. Its default run checks all choices in degrees 53 and 54, and selected choices in degrees 97 and 128.
