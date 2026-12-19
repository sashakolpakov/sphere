# Uniform reset on the doubly cubic mother

Consider the [paired-triple test for the flag mother](one-product-equation-for-each-paired-triple.md). Suppose each variable is the output of exactly one row. Index the rows by their output and write
$$
                         y_i=y_{A(i)}y_{B(i)} .
$$
The input slots are ordered and can have equal values. Say that the two maps *reset uniformly* when there is a length $h$ such that every word of that length in $A,B$ maps all states to a single state. Different words may have different images. Call the system *doubly cubic* when each state also occurs exactly twice amongst all the input slots, counted with multiplicity.

**Theorem.** If a doubly cubic uniform-reset system occurs in the connected planar paired-triple test, then $n=2^d$ and its two maps, up to simultaneous relabelling, are the binary shift register on strings of length $d$. They drop the first bit and append respectively $0$ and $1$. This includes the one-state system at $d=0$. Every one of these systems occurs in the test. At each $d\ge1$ there are exactly four sets of planar incoming orders on the indexed register, even when the planar coefficient may vary. At $d=0$ there are two.

## The two rotations

Use right path products for permutations on darts. Write the positive row $i$ as a $W$-cycle $(a_i,b_i,o_i)$, with its two input darts followed by its output dart. The first two are marked $a$ and the last $b$ in the paired-triple convention. Its negative row is obtained by the order-reversing involution $J$. Let $J'$ be the edge involution of the coefficient chart.

On all darts put $Z=JJ'$ and $T=JW$. Then $T$ is an edge involution. The two $Z$-cycles for a variable $j$ are its poles $+j,-j$, exchanged in reverse order by $J$. At $+j$ start with $o_jJ$, then take a linear order of all the input darts $a_i,b_i$ which read $j$. At $-j$ take the opposite order of the matched darts. These lists specify all of $Z$, and hence specify $J'=JZ$. Conversely arbitrary such lists yield an involution $J'$ exchanging the marked types, since $JZJ=Z^{-1}$. The involution $T$ has the following three edges for each row:
$$
 (+i,+A(i)),\qquad (-A(i),+B(i)),\qquad (-B(i),-i).
$$
Indeed $a_i T=o_iJ$, $b_i T=a_iJ$ and $o_i T=b_iJ$. Call the middle edge the cross edge of row $i$. The chart $(Z,T)$ is the rotation on the variable poles with these edges.

Here is a direct check that either chart may be used for the plane test. Uniform reset makes the product presentation trivial. Define $i\sim_k j$ when all length-$k$ words take $i,j$ to the same state. The equivalence for $k+1$ means that both pairs of children are equivalent for $k$. Inductively $i\sim_k j$ implies $y_i=y_j$ in the presented group. All generators ultimately coincide, and $y=y^2$ kills the last generator. In particular the square exponent matrix and its transpose have full binary rank.

If a binary function $q$ is constant on $Z,T$ orbits, put $s_i=q_i+q_{iJ}$. It is invariant under $J,J'$, since $q$ is invariant under $Z=JJ'$. Also $q_{iJ}=q_{iW}$ by $T$-invariance, so $s$ sums to zero on every $W$-triangle. Full rank of the product rows gives $s=0$. Thus $q$ is invariant under $J,W,J'$, and is constant if $W,J'$ are transitive. Conversely, for $q$ constant on $W,J'$ orbits the same $s$ is invariant under $W,J$ by $WJ=JW^{-1}$. Moreover $q_{iJ}=q_{iZ}$, so $s$ sums to zero on each variable cycle. These are the transpose equations on row labels, hence $s=0$ again. Such $q$ is constant if $Z,T$ are transitive. This proves equivalence of connectedness. The face counts agree since $J(ZT)J=J'W^{-1}=(WJ')^{-1}$. Both charts have $2n$ vertices and $3n$ edges. Thus Euler equality, or equivalently planarity of the connected rotation, agrees in the two charts.

## The two trees force every state to have a twin

Positive indegree equals positive outdegree two at every state. Uniform reset implies the two-map graph is weakly connected. A finite weakly connected balanced digraph is strongly connected: a source in the condensation has no entering edge and hence no exiting edge. In particular every quotient of this action remains strongly connected.

The equivalences $\sim_k$ increase from equality to the universal relation. Each is respected by both maps: equality after every length-$k$ word implies equality after every length-$(k+1)$ word, including those with either specified first symbol. If $n>1$, take the last quotient by $\sim_k$ which still has more than one state. On it $A$ and $B$ are each constant. Strong connectivity forces their two images to be distinct and exhaustive. Therefore on the original states the two image sets $\operatorname{im}A$ and $\operatorname{im}B$ are already disjoint and exhaustive. Each $A$-target has two $A$ predecessors and no $B$ predecessors; the converse holds for each $B$-target.

There is a twin pair, meaning two distinct states with identical ordered children. Otherwise $\sim_1$ is equality and the recursion for the equivalences keeps equality at every step. Also $A^h$ and $B^h$ are constant, so each map by itself has one rooted functional tree with a loop at its fixed root. In $(Z,T)$ the plus poles carry the tree of $A$ and the minus poles the tree of $B$. Remove their root loops. Every cross edge joins a minus pole of an $A$-target to a plus pole of a $B$-target. At each such pole its only tree edge is the outgoing stem, and it carries exactly two cross edges.

Contract both trees in the plane rotation. The two resulting vertices are joined by the $n$ cross edges in opposite cyclic orders. This follows by fixing one edge and cutting its two vertex discs and ribbon into a single disc: the other disjoint ribbons run in their boundary order. At each of the preceding leaves its two cross edges are consecutive in this common order, since its tree has only the one stem there. Thus the pairing by common $A$-target and the pairing by common $B$-target are perfect matchings into adjacent pairs of the same cycle. At $n=2$ there is just one such matching. For even $n\ge4$ there are two, and they share no pair unless they coincide. Since twins give a common pair, both matchings coincide. All states therefore occur in twin pairs, not just the original two.

## Contracting all twin pairs preserves the registered rotation

Let $q$ range over the twin classes. Denote the two outputs of the states in class $q$ by $a_q,b_q$. These are sites, in contrast to the input darts $a_i,b_i$ above. The $a_q$ list the $A$-targets without repetition, the $b_q$ list the $B$-targets without repetition, and the two lists partition the original states. Write $[i]$ for the class of $i$ and
$$
                      \bar A(q)=[a_q],\qquad \bar B(q)=[b_q].
$$
The quotient is doubly cubic because the tagged incoming occurrences at $q$ are precisely the sites of its old class: $a_p\in q$ identifies the slot $(p,A)$ and $b_p\in q$ identifies the slot $(p,B)$. There are exactly two. Uniform reset descends.

Keep $+a_q$ as $+q$ and $-b_q$ as $-q$. The other two poles $-a_q,+b_q$ are joined by the two cross edges indexed by the states in $q$. Delete one edge from each pair of parallels and suppress the resulting two degree-two vertices. Their free stems lead to $-b_{[a_q]}$ and $+a_{[b_q]}$, producing exactly the quotient cross edge from $-\bar A(q)$ to $+\bar B(q)$. On the retained vertices the old plus and minus tree edges give precisely the $\bar A,\bar B$ tree edges; this description keeps their root loops. Deletions and suppressions preserve planarity.

In particular the **ordinal registration** at the two retained poles agrees. Before contraction the cross edges with names $i,j\in q$ have opposite orders relative to the stems at $-a_q$ and $+b_q$. To see this even when a putative digon might enclose other darts, contract the two trees as above. Deleting the consecutive name pair from the common order leaves all remaining cross edges on one side at both ends, hence the orders at the stems are opposite for $n>2$. Equivalently, the two stems are on the same side of the parallel edges: there is a path between the two leaves avoiding those edges, through their trees and any other cross edge. At $n=2$ there is no outside cross edge. In that case the quotient has just one state and admits the plane rotation with its two loops and bridge; no inherited order is needed. For $n>2$, reversing each old order by its own $J$ correspondence gives opposite orders at $+a_q,-b_q$ on the two slots named $i,j$. These are exactly their names as tagged incoming occurrences in the quotient. A root loop, when present, simply uses its original slot at the root. Thus this is a valid planar registered quotient, not merely a planar graph minor.

The action above a quotient is uniquely determined. Name a state $(q,0)=a_q$ or $(q,1)=b_q$ and put $D_0=\bar A,D_1=\bar B$. Reading $e\in\{0,1\}$ sends $(q,s)$ to $(D_s(q),e)$. If the quotient is the length-$d$ shift register this is exactly the length-$(d+1)$ register on the concatenation of $q$ and $s$. Repeated division by two proves necessity and the claimed classification.

## Constructing the plane rotations back up

Start at one state with its two loops, one at each pole, and the cross edge joining the poles. Order its two incoming slots at the plus pole as $A,B$ and reverse at the minus pole. Given the quotient rotation, keep $+q,-q$ as $+a_q,-b_q$. On each cross edge $-\bar A(q)$ to $+\bar B(q)$ insert the two leaves $-a_q,+b_q$, and double the edge between them inside a narrow ribbon. Name these parallel edges by the two incoming occurrences of $q$. Their orders at the leaves relative to the stems are opposite. Assign the names at $-a_q$ in reverse of the order at the retained $+a_q$; the resulting order at $+b_q$ is then also opposite to that of its retained partner $-b_q$. This constructs all specified poles and edges with coherent registration and preserves planarity. For binary words this choice orders the two input occurrences at each plus pole by the first bit of their source, $0$ then $1$, and reverses them at the minus pole. The two sources differ exactly in that bit. At length zero use the two tagged slots themselves.

The contraction and expansion are inverse on the sets of indexed incoming orders when $n>2$. The two orders at the original $+a_q,-b_q$ are determined by the inherited orders at the quotient $+q,-q$. The other two orders at $-a_q,+b_q$ are their respective reverses. Thus no new choice is lost in contraction. At $n=2$ all four choices of the two orders are planar: the chart consists of a digon, a stem at each endpoint and a loop at each end of the stems. One can place each stem and its loop on either side of the digon independently. At $n=1$ either order of the two tagged inputs is planar. These orders determine $J'$ after naming the states. In the indexed shift register each state is named by the unique length-$d$ word which resets to it, so an automorphism preserving the ordered inputs fixes every state.

## The signed inverse

Let $D_{ij}$ count the input slots of row $i$ with value $j$. Under double cubicity and uniform reset of length $h$, $D^h$ has identical rows, and its column sums are $2^h$. Consequently $D^h=(2^h/n)\mathbf1\mathbf1^T$. Direct multiplication gives
$$
                 (I-D)^{-1}=I+D+\cdots+D^{h-1}-D^h .
$$
At the minimum reset length $d\ge1$ in the shift register, the $(u,v)$ entry counts the nonempty suffixes of $u$ which are prefixes of $v$, then subtracts one. The overlap length $d-k$ corresponds to the unique possible walk of length $k<d$. For $d\ge2$ uniform independent $u,v$ have expected overlap count $1-2^{-d}$, while overlaps of both lengths one and two occur together with probability $1/8$. Hence at least $1/8+2^{-d}$ of all entries equal $-1$. The $(0^d,0^d)$ entry is $d-1$. The support of this signed inverse can therefore have quadratic size even inside the classified family.

The dependency digraph also contains at least $2^d/d$ disjoint directed cycles: partition the strings into rotation orbits and at each state append its first bit. Any set meeting all directed cycles has at least this size.

[Direct rotation, reset and signed-inverse checks](verify_uniform_reset_doubly_cubic.py)
