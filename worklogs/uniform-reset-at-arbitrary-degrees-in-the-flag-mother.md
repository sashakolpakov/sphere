# Uniform reset at arbitrary degrees in the flag mother

Use the [one-bijection test](one-product-equation-for-each-paired-triple.md) for $\Gamma=A_4*_{C_3}S_3$. Suppose each of the $n$ variables is the output of one row. Write
$$
                            y_i=y_{A(i)}y_{B(i)}
$$
with $A,B$ arbitrary maps on the states. For each state retain the linear order of all its incoming slots, tagged by source and symbol. The maps reset uniformly if for some $h$ every length-$h$ word in the two symbols acts as a constant. The constant can depend on the word.

**Theorem.** Up to simultaneous relabelling, the number of uniformly resetting systems with their incoming orders passing the connected rotation test is at most $C^n$ for an absolute $C$. The incoming degrees are unrestricted, including zero. This bounds their contribution to the one-bijection count over *any* fixed marked coefficients by $6n C^n$.

The [balanced case](uniform-reset-on-the-doubly-cubic-mother.md) gives just the binary shift registers. In general the proof recovers the two ordered lists of maps from a smaller action, ordered binary trees and the final degrees. The order of performing the splits is unnecessary.

## The two ordered trees

Use the [two rotations](uniform-reset-on-the-doubly-cubic-mother.md#the-two-rotations) on the same darts. Uniform reset implies triviality of the product presentation by identifying states that agree after every word of a given length, inductively from length zero. In particular the rank test holds. The calculation relating $(W,J')$ to $(Z,T)=(JJ',JW)$ uses only that rank and the counts of variables and rows, so it applies to variable poles of arbitrary degrees. Write $I_x$ for the ordered list of incoming occurrences at $+x$, starting after its output slot. At $-x$ it is reversed. The turn edges are
$$
      (+i,+A(i)),\qquad (-A(i),+B(i)),\qquad (-B(i),-i).
$$
The middle edge is named $i$. A connected plane rotation on these poles, with the given orders, is the test. Here and below plane means Euler equality for the permutations.

First suppose that the directed graph of $A,B$ is strongly connected and has more than one state. Its states are partitioned into the two disjoint nonempty sets $\operatorname{im} A,\operatorname{im} B$, called types $A,B$. Indeed quotient by equality after all words of length $h-1$ for the smallest reset length $h$. The quotient has more than one state, is strongly connected and both its maps are constant. Its states must be those two distinct images. This proves disjointness upstairs and strong connectivity gives exhaustion. Any two states with the same ordered children will be called twins. They exist by minimality of $h$ (for $h=1$ every pair works). When $n>2$, twins have the same type, since identifying just those two leaves a strongly connected resetting quotient with more than one state.

Each of $A,B$ has a single fixed root and no other directed cycle, by its constant power. Remove the two fixed loops. Read the plus tree with its original order and the minus tree with its order reversed. Each has parent edges towards the root. The $A$ tree has the states of type $B$ as leaves with middle edges attached. The $B$ tree has the states of type $A$ as leaves with middle edges attached. In these readings a vertex $x$ uses $I_x$ for its ordered children in one tree and for its ordered middle edges in the other. At the root omit the self slot when reading children and take the remaining order cyclically.

Contracting the trees leaves two vertices joined by the $n$ middle edges. Their orders must be opposite in the original rotation, since Euler equality requires all $n$ face cycles to have length two. Thus in the chosen readings the two cyclic lists of middle edges agree. Denote their common order by $\Omega$. Conversely equal lists suffice for Euler equality after the loops have been removed, since contracting a tree edge preserves the face count. The two deleted loops must each have had consecutive ends. In fact every branch at its root leads to a middle edge. Two branches separated by the loop are connected through the opposite tree, contradicting Euler equality (contract the path to obtain two interlaced loops). A loop with consecutive ends can be inserted at any corner, increasing the face count by one. Consequently the self slot at each root is first or last in its linear list.

Each $I_x$ is an interval in $\Omega$, in the given linear order, by its reading at a leaf. The lists of type $A$ partition $\Omega$, as do those of type $B$.

## Contracting adjacent twins

Stop if $n\le2$, either map is constant, or some $A$ list and some $B$ list together cover all states. Otherwise take two twins. Their common targets $a,b$ give two intervals meeting in at least two names. Cut $\Omega$ at a name outside those two intervals. Their intersection is now a linear interval of size at least two, so take consecutive names $i,j$ in this order in both lists. They are twins of the same type. Assume type $A$ by exchanging the roles of the two tree readings if necessary.

Identify $i,j$ to $q$. Change their consecutive appearances as sources in $I_a,I_b$ into the single name $q$. As **targets** concatenate $I_i,I_j$, in that order, to give $I_q$. If $a$ is a member of the pair, first perform the source replacement inside its list. These instructions give the quotient maps and a well-defined list at every state. They preserve the rotation test.

Indeed in the $B$ tree the two states are consecutive leaves attached at $b$. Replace them by one leaf with their concatenated lists. In the $A$ tree, if neither state is its root, they are consecutive siblings at $a$. Replace them by one vertex with their children concatenated. In both tree readings these operations preserve the middle-edge order, apart from replacing the two consecutive edge names $i,j$ by $q$ where they are read as sources.

There is one extra check if $i$ or $j$ is the $A$ root. If $i$ is that root, $a=i$ and $I_i=(i,j,R)$ with $R$ the rest of the list, since the self slot is extreme. Put $I_j=S$. The prescribed list is $(q,R,S)$. Removing the root loop and contracting the edge to its child $j$ gives cyclic child order $(S,R)$, which equals $(R,S)$ cyclically. Reinsert the loop at the corner giving $(q,R,S)$. In the other tree the concatenation has exactly this linear order. If $j$ is the root, write $I_j=(R,i,j)$ and $I_i=S$. The prescribed order is $(S,R,q)$ and the contracted cyclic order is $(R,S)$, again the same after deleting the self slot. The root of the opposite tree, if it is $b$, retains its extreme self slot. The common cyclic order test is thus preserved in every case. Simply keeping the old loop corner could give the wrong registration.

## Counting the stopped systems

At a stop of more than two states there is a set of at most two states $H$ meeting the children of every state. This follows directly from the stopping rule. After deleting $H$ every state has outdegree at most one. Every remaining state is reached along a path starting with an arrow from $H$, by strong connectivity and taking the last visit to $H$. Each such path leads to at most one directed cycle. Hence there are at most $2|H|$ directed cycles outside $H$.

The number of stopped ordered systems is exponential. Retain the rotation on the variable poles without its opposite pairing. This costs $O(n)$ bits by the plane tree and remaining noncrossing edges, with one mark per output slot and a sign per pole. Name mates for $H$ and one variable per residual cycle, at most six pairs. Once the two child pairings of an unregistered row are known, its own pairing is forced. Start at the marked output dart and traverse the three turns using the two known child correspondences. At paired poles, the two marked slots match and the orders are reversed, so no offset is missing. Repeated scans recover all pairs since the residual dependencies are acyclic. This reconstructs every row with its ordered slots.

## Expanding without recording a history

Choose a representative of the stopped ordered system. Record an ordered full binary tree for the descendants of each of its states, with the two children at a split ordered as $i,j$ above. Name the final states by leaves. Record each final incoming degree in unary. The forest has at most $2n$ vertices and the degrees sum to $2n$.

For each stopped target $x$, take its list $I_x$. Replace each source there by the ordered leaves of that source's tree, retaining its input symbol. Cut the resulting list at the given degrees of the successive leaves of $x$. This recovers all the final lists.

To verify the rule, maintain, for each stopped target, the concatenation of all current descendant lists in leaf order. Each expansion duplicates the source being split at each of its two slots into the two consecutive children, in that order. As a target it divides its own list into two consecutive parts, which does not change the concatenation. These statements hold together also for a self slot, by the root calculation. Induction gives the claimed rule. Thus all expansions of all stopped systems together cost $O(n)$ bits beyond the stopped system.

## Transient states

Without strong connectivity there is a unique sink component $P$, since a sufficiently long word sends every state into the same component. All directed circuits lie in $P$. Indeed the word read around a circuit, raised to a sufficiently large power, fixes its starting state and sends all states to that state, including the states in $P$. Restrict to the rows in $P$, whose children all belong to $P$. Deleting the other row turns and poles gives the induced orders. This rotation is connected by the two rooted trees joined by the middle edges, and inherits Euler equality by deletion. The preceding count therefore applies to it, including the one-state possibility.

In the full variable rotation mark the turns retained in this restriction. There are at most $6|P|$ identifications of the connected restricted rotation with a given representative, since one dart image forces the rest. This installs all pairs of $P$ in the full rotation by their marked slots. The remaining rows are now recovered by the acyclic scan. The count is still exponential.

Finally a connected coefficient rotation on $6n$ darts has at most $6n$ automorphisms by the same propagation, giving the fixed-coefficient assertion. This argument uses uniform reset to supply the successive twin identifications. Normal generation by itself has not been used to infer reset.

[Checks of the twin contractions, root order and full list recovery](verify_uniform_reset_all_degrees.py)
