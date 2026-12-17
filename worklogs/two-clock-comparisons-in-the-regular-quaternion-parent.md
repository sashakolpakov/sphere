# Two clock comparisons in the regular quaternion parent

Use the [two arbitrary-permutation quaternion realization](four-returns-after-a-second-bipartition.md#an-unconstrained-two-word-specialization). Its two peripheral words are \(b^2a^{-2}\) and \(ab^{-1}ab\). Start with the regular eight-site action by right multiplication by the quaternion units \(i,j\), and place \(m\) fibre sites over every point. The positive and negative generator edges form \(K_{4,4}\). Label one shore by \(A=1,B=-1,C=ij,D=-ij\), and the other, in order, by \(0=i,1=-j,2=-i,3=j\). Write \(M_0=\{03,12\}\), \(M_1=\{01,23\}\). The sixteen actual quadrilateral returns of the base have these blue pairs at the indicated red pair:
\[
\begin{array}{c|c}
 AB&M_0\\
 CD&M_1\\
 AC,BD&M_0\cup\{13\}\\
 AD,BC&M_1\cup\{02\}.
\end{array}
\]
For example, tracing each four-letter word from all eight group elements and recording its two vertices of each colour gives the table. A choice of an arbitrary permutation on each red-to-blue edge, using inverses in reverse, specifies the original two generator images on the \(8m\) sites. Its first returns fill precisely the lifted polygons in this table.

Put the identity on every \(A,B\) edge. Their subcomplex is then the union of \(m\) disjoint connected pieces, each with fundamental group infinite cyclic: per sheet the graph \(K_{2,4}\) has rank three, and the two square disks for \(03,12\) remove two independent loops. Write \(C_j,D_j\) for the moving rows. The six comparisons of row \(C\) with \(A,B\) include all unordered pairs of columns once. They give exactly the face counts of the ordinary four-matching table \((C_0,C_1,C_2,C_3)\), even though in the larger group some comparisons can pass through the fixed core circles. The same holds for \(D\).

## A realizable local change of a stride

If \(P\) is a full cycle, the native table \((1,P,S,T)\) is a sphere whenever \(S,T\) are both noncrossing permutations in the oriented \(P\)-circle. Indeed \((1,P,S)\) is planar and connected. The [positive presentation](three-positive-cycle-orders-at-each-cubic-pole.md) then includes the cyclic-order words of \(T^{-1}\) and \(T^{-1}P\). Their incidence graph, with an edge for each fibre site, is connected because their generated equivalence contains the full cycle \(P\). It is a tree by \(c(T)+c(T^{-1}P)=m+1\). Leaf elimination kills all the letters. The sign convention that reverses all cyclic orders gives the same conclusion.

In particular take \(S\) to reverse the \(P\)-circle, and choose \(T\) as the reversal with \(T S^{-1}=P^h\) in the rightmost-first composition convention. The transitions on the two disjoint pairs \(01,23\), read on their blue shore, are then \(P,P^h\), for any integer \(h\). Both reversals are noncrossing involutions. Removing a single transposition from either replaces it by two fixed points, preserves noncrossing, and changes the second transition by a single transposition. This realizes a local departure from an exact stride without changing the sphere proof for the moving table.

## Euler cost of consecutive exact strides

Take these moving tables with full cycles \(P,Q\) and respective second transitions \(P^h,Q^{h+1}\). Write \(g=\gcd(m,h)\), \(g'=\gcd(m,h+1)\). The four-coloured sphere of row \(C\) has exactly \(v_C=g+3\) true vertices. Two three-colour residues contain the pair \(1,P\) and each is connected. The other two are the orbits of two pairs of dihedral reflections whose product generates \(P^h\). On its \(g\) residue classes, the two reflection systems have adjacent reflection phases: the triple \((1,S,T)\) uses \(S,T\), and \((P,S,T)\) may be read as \(P^{-1}S,P^{-1}T\). The orbit counts of two adjacent reflections of a \(g\)-cycle sum to \(g+1\), by counting their fixed points, with either parity of \(g\). Similarly \(v_D=g'+3\).

A four-coloured sphere table of height \(m\) has \(2m+v_C\) two-colour polygons, by Euler characteristic using its dual cells. In the full quaternion complex the fixed core has Euler characteristic zero. Each moving row adds \(m\) vertices, \(4m\) edges, and its \(2m+v\) polygons before the \(C,D\) comparisons. The final two sets of polygons number \(c(P^{-1}Q)+c(P^{-h}Q^{h+1})\), with \(c\) counting all cycles. The complex is connected because \(P\) already connects the fixed sheets. Finite first homology implies Euler characteristic at least one. In transposition length \(|W|=m-c(W)\), this gives
\[
             |P^{-1}Q|+|P^{-h}Q^{h+1}|\le g+g'+5.
\]
Multiplying by a transposition changes cycle count by one, so the second term is at least \(|g-g'|\). Since \(g,g'\) are coprime divisors of \(m\), the allowable first-order changes satisfy
\[
                         |P^{-1}Q|\le2\sqrt m+5 .
\]
After fixing one full cycle, this allows only \(m^{O(\sqrt m)}\) relative orders, since each transposition has fewer than \(m^2\) choices. Each pair of reflection phases contributes only polynomially many further choices. The computation uses the original fixed circles rather than capping them in advance.

## A common displacement character for equal strides

After adding relations killing the fixed core circles, the original group surjects onto a two-vertex graph group when each moving four-matching table is a connected sphere: each moving side is now simply connected, with the \(m\) fixed sheets as common points of the two sides. Its edges, one per sheet, can be denoted \(z_i\), setting one edge to one. A \(C,D\) comparison of blue-shore transitions \(U,V\) then reads products of \(z_i z_{U i}^{-1}\) around the orbits of \(V^{-1}U\), up to consistent reversals. There are two such families.

If these comparisons are \((P,Q)\) and \((P^h,Q^h)\), assign \(z_i\) the difference \(\delta_i-\delta_{i_0}\) in \(\mathbb Z/m\), where \(\delta_i\) is its position in the \(P\)-order minus its position in the \(Q\)-order. On a \((P^r,Q^r)\)-orbit the \(P\)-positions change by \(r\) at every step. Summing the \(Q\)-position changes around the orbit cancels the same amount, so both families vanish. If the image has order \(d\), relative orders with this property have at most \(m d^m\) possibilities for fixed \(P\), since all the differences lie in one coset of the unique subgroup of order \(d\). Any finite residual group has order at least \(d\). A perturbed noncrossing reversal can break this character. Small residual rank before such a perturbation and normal generation after it are additional conditions.

The [checker](verify_quaternion_parent_clocks.py) traces the actual sixteen squares, compares the cell inventory with the two native free-group words, checks the finite-homology Euler condition, and tests the noncrossing deletion on the two moving sphere tables.

## Two nonlinear comparisons with four independently selectable orders

On the \(2k\) sites take the first full order
\[
 P=(A_0,\ldots,A_{k-1},B_0,\ldots,B_{k-1})
\]
and the second full order
\[
 Q=(A_0,\ldots,A_{k-1},B_{\pi(0)},\ldots,B_{\pi(k-1)}).
\]
Put the intershore reversal \(S\) in both moving tables in their own full order. In each table choose \(T\) independently on the two half-arcs as an arbitrary noncrossing permutation in their respective forward orders. The union of the two permutations is noncrossing in the full order, so each moving table is still a sphere. This permits arbitrary cycle lengths in both \(T\)'s.

Write \(\mathcal N_k\) for the oriented noncrossing permutations on the natural \(k\)-cycle and use rightmost-first composition. **After adjoining the fixed core circle relations**, the exact presentation has one letter \(b_i\) per right site. Take \(p=(*,0,\ldots,k-1)\), fix \(*\) under \(\pi\), put \(q=\pi p\pi^{-1}\) and \(b_*=1\). Its three sets of words are

1. Along each orbit of \(q^{-1}p\), take the ordered product of the differences \(b_i b_{p(i)}^{-1}\).
2. Take the positive cyclic-order words of \(\pi\sigma\).
3. Independently take the positive cyclic-order words of \(\pi\tau\).

Here each of \(\sigma,\tau\) ranges over **all** of \(\mathcal N_k\mathcal N_k^{-1}\). The unit returns on the common left arc identify all its letters, and the choice of tree edge sets their common value to one. Contracting the common arc to the dummy site gives the first family, including both seams.

For the two other families let \(t(i)=k-1-i\). Name the four private choices \(T_{C,A},T_{C,B},T_{D,A},T_{D,B}\) by their physical shore in the private order. Write \(u=T_{C,B}t\), \(s=T_{C,A}t\), \(v=T_{D,B}t\), \(r=T_{D,A}t\). On the left sites the two transitions have right targets \(u(i),\pi v(i)\). The relation on a return traverses the inverse right letters at the targets \(j=u(i)\). The target order is \(u v^{-1}\pi^{-1}\), whose inverse records the positive word. On the right sites the transitions have left targets \(s(j),r\pi^{-1}(j)\), leaving positive right letters in the order \(\pi r^{-1}s\). Consequently
\[
 \sigma=T_{D,B}T_{C,B}^{-1},\qquad
 \tau=t T_{D,A}^{-1}T_{C,A}t .
\]
Reflection by \(t\) sends \(\mathcal N_k\) to \(\mathcal N_k^{-1}\). The two desired factorizations can be prescribed independently.

In particular put \(k=2h\) and inflate **any** permutation \(\mu\) by \(\pi(2j+e)=2\mu(j)+e\), \(e=0,1\). The first family identifies the two letters over each \(j\) by a common unit transition. The remaining first-family words are exactly its original dummy-site comparison for \(\mu\). For each of \(\sigma\) and \(\tau\) take its noncrossing left factor supported on even sites and its inverse-noncrossing right factor supported on odd sites. Each support inherits the natural macro order. On \(h\) letters we therefore get the dummy-site comparison together with four positive word systems of permutations
\[
       \mu U_1,\quad \mu U_2^{-1},\quad
       \mu U_3,\quad \mu U_4^{-1},
       \qquad U_1,U_2,U_3,U_4\in\mathcal N_h
\]
chosen independently. The moving tables have \(4h\) sites and the quaternion action has degree \(32h\). The original quaternion group surjects onto this presentation. To use a passing family for the sphere lower bound one must also control the normal subgroup generated by its fixed core circles and retain superexponentially many inequivalent registrations. The [nonlinear checker](verify_quaternion_nonlinear_orders.py) compares cyclic words letter for letter under both reductions.
