# Arbitrary paired noncrossing chords in the mother group

In the [tree insertion test](paired-insertions-in-a-tree-of-the-commutator-mother.md)
we can drop the entire underlying tree of $s,v$ cycles.
**Every pair of noncrossing systems is allowed**, with independent
orientations on all chords. The sphere size now depends only on
the number $r$ of pairs, even if there were many more tree sites.

Take a full order $H$ on $4r$ marks, $r\ge1$. Give $2r$ of
them a noncrossing matching in red, the rest a noncrossing
matching in blue. Crossings between colours are allowed. Write
the two ends of each red chord as $p,u$ and those of each blue
chord as $w,q$, in either order. Vary **any bijection** from
red chords to blue chords. Name the ends of each matched pair
by the same index $i$. Compose rightmost first and put
$$
                P=\prod_i(p_i\ w_i\ u_i\ q_i),\qquad D=P H.
$$

Start at a fixed cut of $H$ and form a running product on the
right, initially one. At $p_i$ use $z_i$ and at $u_i$ use
$z_i^{-1}$. At blue marks do nothing. Write $L_t$ for the
product just before mark $t$. The cycle closes freely. Each
right side below is a path in the tree of red chords.

Count a bijection if
$$
 \begin{aligned}
                     c(D)&=r+1,\\
  \langle z_1,\ldots,z_r \mid
               z_i=L_{w_i}^{-1} L_{q_i}\text{ for all }i\rangle&=1 .
 \end{aligned}                                                   \tag{1}
$$

Write $B_r$ for the maximum count on any fixed oriented input.
Then
$$
                       B_r\le 48(4r) 2^{O(r)} S_{16r+4}.         \tag{2}
$$
In particular finding any sequence with unbounded $\log B_r/r$
would prove the sphere lower bound. The converse follows from
the tree insertion test, since its $M_n$ is bounded by
$\max(1,B_1,\ldots,B_n)$. The construction below uses the
[three-block mother and its signed words](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles).

## A group on the cycles of $D$

Give each mark $t$ the letter $h_t$ of its $D$-cycle. Pin any
one letter to one by a singleton word. Impose
$$
                       h_w^{-1} h_p h_q^{-1}h_u=1               \tag{3}
$$
for each matched pair, dropping its index. We prove this group
trivial under the second condition in (1).

Think of $h_t$ as the value just **after** $t$. The value just
before it is $h_{H^{-1}t}=h_{P t}$. Equation (3) gives the two
identities
$$
 z_i=h_w^{-1}h_p=h_u^{-1}h_q,\qquad
 b_i=h_q h_p^{-1}=h_u h_w^{-1}.
$$
Thus the jumps at $p,u$ are right multiplication by $z_i,z_i^{-1}$
and those at $q,w$ are left multiplication by $b_i,b_i^{-1}$.
Both families close freely by their respective noncrossing
conditions. Let $T_t$ be the blue running product on the left
just before $t$. With $h_*$ the value at the cut, the value
before $t$ is
$$
                          T_t h_* L_t .
$$

The blue product just after $w$ equals the product just before
$q$ since every intervening blue pair cancels, also across the
cut. Comparing $h_w$ just after $w$ with $h_p$ just before $q$
gives exactly $z_i=L_{w_i}^{-1} L_{q_i}$. In the other direction
the red product just after $p$ equals that just before $u$.
Comparing $h_p$ just after $p$ with $h_q$ just before $u$
gives $b_i=T_{u_i}T_{p_i}^{-1}$. These identities have used
no commutativity.

It follows from (1) that all $z_i$ are one. To finish, first
consider additive solutions of (3) over the rationals. Write
$C_{ij}$ for the indicator of $p_j$ in the open forward interval
$(w_i,q_i)$ minus that of $u_j$. The red system is $z=Cz$.
The blue system is $b=C^\top b$. Indeed
$$
 {\bf1}_{q_j\in(p_i,u_i)}-{\bf1}_{w_j\in(p_i,u_i)}
 =
 {\bf1}_{p_i\in(w_j,q_j)}-{\bf1}_{u_i\in(w_j,q_j)} ,
$$
by the cyclic order of the four marks. The trivial red group
gives invertibility of $I-C$ by abelianization. Hence $b=0$
as well, so every additive solution is constant, zero after
pinning.

Now in the full group the already proved $z_i=1$ leaves only
the identifications $h_p=h_w$, $h_q=h_u$ and the pin. If they
left two or more classes, assigning a rational one on a class
away from the pin and zero elsewhere would give a nonzero
additive solution of (3). This proves triviality in the full
group. This step avoids assuming that trivial abelianization
alone suffices.

## The two rotations

Use a single vertex with one oriented loop for each letter.
Before the pin, rotate the occurrences at the source ends by
$D$ and at the target ends by $D^{-1}$. In (3) the turns at
sources form the matching $M$ and those at targets form $N$,
where
$$
            M=\prod_i(w_i\ p_i)(q_i\ u_i),\qquad
            N=\prod_i(p_i\ q_i)(u_i\ w_i).
$$
Both graphs are connected. For $M$ this is precisely the
identification argument above. For $N$ any function constant
on $\langle D,N\rangle$ orbits also solves (3) additively,
so is constant.

The identities
$$
                M P=\prod_i(w_i\ q_i),\qquad
                N P=\prod_i(p_i\ u_i)
$$
show that $M D,N D$ both have $r+1$ cycles by noncrossing
in $H$. Inverting the rotation at the targets does not
change this count since $N$ is an involution. Each side
therefore has rotation sum
$$
                         (r+1)+2r+(r+1)=4r+2
$$
on $4r$ ports. These are connected plane rotations. Place the
pin occurrence at its two ends in corresponding opposite gaps.
Its turn joins the two sides by one bridge, preserving the
plane equality. The signed walk group is precisely (3) with
the pin. Its total length $4r+1$ gives $16r+4$ tetrahedra.

For the inverse, the signed walk transfer has multiplicity at
most 48 with walks considered up to cyclic start and reversal.
Recover the orientation of each letter and choose a direction
for each word. Mark the four roles $w,p,q,u$ on the occurrences
of each long word. All these choices cost at most $2^{O(r)}$.
Remove the pin. The source orders recover $D$, the words give
$P$, and hence $H=P^{-1}D$. The choice of the image of the
first mark among $4r$ sites numbers the full order and recovers
every matched pair. This proves (2).

[Checks of both orders, group identities and the signed transfer](verify_arbitrary_paired_chords.py)

## Exact inverse and finite groups

In fact the group in (3) with the pin is **isomorphic** to
the red path group whenever $c(D)=r+1$ and $\langle D,M\rangle$
is transitive. This requires no rank condition.

Given any solution in the red group put
$$
      a_{p_i}=a_{q_i}=z_i,\qquad a_{u_i}=a_{w_i}=z_i^{-1}.
$$
An $M$ edge ending at $t$ carries label $a_t$, so opposite
directions give inverse labels. The product around each $M D$
cycle is one. Indeed write $l_t$ for the red running value
**after** mark $t$. Then
$$
                         l_{M D t}=l_t a_{M D t}.
$$
For a red $H t$ this is the usual update. For a blue $H t$,
the involution $M P$ takes it to the opposite blue end, and
the equation uses $z_i=L_{w_i}^{-1}L_{q_i}$ or its inverse.

The graph of $D$-cycles and $M$ edges is connected and plane
as above. Integrate the labels on a spanning tree from the
pinned vertex. After this substitution the tree labels are
one. The remaining edges form a tree on the $M D$ circuits.
For connectivity, any nontrivial cut of these circuits would
give a nonempty even subgraph on the first tree. Indeed at
each vertex the circuit sides change an even number of times
in the rotation, and the full circuit adjacency is connected
by transitivity. The edge count now gives a tree. Taking leaves,
the identity products force the remaining labels to one in
the new coordinates. This proves that the uniquely determined
values at the original vertices obey $h_t=h_{M t}a_t$ on every
edge. They satisfy (3) and recover precisely the original $z_i$.
Conversely the $z_i$ from (3) recover all $h_t$ by this same
tree propagation. These are inverse substitutions.

If the red group is finite of order $d$, both rotations are
connected by the additive argument above, since $I-C$ still
has full rational rank. Write $B_{r,d}$ for the corresponding
maximum with $c(D)=r+1$. Then
$$
               B_{r,d}\ \le\ 2^{O(rd)} S_{(16r+4)d}.            \tag{4}
$$
Use the free mother on the $h$ letters with words (3) and the
pin. Take the regular action of the presented group. Each
word acts identically on the sheets, and its based returns
with all access paths generate the kernel of the presentation
map. This kernel is the stabilizer. Hence the
[direct ordinary construction](sheet-tree-normalization-in-the-free-mother.md#direct-count-for-all-ordinary-actions)
passes in degree $d$.

For recovery allow the initial 48 choices of the signed walk
transfer. After subdivision each left site carries a copy of
the base turn graph, with its turns and rotations. Mark the
same distinguished incidence in each copy in at most
$(8r+2)^d$ ways. Identify the copies by propagating these
incidences through turns and rotations. The opposite ends of
each occurrence are paired through a right site, so passing
to the common names recovers every base pairing. The inverse
for (2) now applies. This proves (4) even though the base words
themselves vary.
