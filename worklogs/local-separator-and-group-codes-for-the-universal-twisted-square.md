# Reading rigid twisted squares across separators

Fix permutations $Y,Z$ on the numbered set $[n]$. Consider the [twisted square of the flag mother](universality-of-the-pure-twisted-square-in-the-flag-mother.md)
$$
                Q^2=YQZ,\qquad G_Q=\langle x_i\mid x_i x_{Qi}=x_{Zi}\rangle.
$$
For each answer let $J_Q$ join the three vertices $i,Qi,Zi$ pairwise, omitting loops. One may add the edges of **any fixed graph** $K$ common to all answers. The rooted inputs $Y,Z,K$ are side information throughout. If the $J_Q$ of a family of answers with $H_1(G_Q;\mathbb Q)=0$ admit hereditary balanced separators of size $O(m^\alpha)$ on $m$ vertices, for uniform $\alpha<1$ and constants, then the family has at most $\exp(O(n))$ members. The cost works component by component even when the decompositions depend on the unknown $Q$.

## Recovering the component partition for free

Let $Q,D$ be two such answers and set $h=Q^{-1}D$. The [support-component condition](exponential-order-of-subgroups-preserving-support-components.md#all-subgroup-cosets-in-a-universal-equation) says that $h$ preserves each component of the graph on its support induced by the triples of $Q$. This conclusion only uses the group test of $D$. Adding fixed edges preserves the conclusion. If $h$ fixes $U$ pointwise, it follows that $i$ and $hi$ belong to the same component of $J_Q-U$ for every $i\notin U$.

**Partition lemma.** If $D$ and $Q$ agree on $U$, the component partitions of $J_Q-U$ and $J_D-U$ are equal. In fact if $i\notin U$, then $hi$ is in the component of $i$, and $Di=Qhi$ is also in that component whenever it survives deletion. Likewise $Zi$ is in that component if it survives. If $i\in U$, the surviving ends of its triple are the same for both answers since $Di=Qi$. Thus every surviving edge of $J_D$ lies within a component of $J_Q-U$. The fixed edges also have this property. Apply the reasoning with the two answers exchanged to obtain the reverse refinement.

## The separator code

At a current vertex set $C$ of size $m$ choose a separator $S_C\subset C$. Its children are the nonempty components after removing $S_C$ from $J_Q[C]$, in order of their smallest numerical sites. Start with the entire set. At the root an empty separator can just split an already disconnected graph. Use full deletion to finish a singleton. The general charge is
$$
               O\!\left(\sum_C(1+|S_C|)\log(2|C|)\right).       \tag{1}
$$

Send the size of $S_C$ followed by its members' sorted ordinals in $C$. At each member $u$ send $Qu,Q^{-1}u$, also by local ordinals. Omit an entry if it has already been supplied: sending a value determines the corresponding preimage. If one of these two neighbours is outside $C$, it is in an ancestor separator and its partner is therefore known. This prices the node as in (1). An explicit component membership list is unnecessary.

To prove injectivity, compare candidates with the same bit string. Both parse the root fields identically. Once they agree at an ancestor separator, the partition lemma says that they have the same children. At the next separator, the list of available numerical names in each common component is identical, so all fields decode identically. This induction works on one branch using only its ancestor separators, since distinct earlier components cannot acquire a new edge when more sites are removed. The locally stored values and preimages finally cover all sites. This comparison proof requires no algorithm for finding a separator from the transcript alone.

If each child has size at most $\eta m$ for fixed $\eta<1$, each root-to-leaf path visits $O_\eta(1)$ nodes in a dyadic size interval $[t,2t)$. The sum of their sizes over the tree is $O_\eta(n)$ since nodes on an antichain are disjoint. At that scale (1) costs $O(n(1+t^\alpha)\log(2t)/t)$. The dyadic sum is $O(n)$. The argument applies whenever a hierarchy with this charge exists, without a bound on the number of children or an embedding of the entire graph in a group.

## Independent group labels on known blocks

Now require the full group $G_Q=1$. Apply the [group-increment separation lemma](group-increments-separating-two-roots-of-the-universal-square.md) on a partition into blocks $C$ for which every arrow of $Q$ that crosses a block boundary, including its two endpoints, is fixed. The $Y$ arrows are given. Let $B_C$ be the set of sites of $C$ from which a $Y$ or $Q$ arrow crosses a block boundary, and $b_C=|B_C|$. Both the sets and their numerical orders are then fixed. The groups and labels in the following code can be chosen separately **for every block and every candidate**.

For a candidate $Q$, place the sites of $C$ injectively at elements $g_i$ of a group $A_C$. At $i\in C\setminus B_C$ form the two increments in $A_C$
$$
                    a_i=g_{Qi}g_i^{-1},\qquad b_i=g_{Yi}g_i^{-1}.
$$
In each block give the increment symbols names in order of decreasing frequency, breaking ties arbitrarily. At $i$ send its increment names, with a marker and its numerical rank in $B_C$ in place of the pair when $i\in B_C$. Also send a copy of the corresponding symbols at $Qi$. Plain or boundary occurrences are distinguished by a bit. Ranks and increment names are **local to their block**, so no group description or global correspondence of names is sent.

To see why equal codes force $D=Q$, put $h_o=DQ^{-1}$. It preserves each block: at a crossing source $Q$ and $D$ have the same registered output, and at every other source both keep the output in the source block. The common arrays at $i$ and at the candidate images imply that the symbols of $Q$ at $Qi$ and $Di$ agree for every $i$. The marker ranks now force $h_o$ to fix all sites in $\bigcup B_C$. At every other site $j$, the actual two increments of $Q$ at $j$ and $h_o j$ are the same since the symbols refer to the same block's dictionary for $Q$.

Regard every $A_C$ as a factor of a common free product. Define the same two increments there at the boundary sites; their invariance under $h_o$ is automatic at the fixed sites, regardless of which blocks their edges meet. Put $u_i=g_{Qi}^{-1}g_{Di}$. Using $a_{Di}=a_{Qi}$ in the middle and then $b_{DZi}=b_{QZi}$ gives
$$
 u_i u_{Di}=g_{Qi}^{-1}g_{Di}g_{QDi}^{-1}g_{D^2i}
            =g_{Q^2i}^{-1}g_{D^2i}
            =g_{YQZi}^{-1}g_{YDZi}=g_{QZi}^{-1}g_{DZi}=u_{Zi}.
$$
Thus $i\mapsto u_i$ solves the presentation for $D$. Its triviality gives $g_{Qi}=g_{Di}$, so $Qi=Di$ by injectivity inside their common block.

Writing $H_C$ for the binary empirical entropy of the two increment lists combined over nonboundary sites in $C$ (zero for an empty list), the code length is
$$
            O\!\left(n+\sum_C |C|H_C+\sum_C b_C\log(2+b_C)\right).     \tag{2}
$$
A symbol of frequency $p$ has rank at most $1/p$ and an integer prefix code of length $O(1+\log(1/p))$. The duplicate arrays have identical symbol histograms. Boundary ranks cost $O(1+\log(2+b_C))$ each. If the $Q$-preimages of all boundary sources are already known, $h_o$ fixes them directly and a boundary marker alone suffices. The charge for their ranks then disappears.

Finally these block hypotheses can be arranged at the leaves of a separator hierarchy. Include the fixed undirected $Y$ edges in $K$. At a separator $S_C$, besides the neighbourhood $Q^{\pm1}S_C$ already sent, consider the known $Y^{\pm1}S_C$. Send the $Q$-preimages also at these four neighbourhoods if still unknown. All addresses in $C$ have the same local cost, and any needed preimage outside $C$ is in an ancestor separator whose values are known. A source in any surviving leaf with a crossing $Q$ or $Y$ edge is now adjacent to an ancestor separator. Hence its $Q$-preimage has been registered. Regard separator sites as singleton blocks with all their incidences pinned. All crossing $Q$ arrows are known, and the partition lemma gives the same terminal blocks whenever the separator transcripts agree. The total cost is (1) on internal nodes plus $O(n+\sum_C |C|H_C)$ over terminal blocks. This permits different group charts on individual pieces without placing the whole graph in a single Cayley graph.
