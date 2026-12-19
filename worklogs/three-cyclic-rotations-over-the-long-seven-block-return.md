# Three cyclic rotations over the long seven-block return

In the [seven-block Schreier table](seven-block-lifts-of-the-twisted-square.md), activate three base returns by taking $w=k=K=hP$ and requiring $K$ full and $|h|+|P|=|K|$. Use left permutations throughout. Suppose $P$ is a perfect matching, and name the sites $E_i,O_i$ with $P E_i=O_i$ for $1\le i\le m$. Take $h=(a,b)$ on the two banks. The long-return conditions become
$$
                  ab\text{ full},\qquad |a|+|b|=m-1.             \tag{1}
$$
Indeed $K^2|_E=ab$ and $|P|=m$. Thus the cycle-incidence graph of $a,b$ is a tree. These two nontrivial shorter returns have lengths $m-1,m$, while $K$ uses $2m-1$.

Take $s^3=1$ on the $m$ sheet names, put $c=s^{-1}b$ and $g=sa^{-1}$. Define the matching $L E_i=O_{g i}$ and put $H=h^{-1}L$. The numerical test for $H$ and its full based return group are respectively
$$
                 s a s^{-1}=c^2 a c,                              \tag{2}
$$
$$
 \left\langle x_i\ \middle|\ x_i=x_{ai}\,x_{a s i}\,x_{a c^{-1}s i}\,x_{c^{-2}s i}\right\rangle. \tag{3}
$$
In particular (3) maps onto $C_3$ by assigning all $x_i$ its generator. A family with **exact** group $C_3$ would qualify for [the finite group transfer](small-finite-groups-sphere-transfer.md). The original size is $84m$, the covered size $252m$. In the [flag stabilizer dictionary](mother-group-permutation-coordinates.md) finiteness gives zero rational first homology for the compact truncation. Duality gives $H_2(X,\partial X;\mathbb Q)=0$ and then $H_1(\partial X;\mathbb Q)=0$, so the uncoloured manifold count applies. For fixed coefficients the seven-block decoding loses at most $672m$ prior to passing to the cover. Each covered triangulation has at most $24(252m)$ possible generators of a deck group of order three.

## Reduction of the based returns

For $J=H^{-1}hH^2=H^{-1}LH$ set $C=HKH^{-1}$. The seven-block equation is $CLC^{-1}=P$. The two crossings of $C$ from $E,O$ respectively are $b^{-1}(ga)^2$ and $a^{-1}(g^{-1}b)^2$. Hence the single equation is
$$
              a^{-1}(g^{-1}b)^2g=b^{-1}(ga)^2.
$$
For $p=sbs^{-1}$, $q=s^{-1}bs$, substituting $g=sa^{-1}$ and $s^3=1$ gives $pb=aq^{-1}a^{-1}$. Since $pb=s^{-1}c^2$ and $q=cs$, this is (2).

The unsuppressed site letters $X_j$ satisfy, after reindexing the seven-block rows by $H^{-1}j$,
$$
 X_j=X_{H^{-1}j}^{-1} X_{K H^{-1}j} X_{K H^{-1} L j}^{-1}X_{H^{-1} L j}.
$$
The two rows of a matched pair have inverse right sides. Eliminate $X_{O_{g i}}=x_i^{-1}$ with $X_{E_i}=x_i$. The $E_i$ row reads $x_i=x_{ai}x_{aga i}x_{(g^{-1}b)^2g i}x_{g^{-1}bg i}$. The numerical equation rewrites its third index as $a b^{-1}s^2 i=a c^{-1}s i$ and the fourth as $(pb)^{-1}i=c^{-2}s i$, proving (3).

## Which choices survive the first returns

A quotient of (3) identifies $x_{ai}=x_i$. Reindexing by $j=si$ gives $x_j x_{c^{-1}j}x_{c^{-2}j}=1$. Comparing consecutive rows then identifies $x_{c^3j}=x_j$. In particular, if $c^3=1$ the full group has first Betti number at least $c(a)-c(c)$, where $c(v)$ denotes the number of cycles of $v$. Also $|c^3|\le2|a|=2(c(b)-1)$ follows directly by factoring $c^3=(c^2ac)(c^{-1}a^{-1}c)$.

Let $V=\langle b,p,q\rangle$, which $s$ normalizes. On each $V$-orbit assign a scalar $y_i$, and put $x_{ai}=y_i$. The last letter in (3) then agrees with its left side because $c^{-2}s=aqa^{-1}$. The three other letters read $y_i,y_{si},y_{s^{-1}i}$ because $b^{-1}s^{-1}=c^{-1}s$. Each 3-cycle of $s$ on the $V$-orbits thus supplies two independent rational characters by choosing the three scalars with sum zero. Independently, assign $y_i$ one generator of order three per joint $(b,s)$-orbit. The same substitution maps (3) onto the free product of these cyclic groups. Finiteness requires $V$ transitive: there must be only one joint orbit, and $s$ cannot permute three $V$-orbits in it.

For example, partition $m=4d$ sites into packets $\mathbb F_2^2$; let $b,p,q$ act by translations $(1,0),(1,1),(0,1)$ in each packet. Let $a$ be a single cycle on the $2d$ sites with first coordinate zero, commuting with $q$, and fix all the other sites. Such a cycle lists one representative of each $q$-pair and then their partners in the same order. The $b$-pairs join its sites to the fixed sites, giving (1). On packets take any permutation $\pi$ with $\pi^3=1$ and on the two coordinates use the linear map sending $(1,0)$ to $(1,1)$ and $(0,1)$ to $(1,0)$. Together they give $s$ with the stated conjugates and $pb=q=aq^{-1}a^{-1}$. For $3\mid d$ there are already $d!/(3^{d/3}(d/3)!)$ distinct choices having only triples. The first Betti number of every such return group is at least $2d/3$. The same lower rank holds if the arrows on packets also translate their targets while preserving $s^3=1$.

In fact the periodic quotient gives a necessary numerical window in every finite case. As $b=sc$ and $(s,c)$ is transitive, its permutation Euler inequality gives $c(s)+c(c)+c(b)\le m+2$. Thus $c(a)-c(c)\ge c(s)-1$ by (1). Identifying $x_{c^3i}=x_i$ in the periodic quotient costs at most $|c^3|$ ranks; in each $c$-cycle all remaining words are cyclic conjugates. Consequently
$$
          c(s)-1\le |c^3|\le 2|a|.
$$
More precisely the first Betti number is at least $o(a,c^3)-c(c)$, with $o$ the joint orbit count. In particular $c^3=1$ is impossible for a finite return group as soon as $m>3$, regardless of the order of $b$ or how many fixed points $b$ has.

More generally if $V$ is abelian and the group (3) is finite, its transitive $V$ acts regularly. Both $q$ and $a q a^{-1}=(pb)^{-1}$ commute with $b$. When $b$ has no fixed point, $\langle b,a^{-1}ba\rangle$ is transitive. To see this, take left and right copies of each $b$-cycle, with edges from the left copy containing $i$ to the right copy containing $ai$. Root the $(a,b)$ tree at a $b$-cycle. Every nonroot $b$-vertex has at least one child $a$-vertex since its degree is at least two. Starting from the leaves, follow the rotation there through each of its other incident $b$-vertices, whose two copies are already connected by induction. This joins the left and right copies of the parent $b$-vertex. The argument also joins the root copies. Now the whole graph is connected. A member of the simultaneous centralizer is determined by one site image, giving at most $m$ choices of $q$. Then $p=(aq^{-1}a^{-1})b^{-1}$ is known. The choices of $s$ with these cyclic conjugations form a subset of a coset of the centralizer of transitive $V$, of size at most $m$. If $b$ has a fixed point, its membership in the transitive abelian $V$ already gives $b=1$. Thus at fixed $(a,b)$ the finite cases with abelian $V$ have at most $m^2$ choices. This applies to every $b^2=1$: $pb=aq^{-1}a^{-1}$ is then involutive, so $p,b$ commute, and conjugating twice by $s$ gives all three commutations.

[Verification of (2), the reduced words, the packet assignments and the native seven-block square](verify_cyclic_long_return.py).

## Registering the cube cycles of a commutator

Put $U=c^{-1}ac$. One may start from $b,U$ and set $Q=bU b^{-1}U^{-1}$. The exact remaining tests for a candidate $c$ are
$$
 c^3=Q,\qquad (b c^{-1})^3=1,\qquad (U,c^{-1}b c)\text{ has a tree as its connected cycle-incidence graph}. \tag{4}
$$
Indeed $a=cUc^{-1}$ and $s=b c^{-1}$, so (2) is $bU b^{-1}=c^3 U$, and the final test is (1) conjugated by $c^{-1}$. Set $y_j=x_{cj}$. Substitution at $i=cj$ in (3) gives
$$
 y_j=y_{Uj}\,y_{U c^{-1}b j}\,y_{U c^{-2}b j}\,y_{Q^{-1}b j}. \tag{5}
$$
Let $r$ count the joint $(b,U)$-orbits. Assigning one common letter per such orbit yields a quotient of (5) with one positive triple relation for each orbit of $c$ on the $Q$-cycles. A $Q$-cycle kept individually gives the cube of its component letter. Three $Q$-cycles merged into a $c$-cycle give the product in cyclic order of their component letters. To see the order, the first letter on the right agrees with the left; putting $j'=b j$ leaves the letters at $c^{-1}j',c^{-2}j',j'$ in that order.

If exactly $t$ triples of $Q$-cycles are merged, the number of candidates up to simultaneous conjugacy is bounded by $C^m(1+t)^{O(t)}$. In particular achieving a superexponential family through (4) requires more than $O(m/\log m)$ such triples. Each $(b,U)$-orbit is a union of $Q$-cycles. The diagram on the $r$ components joined by the triples is connected because $a,b$ are transitive and belong to $\langle b,U,c\rangle$. Thus $r\le 1+2t$. The cycle-incidence graph of $(b,U)$ has $m$ edges and $c(b)+c(U)=m+1$ vertices by (1), so its total cycle rank is $r-1$. Encode spanning trees as an ordered list of rooted two-coloured plane trees with the remaining $2r-2$ edge ends marked in their corner orders; the list and marks cost $C^m$. Pair the marked ends in at most $(2r)^{r-1}$ ways. The recovered rotations give $b,U$ and hence $Q$. Mark the $3t$ participating $Q$-cycles by a bitmap; group and cyclically order them in at most $(3t)!$ ways. Within a triple of length-$\ell$ cycles the cube root has $\ell^2$ possible phase offsets, with the third forced by its cube. The product of these phase counts is exponential in $m$. A single unmerged $Q$-cycle admits at most one cube root acting on itself, since its centralizer there is cyclic. This proves the count. If $3$ does not divide the order of $c$, then $t=0$, $b,U$ form a tree, and $c$ is determined by $Q$.
