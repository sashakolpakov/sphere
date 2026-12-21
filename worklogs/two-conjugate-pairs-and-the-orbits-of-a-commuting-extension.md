# Two conjugate pairs and the orbits of a commuting extension

Use rightmost-first permutations and multiply labels in traversal order. Fix $F,Z$ on $n$ names, put $D=F^{-1}Z$ and assume
$$
             \langle F,Z\rangle\ \text{transitive},\qquad
             c(F)+c(Z)+c(D)=n+2 .                               \tag{1}
$$
Take a single unknown permutation $X$ such that
$$
                 Y=FXZ,\qquad XY=YX,\qquad W=YX^{-1}.
$$
Here we allow **all** joint orbits of the commuting pair. Give the $X,Y$ arrows at $i$ labels $x_i,x_{Zi}$ respectively. Require commutation with labels, that is,
$$
                     x_i x_{ZXi}=x_{Zi} x_{Yi}.                   \tag{2}
$$
For each joint orbit $O$ choose a primitive element $(u_O,v_O)$ in
$$
        \Lambda_O=\{(u,v)\in\mathbb Z^2:X^uY^v i=i\},\quad i\in O .
$$
The lattice is independent of $i$. Primitive means indivisible **in this lattice**. Set the label of $X^{u_O}Y^{v_O}$ at one site equal to one. By (2) changes of site conjugate this product. A pass requires the group on (2) and these extra words to be trivial.

This test contains [consecutive powers](consecutive-powers-on-individual-cycles-in-the-free-mother.md) with the vector $(d+1,-d)$, since it sets the labelled $X$ equal to the labelled $W^d$. It also includes $X,Y$ generating a noncyclic group on an orbit. Below we give an existence criterion on **any** prescribed commuting action if $D$ must be full, and a bound on the freedom in choosing $X$ at general $D$.

## Transfer in the free mother

For $s=\sum_O (|u_O|+|v_O|)$ the simultaneous classes of passing inputs, including the vectors, count at most
$$
                         C^{n+s} S_{16n+4s}.                     \tag{3}
$$
Use the [reflected commuting test](reflected-commuting-matchings-in-the-free-mother.md) in the free mother $F(t,p,q)$ with the six returns $t,p,q,pt,qt,qp^{-1}$. In its notation take two copies of the names, $Q$ exchanging them, and
$$
                V=Q(X\oplus X^{-1}),\qquad
                \sigma=Z\oplus F^{-1}.
$$
The plane count is $n+c(Z)+c(F)+c(F^{-1}Z)=2n+2$ and transitivity is (1). The two commuting actions $QV,Q\sigma^{-1}V\sigma$ are $X\oplus X^{-1},Y\oplus Y^{-1}$. Both $V$ and $\sigma^{-1}V\sigma$ exchange copies. So does $\sigma^{-1}V\sigma QV$. There are no fixed sites or half rows. Choose the first copy in every orbit pair. The square read there is exactly (2), and the primitive words are the stated ones. Marking the first copy costs at most $2^{2n}$, and recovers $X,F,Z$ from the three permutations. The reflected transfer gives (3). At fixed numerical $F,Z$ each class costs at most $n$ named solutions by transitivity.

## Two transitive pairs with the same product

Put
$$
         I=F^{-1}W=XZX^{-1},\qquad J=W^{-1}Z=Y^{-1}F^{-1}Y .
$$
Then $IJ=D$. Conversely given $IJ=D$, the numerical solutions with this pair are **all** the simultaneous isomorphisms
$$
                P:(Z,J)\longrightarrow (I,F^{-1}),\qquad
                X=PZ^{-1},\quad Y=FP .                             \tag{4}
$$
Indeed $P=XZ=F^{-1}Y$. For the converse, with $Y=FXZ$ the product equation $XZX^{-1}Y^{-1}F^{-1}Y=F^{-1}Z$ is equivalent by cancellation to commutation. This algebra also works over labelled permutations.

Write $r=\#\operatorname{Orb}(X,Y)$. If the abelianization after adding the $r$ words vanishes over even one field, $\langle I,J\rangle$ is transitive. To see this write $L_i$ for the additive left side of (2) minus its right side. The $r$ sums on joint orbits vanish identically. These span **all** row dependencies since there are only $r$ further words. For any $w$ invariant under $I,J$ we also have
$$
   -\sum_i w_i L_{Y^{-1}Zi}
      =\sum_i w_i(x_{Zi}-x_{ZJi}-x_{X^{-1}Ji}+x_{ZX^{-1}Ji})=0 .
$$
The first two terms cancel by $J$ and the last two by $J$ and $XZX^{-1}=I$. Thus $w_i=f_{Y^{-1}Zi}=f_{Ji}$ for some $X,Y$-invariant $f$. Invariance of $w$ under $J$ gives $w=f$. Now $w$ is invariant under $X,Y,Z$ and therefore constant by (1).

In particular $c(I)+c(J)+c(IJ)=n+2$ on one orbit. This extends the [two-pair argument for the twisted square](two-permutation-pairs-and-the-six-crossing-equations.md) to the full commutation equations with an arbitrary choice of primitive words.

## A presentation on cycle letters

If $\langle I,J\rangle$ is transitive then (2) has the following equivalent presentation, before adding any primitive words. Use letters $h_i$ constant on $D$ cycles, $a_i$ constant on $Z$ cycles and $b_i$ constant on $J$ cycles. Pin one $h$ to one. The rows and the readout are
$$
                 b_i=h_i a_i h_{Pi},\qquad x_i=a_i h_{Xi}.        \tag{5}
$$
Use this readout in every additional word.

In fact the labelled $I=XZX^{-1}$ and $J=Y^{-1}F^{-1}Y$ have identity products on every cycle and their product is bare $D$. Thus their increments at $i$ are $h_i^{-1}h_{Ii}$ and $h_i^{-1}h_{Ji}$ for unique normalized $h$. This is the [plane pair integration](compact-signed-turns-for-two-planar-pairs.md#plane-normalization) on $I,J^{-1}$, using $IJ$ as mixed step. Equivalently integrate along a spanning tree of the bipartite graph of their cycles. There are $c(D)-1$ edges outside the tree, and peeling the complementary tree of product cycles enforces every remaining equation. Since $D$ is bare, $h_{Di}=h_i$. Reading at $Xi$ for $I$ and at $i$ for $J$ gives
$$
      x_i^{-1}x_{Zi}=h_{Xi}^{-1}h_{XZi},\qquad
      x_{Zi}x_{ZJi}^{-1}=h_i^{-1}h_{Ji}.
$$
Hence $a_i=x_i h_{Xi}^{-1}$ and $b_i=h_i x_{Zi}$ are constant on the stated cycles, with exactly (5). The same identities in reverse recover (2). This works in arbitrary groups.

## The permutation of the $W$ cycles

Write
$$
 \ell=c(W),\qquad h=c(D),\qquad
 \mathcal B=\operatorname{Orb}(Z,W),\qquad b=|\mathcal B|.
$$
Here $\mathcal B=\operatorname{Orb}(Z,J)$. Let $\pi$ be the permutation of the $\ell$ cycles induced by $X$, also induced by $Y$. Its cycles correspond to the $r$ joint orbits. Form the bipartite multigraph $M$ on $\mathcal B$ and the joint orbits, with **one edge per $W$ cycle** between its two owners. This graph is connected by (1) since $\langle X,Y,Z\rangle$ contains $F$.

In (5) set all $h_i$ to one. This leaves exactly one free letter $z_B$ for each $B\in\mathcal B$ with both arrow labels at $i$ equal to $z_{B(i)}$. This quotient also follows directly from (2). For a joint orbit $O$ let $g_O$ be the length of its $\pi$ cycle. Read the word $U_O$ of the $z_B$ on those $g_O$ edges in $\pi$ order. The primitive word becomes
$$
                  U_O^{\,k_O},\qquad k_O=(u_O+v_O)/g_O.           \tag{6}
$$
Both positive steps advance by one, and the reverse steps read the inverse letter of the preceding edge. This proves the formula including negative exponents. In particular $k_O$ is integral.

Consequently a pass requires the $r$ by $b$ incidence count matrix of $M$, with row $O$ multiplied by $k_O$, to have column rank $b$ over every field. There must be a matching covering the $b$ vertices on the first shore. Put $e=\ell-2b+1$. Then
$$
                     0\le r-b\le e\le h-1 .                      \tag{7}
$$
The lower inequalities follow by rank and connectivity of $M$. The last follows by applying the cycle inequality to $Z,J^{-1}$ on $b$ orbits, since $ZJ^{-1}=W$ and $c(Z)+c(J)=n+2-h$.

## How much of a component matching is free?

At fixed $F,Z,W$, the number of distinct passing $X$, allowing any primitive vectors, is at most
$$
                          C^n e!.                               \tag{8}
$$
Indeed $X$ is an isomorphism $(Z,W)\to(I,W)$ and hence is fixed on a whole $B$ by one arrow there. Choose a matching in $M$ covering $\mathcal B$. Contract its $b$ edges. The resulting connected multigraph has cycle rank $\ell-b-r+1\le e$. Choose a spanning tree of it. For each edge outside the tree, put the component $B$ containing its $W$ cycle into a set of seeds. Give their target components explicitly. Selecting the sets of sources and targets costs $O(n)$ bits and the bijection costs at most $e!$ choices. Give one site image in each target for a fixed source site, with product of target sizes at most $2^n$.

For each unseeded $B$ mark the $W$ cycle $C_B$ selected by the matching, and mark **as a separate unordered set** the cycles $\pi(C_B)$. In each of the latter mark the image of the chosen origin of its source cycle. These marks cost $O(n)$ bits. To recover a component, start from $C_B$ and follow known inverse $\pi$ steps until reaching a marked target, counting the starting cycle too. If an inverse step is unknown before then, defer this component. The first marked target reached must be $\pi(C_B)$ since only one edge was selected at that joint orbit. The marked site determines the isomorphism on $B$.

To see that this recovers everything, a component only needs the other components incident to its matched orbit to be known. An edge from such a component to this orbit survived in the chosen tree if its source was unseeded. After contraction these dependencies among unseeded components have no directed cycle, including loops and opposite pairs, since they use distinct tree edges. Thus until completion at least one component can be recovered. No deletion order needs to be sent.

For fixed $F,Z$, one may first choose the connected pair $I,J$ up to conjugacy in at most $C^n$ ways by the [connected pair count](the-cube-determines-the-symmetric-cubic-extension.md#proof-of-the-component-estimate). Register $IJ$ against $D$ by matching the $h$ cycles and giving their shifts. This costs at most $h!2^n$ choices and determines $W=FI$. Thus the total number of passing $X$ at fixed coefficients is at most $C^n h!(h-1)!$. In particular $h=O(n/\log(2+n))$ gives an exponential count even with no bound on the chosen vectors, counting $X$ only. The coefficient pairs up to renaming themselves have exponential count.

## Exact construction with a full difference

**Theorem.** Given any two commuting permutations $X,Y$ on the same nonempty set, there are coefficients satisfying (1), with $D$ full, and primitive words giving a pass, if and only if
$$
                      c(YX^{-1})=2r-1 .                           \tag{9}
$$
One may take $Z$ to be a matching of $r-1$ pairs and use $s\le 3n$. For given coefficients satisfying (1) with $D$ full and $Y=FXZ$, the exact group test is that $M$ have a perfect matching and $|k_O|=1$ for every $O$.

For necessity use (7) at $h=1$. This gives $r=b,\ \ell=2b-1$, and $M$ is a tree. Moreover (5) already has all $h_i=1$ so (6) is the entire group test. The determinant of the unweighted incidence count matrix is zero if no perfect matching exists and $\pm1$ otherwise, since a tree has at most one perfect matching. Hence the stated conditions are necessary integrally. Conversely if they hold, contract the matching. Each remaining edge gives a dependency of the matched equation on another variable. The directed graph is acyclic since the contracted graph is a tree. Eliminate from a sink, using that its own letter occurs once with exponent $\pm1$. This kills the entire group.

For existence under (9) give orbit $O$ exactly $g_O-1$ children in a rooted tree of joint orbits. Such a tree exists since these nonnegative counts sum to $r-1$. For instance repeatedly remove a zero count and reduce a positive count by one, then restore the removed vertices in reverse. In each orbit designate one $W$ cycle and assign the other cycles bijectively to its children. Choose a site on every cycle. For each child exchange its designated site by $Z$ with the site assigned to it by its parent. Put $I=XZX^{-1}$ and $F=WI^{-1}$.

On the $\ell$ cycles of $W$ the $Z$ edges and their $\pi$ translates, the $I$ edges, form a tree together. Indeed in every child subtree all cycles are connected by induction. Each child then joins its assigned parent cycle to the **next** one under $\pi$, since both ends in the child belong to that connected subtree. These successive joins omit just the one out of the designated parent cycle, so connect all parent cycles. There are $2(r-1)=\ell-1$ edges in total. Therefore $I W^{-1} Z=D$ is full. Each transposition joins two current cycles, whether applied on the left or right. Likewise $c(F)=\ell-(r-1)=r$ and $c(Z)=n-r+1$. This proves (1), including transitivity since $D$ is full. The components in $\mathcal B$ consist of the designated root cycle and the paired cycles. Matching every orbit to the component of its designated cycle is a perfect matching in $M$.

Finally, if the $W$ cycles in $O$ have common length $l$, then $X^{g_O}$ acts on them as a rotation $W^a$ with the same $0\le a<l$ everywhere, by commutation. Use the lattice element
$$
                         (u_O,v_O)=(g_O+a,-a).
$$
Its coordinate sum is $g_O$, the least positive possible. This proves primitivity and gives $k_O=1$. Its cost $g_O+2a$ is at most $3|O|$. All steps are reversible at the level of the passing test.

In particular any single transitive $\mathbb Z^2$ action with $g$ cycles of $YX^{-1}$ admits such an extension by $g-1$ fixed sites for both generators. For translations on $C_p\times C_q$ along the two coordinates, this uses $\gcd(p,q)-1$ extra sites. The construction allows arbitrary orbit actions at linear cost. By (8) and the connected pair count the full-difference construction has only exponential inventory. For the general test a gain must allow more $D$ cycles, either through their registration or through the residual choices in (8).

[Checks of the coset permutations, labelled equations, recovery and construction](verify_commuting_orbit_trees.py)
