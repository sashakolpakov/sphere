# Four cycle families of one permutation on a dihedral strip

Use the [nine-comparison mother](nine-permutation-comparisons-in-the-quaternion-mother.md), with shared triangle on rows 0,1,2 and the comparison of rows 3,4 omitted. Two transfers below keep the sheet multipliers constant. The second admits an arbitrary permutation of k intervals. All stabilizer statements concern the full nonabelian group.

## A cubic coset graph with two extra perfect matchings

Describe the five rows by matchings between two copies of the sheets, with the first matching used to identify the copies. Choose the two tip matchings pointwise from the actual edges of the three shared matchings. Every tip edge then occurs in a singleton comparison that identifies it with its chosen shared edge. After these identifications the group is exactly the group of the native cubic graph modulo the signed circuit words of the nine symmetric differences of matchings. A two-edge circuit between parallel edges is retained if the distinguished edges differ. This follows directly by projecting each original alternating return to the cubic graph. Conversely every remaining nontrivial symmetric-difference circuit occurs as such a return. The statement applies to multigraphs and to matchings chosen differently on every edge.

For a fixed three-sheet template take shared matchings i↦i, i↦i+1, i↦i+2 modulo three and tips i↦−i, i↦1−i. The cubic graph is K₃,₃. Each of its nine symmetric differences has one nontrivial circuit. Gauge to one the edges on row zero and column zero, and write a,b,c,d in row order on the remaining two-by-two subarray. Oriented cyclic words for the pairs in lexicographic order, omitting 34, are

    d b⁻¹ a,  a c⁻¹ d,  a c⁻¹ d b⁻¹,  a,
    c⁻¹ b,    c⁻¹,       b d⁻¹,
    b⁻¹,      d⁻¹ c.

Assigning arbitrary sheet permutations to these four entries defines a graph cover of the cubic core. Lift the five matchings by their prescribed physical edges. All singleton identifications still hold and circuits in the nine symmetric differences lift to their first returns in the free group of the template. With A=a, B=b, C=c, H=c⁻¹d b⁻¹ the preceding nine words become, up to cyclic conjugation or inversion,

    B, C, B⁻¹ C, C H, H B,     A, A H, A C H, A H B.

In this formula group products are composed as functions, rightmost first. The displayed gauge words can equivalently be read in this convention by taking monodromy with inverse oriented edge transports under left composition. The choice is uniform and does not alter the cyclic lists.

A transitive action of this four-generator free group of degree h gives a nine-comparison action of degree 3h with the same filled stabilizer. Forgetting the three blocks loses at most a polynomial factor: a connected rooted edge-coloured graph covering this fixed template has at most three projections with the root fixed, since the image of one vertex determines the rest by its named incident edges. If physical parallel edges coincide after lifting, their names are the three native colours and still determine continuation. Thus superexponentially many such gauge actions suffice.

## Eliminate five of the families before choosing A

Let the old letters act on Z/m × Z/2 by

    H(i,j) = (i+1,j),    B(i,j) = (−i,j),    C(i,j) = (δ−i,j+1).

The offset δ is arbitrary. The four words B,C,CH,HB act involutively. Their squares present the group (Z(H) × Z(W)) ⋊ C₂(B), with W=BC and B inverting both translations. Indeed B and C both invert H, so their product commutes with H. Conversely these give back precisely the four squares. Passing to this group preserves the filled stabilizer since all four square relations are already powers of first returns. The translations act transitively on the strip. The origin stabilizer is Λ⋊⟨B⟩ for the lattice Λ of translations acting trivially. The reflection classes of B,C,CH,HB comprise all four possibilities for the two translation coefficients modulo two. Hence every λB for λ in Λ is conjugate to one of the four, and is killed by the transported fixed return on the appropriate sheet. In particular B and all translations in Λ die. The fifth return family B⁻¹C lies in the old group and is consequently redundant after this step.

Add A as any permutation of the same 2m sheets. Collapse the connected old Schreier graph and its killed stabilizer. There is one independent arrow yₚ for A at each site p, no further old generators, and the four remaining families are read as follows. For q in {1,H,CH,HB} and every cycle of qA impose the product, in cycle order, of its yₚ. These are the full remaining relations. The collapse can also be obtained from the free-product normal form for the old group and the cyclic group on A. The number of identifications among strip permutations from simultaneous conjugacy is at most 2m for fixed old coordinates, since the old transitive action has centralizer of order at most its degree.

## Crossing the two lanes and permuting four-slot intervals

Write u(i)=i+1 and Rⱼ(i)=j−i. Let A be the involution matching (i,0) to (σ(i),1), and put f=R_(δ−1)σ. The A returns leave one generator xᵢ per column, with the opposite traversal carrying its inverse. For CH the rows are simply the positive cyclic products of xᵢ over the cycles of f. The H and HB families have a common rule: given p,b, impose for each cycle O of pb

    product in pb-order over i in O of xᵢ x_(b i)⁻¹.

Starting in lane zero, take a forward matching, follow the operation in lane one, take the reverse matching, and return in lane zero. This gives (p,b)=(u,f⁻¹u⁻¹f) for H and (R₁,f⁻¹R_(2δ−3)f) for HB. Lane-one starting cycles give no additional words for H or HB since each of their steps switches lanes. For CH the other lane gives the inverse relators.

Choose any integer D, set δ=2+2D and m=4k, and choose f(4i+t)=4F(i)+t for an arbitrary permutation F of Z/k and 0≤t<4. At slots t=1,2,3 the H two-step is fixed, forcing equality of x at consecutive slots of an interval. Denote their common generator by Xᵢ. At t=0 the resulting H rule on indices is still (u,F⁻¹u⁻¹F), now with u on Z/k. The CH rows become the cycle products for F. In the HB rule both reflections exchange t with 1−t modulo 4. Their two-step preserves each slot. The two remaining column rules are exactly

    (R₀, F⁻¹R_DF),    (R₋₁, F⁻¹R_(D−1)F),

one from t=0,1 and one from t=2,3. The repeated slot equations have the same projected words. Indeed the floor of (1−t)/4 is zero in the first pair and minus one in the second, whereas the floor of (2δ−3−t)/4 is larger by D. All these projected words, including those from the commutator, are imposed on the same k generators.

The input is a single arbitrary F, and the nine-comparison action degree is 24k. The original sphere transfer has a further constant multiplier. Hence it suffices to prove an unbounded log-count per k among F for which these explicit words normally generate the free group. The interval collapse alone does not establish that growth.

The [verification script](verify_dihedral_strip_returns.py) independently builds the three-by-three cover and reads the nine comparison cycles on its full sheets. The abelianizations modulo 2, 3 and 5 agree with the four projected rules on the tested permutations and offsets.

## Killing one parity before choosing its partner

Take k=2m with m odd and write u(i)=i+1 on Z/m. Fix an integer b with gcd(b+1,m)=1. For an arbitrary P in S_m put A=R_b P, B=R_b. Define the block permutation in the preceding section by

    F(2i) = 2A(i),    F(2i+1) = 2B(i)+1,    D = 4(b+1).

All generators at odd slots vanish. The full residual presentation has one generator Xᵢ per even slot. Its positive cyclic products are taken over the cycles of three permutations

    P,    u² P,    R_b P.

There is just one further difference family, using the displayed two-step rule with (p,q)=(R₀,P⁻¹ R₋₂ P). Thus the input retains every choice of P. The nine-comparison degree is 48m.

To see this, write d=D/2 and denote even and odd generators by Xᵢ and Yᵢ respectively. In the first reflection comparison, on odd slots the two maps are R₋₁ and B⁻¹ R_(d−1) B. They coincide because d=2(b+1). The singleton two-steps give Yᵢ=Y_(R₋₁ i). Meanwhile the positive B cycles give Y_(R_b i)=Yᵢ⁻¹ and kill the variable at the fixed point of R_b. The product of the two reflections translates by b+1 up to sign and is a full cycle. Every Y vanishes.

On the even slots the same reflection comparison uses R₀ and A⁻¹ R_d A=P⁻¹ R₋₂ P. The original positive row on the even slots uses A. For the translation comparison the even two-step induces u B⁻¹ u⁻¹ A=R_(b+2)A, with only the positive even letter surviving. On odd slots the two-step is A⁻¹ B, and the surviving letters are the inverses of the X at successive indices of this map. Invert the full word to obtain positive X in the cycles of B⁻¹ A. These give u²P and P, respectively. The last reflection comparison switches parity with each half step. Its even two-step is R₋₁ B⁻¹ R_(d−1) A=R_b A=P. The odd words are inverse cycles of the even words. This gives exactly the three positive families and one difference family above.

There is a verified passing stock before the two supplemental families are used. Let c count all cycles including fixed points. Whenever

    c(P) + c(u²P) = m+1,

the positive P and u²P words alone kill every X. Build a bipartite graph with one vertex per cycle in either family and one edge i between the cycles containing i. It is connected since (u²P)P⁻¹ is a full cycle on odd m. The displayed count says it is a tree. At a leaf the cycle product kills its single surviving letter. Remove it and iterate. In the circular order given by u² the permutations satisfying the count are the usual noncrossing permutations with reversed cyclic orientations on their blocks. Indeed the two cycle permutations specify a connected orientable one-face bipartite map; the displayed equality is the tree condition. Conversely the corners of a rooted plane bipartite tree read its two permutations and its ordered one-face tour, with the root edge fixing the cyclic labelling. Thus exactly the m-th Catalan number of labelled choices pass this way. A faster stock would require using the two remaining families, or finite residual groups with controlled order.

### Involutions preserving the axis pairs

Suppose in the last presentation that P is an involution commuting with R_b. The P and R_bP families then give X_(P i)=Xᵢ⁻¹ and X_(R_b i)=Xᵢ. There is exactly one free letter per four-site orbit of ⟨P,R_b⟩ after these two families. On two-site orbits either P or R_bP fixes both sites, since R_b on odd m has only one fixed point. Such sites are killed by their singleton returns. A one-site orbit also dies. On a four-site orbit the two displayed identifications give one unrestricted generator and its inverse.

Put V=u^(−b) and T=u^(b+2). In these generators the two remaining word families are the following.

* For each cycle of VT P, take the positive product of its Xᵢ in cycle order.
* For each cycle of V P T P, take the product of the factors Xᵢ X_(T P i) in cycle order.

Indeed R₀=V R_b, R₋₂=T⁻¹R_b and R_b inverts the translations. Thus R₀ P R₋₂ P=V P T P. In the mixed factor the variable at P R₋₂ P i equals the variable at P T P i by R_b symmetry and hence the inverse of the one at T P i. The two cyclic shifts V and T can be chosen to act in independent CRT coordinates: if m=pq is a product of odd coprime integers, take b≡0 modulo p and b≡−2 modulo q. Then gcd(b+1,m)=1, V translates only modulo q and T only modulo p.

For h four-site orbits a finite quotient requires h ≤ C₁+C₂, where C₁ counts the closed alternating components of the involutions S=R_(b+2) and J=R_bP, and C₂ counts those of R₀ and P R₋₂P. Indeed VT P=SJ and X_(J i)=Xᵢ⁻¹. On a path component J reverses the unique SJ-cycle. Its word cancels by reading the two halves in opposite order, with any J-fixed site already killed. On a closed component J exchanges the two cycles and reverses their order, giving opposite words. The same path and cycle argument applies to the difference words in the second family. Its two involutions have one fixed site apiece, hence C₂=(c(V P T P)−1)/2. In particular a necessary numerical test is

    2h ≤ c(VT P) + c(V P T P) − 1.

This test does not count any of the unverified involutions as passes.
