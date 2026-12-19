# Arbitrary windings and noncommuting packet registrations

On $k$ packets of $m$ slots, take the [repeated-block four-cycle table](repeated-blocks-in-the-four-cycle-rotation.md) with
$$
 \phi(j,i)=(T_i^0j,Ci),\qquad \tau(j,i)=(\sigma_i j,i).
$$
Here $C$ is the full numerical slot cycle and $\phi$ is full on all $mk$ sites. The permutations $P,u,v$ of the slots act identically in all packets. The transports $T_i^0$ and all $\sigma_i$ are arbitrary. The number of passing actions up to renaming is $\exp(O(mk))$, including registrations that change the positive $\beta$ rotation.

We use permutation products acting on the rightmost input first. A separate labelled-graph convention below allows a word to be read as a path in written order.

## Two charts on the same full cycle

The two necessary plane tests give $u,P$ as inverse noncrossing prefixes of $\phi$, and give the positive and negative $\beta$ rotations $\tau^{-1}u\tau,\tau^{-1}v\tau$ as inverse prefixes of $\phi,P$, respectively. The last inclusion forces $\sigma_i=\sigma_{vi}$ since its arrows stay in individual packets. Consequently, exactly as in [the registration word lemma](folding-the-registration-words-within-a-block.md#what-both-plane-rotations-imply), the cycle equality forces
$$
 v=P^{-1},\qquad P\le u\le C^{-1},\qquad c(H_\tau)=1+\delta .
$$
Indeed its left side there is a nonnegative multiple of $k$, and its right side in the general case is still $c(H_\tau)-1-\delta<k$. Here $H_\tau$ is the packet return of $\phi\tau^{-1}$, and $\delta=\sum_D|\sigma_D^{|D|}|$, where $D$ ranges over slot cycles of $P$. The packet permutation is constant on each such $D$ because $\tau$ commutes with $v$. The slot prefix conditions follow by projecting the full-cycle equality to the slots, as in the arbitrary-winding section of the repeated-block proof. We also use the necessary native group condition from the same word lemma,
$$
          \langle u^{-1}P,uP^{-1}\rangle\text{ transitive on every
          slot cycle of }u.                                        \tag{1}
$$

Fix the two positive rotations $u,u'=\tau^{-1}u\tau$ on the same full $\phi$. In numerical $\phi$ coordinates their two inverse prefixes cost at most $4^{2mk}$ choices. To retain the model, record $m$, a slot origin and the local slot data. These cost at most exponentially in $mk$. A root and a direction of $\phi$ recover the slots modulo $m$. Both $u$ and $u'$ project to the same slot permutation $u$. The repeated $P$ inside a $u$ cycle lifts as the appropriate power of $u$ at each slot, since $P\le u$ and both are pure in the initial packet names.

Use two *known* packet namings on the resulting sites. For the primary naming, number the sheets in a representative slot of each $u$-block and extend around its cycles using $u$ so that this rotation is pure. For the secondary naming do the same using $u'$. Its cycles project bijectively to slot cycles because $u'$ is conjugate to $u$ by a slot-preserving bijection. Initial numberings can be fixed by the rooted $\phi$ order. In each naming normalize the positive transports by one gauge per slot block, as in [the tree normalization](repeated-blocks-in-the-four-cycle-rotation.md#normalizing-the-packet-names). This uses only the respective known pair. Let $T_i$ and $S_i$ be the resulting primary and secondary transports of $\phi$. Both satisfy
$$
       \sum_i |T_i|=\sum_i |S_i|=k-1 ,
$$
and both products in traversal order are full. Each family is therefore a reduced factorization of a full cycle.

At slot $i$ let $b_i$ be the **known** change from secondary packet names to primary names of the same physical site. Then
$$
                 S_i=b_{Ci}^{-1} T_i b_i .
$$
Let $q_i$ be the action of $\tau^{-1}$ in primary packet names, an endomorphism on this slot. The intertwining identity $u'=\tau^{-1}u\tau$ and purity of $u$ in primary names and $u'$ in secondary names give
$$
            q_i=b_i z_B\qquad (i\in B)
                                                                    \tag{2}
$$
for one unknown packet permutation $z_B$ per $u$-block. Indeed $b_i^{-1}q_i$ takes the primary names through $\tau^{-1}$ to secondary names and is identical at slots $i$ and $ui$. In primary names $P$ remains pure and commutes with $\tau$. Thus $q_i$, and by (2) also $b_i$, are constant on each $P$ block. These known frame changes across the two charts are used even when the $z_B$ at different blocks are unrelated.

## The local orbit partitions of the transports

Read the slots in descending order $E=C^{-1}$. The gap before $i$ in the directed polygon cactus of the noncrossing partition $P$ is the cycle $g_i$ of $R=E P^{-1}$ containing $i$. Each slot is an edge from $g_i$ to $g_{Ei}$ and slots in the same $P$ block form a directed polygon. At gap $g$ let $\mathcal E_g$ be the packet orbit partition of the $T_i$ with $g_i=g$.

For any two polygon labels incident at $g$, the ratio $b_i b_j^{-1}$ preserves **each** class of $\mathcal E_g$. Incoming and outgoing labels give the same list at a gap since every incident polygon has one arrow of each kind there. It suffices to prove the assertion for indices $i,j$ belonging to the $R$ cycle $g$. Since $C R i=P^{-1}i$,
$$
                    S_{Ri}= b_i^{-1}T_{Ri} b_{Ri}.
$$
Multiplying these identities in written order around $g$, starting at $Ri_0$, conjugates the product of its $T$ factors by $b_{i_0}^{-1}$. For either family of transports, every ordered product of any sublist is length-additive. To see this, concatenate shortest transposition decompositions for the global full cycle. Their $k-1$ edges form a tree, and any order on a subforest still merges two different components with every edge. In particular the cycles of the gap product are precisely the joint orbits of its factors, in either family. After conjugating the $S$ factors by $b_{i_0}$ they therefore all preserve each $\mathcal E_g$ class. The displayed identity, starting with $b_{i_0}b_{i_0}^{-1}=1$, then gives the same property for $b_j b_{i_0}^{-1}$ successively around $g$. This proves the ratio assertion.

## Connectivity of a graph known from the two charts

Give each global gap a left vertex $L_g$. On the right use a separate vertex $R_{g,B}$ for every $u$-block $B$ incident at $g$. Slot $i$ is an edge
$$
                    L_{g_i}\longrightarrow R_{g_{Ei},[i]_u} .
$$
Take the packet lift of this graph with edge permutation $b_i$, and add a loop carrying $T_i$ at $L_{g_i}$ for each $i$. This entire graph is known. For path reading use the right packet action $j\cdot w=w^{-1}(j)$, so a concatenation is evaluated in written order. Reversing an edge inverts its label.

We prove that the lift is connected. For an indicator of any union of lifted components, let $f_g(j)$ be its values on the left fibre at $g$. Each $f_g$ is constant on $\mathcal E_g$. Suppose two edges with labels $b_i,b_j$ have the same right endpoint $R_{h,B}$. The indicators on their left fibres are related by $b_i b_j^{-1}$, which preserves every class of $\mathcal E_h$ by the gap calculation. Hence **if one predecessor has the same indicator as $h$, then every predecessor at this right vertex does**.

Apply this rule within a single $u$-block $B$. Its local $P$ polygons form a connected directed cactus with vertices the local gaps. These local gaps embed among the global gaps. Indeed restoring a nested child $u$-interval inserts a closed walk of its polygons at one gap of the parent, and disjoint top intervals share their initial gap. This builds the global cactus by gluing the local cacti at individual gap vertices. Inside a local piece, the bipartite graph on two gap copies is connected by (1) since two slot edges share their left vertex according to $uP^{-1}$ and their right vertex according to $P^{-1}u$.

Start each local gap in its own class. Repeatedly, if a predecessor of a gap $h$ is in the same class as $h$, merge all its predecessors into that class. The indicator rule proves equality at each merge. Each class stays connected in the undirected cactus, since the predecessors are adjacent to $h$. At termination suppose there are $r>1$ classes. Contract these connected classes and discard loops. The quotient is a connected directed cactus, with at most $2r-2$ cross edges. Indeed every remaining cycle has length at least two, different cycles are edge-disjoint, and their lengths minus one sum to $r-1$. Contraction preserves this description by successively shortening cycles and gluing at their shared vertices. Every class receives a cross edge, since incoming and outgoing cross degrees agree and the quotient is connected. A right gap receiving any cross edge receives **only** cross edges by the termination rule. There are at least $r$ such right gaps. In the connected local bipartite graph project the left gaps onto the $r$ classes. Right gaps without cross edges attach to just one left class and can be discarded. The others must connect these $r$ left vertices, so they require at least $2r-1$ cross edges. This contradicts the cactus bound. All local indicators are equal.

The local pieces meet at left gaps, giving one global left indicator $f$. It is invariant under all $T_i$ and is constant because their product is full. The edges then give the same constant at every right vertex. This proves connectivity of the known lift.

## The plane record and its identification

At each global gap retain its $P$ polygon arrows with the label $q_i$, and attach a loop with the label $T_i$ just before the outgoing polygon arrow for slot $i$. Use the planar cyclic order of the noncrossing polygons, inserting the loop so that the outer walk reads $T_i q_i$ in descending slot order. Its packet product is $H_\tau$ up to conjugacy. The other face returns are the singleton transports $T_i$ (up to inversion), and the polygon powers $q_D^{|D|}$ (up to inversion). This base rotation system is a planar cactus with its added loops, and has $O(m)$ darts.

Its packet lift is connected. In fact double its gap vertices as in the preceding construction, keeping the $T_i$ loops at the left copies and directing the $q_i$ arrows from left to right. In primary names, (2) says that this doubled lift is the known connected graph with a change of packet names only on each right $(g,B)$ fibre. Identifying its copies of each gap gives the claimed connectivity of the packet lift of the rotation system.

The Euler characteristic of this connected lift is
$$
              2k-\sum_i|T_i|-\sum_D |q_D^{\,|D|}|-|H_\tau|=2 .
$$
Indeed its vertex and edge counts multiply by $k$ while every base face loses the transposition length of its first return from its lifted face count. The equality follows from $c(H_\tau)=1+\delta$ and the two transport length sums. Thus the packet lift is a rooted plane map with $O(mk)$ darts. Record it together with its projection to the fixed slot cactus. One chosen image of the root dart determines that projection throughout a connected map, by following the rotation and edge involution. Hence recovering the projection costs at most $O(m)$ choices in addition to the exponential rooted-map inventory.

From the plane map and projection form its split doubled lift again, without needing packet names. The chart record and the map record now give two copies of the same **connected** graph over its known split base. Each directed edge label specifies a bijection of endpoint fibres, including for a loop. Thus one choice of an image in a specified root fibre determines the entire identification along paths, with at most $k$ choices.

At a right $(g,B)$ vertex and the left vertex of the same gap, the two identified fibres in the plane record come from the *same* packet fibre before doubling. Compare the two chart-to-map bijections there. They determine $z_B$ because in primary names the left change is identity and the right change sends $j$ to $j\cdot z_B$ for the right-action convention, as is seen on each edge labelled $q_i=b_i z_B$. Any change of the map's local packet names cancels in this comparison. Equation (2) recovers all $q_i$, hence $\tau$ in the chart coordinates. All the remaining table data are already known. This proves the exponential bound for arbitrary windings and registrations in the stated slot-preserving model.

The verifier reconstructs three noncommuting registrations from independently renamed chart and map fibres. All three examples also pass the original native group and rotation tests. [Executable verification](verify_noncommuting_packet_windings.py)
