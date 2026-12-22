# Two commutator actions from bipartite pinned matchings

Use the [single pinned matching](a-pinned-matching-in-the-contact-permutations.md)
on $2t+2$ sites, $t\ge1$. Keep the pair $(0,1)$. Put $E_i=2i$,
$O_i=2i+1$ for $i\in[t]$ and take $A(E_i)=O_{S i}$ for an arbitrary
permutation $S$. Put $T=(1,\ldots,t)$ and use rightmost-first products.
Thus $S,T$ specify a transitive action of a rank-two free mother,
with the generator $T$ full and the name $1$ distinguished. Set
$$
 R=ST,\quad V=TST^{-1},\quad W=TRT^{-1},\qquad
 C=SV^{-1}=RW^{-1}.
$$

**Criterion.** The pinned matching passes precisely under the following
conditions.

1. Both pairs $(S,V)$ and $(R,W)$ are transitive and plane with
   common product $C$ when the second permutation is inverted.
   Thus $c(S)=c(R)=a$ and $2a+c(C)=t+2$.
2. The edge $1$ between its $S$ and $V$ cycles is a bridge in their
   bipartite incidence graph.
3. The following group with entirely cyclic indexing is trivial.
   $$
      u_1=1,\qquad v_{S i}=v_{T^{-1}i}u_i v_i,\qquad
                  u_{S^{-1}i}=u_i v_i u_{T i}\quad(i\in[t]).          \tag{1}
   $$

In particular $t$ must be odd. Every action satisfying the criterion
contributes to the lower-bound test with linear size, and at fixed
$a,b=c(C)$ the number of possibilities is bounded by
$$
                          C_0^t \min(a!,b!).                         \tag{2}
$$
Both $a,b$ must thus exceed order $t/\log(2t)$ along any subsequence
on which the normalized logarithm tends to infinity.

## Two orbit tests before counting cycles

Write $z_1=x,\ z_{E_i}=u_i,\ z_{O_i}=v_i$. The pinned presentation
uses the rows of (1) with two exceptions. At $i=1$ in the first
family use $x$ in place of $v_t$, and at $i=t$ in the second use
$x$ in place of $u_1$. The extra relation is
$$
                              v_t x u_1=1                            \tag{3}
$$
and $u_1$ is initially free.

If $S,V$ are intransitive, choose a nonconstant integer function $f$
on their joint orbits, zero at $1$. In additive notation
$u_i=f_i,\ v_i=-f_{T i},\ x=0$ solves all the pinned relations.
Indeed $f_{TS i}=f_{T i}$ and $f_{S^{-1} i}=f_i$, and $v_t=u_1=0$.

If $R,W$ are intransitive, an orbit-constant $f$ gives
$u_i=f_i,\ v_i=-f_i$ for the cyclic relations since
$f_{S i}=f_{T^{-1}i}$ and $f_{S^{-1} i}=f_{T i}$. If $1,t$ are
in the same orbit, take the function zero there and nonzero elsewhere
and use $x=0$. If they are separated, work modulo three and put
$f_1=1,\ f_t=-1,\ x=1$. Both boundary values $u_1,v_t$ now equal
$x$ and (3) holds since $3x=0$. This rules out the second orbit
even when a binary test alone cannot detect it.

## The two equalities and the bridge

Let $P$ fix $0$ and advance the other $2t+1$ sites in numerical
order. Then
$$
      c(AP)=c(S)+c(R),\qquad
      q=o(A,P^2 A P^{-2})=c(C)-\delta,\quad
      \delta=[1,S1\text{ lie on different } C\text{ cycles}].
$$
Indeed $AP$ uses $S^{-1}$ on $E$ and, after bypassing $0,1$,
uses $R$ on $O$.

For the second formula first use $T$ separately on both tracks
$E,O$, fixing $0,1$, in place of $P^2$. The resulting conjugate
matching joins $E_i$ to $O_{V i}$ and has the pair $(0,1)$. Its
alternating circuits with $A$ away from $(0,1)$ read $C$ on the
$O$ track. To restore $P^2$ left multiply the two-track successor
by $(E_1\,1\,O_1)$. After bypassing $0,1$ on the new alternating
circuits, this exchanges $E_1,O_1$ on the conjugate matching.
They were in the circuits of $S1,1$ respectively. Different circuits
merge. A common circuit stays one circuit, since the two sites
are on opposite tracks. In detail, cutting the two incident
conjugate edges leaves a path between these sites and a path
between their former mates, and the exchange joins the two paths.
If the sites are mates the exchange changes nothing.

By transitivity,
$$
     2c(S)+c(C)\le t+2,\qquad 2c(R)+c(C)\le t+2 .
$$
The pinned cycle test is $c(S)+c(R)+c(C)-\delta=t+2$.
Hence both inequalities are equalities and $\delta=0$.
Since $S$ and $R$ have the same sign, $T$ is even and $t$ odd.

To see the bridge assertion, rotate the edges at the two classes
of vertices by $S,V^{-1}$. A product walk visits each edge on its
two sides at the positions $i,S i$ on the $C$ cycles, using the
half-step through its $S$ vertex. A bridge is traversed both ways
by the same walk, because any closed walk crossing the cut returns.
For a nonbridge, erase the edge, retaining the two cyclic orders
by first return. Both endpoints retain positive degree. If the two
visits belonged to the same walk, erasing the edge would split
that walk, raising the product cycle count by one while preserving
connectivity and both vertex counts. This contradicts the cycle
inequality on $t-1$ edges. Thus $\delta=0$ is exactly condition 2
under condition 1.

## Removing the pin over arbitrary groups

For $i\ne1$ put $y_i=v_{T^{-1}i}u_i$. At edge $1$ put
$y_1^S=xu_1$ and $y_1^V=v_t x$. Elsewhere use the same $y_i$
on both sides. The cyclic rows with the pin say
$$
       v_{S i}=y_i^S v_i,\qquad
       u_{S^{-1}i}=u_i y^V_{T i}.
$$
Thus the products of $y^S$ around $S^{-1}$ are one, by the first
rows. The second rows give products of $y^V$ around $V^{-1}$
equal to one. Inverting the latter products gives inverse labels
in $V$ order.

In these rotations $S^{-1},V$, which still give equality, a single
bridge with independent labels at its two ends must have both labels
trivial. To check this directly, take a spanning tree containing
the bridge and contract all its other edges. At a contracted edge
the two cyclic words read $h U$ and $h^{-1} W$ after rotating and
possibly interchanging them. Their equations give the new cyclic
word $U W=1$. This concatenates the orders with the contracted
slots removed. Each contraction removes one vertex and one edge
and leaves the product walk count unchanged, by skipping the two
occurrences. After contraction the bridge joins two vertices and
every other edge is a loop. The two ends of different loops at one
vertex cannot alternate. Indeed the tree alone has a single walk,
and each additional loop switches two continuations. All switches
must split walks by equality, whereas two alternating switches
performed first would give a split followed by a join.
Thus in each of the two words, starting at the bridge, the other
letters cancel by successively removing adjacent inverse pairs.

We obtain $xu_1=v_t x=1$. Now (3) gives $u_1=1$ and then
$x=v_t=1$. The very same bridge argument in (1), with both
edge labels $v_t u_1$, gives $v_t=1$ there. Consequently the two
presentations give isomorphic groups by adjoining or dropping $x=1$.
Together with the orbit and cycle arguments this proves the criterion.

## Counting the remaining identifications

A transitive plane pair has at most exponentially many possibilities
up to simultaneous naming. For example, in the bipartite incidence
graph take a spanning tree with its cyclic orders and specify the
ends omitted in each tree gap. The omitted edges are a noncrossing
matching in the tree walk by the same switch argument.

First prescribe $(S,V)$ up to naming. A conjugator $T$ from $S$
to $V$ permutes the $a$ cycles and shifts their origins. The shifts
cost at most $2^t$ and naming the starting position on the full $T$
costs at most $t$. Alternatively prescribe both anonymous pairs and
identify their common $C$. This takes at most $2^t b!$ choices
by the same argument, and $T=S^{-1}R$ is now determined. This proves
(2). Since $2a+b=t+2$, one may use $\lfloor(t+2)/3\rfloor!$
in (2) uniformly.

## A group only on the commutator cycles

In (1) one can reduce to $b-1$ generators and $b-1$ cyclic return
relations. Use one $h$ per $C$ cycle, writing $h_i$ at site $i$,
and set $h_1=1$. Form
$$
   y_i=h_{S i}^{-1}h_i,\qquad
   d_i=y_{R^{-1}i}\ y_{S^{-1}i}\ y_{Ti}^{-1}\ y_i^{-1}.
$$
Require $d_{C^{1-l}i}\cdots d_{C^{-1}i} d_i=1$ on each length $l$
cycle of $C^{-1}$, omitting any one cycle. These equations give
a group isomorphic to (1).

Here is a direct proof. The product equations of $y$ around
$S^{-1},V^{-1}$ give exactly the displayed representation by $h$.
Indeed $h_{S i}=h_{V i}$ is just constancy on $C$ cycles. Thus the
substitution satisfies the product equations. Conversely take the
graph on the $C$ cycles with edges joining $[S i]$ to $[i]$. In the
rotations $S,V^{-1}$ these are the two product-walk sides
of edge $i$. Choose a spanning tree in the original bipartite
incidence graph. Its complementary edges are a tree on the $C$
cycles. To see connectivity, a cut of product walks has even
incidence at each vertex of the original graph, so cannot be
supported on a tree. The count follows by equality. Solve first
for the $h$'s along these complementary edges. The remaining $y$'s
are determined by stripping original tree leaves in the product
equations. This proves the assertion over any group.


Put $w_i=v_{T^{-1} i}$ so $u_i=w_i^{-1}y_i$ and $w_1=y_1$.
The two systems of rows become left transports
$$
 w_{V i}=y_{T^{-1}i} w_i,\qquad
 w_{S^{-1}i}= y_{S^{-1}i}y_{Ti}^{-1}y_i^{-1} w_i .
$$
Transport around each $V$ cycle is trivial by the $S^{-1}$ product
rule. Around an $S^{-1}$ cycle the outer $y$ terms telescope and
the remaining terms use the $V^{-1}$ product rule. Taking first
the second step and then the first gives $w_{C^{-1}i}=d_i w_i$.

These three families of circuits suffice for unique transport from
$w_1$ once all but one of the mixed circuits are imposed. Indeed
choose a tree of names using the two kinds of arrows and determine
all $w_i$ on that tree. Change coordinates at each name by the
resulting $w_i$ so all tree arrows have identity transport.
In the adjacency graph of the three circuit families each arrow
joins its own generator circuit to its mixed circuit. The graph
is connected by transitivity, and deleting the tree arrows leaves
it connected by the same even-incidence argument. This leaves
$t+1$ arrows on $t+2$ circuits. Strip leaves toward the omitted
circuit to force every remaining arrow to be the identity in these
coordinates. All the reconstructions use words, giving inverse
group substitutions as claimed.

[Checks of the orbit witnesses, both products and noncommuting presentations](verify_bipartite_pins.py)
