# An odd number of lists and one noncrossing permutation

In $\Gamma=A_4*_{C_3}S_3$ take the [nine comparisons](nine-permutation-comparisons-in-the-quaternion-mother.md). The following counting test permits an arbitrary number of copies of the **same** unknown matching between two lists. The matching letters are identical on all copies. There is only one set of cycle words left, with no condition on the lengths of those cycles. We use left permutations.

Choose $d\ge1$, $k=2d+1$, and an $m$-cycle $s$ on $[m]$. On $n=km$ sites use the full cycle $S$ with blocks
$$
       E_i,\ a_{i,d},\ldots,a_{i,1},\ b_{i,1},\ldots,b_{i,d}
$$
in the order of $s$ on $i$. Let $\alpha$ be a prefix of $S^{-1}$ in transposition length. For an arbitrary $\pi$ on $[m]$ form
$$
       V_\pi(E_i)=E_{s\pi i},\quad
       V_\pi(a_{i,j})=b_{\pi i,j},\quad V_\pi(b_{\pi i,j})=a_{i,j}.
$$
Label the steps from $E_i$ and $a_{i,j}$ by $g_i$, and the step from $b_{\pi i,j}$ by $g_i^{-1}$. Read the $V_\pi$ labels in walking order around each cycle of $\alpha V_\pi$.

The condition on the coefficients uses just a graph on $2m$ names $P_i,N_i$. Give slots the following input and output names.

| Slot $x$ | Input $I(x)$ | Output $O(x)$ |
|---|---|---|
| $E_i$ | $N_{s^{-1}i}$ | $P_i$ |
| $a_{i,j}$ | $P_i$ | $P_i$ |
| $b_{i,j}$ | $N_i$ | $N_i$ |

Join $I(x)$ to $O(\alpha x)$ for every $x$. **Require this graph to be connected.** With $s,d,m,\alpha$ fixed, let $F$ be the number of permutations $\pi$ whose cycle words present the trivial group on the $g_i$. Then
$$
                       S_{192n}\ \ge\ F/(2n\cdot96\cdot24\cdot192n).       \tag{1}
$$

## The Schreier action

Use two copies $W,B$ of the $n$ sites, with roles $0,\ldots,2d$. Identify $a_{i,j}$ with role $2j-2$, $b_{i,j}$ with $2j-1$ and $E_i$ with $2d$, always at index $i$. Define involutions $K,H$ exchanging $W$ with $B$ on the following pairs of adjacent roles within each index, leaving the unused role fixed on both shores.
$$
 K:\ (0,1),(2,3),\ldots,(2d-2,2d-1),\qquad
 H:\ (1,2),(3,4),\ldots,(2d-1,2d).
$$
For each role pair $(r,r')$ this means $W_r\leftrightarrow B_{r'}$ and $W_{r'}\leftrightarrow B_r$. The components on the two colours are paths. At index $i$, the path $P_i$ contains the even $W$ roles and the odd $B$ roles, with the remaining sites in $N_i$.

Complete just the maps $W\to B$ of $K,H$ to bijections $k_0,h_0$. On the missing role $2d$ take $k_0$ with transport $s^{-1}$, and on the missing role 0 take $h_0$ with identity transport. Directly $k_0^{-1}h_0=S$. Use the involution $L$ sending $B$ to $W$ by $\alpha k_0^{-1}$ and returning by its inverse. Contracting the $K,H$ paths in the graph of the three involutions gives exactly the stated coefficient graph. Thus the three generate a transitive action.

Finally $J$ exchanges $P_i,N_{\pi i}$ matching equal roles, so it commutes with $K,H$. It exchanges shores. Use comparison rows $1,L,J,K,H$ with only $K,H$ uncompared.

## Killing the coefficient subgroup

The single-row comparisons of $K,H,L$ with the identity collapse each two-cycle to a single unoriented edge, meaning the two transports are inverse. They kill each fixed loop. The two further comparisons $LK,LH$ kill exactly the words of the alternating circuits of the corresponding two colours. Indeed a path component gives backtracking, and the two opposite traversals of each alternating circuit give equivalent relations.

Write $a,b$ for the numbers of these circuits for $K,L$ and $H,L$. On $W$ the permutations $L k_0,L h_0$ are $\alpha,\alpha S$. Their cycles avoid the completed arrows on precisely the alternating circuits. There are just $m$ completed arrows for each. Since $c(\alpha)+c(\alpha S)=n+1$, this proves
$$
                      a+b\ \ge\ n+1-2m .
$$

The connected coefficient graph before contraction has $2n$ vertices and $n+2(n-m)$ edges. Select one edge of the colour $K$ on each $K,L$ circuit and one of $H$ on each $H,L$ circuit. Each selected edge belongs to exactly one of these relations, so all may be removed simultaneously while preserving connectivity. The displayed lower bound forces the remaining graph to be a tree. Thus the filled coefficient group is trivial, including over noncommuting labels. In a tree gauge all its transports can be set to one.

## The only surviving words

The identity comparison makes the labels on paired $J$ sites inverse. The $J,K$ and $J,H$ comparisons identify these labels along every $K,H$ path. For example, when $Kx\ne x$, the $KJ$ cycle at $x$ has length two, giving $w_x w_{JKx}=1$, or $w_x=w_{Kx}$. This uses commutation and the fact that $J$ takes the whole path to a different one. The endpoints fixed by $K$ give no further relation. This leaves exactly $m$ free letters, one $g_i$ on $P_i$ and its inverse on $N_{\pi i}$.

The final comparison is $LJ$. Its permutation on $W$ is $\alpha V_\pi$, with labels precisely as claimed. Its cycles on $B$ give the inverse words in reverse traversal, since each $L,J$ component is an alternating circuit. This proves the exact presentation. For the fixed coefficient action each simultaneous conjugacy class has at most $2n$ readings because a permutation centralizing a transitive group is determined by one image. Recover $\pi$ from $J$. Apply the nine-comparison inequality in degree $2n$ to obtain (1).

## An obstruction independent of the number of copies

In fact the following bound holds **for every prefix $\alpha$**, even without connectivity. Write
$$
            2g=m+1-c(\pi)-c(s\pi).
$$
The group on the $m$ letters has abelianization of dimension at least $g$ over every field. Thus $\pi\le s^{-1}$ is necessary and only Catalan many permutations can work across all choices of $\alpha$ and $d$ at fixed $s$.

To prove this let $P=V_\pi,\ Q=S^{-1} V_\pi,\ R=\alpha V_\pi$ with the common outgoing labels of $V_\pi$. The $P$ words abelianize to the $s\pi$ cycle sums, the other $dm$ pairs cancelling. For $Q$ the $a_{i,1}$ sites follow $\pi$. For each $i$, $E_i$ pairs with $b_{\pi i,d}$, and $a_{i,j}$ for $j>1$ pairs with $b_{\pi i,j-1}$. Again the labels on all pairs cancel. Thus
$$
             c(P)+c(Q)=2dm+c(s\pi)+c(\pi)=n+1-2g,
$$
and the combined $P,Q$ exponent rows have rank at most $m-2g$, since both families sum to the same vector.

Let $h,k'$ be the numbers of orbits for $(R,P)$ and $(R,Q)$. The two permutation cycle inequalities give
$$
 2c(R)+c(P)+c(Q)+c(\alpha)+c(\alpha S)\le 2n+2(h+k').
$$
Hence $c(R)\le h+k'-1+g$.

Make a bipartite graph on the two orbit lists with one edge per $R$-cycle joining its two containing orbits. It is connected since $P Q^{-1}=S$. At each vertex the sum of incident exponent rows is in the span of the $P,Q$ rows, by summing over that whole orbit. These dependencies have rank $h+k'-1$ on the formal edges by the incidence rank formula. Therefore the new rows contribute at most $g$ dimensions modulo the old ones, proving the bound.

[Check of the labels and the coefficient graph](verify_odd_lists.py)

## Two independent prefixes and arbitrary repetition counts

There is a different transfer that permits the missing $g$ dimensions. Allow an integer $d_i\ge0$ at each source, take $n=m+2\sum_i d_i$, and in block $i$ put the sites
$$
            E_i,\ a_{i,d_i},\ldots,a_{i,1},\
                         b_{i,1},\ldots,b_{i,d_{\pi^{-1}i}} .
$$
Thus each of the two lists can be empty independently. Keep $P=V_\pi,\ Q=S^{-1}V_\pi$ with exactly the same formulas as above, and choose **two** prefixes $\alpha,\beta\le S^{-1}$ independently. No coefficient graph condition is needed. Use these four systems on the $m$ letters with the indicated signed labels:
$$
            W(\pi;g),\quad W(s\pi;g),\quad W(\alpha P),\quad W(\beta P).
$$
Indeed in the [four positive comparisons](five-block-imprimitive-lifts-of-the-four-positive-cycle-systems.md#a-direct-four-side-table) take moving permutation $P^{-1}$ and fixed rows $1,S^{-1},\alpha,\beta$. The cyclic words of $P\alpha$ become those of $\alpha P$ on shifting from the inputs to the outputs of $\alpha$, using one free letter at the input of each $P$ step. The same holds for every row. The two-cycle words on the $a,b$ pairs of $P$ and the opposite pairs of $Q$ eliminate all letters outside $E$. In detail, for each $i$ the relations identify letters with alternating signs down the path
$$
 E_i,\ b_{\pi i,d_i},\ a_{i,d_i},\ldots,b_{\pi i,1},\ a_{i,1}.
$$

Here the last site is $E_i$ if $d_i=0$. The $Q$ action on those last sites is $\pi$ since each last site maps to the slot just before the $b$ list at $\pi i$. The $P$ action on the $E$ sites is $s\pi$. This proves the four-system formula without any commutation of letters.

With $m,n,s$ fixed, let $H$ count distinct $\pi$ passing for some choice of the $d_i,\alpha,\beta$ at that size. Use numerical order starting at $E_1$. Knowing which $m$ sites are the $E$ sites recovers $\pi$ from $P$ since their order is prescribed. Consequently
$$
                     H\le 96 n\binom{n}{m} S_{4n}.
$$
For uniform $d$ the binomial factor is unnecessary. The single-prefix rank bound above applies unchanged with $dm$ replaced by $\sum d_i$. In particular on any pass each of the two added systems must have rank exactly $g$ modulo the first two, with complementary images, over **every** field. The integral version is also exact. The first two row families are the incidence rows of the connected bipartite graph of cycles of $\pi,s\pi$, with one shore negated. They span a primitive sublattice, as witnessed by a tree minor. Thus on a pass the quotient lattice $\mathbb Z^{2g}$ is the direct sum of the two added images. Their rational ranks sum to $2g$ and the two images generate the whole lattice.
