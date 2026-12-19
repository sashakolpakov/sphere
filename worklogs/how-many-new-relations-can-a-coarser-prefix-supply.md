# How many new relations can a coarser prefix supply?

Use [the arbitrary-permutation transfer](reading-the-twisted-square-error-around-its-cycles.md) for the flag mother $\Gamma=A_4*_{C_3}S_3$. Compose rightmost first. Assume
$$
 Y\le K\le V,\quad Z\le V,\quad V\text{ full},\quad D^2=YDZ.
$$
Put
$$
 P=DY^{-1},\quad B=DZ^{-1},\quad S=ZY^{-1}=B^{-1}P,\quad
 T=KY^{-1},\quad C=DK^{-1}=PT^{-1}.
$$
Let $d$ be the number of orbits of $\langle P,B\rangle$ and $a$ the number for $\langle D,Y,Z\rangle$. Write $G_0$ for the square group on letters $x_i$ with rows
$$
                 u_i=x_i x_{Yi}^{-1}x_{D^{-1}Yi}^{-1}=1 .
$$
The transfer adds $W(C;x)$, one product around each $C$-cycle. Write $G_K$ for the result.

**Theorem.** Over any field the abelianization of $G_0$ has dimension at least $d-a$. The new words can remove **at most $d-a$ dimensions**. For an actual pass the abelianization of $G_0$ must therefore have exactly this dimension over every field. When the two necessary cycle equalities below hold, the full nonabelian test reduces to adding at most $d-a$ specified words to $G_0$. If $d=a$, then $G_K=G_0$ for every allowed $K$, even when the square group has nontrivial abelianization.

## Dependencies on the original rows

The identities $B=D^{-1}YD$ and $P=D^2ZD^{-2}$ follow from the square. Write $Q=D^{-1}Y$. The rows imply $x_{Yi}=x_{Qi}^{-1}x_i$, so the $P$ words telescope since $P(Yi)=YQ^{-1}i$. Also $x_{Bi}=x_{Di}x_{YDi}^{-1}$, so the $B$ words telescope since $DBi=YDi$.

Let $e_i$ denote the exponent row of $u_i$. For each orbit $O$ of $\langle P,B\rangle$,
$$
      \sum_{i\in D^{-1}O}e_i=-\sum_{j\in O} x_j
                     =\sum_{i\in DO}e_i
$$
in additive notation. This uses $D^{-1}O=Y^{-1}O$, $QDO=O$ and $YDO=DO$. The displayed dependencies have rank $d-a$. A linear combination with weights constant on each $O$ vanishes precisely when the weight function is also invariant under $D^2$. But $\langle P,B,D^2\rangle$ contains $Z$ and $S$, so also $Y$ and $D=PY$. Thus the kernel has dimension $a$. This proves the first lower bound.

## How the new cycles join two orbit partitions

Write $c$ for cycle count and $h,h'$ for the orbit counts of $(P,C)$ and $(B,C)$ respectively. Use a bipartite graph with these two orbit sets as vertices and one edge per $C$-cycle, joining its two containing orbits. Its number of connected components is $b$, the orbit count for $\langle P,B,T\rangle$, since $T=C^{-1}P$.

Let $l$ be the orbit count for $\langle K,Z\rangle$. Then
$$
                         d-b\ge a-l .                              \tag{2}
$$
Indeed adding $T$ to the $d$ components makes $d-b$ independent joins. After first coarsening to the $a$ components the same edges can make at most that many joins. The result of those joins is a coarsening of the $l$ components, since $K=TY$.

The common prefixes $K,Z$ give $c(K)+c(Z)+c(ZK^{-1})=n+2l$. For example, for two prefixes of $V$, the triangle inequality through $V$ proves the upper bound for the relative length needed in the transitive case. Apply this within each orbit, restricting both noncrossing partitions to its inherited cyclic order, and use the reverse bound from the cycle inequality. Thus
$$
 c(P)+c(B)+c(T)+c(ST^{-1})=2n+2l,
$$
since $c(P)=c(Z)$, $c(B)=c(Y)$, $c(T)=n-c(Y)+c(K)$ and $ST^{-1}=ZK^{-1}$.

For a permutation pair on $n$ names with $h$ orbits the sum of the two cycle counts and that of their relative permutation is at most $n+2h$, by the cycle inequality. Here the two bounds read
$$
\begin{aligned}
     c(P)+c(T)+c(C)&\le n+2h,\\
     c(B)+c(ST^{-1})+c(C)&\le n+2h'.
\end{aligned}
$$
Adding the two bounds gives
$$
                 c(C)\le h+h'-l.
$$

At each graph vertex the sum of the incident new words in the abelianization is already zero, by the corresponding $P$ or $B$ words. These vertex dependencies have rank $h+h'-b$ in the space indexing the new rows, by the incidence rank of a bipartite graph. Thus at most $c(C)-h-h'+b\le b-l\le d-a$ new independent conditions survive. Strictness in (2) or in either cycle inequality prevents a pass. All three must be equalities automatically if $d=a$ since the graph has nonnegative cycle rank.

## Which words to keep

Suppose both equalities hold. In every orbit of either pair, any one of its cycle words follows from all the others, in the noncommuting group. Here is the word argument for $(P,C)$. Use one copy of each $P$ word and the inverse of each $C$ word. Pair opposite letters of the same name. The graph of these words is connected in the orbit. Identifying start with end and end with start in each letter pair gives $c(P^{-1}C)$ corner classes counted locally, by tracing the two cyclic orders.

On $s$ names in that orbit, with $v$ words, concatenate along a spanning tree of the word graph, cancelling the opposite letters used for each join. The remaining $s-v+1$ pairs give a connected graph on the corner classes, since the joined boundary runs through the classes. Equivalently each cancellation joins the two cyclic lists, preserving the existing corner identifications. There are $s-v+2$ classes by cycle equality, so the remaining graph is a tree. The boundary freely reduces to the identity. Since joining words multiplies cyclic conjugates, each original word follows from the rest. The same argument applies to $(B,C)$.

Take any spanning forest of the bipartite graph above. Keep the $C$ words outside it. At a leaf of a tree of omitted edges the corresponding $P$ or $B$ words and the other incident $C$ words are already valid, recovering its missing word. Continue inward to recover them all. Exactly $b-l$ words were retained, which equals $d-a$ whenever (2) is tight.

## The first possible rank gain

Take $V=(0\,1\,2\,3\,4)$ and
$$
 Y=(0\,1)(2\,3),\quad Z=(0\,1\,3\,4),\quad
 D=(0\,1\,4\,2),\quad K=(0\,1\,2\,3).
$$
Then $M=1$, $P=(0\,4\,2\,3)$ and $B=(0\,2)(3\,4)$, so $d=2$. The original group is free on $x_3$ with $x_1=1$, $x_2=x_3^2$, $x_0=x_3^{-2}$ and $x_4=x_3^{-1}$. Now $C=(0\,3)(2\,4)$. Just the word $x_0 x_3$ kills that generator. The other added words are unnecessary.

## What this means for the five-cycle registrations

In the [factorial five-cycle stock](factorially-many-complete-cube-roots-with-a-free-return-group.md), $d=a=1$. To verify $d=1$, use the [nine-site substitution](a-nine-sheet-cube-and-square-lift-in-the-ternary-action.md). The coarse cycles of $P$ and $S$ are
$$
 \begin{aligned}
 P&:(0\,5\,3),(1\,2\,8\,7),(4\,6),\\
 S&:(0),(1),(2\,6),(3),(4\,8\,5\,7).
 \end{aligned}
$$
Because $P=D^2 Z D^{-2}$, all sites over $0,5,3$ lie on one $P$-cycle. Indeed the base $Z$-cycle $(2\,5\,8)$ has full copy return, a product of the sign switch and the positive clock up to inversion and cyclic order. Its image under the coarse $D^2$ is precisely that set. From every lift of 5 the $S$ arrows reach all lifts of 4, 8 and 7, and $P$ then reaches all remaining sites. Thus $\langle P,S\rangle=\langle P,B\rangle$ is transitive.

Consequently **every allowed coarsening leaves the free group of rank $4m/5$ unchanged** for those exact roots. A substitution exploiting this new system needs different roots or nonidentity $M$.

## Repeating the gain with arbitrary permutations on copies

Repeat the five-site $Y,Z$ on $m$ copies. Replace the seed $D$ by $D_t$, from any permutation $t$ on those copies. At a source with residue $r$ go to the old $D r$ with transport $t^{q_r}$, using
$$
                  (q_0,q_1,q_2,q_3,q_4)=(0,-1,-2,1,2).
$$
Every one of the $m!$ choices satisfies the square, since $q_i+q_{Di}=q_{Zi}$ on residues.

The original group on $5m$ letters is exactly free on the $m$ arrow labels of $t$. Indeed on the base the universal labels of $D$ are $z_i=x_{Di}$, the indicated powers of the one free generator. The universal substitution works in the wreath product of any group on $m$ copies. It gives all labels on the lifted square by assigning an arbitrary group element to each $t$ arrow and using the induced labelled powers, and the residue-3 arrows read back those elements.

Consequently, for **any** allowed $K$ on $5m$ sites, the new test is just to read every cycle of $D_t K^{-1}$ with labels on the $D_t$ steps obtained from the powers above. Indeed $x$ is the label of the $D_t$ arrow landing at the site, so the cyclic products agree. This leaves one arbitrary permutation and $m$ generators. The rank requirement is sharp for every $m$.

For example let $K_0$ repeat the displayed $K$ and take
$$
          K_*=\rho K_0,\qquad
          \rho=\prod_{i=0}^{m-2}(4_i\;0_{i+1}).
$$
In the full order concatenating the five-site copies, $K_*$ is consecutive on each block of its support. It extends $Y$ and is compatible with $Z$. On the letters $A_i=0_i$ and $B_i=4_i$ the labelled first return of $D_t K_*^{-1}$ is
$$
               (t^{-1}\text{ on }A,\ t\text{ on }B)\,\rho .
$$
Indeed the paths from 0 and 4 before the switch pass respectively through 3 and 2, giving total powers $1-2$ and $2-1$. The remaining fixed sites of residue 1 carry the identity. At $t=1$ the interior pairs thus identify successive letters of the free group, and a singleton kills the common letter. This kills all $m$ generators in one transitive coefficient action. It supplies a linear rank gain on $5m$ indices, or $30m$ tetrahedra.

For this particular $K_*$ no other $t$ passes. Each free generator occurs once positively and once negatively after the indicated simplifications. Hence at least $m+1$ cycles on $2m$ names are needed by abelianization. Only $A_0,B_{m-1}$ can be singletons, so both are fixed and all other cycles are pairs. The pair at $B_i$ implies $t^{-1}(i+1)-1=t^{-1}(i)$ for every $i<m-1$. Together with $t(0)=0$ this gives $t=1$. Different coefficients can leave powers of absolute value two in the words instead of the two opposite occurrences here.

[Ordered substitution and first-return checks](verify_coarser_prefix_gain.py)
