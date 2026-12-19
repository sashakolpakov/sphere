# The cycle presentation and Gram determinant in the dihedral action

Take the [eight-site construction in the cubic mother](dihedral-packets-with-one-open-return-in-the-cubic-mother.md). Its two transitive pairs $(F,P),(F,L)$ satisfy the permutation Euler equality. The alternating $L,P$ circuits are octagons. Let $k$ count these packets, $t+1=c(F)$, $f(i)$ be the $F$-cycle of $i$, and $f_0=f(h)$ be the chosen root. Write $u_i$ for $u_{f(i)}$, **one letter for the entire cycle**, and set $u_{f_0}=1$.

From $i$ take eight sites in order, stepping by $L,P,L,P,\ldots$. Call their alternating product of $u$ letters with signs $+,-,+,-,+,-,+,-$ the word $D_i(u)$. For each nonroot cycle $f=(i_1,\ldots,i_s)$ in forward $F$ order use just the relation
$$
                     D_{i_s}(u)\cdots D_{i_1}(u)=1 .                 \tag{1}
$$
**These $t$ words on $t$ letters present the exact stabilizer quotient of the connected construction.** No condition on $k$ relative to $t$ is needed. In particular the $t=0$ case always passes. Each packet whose alternating cycle word freely cancels may be omitted from (1).

Number each octagon from $0$ to $7$ starting along $L$. Let $\epsilon_i$ be $+1$ at even positions and $-1$ at odd positions. Define
$$
                M_{fQ}=\sum_{i\in f\cap Q}\epsilon_i
                   \qquad(f\ne f_0,\ Q\text{ a packet}).
$$
The matrix of (1) on abelianizing is precisely $MM^T$. On any pass, exactly $t$ columns of $M$ are nonzero and they form a unimodular matrix. Given the two charts restricted to those packets with their common names, the entire record has at most $C^{8k}$ reconstructions up to renaming, for an absolute $C$. Thus the possible factorial growth is confined to the square unimodular case at the level of the incidence test.

## The two identities inside a packet

Keep the notation $v_i,d_i$ of the eight-site calculation, with $d_i$ the alternating word on its original letters $g$. The normalized group may use the relations $v_{Fi}=d_i v_i$ at **all** sites and $v_h=1$, since the omitted relation follows from the others by the $(F,P)$ calculation. Put
$$
                 T=PL,\qquad B_i=v_i v_{Li}^{-1}.
$$
The following identities hold already as words in the original free group.
$$
 \begin{aligned}
 d_{Pi}&=d_i^{-1},\qquad d_{Ti}=B_i^{-1}d_i B_i,\\
 B_i B_{Ti} B_{T^2 i} B_{T^3 i}&=d_i^{-3}.                         \tag{2}
 \end{aligned}
$$
Indeed the first reverses the alternating word. The product $B_i$ reads the last six letters of $d_i$ in reverse order with signs reversed. Conjugating by it as displayed rotates the first two letters to the end. Four such six-step paths read three reversed circuits.

Conversely, values of all $v$ and $d$ satisfying (2) come from unique original $g$ values. On a packet the seven $v$-edges omitting any one edge form a tree in the step-three circuit. Their words together with one based $d$ form a free basis by the [packet change of basis](dihedral-packets-with-one-open-return-in-the-cubic-mother.md#the-packet-calculation). The last equation fixes the eighth $v$, and the first line propagates that based $d$ to all sites.


## Integrating on the second chart

We use this elementary fact for a connected pair $(F,L)$ at Euler equality with $L$ a perfect matching. Suppose $p_{Li}=p_i^{-1}$ and the ordered product of the $p_i$ around each $F$-cycle is one. Then there are unique values $a_i$, with $a_h=1$, satisfying
$$
                      a_{Fi}=a_{Li}=a_i p_i .                       \tag{3}
$$
In particular $a_{FLi}=a_i$. For a left multiplier $p_i a_i$ the same statement uses reversed products, by inversion. To see existence, label the $F$ and $L$ arrows out of $i$ by $p_i$. The $F$ and $L$ circuit products vanish by assumption and two steps $L,F$ have product one. Apply the [two-tree elimination on the coefficient graph](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md#one-unknown-permutation). More explicitly, set a spanning tree of arrows to one by site potentials. Each remaining arrow has two incidences in the circuit words for $F,L,(FL)^{-1}$. These arrows form a tree on the words. Indeed the full word adjacency graph is connected by transitivity, and a cut using only the original spanning tree would be an even subgraph of that tree by summing the words modulo two. The edge count follows from Euler equality. Leaf elimination now sets every remaining label to one. Connectivity gives uniqueness.

In the normalized group $p_i=v_i^{-1}d_i v_i=v_i^{-1}v_{Fi}$ has the required cycle products by telescoping. The first line of (2) gives $p_{Li}=p_i^{-1}$. Use (3) and write
$$
                  v_i=u_i a_i .
$$
Indeed $v_i a_i^{-1}$ is constant around each $F$-cycle, with root value one. For $c_i=u_i u_{Li}^{-1}$ this implies
$$
        B_i=d_i^{-1}c_i,\qquad
        d_{Ti}=c_i^{-1}d_i c_i,\qquad
        B_i B_{Ti} B_{T^2 i} B_{T^3 i}
             =d_i^{-4}c_i c_{Ti}c_{T^2 i}c_{T^3 i}.
$$
Comparing with $d_i^{-3}$ in (2) yields $d_i=D_i(u)$ exactly. Thus the $F$-cycle equations give (1).


## Reverse substitution

Start with the letters $u$ subject to (1), and set $d_i=D_i(u)$. Direct rotation gives $d_{Pi}=d_i^{-1}$ and $d_{Ti}=c_i^{-1}d_i c_i$. The reversed product around the root is also one. This is the same $(F,P)$ elimination as for the omitted edge, applied to the inverse pairs $d_i,d_{Pi}$.

Set $b_i=u_i^{-1}d_i u_i$. Then $b_{Li}=b_i^{-1}$ by the two word identities. Reversed products of $b$ around $F$-cycles vanish since $u$ is constant there. Use the left multiplier version of (3) to obtain
$$
                    a_{Fi}=a_{Li}=b_i a_i,\qquad a_h=1 .
$$
Set $v_i=u_i a_i$. Then $v_{Fi}=d_i v_i$, $v_h=1$ and $B_i=d_i^{-1}c_i$. The four-factor product is $d_i^{-4}D_i(u)=d_i^{-3}$, so (2) holds. Recover $g$ by the packet basis. The two integrations agree in either direction since $a_i(v_i^{-1}d_i v_i)=b_i a_i$ and the initial value is fixed. All the operations are word substitutions along fixed paths. This proves the group isomorphism.

## The determinant and deletion of surplus packets

At a site $i$ of packet $Q$, the exponent vector of $D_i$ is $\epsilon_i$ times column $Q$ of $M$. Summing along (1) therefore gives $MM^T$. Consequently the absolute determinant of the square abelian presentation is
$$
                  \det(MM^T)=
                  \sum_{|S|=t}\det(M_{:,S})^2 .                       \tag{4}
$$
If $t>k$ the sum is zero. On a pass it equals one. Hence there is a unique basis of $t$ columns, with determinant $\pm1$. Every other column vanishes, since replacing any one basis column by it gives determinant zero. Conversely this condition suffices for trivial abelianization.

Call the basis packets active. Suppose $t>0$. Both charts stay connected after taking the first return of $F$ to the active sites and retaining just the active pairs of $P,L$. Indeed restore the root row of $M$. Each active column is a sum of four signed edge incidence vectors of the corresponding $P$-pairs, since each pair joins a positive and a negative site. The same holds with $L$. The columns span all zero-sum vectors on the $t+1$ vertices, forcing both active graphs to be connected. This also proves that every original $F$-cycle retains a site. In fact, choosing $P$ or $L$ independently per active packet, multilinearity of the determinant gives a spanning tree using one edge from each chosen set of four. Some term is nonzero and a nonsingular reduced incidence matrix on $t$ edges is a tree.


Deleting the remaining edges of either chart preserves Euler equality. To see this, delete one pair at a time. The vertices stay connected and nonempty. The number of product cycles changes by one in absolute value, as is seen by bypassing the two slots of the pair. It can only drop by one since a rise would violate the connected permutation Euler inequality. Equivalently each reinsertion splits a product cycle.

Record the number of extra sites in each gap of the active $F$ orders. This costs exponentially many choices by compositions. All extra sites now have common names in the two charts. For $P$, place these sites in the product cycles of the active chart in their gap order. In each such cycle the inserted $P$ pairs form a noncrossing matching. Indeed the same deletion argument permits any order of reinsertion, and two interleaved pairs would give a split followed by a merge. The same proof gives an independent noncrossing matching record for $L$. Thus the two insertions jointly cost at most $C^{8k}$, including a possible new root site. When $t=0$ there is just one cycle and both matchings are noncrossing in it from the start.

Consequently an exponential bound for the square unimodular chart pairs would suffice for **all** abelian passes of the eight-site construction. In passing from the full group to this upper bound we need only preserve the abelian test. There is a stronger deletion whenever the alternating word of a discarded packet freely reduces to one. All of its rotations and reversals then vanish in (1), and deleting its sites preserves the full group with the same cycle generators. This includes any zero column supported on at most two distinct cycles before taking signed sums. After cancellation an alternating word on just two distinct letters must alternate their names as well as the signs, so any nonempty cyclic reduction would have nonzero exponent vector.

[Checks of the cyclic words, integrations and determinant](verify_dihedral_cycle_presentation.py)


## The third permutation pair

There is a second way to locate the extra packets. It needs only $\operatorname{rank}_{\mathbb Q}M=t$. Put
$$
                    A=P F^{-1},\qquad B=L F^{-1}.
$$
Then $\langle A,B\rangle$ has exactly $k-t+1$ orbits, each at Euler equality. In particular the square nonsingular case gives a **third transitive plane pair**, now with $AB^{-1}=PL$ consisting of $2k$ four-cycles.

Indeed $c(A)=c(B)=4k+1-t$ by the original equalities, so the sum of the three cycle counts is $8k+2(k-t+1)$. The permutation inequality gives at least $k-t+1$ orbits. Conversely, for a rational function $x$ on these orbits we have
$$
                     x_{Pi}=x_{Li}=x_{Fi}.
$$
Since $x$ is constant on the two $PL$ cycles of a packet $Q$, write $x_i=a_Q+\epsilon_i b_Q$. Then $x_{Fi}-x_i=-2\epsilon_i b_Q$. Summing around each $F$-cycle gives $Mb=0$. The kernel of $x\mapsto b$ consists of the constants, since $b=0$ gives invariance under $F,P$. This bounds the dimension by $1+\dim\ker M=k-t+1$. Equality proves the assertion and shows that all $b\in\ker M$ occur.

When (4) equals one, each active packet has both four-cycles in the same orbit since $b_Q$ must vanish. Each surplus packet joins two distinct orbits since we may take $b$ to be its unit vector. The resulting graph of orbits joined by surplus packets is connected. Indeed $P$ switches the two four-cycles of each packet, and $\langle A,B,P\rangle$ contains $F,P$. With $k-t$ edges on $k-t+1$ vertices this graph is a tree.
