# Packet endpoints for arbitrary four-block transports

Use right actions and read products as paths from left to right in the [four-block order-four mother](a-fixed-four-block-quotient-for-the-order-four-mother.md). Its six return words are $p,r,pw,wr,w,w^{-1}Q$, where $Q=p^{-1}rp r^{-1}$. Assume the induced action is connected and $w$ is an involution; $p,r$ are arbitrary permutations on $d$ names. Write $o(x,w)$ for the number of joint orbits, $c(x)$ for the number of cycles and
$$
 2g(x,w)=d+2o(x,w)-c(x)-c(w)-c(xw).
$$
This is the sum of the twice-genera of the permutation rotations on the joint orbits. Let $G=g(p,w)+g(Q,w)+g(r,w)$. On every pass, even just a binary homology pass,
$$
 2G+|\operatorname{Fix}(w)|+c(Q)+2\ \le\ 2o(p,w)+2o(Q,w).             \tag{1}
$$

In particular suppose $p,Q$ are both full. Then $d=2m+1$ because a commutator is even. The involution $w$ must have exactly one fixed site, its pairs are noncrossing in both full cycles, and the rotation $(r,w)$ must be planar on every orbit. These conclusions permit arbitrary cycle lengths of $r$.

## The constant vectors on joint orbits

Take permutation matrices acting on row basis vectors by the right action and compose them in path order. In terms of the four edge transports $1,p,pwr,r$, the incidence matrix on order-four generator cycles modulo two is
$$
 M=I+P+PWR+R=(I+P)(I+R)+P(I+W)R .
$$
Indeed an edge at the initial vertex $i$ meets the terminal vertex at its transported name. Every column indicator vector of an $(r,w)$-orbit belongs to $\ker M$, so $h=\operatorname{rank}_2 M\le d-o(r,w)$. The [binary rank identity](the-binary-incidence-rank-of-the-four-square-returns.md) requires the sum of the six cycle counts to be $4d+2-2h$ on a binary pass.

Put $l=(d-|\operatorname{Fix}(w)|)/2$. For each $x=p,Q,r$, the rotation identity gives $c(xw)=l-c(x)+2o(x,w)-2g(x,w)$. Summing the six counts gives
$$
 d+2l-c(Q)+2\big(o(p,w)+o(Q,w)+o(r,w)\big)-2G.
$$
The bound on $h$ gives (1). For $p,Q$ full its right side equals four, forcing $G=0$ and a single fixed site, with equality $h=d-o(r,w)$. For a full cycle, $g(x,w)=0$ says precisely that the matching chords are noncrossing: each joining chord must split one current boundary to reach $c(xw)=1+l$.

For these full cycles, the passing count at fixed $m,o=o(r,w)$ is at most $C^d(m+1-o)!$ up to simultaneous conjugacy. Fix the numerical full order of $p$. The near-perfect noncrossing $w$ has at most $d\,\mathrm{Cat}_m$ choices. A component of the planar $(r,w)$ rotation with $j$ paired edges has at most $C_1^{j+1}$ possible rooted readings, including the possible fixed $w$ dart. This follows by the plane-tree and noncrossing-complement encoding. First order the $o$ components, with separator positions of exponential cost, and then label all $m+1$ $w$-packets in their slots at a cost of at most $(m+1)!2^m$. Each actual labelled rotation has at least $o!$ such codes, since the component order is arbitrary. The ratio is at most $2^{m+1}(m+1-o)!$. The commutator $Q$ is determined once $r$ is known.

## What the full group still tests

With $p,Q$ full, let the three planarity conditions hold. Use the full $p$ orbit as a spanning path and its return to set all $p$ labels to one. The $w$ and $pw$ returns then set all $w$ labels to one: the noncrossing chords successively cut off an innermost arc of the $p$ cycle. In the $(r,w)$ diagram the $r,w,rw$ words kill every loop in each component. Combinatorially, contract the generator cycles to the two sets of stars and choose a spanning tree in each incidence graph. By the rotation equality at genus zero the remaining edges are a dual tree, whose leaf face words eliminate all of them. The resulting based-path groupoid has unique paths between sites of the same component. Since the $w$ labels are one, this writes the still available directed $r$ labels as
$$
            R_i=t_{[i]}^{-1}t_{[ir]},                                 \tag{2}
$$
with $[i]$ the $w$-packet of $i$. Use one free representative potential $t$ per packet and pin one to one per $(r,w)$-component. Conversely these freely chosen potentials satisfy all five families, so (2) loses no group relations.

A $Q$ step from $i$ to $j=iQ$ now reads $R_{ip^{-1}}R_j^{-1}$. Filling $w^{-1}Q$ is equivalent to filling the entire $Q$ walk and equating its positive subarc between the two ends of each $w$ pair to one. Indeed its returns are the pieces cut from the $Q$ polygon by the noncrossing chords whose labels are already one. Successive innermost eliminations verify the two sets of relations imply each other in the full group.

## Exact group when both orders use adjacent packets

Let $m\ge1$. Take names $s,a_i,b_i$ for $1\le i\le m$, with $w(a_i)=b_i$, $w(s)=s$. Prescribe
$$
 p=(s,a_1,b_1,\ldots,a_m,b_m),\qquad
 Q=(s,a_{i_1},b_{i_1},\ldots,a_{i_m},b_{i_m})
$$
for an arbitrary ordering $i_1,\ldots,i_m$. All $m!$ orders admit $d$ eligible $r$, because
$$
                 pQ=(s,b_1,\ldots,b_m,a_{i_1},\ldots,a_{i_m})
$$
is full and $rp=(pQ)r$. Thus $r$ sends this displayed order to the $p$ order with one cyclic offset. For fixed offset its values on $s,b_1,\ldots,b_m$ are independent of the ordering.

If $(r,w)$ is nonplanar this action fails by (1). Otherwise define a function on the $m+1$ packets by
$$
 F([j])=[jr],\qquad j\in\{s,b_1,\ldots,b_m\}.
$$
Let $t_F$ be its number of weak components and $a_F$ the gcd of the lengths of its directed cycles. With $C_1=1$ and $F_0=1$, the **full filled stabilizer** is
$$
                         F_{t_F-o(r,w)} * C_{a_F}.                     \tag{3}
$$

Indeed the $Q$ comparisons on the individual adjacent pairs impose $R_{a_i p^{-1}}=R_{b_i}$. These give $R_s=R_{b_1}=\cdots=R_{b_m}=z$. The full $Q$ circuit then telescopes: the $s\to a_{i_1}$ step contributes $R_{b_m}R_{a_{i_1}}^{-1}$, each $b_{i_j}\to a_{i_{j+1}}$ step contributes $R_{a_{i_j}}R_{a_{i_{j+1}}}^{-1}$, and the closing step contributes $R_{a_{i_m}}R_s^{-1}$. By (2) the equations left are $t_{F(v)}=t_v z$ at every packet. Each weak functional component has one directed cycle. Applying its tree equations leaves one base potential and the relation that $z$ to that cycle length is one. One base potential disappears per pinned joint orbit, with no relation on the others. This proves (3).

There are at most $C_2^m$ passing inputs in this adjacent family, counted even with the displayed numerical $p$. Fix the offset, so the named functional graph $F$ is already known. A pass requires its weak components to coincide with the $(r,w)$-components. Encode the rooted planar rotations individually in the prescribed numerical order of the $F$ components. A bit on each packet specifies its $b$ end, with the fixed site reading $s$. The encoded rotation now exhibits the functional graph on its anonymous packets. Each of its components has maximum undirected degree at most three, since $r$ is injective and a packet contains at most two possible images. Reading it as the prescribed named component costs at most $v\,6^v$ choices on $v$ vertices: pick a root image and propagate local neighbour bijections along a tree. These costs multiply to $C_3^m$, after which $r$ and the original order are recovered. Including all offsets preserves the exponential bound.

[Direct checker](verify_full_commutator_packet_endpoints.py). It compares the binary rank test to a separate abelianization of all six first-return families after contracting a Schreier tree. It also checks (3) in characteristics two, three and five for every ordering and offset through five pairs.
