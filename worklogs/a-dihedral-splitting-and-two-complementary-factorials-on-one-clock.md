# A dihedral splitting and two complementary factorials on one clock

Use the [perfect matching reduction](one-perfect-matching-on-the-full-cubic-clock.md) in the cubic mother $\Lambda=S_3*_{C_2}S_3$. Put $n=2k>0$ and
$$
 L=(0\,1\,\ldots\,n-1),\quad Z=ML,\quad Y=LML^{-1},\quad W=YZ.
$$
Count **numbered** perfect matchings $M$ satisfying $c(Z)+c(W)=k+2$ and the stabilizer test. Write
$$
 r=k+1-c(Z)=c(W)-1,\qquad
 b=\#\operatorname{Orb}(M,W),\qquad h=\#\operatorname{Orb}(M,Y).
$$
Then $h\ge b$. At given $k,r,b,h$ the number is bounded by
$$
             C^{2k}\min\{r!,\ (k-r+b-h)!\}.                         \tag{1}
$$
Already full binary rank of the signed stabilizer rows suffices in place of the group test. In particular after summing over $b,h$ the second factorial can be taken to be $(k-r)!=(c(Z)-1)!$. Thus **both extremes** $r=O(k/\log(2k))$ and $k-r=O(k/\log(2k))$ have exponential inventories. The second estimate applies to arbitrary cycle lengths of $Z$. The first factorial is the [interlacement rank estimate](the-successor-matrix-and-signed-interlacement-on-the-cubic-clock.md#a-counting-consequence).

## The index-six subgroup after the matching relation

In the [index-six subgroup](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md#one-unknown-permutation), use function products throughout, including in the abstract group. In these conventions the presentation is
$$
     \langle l,y,z\mid l^2=ylz\rangle
$$
and the three return classes up to conjugacy and inversion are $y,z,y^{-1}z$. Here $z$ denotes the inverse of the generator called $c$ in the linked calculation. Put $m=lz^{-1}$, so $y=lml^{-1}$. The relation $y^2=1$ already holds in the permutation image and all its conjugates are killed by the returns. Equivalently impose $m^2=1$. Now $w=yz$ is the third return. The remaining relation can be written
$$
                 w m w^{-1}=y m y m y=(y m)^3 m.                    \tag{2}
$$
Indeed $l=mz$ gives $z m z^{-1}=m y m$, and $z=yw$ gives (2). These substitutions reverse.

Consequently the quotient of the index-six group is $U*_{J} V$ with
$$
 U=\langle m,w\mid m^2=1\rangle,\qquad
 V=\langle m,y\mid m^2=y^2=1\rangle,\qquad
 J=\langle m,e\rangle,\quad e=w m w^{-1}=(y m)^3m .
$$
The two reflections generate an infinite dihedral subgroup by free reduction in $U$ and by the infinite order of $(ym)^3$ in $V$. The index in $V$ is three. Compare the [two-return dihedral splitting](exponential-count-when-one-short-native-return-is-an-involution.md). Here $z=yw$ uses **both** factors, so its cycles can kill generators carried by the graph of orbits.


## A binary dimension calculation

Put $E=WMW^{-1}$ and $t=\#\operatorname{Orb}(M,E)$. Each of these $J$-orbits is an alternating circuit of two perfect matchings, including the possible two-site circuit. Make the bipartite graph with $U$- and $V$-orbits as vertices and $J$-orbits as edges. It is connected since the actions together contain $L$. Its cycle rank is
$$
                      d=t-b-h+1 .
$$

Work with binary labels on generator arrows, summing along paths and allowing changes by differences of site potentials. Give $W$-arrows label zero. Give each $M$ pair a variable $\mu_i=\mu_{Mi}$. On $V$ require all labels to be differences of one potential $f$, so $Y$ has label $f_i+f_{Yi}$. The equations that the two factors induce the same labels on $J$ are precisely
$$
          f_i+f_{Mi}=\mu_i,\qquad f_i+f_{Ei}=\mu_{W^{-1}i}.         \tag{3}
$$
They ensure that (2) holds with labels. Summing around each alternating circuit gives the sole compatibility condition there. In the $t$ equations on $\mu$, a variable for a pair $i,Mi$ occurs once on its own $J$-orbit and once on the orbit containing $Wi,WMi$, cancelling if they coincide. Thus this is a binary incidence matrix. Its graph has $b$ components since connecting the $J$-orbits across all $W$ steps gives precisely the $U$-orbits. Its rank is $t-b$.

There are therefore $k-t+b$ dimensions of $\mu$, with $t$ more dimensions for $f$. Forgetting $f$ loses $h$ dimensions, the constants on $V$-orbits. Potentials preserving the zero $W$ labels are constant on its cycles, and all their differences belong to our label space. Quotienting by them loses $c(W)-1$ dimensions by transitivity. The resulting dimension is
$$
         k+b-h-c(W)+1=q+d,\qquad q=k-c(W)-t+2b .                    \tag{4}
$$

The returns of $y,w$ have zero sums already. The returns of $z=yw$ give at most $c(Z)-1$ independent equations, since their total uses each directed $Y$ arrow once and the two directions of a pair cancel. No label class can survive them on a pass. Indeed zero sums around all $Y,W,Z$ cycles allow a potential making all coefficient arrows zero by the [index-six calculation](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md#one-unknown-permutation). Now the labels on $L$ satisfy the additive square rows, so full binary rank sets them all to zero, and $M=LZ^{-1}$ has zero labels too. Therefore
$$
              q+d\le c(Z)-1=k+1-c(W),
$$
which by (4) is exactly $b\le h$.


## Reading the $U$-orbits

In one $U$-orbit take the cycles of $W$ as ordered vertices and the $M$-pairs as edges. At slot $i$ distinguish a before and an after flag, denoted $i^-,i^+$. Pair $i^+$ with $(Wi)^-$ at each corner. Across an edge pair $i^\pm$ with $(Mi)^\pm$, preserving the sign. These two matchings of flags form circuits. On the minus flags they give the alternating circuits of $M$ and $WMW^{-1}$, by tracing across one corner, one plus edge and one corner back. Hence the number of circuits in the orbit is its number of incident $J$-orbits.

If the orbit has $a$ edges, $v$ ordered vertices and $f$ circuits, put $q_u=a-v-f+2$. It has a rooted description with at most $C^{2a}q_u!$ choices. Here is the deletion argument including the sign convention.

* Hold a spanning tree of the ordered vertices. The adjacencies of the flag circuits across all edges form a connected graph, since connecting the two flags at every slot lets us move around every vertex and across every edge. Any cut in this graph uses an even number of incident ends at each ordered vertex. Indeed the circuit side changes an even number of times on going around the vertex, since corner pairs never change side. Such a nonempty cut cannot be supported on the held tree.
* Thus among the remaining edges choose a tree connecting the $f$ circuits. Delete its edges in any order. At either end of a deleted edge splice the before and after flags together, bypassing the slot. This merges the two different circuits incident with the edge. At each step the current circuits correspond to the components of the deleted forest. There remains one circuit, the held tree and exactly $q_u\ge0$ additional edges. An isolated ordered vertex with all slots bypassed carries one empty circuit.
* Record the ordered tree and all end positions, distinguishing additional and deleted ends. This costs exponentially many choices by ordered tree traversal, including a starting corner and any marked slot. Pair the $2q_u$ additional ends in at most $(2q_u-1)!!\le 2^{q_u} q_u!$ ways with the empty pairing counted once. Now follow the single circuit, retaining the bypassed slots as marks. The deleted pairs are noncrossing in this order. In reverse, every insertion must split a circuit, leaving the two intervening intervals of marks on separate circuits. All later pairs have their marks together on one circuit. Thus a Catalan code recovers every deleted pair, even when some intervening intervals are read backwards. In the empty case the marks are just the slots around the isolated vertex.

Summing $q_u$ gives $q$ in (4). Multiplying the factorial costs gives at most $q!$.


## Assembling the action

Each $V$-orbit is an alternating polygon for $M,Y$, determined up to rooting by its even size. An orbit with $2s$ sites meets $\gcd(3,s)$ orbits of $J$, by (2). In both types of vertex record a local root gives a deterministic enumeration of sites, hence a linear order of all incident $J$-orbits. Use those orders on the bipartite graph of rank $d$. Root it and open the edges outside a spanning tree into marked ends. The ordered tree with the positions of the ends and starts of local orders costs exponentially many choices. Pair the $d$ ends on each side in $d!$ ways.

Supply the local records in this traversal order. Sizes and allocations of the $q_u$ cost exponentially many choices by compositions. At each graph edge identify its two copies of the $J$-orbit. An equivariant identification is determined by the image of one site because $J$ is transitive there. The product of the orbit sizes is at most $2^n$ as they sum to $n$. This recovers $M,W,Y$ on the same sites and therefore $L=MYW$. Mark the origin to recover the numerical order. The total cost is at most $C^n q!d!\le C^n(q+d)!$, proving (1).

In particular the remaining range for superexponential growth requires both $r$ and $q+d$ to exceed every constant multiple of $k/\log(2k)$ along some sequence. Neither the full-cycle constraint nor the argument in (3) gives an exponential count in the middle range.

## An extra saving from the degree-one vertices

Write $h_3$ for the number of degree-three $V$-vertices and $h_1=h-h_3$ for the number of degree-one $V$-vertices. If the signed stabilizer rows have full rank over both $\mathbb F_2$ and $\mathbb F_3$, the second factorial in (1) improves to
$$
                 \bigl(k-r-\max\{h-b,\,h_1-1\}\bigr)! .              \tag{5}
$$
In particular this applies to every pass. The improvement is strict at the level of the factorial argument whenever $b>h_3+1$.

Use labels over $\mathbb F_3$, with the label on the reverse of an arrow equal to the negative of its forward label. On $U$ keep the $W$ labels zero and give each $M$-pair one variable $\mu_i=-\mu_{Mi}$. On each $V$-polygon allow a period $\lambda_v$ around its alternating $M,Y$ circuit. Realize this by giving one directed $Y$-edge label $\lambda_v$ in the circuit orientation, its reverse label $-\lambda_v$, and all other edges zero. Add the differences of an arbitrary site potential $f$. This works also for a polygon on two sites, where the $M$-edge and $Y$-edge are distinct generator edges.

On a $J$-orbit the two labels on its $M,E$ edges can be made equal by this potential exactly when their sums around its alternating circuit agree. There is then one free potential constant on that orbit. In a $V$-polygon on $2s$ sites there are $g=\gcd(3,s)$ such orbits. A circuit on any one reads $(em)^{s/g}=(ym)^{3s/g}$ up to basepoint and orientation. Its $V$ period is therefore $\pm(3/g)\lambda_v$. In particular, the entire period column of a degree-one $V$-vertex vanishes modulo three.

Let $A\mu=C\lambda$ be these $t$ period equations, and set $\rho=\operatorname{rank}[A\ C]$. The kernel has dimension $k+h-\rho$. Choosing compatible potentials adds $t$ dimensions. Passing to the actual labels forgets exactly $h$ constants because the labels determine $\mu$ on the $M$-pairs and recover $\lambda_v$ as the sum around each $V$-polygon. Then global changes of site potential preserving the zero $W$ labels remove $c(W)-1$ dimensions. Hence the label classes killing the $y,w$ returns constructed this way have dimension
$$
                        k-c(W)+1+t-\rho.
$$
The $z$ returns impose at most $c(Z)-1=k-c(W)+1$ further constraints, since their total uses each directed $Y$-edge once and opposite arrows cancel. As in (4), any remaining class can be gauged to zero on the coefficients and is then a ternary solution of the signed stabilizer rows. Full ternary rank therefore forces $\rho=t$.

The left kernel of $A$ has one dimension for each $U$-vertex whose graph of $W$-cycles and $M$-pairs is bipartite. To see this, orient every alternating $J$-circuit and set $\epsilon_i=+1$ if its $M$-step departs at $i$, and $-1$ if it arrives there. Its $E$-step has the opposite sign. A vector $a$ on $J$-orbits is in the left kernel exactly when
$$
                 \epsilon_i a_{[i]}=\epsilon_{Wi}a_{[Wi]}
$$
for each $M$-pair, where $[i]$ denotes the $J$-orbit of $i$. Indeed the $M$ label out of $i$ occurs also as the $E$ label out of $Wi$. Thus $u_i=\epsilon_i a_{[i]}$ is constant under $W$ and negated by $M$. Conversely, every such $u$ is negated by $E=WMW^{-1}$, so $u_i/\epsilon_i$ is constant on $J$-orbits and gives a left kernel vector. Such a function has one parameter on a bipartite component and is zero otherwise, as $2\ne0$ in the field.

Only the $h_3$ trivalent period columns can remove this left kernel. Since $\rho=t$, at least $b-h_3$ of the $U$-vertices consequently have a nonbipartite graph. Each such vertex has $q_u\ge1$. Indeed its block of $A$ has full row rank $f$ on its $a$ edge variables. Differences of potentials on its $v$ ordered vertices give $v-1$ independent vectors of $\ker A$ because they are exact labels with all $W$ labels zero. Hence $a-f\ge v-1$, giving $q_u=a-v-f+2\ge1$.

Keep the local product $\prod_u q_u!$ in the encoding. If $j\ge1$ of the $q_u$ are positive this product is at most $(q-j+1)!$, by repeatedly using $a!b!\le(a+b-1)!$ for positive integers $a,b$. The case $j=0$ contributes one. Taking $j\ge b-h_3$ and multiplying by the assembly cost $d!$ gives a factorial argument at most $q+d-\max(0,b-h_3-1)$. Substituting $q+d=k-r+b-h$ gives (5).

[Checks of the labelled equations, factor orbits and flag circuit deletion](verify_complementary_clock_factorials.py)
