# Removing fixed sheets from the full-cycle barbell

Let \(X\) be the full clock and \(Y\) its second permutation. Functions compose rightmost first. Delete all fixed sites of a nonidentity \(Y\) to obtain a derangement \(y\) on \(n\) old sites with numerical successor \(x\). Write \(B\) for the sites \(b\) with a nonempty deleted run immediately before \(y(b)\). Put \(C=[n]\setminus B,\ g=x^{-1}y,\ f=g^{-1}\). The following tests depend only on \(y,C\).

* Scan each old slot \(k\) in cyclic order. Emit \(g(k)\) if \(k\in C\), then emit \(k\) if \(f(k)\notin C\). The page is planar exactly when \(y\) is reverse noncrossing in this edited order.
* The native group on a planar page has the presentation
  \[
  \langle h_j\ (j\in C)\mid h_j=a_{f(j)}^{-1}a_{f(y(j))}\ (j\in C)\rangle,
  \qquad a_i=h_i\ (i\in C),\quad a_i=1\ (i\notin C).
  \]
  Triviality gives an unmarked sphere on \(12d\) tetrahedra for expanded degree \(d\). Each unmarked sphere loses at most 576 conjugacy classes. [Full-cycle theorem and unmarked inverse](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md)

Extend \(x,y\) by fixed points on the new sites. For each used gap take the cycle consisting of its old successor followed by its new sites in clock order. Let \(D\) be the product of these cycles and \(V=y^{-1}Dy\). Now \(X=Dx,\ Y=y,\ T=X^{-1}Y=gV^{-1}\), and \(Z=T^{-1}YT=V f y g V^{-1}\).

The sites \(V f(j)\) carry \(y\) under \(Z\). All other sites are fixed under \(Z\) and can be dropped when testing noncrossing. If \(f(j)\in C\), then \(V f(j)=f(j)\), so \(j\) is read at that old slot. Otherwise \(V f(j)\) is the first new sheet before \(y f(j)=x(j)\), immediately after old slot \(j\). This gives the scan and shows that every label occurs once.

At index \(V i\) the native row reads \(h_{V f y g(i)}=h_{V i}h_{g(i)}\). For new \(i\) this gives \(h_i=1\). For old \(i\), \(h_{V i}\) reduces to \(a_i\), since \(V\) sends every member of \(B\) to a new site. Put \(i=f(j)\). For \(j\notin C\) the variable \(h_j\) occurs only on the left of its own row, so eliminate that variable and row. This gives the displayed nonabelian presentation for every choice of positive gap lengths.

With one insert per used gap, \(n\le d=n+|B|\le2n\). Deleting the fixed sites recovers \(y,C\) up to a cyclic choice of old origin. If \(P_n\) counts numbered pairs passing both tests, then
\[
                 P_n \le 576n\sum_{d=n}^{2n} S_{12d}.
\]
Thus unbounded \(\log P_n/n\) suffices. Conversely allowing longer gaps adds at most \(2^{O(d)}\) choices of lengths and origin at degree \(d\). The identity \(Y\) contributes one action class.

## Counting by the repeated variables inside cycles

Draw arrows from \(j\in C\) to \(f(j)\) and \(f(y(j))\) when the respective target belongs to \(C\), with signs minus and plus. Let \(b\) be the number of vertices with two incoming arrows **from their own strongly connected component**. For an absolute constant \(K\), all numbered planar pairs with vanishing mod-two abelianization and \(b\le r\) satisfy
\[
                            \#\{(y,C)\}\ \le\ K^n n^r.
\]
In particular sphere constructions with \(b=O(n/\log n)\) have exponential inventory. The cutoff applies even with many fixed sheets and many occurrences shared *between* components.

**Inverse.** Name the labels by their positions on the edited circle. Record the rooted reverse noncrossing permutation \(y\) on that circle, its Catalan inventory, and two bits per label giving membership in \(C\) and \(g(C)\). Root the old list of slots. Give each slot its emission length \(0,1,2\), and choose the start of the resulting visible list. All this data costs \(O(n)\) bits. The old slot \(H(u)\) of each \(u\notin g(C)\) is known from its emission. Each \(k\in C\) causes a moved token to be the first entry emitted at \(H(k)\). As soon as \(H(k)\) and \(H(y(k))\) are both known, that token can be returned to its old position, precisely the slot immediately before \(H(y(k))\). The two possible missing positions in this rule are the tokens moved by \(f(k)\) and \(f(y(k))\), respectively. Thus knowing the old positions of the tokens moved by a feedback vertex set starts a deterministic decoding of every position. The marked tokens can be indicated by one further bit per label, then their positions in increasing label order cost at most \(n\) choices apiece.

Over \(\mathbf F_2\) the relation matrix is \(I\) plus the adjacency matrix. Order the strongly connected components to make the matrix block triangular. Since the whole matrix is nonsingular, so is every diagonal block. Mark every vertex with two internal incoming arrows. Any remaining directed cycle would use all available internal incoming arrows at its vertices. In the original component no other vertex could reach that cycle, hence the component would consist exactly of the cycle. Its diagonal block, identity plus a cyclic shift, has the all-ones null vector. This contradiction proves that the marked vertices form a feedback vertex set. Their moved tokens are an admissible description of size \(b\). This proves the bound.

## Sparse rows and an arbitrary number of crossings

If \(C\cap y(C)=\varnothing\), each vertex has indegree at most one, because \(f\) is a bijection. Off the directed cycles, substitute the rows in reverse dependency order. Trees pointing out of a cycle disappear, and no outside path can enter a cycle vertex already using its unique incoming arrow. Each cycle therefore gives one free factor, infinite cyclic for positive sign product and cyclic of order two for negative product. In particular a sphere in this sector requires an acyclic dependency graph. More generally the inverse above gives an exponential bound for *every* planar pair with acyclic dependencies, regardless of overlap.

For an explicit family take \(n=4m\) and \(y=(0\,2)(1\,3)\) independently on each successive quartet, shifting the entries by four on each subsequent quartet. Retain only the first site in each quartet. The unedited matching has genus \(m\): \(y\) has \(2m\) cycles and \(yx\) is one cycle, traversing relative sites \(0,3,2,1\) up to cyclic order across the packets. More explicitly the walk from \(0_i\) is \(0_i,3_i,2_{i+1},1_{i+1},0_{i+1}\). The edited order on every quartet is \(1,0,2,3\). Its two nested or adjacent pairs give a planar page. Neither target of a retained height lies in \(C\), so all generators die. One insert per used gap gives spheres of degree \(7m\). This shows why planarity of the original matching cannot be assumed in the count.

The [checker](verify_fixed_bead_reduction.py) compares both signed occurrences in every reduced row with the expanded permutations, checks equality of the two page genera, and reconstructs the old order from the marked edited page whenever the binary rank is full, for every derangement and subset through six old sites. It also checks the crossing-packet formulas through fourteen packets.
