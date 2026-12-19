# A tree of three-matching stabilizers after one cyclic return

Use right actions and the [two-matching comparison over four cyclic blocks](two-matchings-over-four-cyclic-blocks.md). Take $p$ full and $r,w$ involutions on $n$ sites, allowing fixed points. Set
\[
                 s=pw,\qquad t=s^{-1}rs,\qquad L=(r,t,w),\qquad D=(r,s).
\]
The six returns are $r,w,s,wr,twr,p=sw$, up to conjugacy and inversion. Fixed-site returns of the involutions are included. Denote by $B$ the cycle rank of the connected incidence graph whose vertices are the $D$ and $L$ components and whose edges are their common $(r,t)$ orbits. Let $\widehat g$ denote the total genus of the doubled $D$ rotations in the [two-matching calculation](two-matchings-over-four-cyclic-blocks.md#the-two-registrations).

**On every binary homology pass, $B=\widehat g=0$.** Recording $D$ and attaching it to the individual $L$ components therefore costs at most $C^n$ choices. On every actual pass, each $L$ component passes the three-matching point-stabilizer test at $rt,rw,twr$, with its fixed-site involution returns. In addition both $s$ and $\beta=r s r$ are noncrossing prefixes of the same full $p$. Thus two more rooted permutation maps and a tree of their common cycles can be specified in the original $p$ order with at most $C_1^n$ choices. These statements allow arbitrary values of the comparison parameter $U$.

## The amalgam calculation

Changing $p$ to $s$ and killing the involution squares before taking stabilizers is legitimate. All $r^2,w^2$ words transport as the identity on sites. Each of their lifts is a native return or the square of an already imposed fixed-point return. Start therefore in the free product of $C_2(r),C_2(w),\mathbb Z(s)$. It has the splitting
\[
 \langle r,s\mid r^2=1\rangle
 *_{\langle r,t\mid r^2=t^2=1\rangle}
 \langle r,t,w\mid r^2=t^2=w^2=1\rangle,
 \qquad t=s^{-1}rs .
\]
The first inclusion of the amalgamated group is injective by reduced words in $C_2*\mathbb Z$. The other includes a free factor. Eliminating the redundant $t$ gives back the initial free product.

For the finite action, vertex stabilizers in the induced splitting of the point stabilizer correspond to $D,L$ components. Edge stabilizers correspond to $(r,t)$ orbits. This is also the based path-groupoid gluing of the Schreier graphs for the two vertex groups along the common two-involution diagrams, identifying the $t$ arrow with its path $s^{-1}rs$ on the $D$ side. The union is connected since it contains $p$. An orbit of two involutions is an alternating path or circuit. Filling the fixed-site involution returns and all $rt$ first returns kills its whole based loop group. For $t$ its fixed returns follow by conjugacy from those of $r$.

Temporarily omit $p$ and add all these $rt$ returns. The quotient is
\[
              F_B * \mathop{*}_{D_i} G_{D_i} * \mathop{*}_{L_i} G_{L_i}.
\]
Here $G_{D_i}$ fills $s,rt$ and fixed involution returns, and $G_{L_i}$ fills $rt,rw,twr$ and fixed involution returns. Indeed after the edge stabilizers disappear, taking a spanning tree in the incidence graph gives precisely this free product. The $L$ mixed word has the usual three-matching order, since $twr$ is cyclically $wrt$.

The single full $p$ return is zero in the abelianization before it is imposed, over any field. Its path $sw$ along the full orbit traverses every $s$ arrow once, and also every $w$ arrow once. The $s$ cycles are filled, the paired $w$ arrows cancel, and any fixed $w$ arrow is filled. The quotient after adding this return is itself a quotient of the original filled group. Consequently a binary pass gives $B=0$ and $H_1(G_{D_i};\mathbb F_2)=H_1(G_{L_i};\mathbb F_2)=0$ separately.

To bound $\widehat g$, write $m$ for the number of $r$ pairs, $V=c(s)$, $a=o(r,s)$ and $\eta_D$ for the number of alternating circuits of $(r,t)$. Let $u$ count $D$ components with no $r$-fixed dart. After filling $s$ and the involution returns, the $D$ graph groups have total rank $m-V+a$. Each alternating circuit contributes at most one binary row and paths retrace. In each of the $u$ components the sum of its circuit rows is zero because each $r$ edge occurs once directly and once transported by $s$. These are independent row dependencies. Therefore
\[
            0=\sum_i b_1(G_{D_i};\mathbb F_2)
                \ \ge\ m-V+a-\eta_D+u\ \ge\ \widehat g .
\]
For the last step the doubled Euler formula is $\widehat g=m+\widehat a-V-\eta_D$ with $\widehat a\le a+u$. The planar-map and incidence-tree codes of the two-matching calculation now apply without any genus or free-registration factors.

## Which three-colour returns are planar

Use the four-colour table from the [order-four action](two-rotations-on-a-cubic-graph-of-squares.md#the-two-order-four-generators). The even coarse sites $0,2$ give the black shore. The two $A$ colours are the forward and reverse arrows departing that shore, and likewise for $B$. These four-colour tables have no fixed steps. The binary return group is unchanged by writing the two square families for $A,B$ and the four mixed bicolour families in these coordinates.

For clarity, planarity of every three-colour residue follows algebraically even from a binary pass. Take one vertex per chamber and the four matching edges there, followed by one face per bicoloured polygon. If the chamber count is $2d$, there are $4d$ graph edges and say $F$ polygons. For any chosen residue, its three colours give an oriented rotation surface (opposite vertex rotations on the two chamber shores). If there are $V_3$ residues in total over the four omitted colours, their Euler sums give
\[
                         2V_3-2\sum g=-4d+2F.
\]
On each residue the binary sum of all its polygon rows vanishes. The dependence vectors form the vertex incidence vectors of a connected graph on the residues, with one edge per polygon joining its two incident residue types. Connectivity follows since all residues through one chamber are connected by their common polygons and adjacent chambers share a residue. The vectors thus have rank $V_3-1$. A binary pass requires $2d+1\le F-V_3+1$, so the displayed equality forces all genera zero.

In the four-block Bass--Serre coordinates use the parallel-edge words $(e_0,e_1,e_2,e_3)=(1,p,pwr,r)$. At black coordinates the $A$ step from $h$ to $h+1$ has identity voltage and the forward $B$ step has voltage $e_h e_{h+1}^{-1}$. In the residue with both $A$ colours and the forward $B$ colour, contract every filled four-step $A$ cycle. The two remaining transitions at $h=0,2$ are
\[
                         e_0 e_1^{-1}=p^{-1},
                \qquad  e_2 e_3^{-1}=pw=s .
\]
One bicolour family reads each separately and the other reads their product $p^{-1}s=w$. Thus this residue is the rotation pair $(p^{-1},s)$ with its two singleton-letter families and product family. Equivalently, its three cycle counts are those of $p,s,w$. It is connected because $p$ is full. Its genus zero equality gives $c(s)=1+|w|$, where $|w|$ is the number of transpositions. In particular $w$ is noncrossing in $p$ and $s$ is a prefix of $p$ in transposition length.

Interchanging the two banks, use the white coordinates in which $B$ shifts the coarse index with identity voltage. Keep the two $B$ colours and the forward $A$ colour. The two transitions now have voltages $e_0^{-1}e_1=p$ and $e_2^{-1}e_3=r s^{-1}r=\beta^{-1}$. This connected residue has the cycles of $p,\beta,p\beta^{-1}$. Planarity is exactly $\beta\le p$.

There is also a nonabelian consequence of the first residue. In the original prequotient with $s,w$ filled, contract the $s$ cycles to vertices. The resulting graph of the $w$ pairs is connected since $sw=p$ is full. It has $c(s)=1+|w|$ vertices and $|w|$ edges (fixed $w$ steps are filled). Thus it is a tree. In particular the $p$ return is already trivial in the prequotient, without adding any $rt$ returns. For a true pass the displayed free product after adding those returns therefore has trivial factors, including each $G_{L_i}$. Fixed-site returns should be retained when applying this statement to partial matchings.

## A named tree from the two prefixes

The original $p$ order specifies $s,\beta$ up to at most $4^{2n}$ choices by the noncrossing prefix bound. Put $c=\beta^{-1}s=rt$, $w=s^{-1}p$ and $\gamma=\beta^{-1}p=cw$. Take the two orbit sets of $H=(s,\beta)$ and $M=(w,\gamma)$, with one incidence for each cycle of $c$. Their joint action is transitive because it contains $s,w$. The permutations $\beta^{-1},s$ and $\gamma,w^{-1}$ give maps on these two orbit sets with common face permutation $c$. Using $c(s)+c(w)=c(\beta)+c(\gamma)=n+1$, the two Euler equalities sum to
\[
              o_H+o_M=1+c(c)+g_H+g_M .
\]
Connectivity gives $o_H+o_M\le1+c(c)$, hence both maps are planar and their incidence graph is a tree. Every object in this paragraph is on the original named sites. The remaining involution $r$ has to exchange $s$ and $\beta$ by conjugation and reverse the $c$ cycles. If $H$ is connected, one image determines $r$. In general $r$ may exchange separate $H$ components with compatible marked permutations.

## A connected three-matching component

If $L$ is connected, $B=0$ forces $X=o(r,t)=a$. Each $D$ component therefore has just one alternating $(r,t)$ orbit. If this orbit is a path it has no closed circuit row. If it is a circuit its one row is identically zero modulo two because each $r$ edge occurs twice. Thus zero binary homology in each $G_D$ forces its graph on $s$ vertices to be a tree. Also each component has at most one $r$-fixed dart, since $r,t$ are conjugate within it and a single alternating path has two ends in total. Summing over all $D$ components gives $V=m+a$ and $\lambda\le a$ where $\lambda=n-2m$. The prefix equality and $|w|\le n/2$ imply $a=1+|w|-m\le1+\lambda/2$. Consequently $X\le2$ and there are at most four cycles of $rt$.

Here is why this gives an exponential inventory in the connected-$L$ case, even with fixed darts. In one connected $L$ let $u,v$ be the numbers of $(r,t),(r,w)$ orbits. After filling these diagrams the loop group is the graph group with $u+v$ vertices and $e=c(r)$ edges, one per $r$ packet including its fixed darts. Read the mixed return in its inverse order $trw=(wrt)^{-1}$, using right path products. In one $trw$ step the incidence edges in the circuit row have packet names $[i],[it]$: the $t$-step turns at the $(r,t)$ polygon, $r$ keeps its packet, and $w$ turns at the $(r,w)$ polygon. Let $f=c(trw)$. The two rotation systems with this face order are $(tr,w)$ and $(t,rw)$. The sum of their binary face rows vanishes on each of their respective components. In the first system this follows because $itr$ lies in the same packet as $it$, in the second because $t$ preserves the component. Their joint action contains $r,t,w$ so these row dependencies have incidence rank $o_1+o_2-1$ for their respective orbit counts. Thus $e-u-v+1\le f-o_1-o_2+1$. The product of two partial matchings has one cycle per path and two per circuit, with path count equal to half the total number of fixed darts of those matchings. Substituting
\[
 2u=c(rt)+(\mathrm{fix}(r)+\mathrm{fix}(t))/2,\quad
 2v=c(rw)+(\mathrm{fix}(r)+\mathrm{fix}(w))/2
\]
and $2e=n+\mathrm{fix}(r)$ in this inequality, and comparing with the sum of the two rotation Euler equalities, forces both genera zero. This argument works on each connected $L$ separately. The map $(tr,w)$ is therefore planar with at most four vertices in the case at hand. Record the rooted planar map at exponential cost, and align its at most four named rotation cycles to the known $(r,t)$ alternating orbits at polynomial cost. The latter orbits are paths or circuits with prescribed colours and total size $n$. This recovers $L$, and the incidence tree recovers the remaining $D$ data at exponential cost.

[Verification of the ranks on the separate components, both prefix equalities and the common-cycle tree](verify_amalgam_of_four_block_returns.py).
