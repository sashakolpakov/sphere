# Two fixed block reflections encode the entire triangular return group

Let \(A,B,C\) be a three-partition donor on \(n\) sites. Each of the three paired incidence maps is connected and planar with rotations \(U,V^{-1}\). There is an odd \(b=O(n)\) and a transitive action on \(8b\) sheets, in eight blocks of size \(b\), with all these properties.

* Two mother generators are fixed pure reflections of the blocks. They generate the regular dihedral group \(T\) of order eight without changing the within-block index.
* The third generator acts entirely inside the blocks. The image of the three generators is the full natural wreath product \(S_b^8\rtimes T\). The six first returns normally generate the entire **finite** sheet stabilizer in this image.
* Modulo those same six returns, the stabilizer in the **free mother** is exactly the donor triangle group. In particular the table is a sphere whenever the donor presentation is trivial. The number of original donor readings per unmarked output is at most \(\exp(O(n))\).

Thus the superexponential sphere question can already be posed with these two pure reflections and this one internal generator, even under full wreath monodromy. The arbitrary internal permutations still have a coupled triangle-presentation condition. [Three-partition donor and its triangle group](native-sphere-tables-from-three-set-partitions.md) · [Finite point-stabilizer criterion](the-exact-finite-stabilizer-test-on-regular-wreath-blocks.md)

## The circular list and the exact groupoid elimination

Use any even number of positions \(t\) around a rim. On \((t,j)\), the first two generators \(x,y\) exchange the two ends of the alternating rim edges, leaving \(j\) unchanged. Let \(z(t,j)=(t,P_t j)\), with permutations \(P_t\) of the same site set. Suppose every consecutive pair \(P_t,P_{t+1}\) has a connected spherical map with its two vertex rotations in these senses, so
\[
 c(P_t)+c(P_{t+1})+c(P_tP_{t+1})=b+2.
\]
Fix one site \(o\). Give each cycle \(K\) of each \(P_t\) a generator \(a_{t,K}\), setting the generator at the cycle of \(o\) to one in each row. There is one relation per site \(j\), the circular product of the letters of its cycles in the successive rows. Reversing the common product order induces an isomorphism by inverting all the letters.

To verify the presentation, in the Schreier groupoid use the first returns of \(x,y\) to make the corresponding edges undirected. The returns of \(xy^{-1}\) kill the circuit round the block rim for each site. Its pure edges can therefore be contracted, leaving the sites as vertices. The \(z\)-edges of row \(t\) now run from \(j\) to \(P_tj\). Their individual cycle words are filled. The returns of \(xz^{-1}\) and \(yz^{-1}\) give the other face words between every two consecutive rows. The complex for one such pair is simply connected: replace each filled individual cycle by a star on its sites, preserving the full groupoid on sites. The remaining alternating face cycles are the facial disks of the bipartite map with the two given rotations. This subdivision of the sphere is simply connected, including at singleton cycles.

For row pair \(t,t+1\), write \(h_{t,j}\) for its unique path transport from \(o\) to \(j\). Then \(h_{t,o}=1\). The same edges in the overlap of pairs \(t-1,t\) give the equations
\[
 h_{t-1,j}^{-1}h_{t-1,P_tj}=h_{t,j}^{-1}h_{t,P_tj}.
\]
Thus \(a_{t,[j]}=h_{t,j}h_{t-1,j}^{-1}\) is constant on each \(P_t\)-cycle. Choose one pair's paths to all sites as the groupoid tree, setting its \(h\)'s to one. Recover all other \(h\)'s by successive multiplication. The only remaining conditions are precisely the stated circular products. This accounts for the common site vertices even for nonconsecutive pairs.

## Making each pair planar using a full cycle

For a connected donor pair \(U,V\) write \(|W|=b-c(W)\). Its plane condition is
\[
                     |U^{-1}V|=c(U)+c(V)-2.
\]
Start with \(h=U\). While \(h\) has more than one cycle, take a transposition \(s\) on two points in different \(h\)-cycles but the same \(h^{-1}V\)-cycle. This is possible: otherwise \(V\) would preserve each current \(h\)-cycle. These are unions of original \(U\)-cycles and \(\langle U,V\rangle\) was transitive. Replace \(h\) by \(hs\). Each step merges two cycles of \(h\) and splits a cycle of \(h^{-1}V\). At termination \(h\) is full, \(|U^{-1}h|=c(U)-1\) by the triangle inequality and the number of steps, and \(|h^{-1}V|=c(V)-1\) by the starting equality. Thus \(F_{UV}=h^{-1}\) is a full rotation making both consecutive pairs \((U,F_{UV})\) and \((F_{UV},V)\) connected planar.

Use the list
\[
 A,F_{AB},F_{AB}^{-1},F_{AB},B,F_{BC},C,F_{CA}.
\]
Each full row contributes only its reference cycle, already gauged to one. The three surviving factors are exactly the site triangle words for \(A,B,C\). Gauging all three reference edges is legitimate in that donor: two are a vertex spanning tree and the triangle at \(o\) kills the third. On eight rim positions the alternating pure involutions have product of order four and act transitively, hence regularly as the dihedral group of order eight.

## Isolating an alternating factor and forcing all signs

Apply the following padding before choosing the full rotations. To duplicate a site \(s\) in selected colours, insert a new site immediately after \(s\) in those cycles and fix it in every other colour. If all three are selected, the new triangle repeats the old triangle word. If two are selected, the new triangle eliminates the singleton letter introduced in the third colour (choose the old reference site). For the pair consisting of both modified colours, the parallel site incidence adds a digon. For a pair with one modified colour it adds a pendant edge. Thus the three connected plane tests and the actual donor group persist.

If necessary use one three-colour duplicate so \(\operatorname{sgn}_2 A+\operatorname{sgn}_2 B+\operatorname{sgn}_2 C=1\). All further padding uses two colours and preserves this parity. Starting at a chosen site \(s\), insert in \(B,C\) until the number of sites outside its \(A\)-cycle is even and at least four. If the lengths of its \(A\)- and \(B\)-cycles agree, make two further such insertions. Call the present site count \(n_0\) and these distinct lengths \(a_0,b_0\). Take a prime \(2n_0<q<4n_0\) and insert \(q-a_0\) duplicates in \(A,B\) at \(s\). The final block size is \(b=q+n_0-a_0\), odd with \(b/2<q\le b-4\). The nominated \(A\)-cycle has length \(q\), while the extended \(B\)-cycle has length \(q+b_0-a_0\), different from \(q\) and below \(2q\). Every other donor cycle is shorter than \(q\); the five full rotations have length \(b\). Raising \(z\) to the least common multiple of every cycle length other than \(q\) isolates a \(q\)-cycle in just one block.

The base group projects transitively in every coordinate because the top translations move the full rotations there. This projection is primitive: no nontrivial block system can admit the prime order \(q>b/2\), since both the block size and the block count would be smaller than \(q\). Jordan's prime-cycle theorem gives \(A_b\) in the projection. Conjugating the isolated cycle by this coordinate action gives the isolated alternating factor, by simplicity, and the top translates it to all eight coordinates. The sign vector of \(z\) has odd augmentation since the five odd-length full cycles are even. Its translates span the regular module in characteristic two because the augmentation ideal of a finite 2-group is nilpotent. Consequently the image contains every internal sign vector as well as \(A_b^8\); together with the pure top it is exactly the claimed wreath product. The same odd internal generator has identity top, so the finite stabilizer test passes. [Prime-cycle theorem in the earlier transfer](prime-block-symmetric-monodromy-for-all-spheres.md#from-chambers-to-primes)

To decode, distinguish the colour roles. The pure generators partition the sheets into \(b\) eight-site regular orbits. Choosing the row origin in each costs at most \(8^b\). The pure edges then identify the common sites across rows, where the three donor roles read the padded permutations. A bitmap marks the old sites; restricting their cyclic orders recovers the donor. Fixed colour choices, marks and the ordinary chamber decoding cost at most exponentially in the size. The case of sphere growth in general reduces to dipole-free contracted sphere donors at linear size and this same exponential precision. [Positive-dipole transfer](../positive-dipole-descendants.md)

The checker built 2,815 small donor registrations and 148 isolated prime markers. On 148 cases it compared the literal six-return presentation to the donor using integral abelianization and reduction to the trivial group; it also checked literal padded presentations on five cases. [Permutation and first-return checker](verify_regular_dihedral_triangle_transfer.py)
