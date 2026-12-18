# A sum of squares for the filled stabilizer in the Klein section

Let $R,S$ act on $4q$ sites as a disjoint union of regular Klein four-orbits. Let $P$ be arbitrary, $X=PR$, $Y=PS$. This gives a [square action](two-planar-schreier-pairs-with-one-square-relation.md). Assume transitivity and the two planar rotation tests. Both cyclic splittings have the same underlying bipartite graph $J$: the vertices are the $(P,R)$- and $(P,S)$-orbits and the edges $e_{[a]}$ are the $P$-cycles. Brackets denote the cycle containing a site. Write $t$ for its cycle rank and choose a spanning tree $T$. For each quartet choose a site $a$. The signed edge vector
$$
 k_a=-e_{[a]}+e_{[Ra]}-e_{[RSa]}+e_{[Sa]}
$$
is a circulation in $J$. Delete the tree columns and form the $q$ by $t$ integer matrix $K$ from these rows. A different representative in a quartet only changes the row sign.

**Exact abelian test.** The abelianization of the native filled stabilizer is $\mathbb Z^t/K^{\mathsf T}K\mathbb Z^t$. In particular its order, interpreted as zero when it is infinite, is
$$
                   \det(K^{\mathsf T}K)
                =\sum_{\substack{I\subseteq\{1,\ldots,q\}\\ |I|=t}}
                        \det(K_I)^2 .
$$
For trivial abelianization there must be exactly $t$ nonzero quartet vectors. They form a unimodular basis of the integral cycle lattice. Conversely those conditions suffice for trivial abelianization. When $t\le1$ they suffice for the full group test, since the native presentation has at most one generator.

## Reading both sides of the matrix

Here $Q=SY=SPS$, so the $Q$-cycles are the $S$-translates of the $P$-cycles. In the $P$-splitting, $(X,R)$ generates $(P,R)$ and $(XSX^{-1},Y)$ generates $(P,S)$. In the $Q$-splitting, $(S,Y)$ generates $(S,P)$ and conjugation by $S$ takes $(R,Y^{-1}XY)$ to a generating pair for $(R,P)$. It identifies the two graphs, interchanging shores. All four pairs are planar under the two named tests: for the complementary pairs the cycle types of the two factors and product are the same as those on the opposite named chart up to permutation, and the orbit lists agree under the indicated identifications. Choose the same tree on both sides of the [two-tree presentation](two-cyclic-splittings-of-the-square-return-group.md).

The native word for the $Q$-return associated to a $P$-cycle is the ordered product around that cycle of the **based** four-edge walks
$$
 \kappa_a=e_{[a]}^{-1}e_{[Ra]}e_{[RSa]}^{-1}e_{[Sa]} .
$$
Indeed start at $i=Sa$ and write $Q=X^{-1}(XSX^{-1})XY$. Read from right to left, changing between the two pairs after each letter. The four successive seam edges, with signs $-,+,-,+$, occur at $Pa,XPa,(XSX^{-1})XPa,SPa$. Their $P$-cycles are exactly the four in $\kappa_{Pa}$. The endpoint is $SPa$, which starts the next step. Each of the four choices of the site of a quartet gives that same walk up to transport, cyclic permutation and inversion. Its abelian vector is $k_a$ at $a,RSa$ and $-k_a$ at $Ra,Sa$.

In the sum around one $P$-cycle $C$, the multiplicity with sign of each chosen quartet row is therefore minus its coefficient in column $C$. This holds with repeated visits and when a quartet meets one cycle several times. Deleting the same tree columns and tree returns gives exactly $-K^{\mathsf T}K$. Cauchy–Binet gives the claimed integer determinant, including the empty minor for $t=0$. If the sum is one it has exactly one nonzero summand. Choose that basis. Any nonzero extra row has a nonzero coefficient in at least one basis direction and can replace the corresponding row to make a second nonzero minor. This proves the assertion about all other rows. A zero circulation projects to zero on the cotree only when it is zero on every edge. A four-edge walk of the displayed alternating form with zero vector has an adjacent cancellation, allowing a cyclic change of start, and freely contracts.

Filling the quartet walks **individually** instead gives the other [commuting-involution model](two-commuting-involutions-and-one-long-cycle-for-every-sphere.md). On eight sites take $Ri=i\mathbin{\mathrm{xor}}1$, $Si=i\mathbin{\mathrm{xor}}2$, and $P$ in zero-based image notation $(6,3,4,5,2,7,0,1)$. The two connected splittings have graph rank one and the two quartet vectors in a cotree coordinate are $1,-1$. The individual walks generate the free group of rank one. The native rotation returns give the finite group of order two. The [checker](verify_klein_square_gram.py) computes the square stabilizer and the matrix over the integers separately.

For a one-vertex sphere the earlier coding by two connected charts can already have $q=t$. In its original dual presentation contracting a tree leaves $n+1$ generators and there are $n+1$ edge relators by Euler's formula. Splitting the vertex adds one vertex and one edge; each diagonal splitting a polygon adds one edge and one face. Consequently its final number of square rows equals its number of non-tree edges. A trivial individual-quartet presentation therefore has square unimodular $K$ on these particular inputs. This explains why the exact determinant by itself gives no general exponential estimate or native nonabelian sufficiency.
