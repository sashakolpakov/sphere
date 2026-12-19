# Folding the registration words within a block

Consider the [repeated-block four-cycle construction](repeated-blocks-in-the-four-cycle-rotation.md) with $m$ slots and $k$ packets. Let the positive rotation $\phi$ advance the slot by its full cycle $C$ and act on packets only at the wrap, by a full cycle $H$. Allow a separate arbitrary packet permutation $\sigma_i$ at every slot, so $\tau(j,i)=(\sigma_i j,i)$. The number of passing actions is at most $\exp(O(mk))$. In particular, the positive $\beta$ rotation may change when conjugated by $\tau$.

Write $P,u,v$ for the repeated slot permutations in $X_\alpha=I(\phi,P)$ and $X_\beta=(u,v)$, with the notation of the cited construction. Permutation products act on the rightmost input first. Absolute order and length refer to transpositions.

## What both plane rotations imply

The first plane test gives $u,P\le C^{-1}$ and $v\le P^{-1}$. If $T_\beta$ acts by $\tau$ on both $\beta$ signs and fixes the $\alpha$ darts, then $K=T_\beta U^{-1}T_\beta^{-1}$. The second plane test is therefore the first one with $\beta$ rotations $u'=\tau^{-1}u\tau$ and $v'=\tau^{-1}v\tau$. The first test's length argument applies directly on the packet and slot sites. It implies $u'$ is an inverse noncrossing prefix of $\phi$, and $v'$ is an inverse prefix of the repeated $P$. In particular $v'$ preserves packets. Its arrow from slot $i$ to $vi$ has packet transport $\sigma_{vi}^{-1}\sigma_i$. Hence $\tau$ commutes with $v$.

The negative part of $c(X_\alpha J)$ is $k c(P)-\delta$, where $\delta$ is the sum of the lengths of the packet returns around the $P$ cycles. The positive part is $c(H_\tau)$, with $H_\tau$ the return to slot zero. On $\beta$ the first return of $X_\beta J$ to the positive darts is $u\tau^{-1}v\tau=uv$. Using $c(X_\alpha)=(m-c(P))k+1$, the equality $c(XJ)=c(X)$ thus gives
$$
 k\bigl(c(u)+c(v)+m-2c(P)-c(uv)\bigr)=c(H_\tau)-1-\delta .
$$
The left side is nonnegative by $c(uv)\le c(u)+m-c(v)$ and $c(v)\ge c(P)$. The right side is smaller than $k$. Both sides vanish. This forces $v=P^{-1}$ and $P\le u$, exactly as in the repeated-block calculation. Now $\tau$ commutes with $P$. Write $q_D=\sigma_i^{-1}$ for $i$ in the $P$ block $D$. We have
$$
 H_\tau=Hq_{[m-1]}\cdots q_{[0]},\qquad
             c(H_\tau)=1+\sum_D |q_D^{\,|D|}|,                     \tag{1}
$$
where the slot order is numbered by $C$ and the brackets denote $P$ blocks.

There is a local transitivity requirement from the **native** group. In the [mixed word equations](the-dual-words-and-the-fixed-involution-of-the-four-cycle-action.md#a-shorter-local-system), $h(Xb_i)=y_{\tau^{-1}v\tau i}=y_{vi}$ and $h(XB_{\tau i})=t_{u\tau i}$ on the full set of packet and slot sites. Substituting $v=P^{-1}$ and $\tau P=P\tau$ gives the word
$$
      t_{P^{-1}i}^{-1}t_{\tau i}\,t_{\tau Pi}^{-1}
                  t_{u\tau i}\,t_{\tau i}^{-1}t_{\phi i} .
$$
Consequently the free quotient obtained by imposing $t_{\phi i}=t_{P^{-1}i}$ and $t_{ui}=t_{Pi}$ still exists. After one normalization its rank is the number of orbits of $\phi P,uP^{-1}$ minus one. The proof in [the native block condition](repeated-blocks-in-the-four-cycle-rotation.md#a-native-condition-on-each-block) applies here because length additivity replaces $\phi P$ by $\phi u,u^{-1}P$, and $|\phi u|=k c(u)-1$ can only join the $k c(u)$ separate packet copies of the $u$-blocks if each such copy is already connected. Thus at a pass
$$
          \langle u^{-1}P,\ uP^{-1}\rangle\text{ is transitive on every
          cycle of }u.                                             \tag{2}
$$

## A local word lemma

Fix one cycle $B$ of $u$ and read its slots in the directed order of $u$, starting at any cut. For each $P$ block $D$ in $B$ introduce a free generator $x_D$. Let $F_B$ be the free group on these generators. Consider the following two families of words.

* Take all the differences $x_Dx_E^{-1}$ for $D,E$ in $B$.
* Take the based polygon words of the noncrossing partition $P|_B$. There is one conjugate of $x_D^{|D|}$ per block, with base at the initial gap. The conjugating paths are specified below.

Under (2), these two families generate $F_B$ **as a subgroup**.

For a proof, give each slot $i$ an arrow bearing $x_{[i]}$, from the gap before $i$ to the gap before $ui$. Identify the end of the $i$ arrow with the start of the $Pi$ arrow. The gap vertices are exactly the cycles of $R=uP^{-1}$. Each $P$ block supplies a directed polygon. This connected graph has one independent circuit per polygon since it has $|B|$ edges and $|B|-c(P|_B)+1$ vertices by $P|_B\le u|_B$. Deleting one edge per polygon leaves it connected, because the rest of that same polygon connects the deleted ends. The remaining edges form a tree.

For explicit based words, view each block as an interval from its first to its last occurrence in the cut word. Distinct intervals are nested or disjoint. Move the letters of each block to the front of its interval, conjugating each child word by $x_D^{-e}$, where $e$ is the number of parent letters to its right. Apply this recursively and process disjoint intervals in their original order. This records one conjugate of $x_D^{|D|}$ per block. The conjugation is a path to the child's attachment gap going backwards along the last $e$ parent edges. For a child one has $0<e<|D|$. These paths avoid the first edge of each parent polygon. Taking those first edges as the deleted edges shows that the recorded polygon words generate the image of the based fundamental group of the labelled graph. Their product in the indicated order is the original word.

Let $L\le F_B$ be generated by the two families. In the right action on $L\backslash F_B$ let $r=L$. Map the labelled graph to the coset graph starting its initial gap at $r$. The map exists since all its based loops lie in $L$. All arrows with any label $x_D$ starting at $r$ have one common target $z$, because all $x_Dx_E^{-1}$ lie in $L$. For each label its unique predecessor at $z$ is $r$.

Make a bipartite graph with a left and a right copy of the gap vertices. Each slot is an edge from the left copy of its starting gap to the right copy of its ending gap. The slot partition at left vertices is given by $R$, and at right vertices by $u^{-1}Ru$. Their joint orbits coincide with those of (2), since $u^{-1}Ru=P^{-1}u$. Thus the bipartite graph is connected. Starting with the left copy of the initial gap, all adjacent right gaps map to $z$. Every left gap adjacent to any such right gap must map to $r$. Propagation over this connected graph proves that every left gap maps to $r$ and every right gap to $z$. The two copies of each gap denote the same vertex in the original graph. Therefore $z=r$, which puts every $x_D$ in $L$ and proves the lemma.

For an explicit evaluation of the recovered words, choose the tree path $w_g$ from the initial gap to each gap $g$. The closed word $\ell_i=w_{g_i}x_{[i]}w_{g_{ui}}^{-1}$ is known from the polygon generators, where $g_i$ denotes the gap before $i$. Choose a reference block with letter $x_*$ and write $r_D=x_Dx_*^{-1}$. Put $L_g=w_g$ and $R_g=w_g x_*^{-1}$. On each bipartite edge,
$$
                  R_{g_{ui}}=\ell_i^{-1} L_{g_i}r_{[i]} .
$$
Start at $L_{\rm root}=1$ and evaluate this equation in either direction along a spanning tree. It recovers $R_{\rm root}=x_*^{-1}$ and then $x_D=r_D x_*$ for every block. This works in an arbitrary group.

## Reading the registration from plane data

Choose numerical names for the full packet cycle $H$. On the fixed named sites the positive inverse prefix $u'\le\phi^{-1}$ costs at most $4^{mk}$ choices. Its packet transport at slot $i$ is
$$
                      \sigma_{ui}^{-1}\sigma_i=q_{[ui]}q_{[i]}^{-1}.
$$
Multiplication along the $u$ cycle therefore supplies all differences $q_Dq_E^{-1}$ within each $u$ block. These are permutations on the same numerical packet names.

In the descending slot word $Q=q_{[m-1]}\cdots q_{[0]}$, first collect the intervals of the noncrossing **$u$** blocks. Move the parent letters, in their given order, before the child intervals. Each child word is conjugated by the inverse of the suffix of parent letters originally to its right, in the appropriate product order. This operation works with different letters within a parent. The order of its slots after collecting is exactly $u$, up to the initial cut, since $u$ is an inverse prefix of $C$. Within each collected $u$ block perform the polygon construction for its $P$ partition from the lemma. The result is an ordered list of conjugates $z_D$ of $q_D^{|D|}$, one for each $P$ block, with product $Q$.

Record the tuple consisting of $H$ followed by these factors. It is transitive because $H$ is full. By (1) the sum of its lengths and the length of its product is
$$
                   (k-1)+\sum_D |q_D^{\,|D|}|+|H_\tau|=2k-2 .
$$
It therefore has a connected plane constellation on $k(1+c(P))$ incidences, as in the [ordered factorization count](repeated-blocks-in-the-four-cycle-rotation.md#an-invertible-plane-factorization-on-the-packets). Its inventory up to simultaneous renaming costs $\exp(O(mk))$. Crucially, $H$ occurs as the first factor itself. One packet origin aligns the tuple with the already named differences from $u'$.

Decode the $u$ blocks in preorder. For a top interval its polygon words are directly in the tuple. For a child interval the extra conjugating suffixes are formed from letters of its ancestors, which have already been recovered. Undo these suffix conjugations. The words now available on the block are precisely the local polygon words and the previously known differences, in one packet naming. Apply the subgroup lemma with $x_D\mapsto q_D$ to determine each $q_D$ uniquely as a word in these given permutations. This recovers $\tau$ on every slot. The slot prefix data cost at most exponentially in $m$, and choosing $m,k$ for a given $n$ is harmless. Altogether this proves the exponential bound.

For positive transports at more than one slot, the numerical equality and local word lemma continue to hold. In that setting the product return intersperses those transports and the $q$ letters. The factorization used here need not contain a literal full packet cycle aligning its factors with the named differences. The present counting proof uses the single wrap.
