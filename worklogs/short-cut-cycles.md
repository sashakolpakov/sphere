# Short coefficient cycles across the two-edge cut

All products act rightmost first. In the
[two-edge-cut doubling](two-cut-doubling.md) one can arrange that
the coefficient has order dividing twelve. In fact one may prescribe
the entire cycle type
$$
                   1^1\,2^n\,3^1\,4^{n-1}
$$
on the $6n$ sites. The main step is choosing the omitted transversal
so that **no two omissions are consecutive** around a coefficient
cycle. A version without adding any sites has at most one exception
at the chosen join, and also gives order dividing twelve.

Write $L_n$ for the maximum of the two-edge-cut test at the displayed
type, and $L_n^+$ for the maximum allowing also $2^{n+1}3^2 4^{n-2}$.
In both counts the unknown acts by $2n$ triples, all its triple
matches cross the cut, and the coefficients are fixed numerically.
For an absolute constant $C$ and $q=6N+1-w$,
$$
 \begin{aligned}
   S_{N,w}&\le C^N L^+_{2q},\qquad S_{N,w}\le C^N L_{2q+2},\\
   L_n &\le L_n^+\le (6n)^2\,192(6n+1) S_{8(6n+1)} .
 \end{aligned}                                                    \tag{1}
$$
The last inequality is immediate from the cut comparison. The
first two follow from the same construction using the more specific
inputs below.

## The balanced input

Use the [balanced free involution](balancing-the-free-involution-by-erasing-a-tree.md)
on $n=2q$ indices. Its data are $A,B,\pi$ with $\pi$ a perfect
matching, $c(A)+c(B)=q+2$, and every pair transitive with the
cycle equality. The product equations
$$
                        a_i b_i=a_{\pi i} b_{\pi i}
$$
on the $A,B$ cycle letters force separate constancy in every group.
Use the [three lists](a-doubled-matching-between-two-fixed-cubic-actions.md#the-upper-estimate-needs-only-one-exchange-between-the-copies)
with any chosen index $s$. The permutations on $3n$ sites are
$$
      X=\prod_i (u_i\,v_i\,z_i),\qquad
      K=(u_s\,v_s)(A\oplus B\oplus\pi).
$$
Thus $K$ acts by $A,B,\pi$ on the respective lists before the
join. The $u,v$ slots are positive, the $z$ slots negative.
This is a free cubic input with $n+1$ cycles of $K$ and marked
site $u_s$. Indeed the negative letters occur twice, giving the
product equations, and at $s$ we identify $a_s=b_s$. The joined
letter generates the entire infinite cyclic group. The connected
plane pairs and their joins give the remaining hypotheses as in
the linked construction.

For the count, fix $A,B$ and vary the matching. The resulting
$K,V$ have exponential inventory up to naming by their cycle equality.
On each representative keep the three list marks and the two joined
sites. Undoing the join and reading the $X$ triples recovers the
two original actions on the same index set. A single index image
recovers the original numbering since $A,B$ are transitive together.
The negative list then gives the matching. This remains true after
the padding below by deleting the two marked new indices.

## A transversal in the positive graph

Consider the graph whose vertices are the positive $K$ cycles,
and whose edge $i$ runs between the vertices at $u_i$ and $v_i$.
This is the bipartite incidence graph of $A,B$ with the endpoints
of edge $s$ identified. There are $q+1$ vertices. Its binary edge
columns, with one vertex coordinate deleted, are denoted $d_i$.

The $q$ vectors $d_i+d_{\pi i}$, one per matched pair, form a basis.
Indeed an assignment orthogonal to them, extended by zero at the
deleted vertex, solves the product equations over $\mathbf F_2$.
Separate constancy and the identification at $s$ imply the assignment
is zero. Expanding the determinant by multilinearity now gives a set
$T$ of $q$ indices, one per matched pair, whose positive edges form
a spanning tree. The loop at $s$ cannot occur in $T$. Before the
identification,
$$
                             E=T\cup\{s\}
$$
is a spanning tree on the $A,B$ vertices. Adding the edge $s$
connects the two copies of the split vertex, and there are exactly
$q+1$ edges on $q+2$ vertices.

## Alternating colours in the contracted order

On positive slots put $\rho=A\oplus B^{-1}$, and let $J_D$ exchange
$u_i,v_i$ at each index $i\in D$, fixing the rest. Since $E$ is a
tree, $\rho J_E$ is a single cycle. Every successive exchange joins
two distinct cycles, as seen by tracking the components of the
partial tree. Let $R$ be the complementary index set, of size $q-1$.
Then
$$
     c(\rho J_E J_R)=c(AB^{-1})=q=1+|R|.
$$
The first equality follows by taking two steps on one shore, and
the second from the original cycle equality.

Thus the chords $u_i v_i$ for $i\in R$ are noncrossing in the
$\rho J_E$ order. Otherwise taking two interlaced chords first
would force a join after a split, contradicting the count.
Read only the $2|R|$ slots of these chords in this order and colour
them alternately. Each chord has opposite colours at its ends,
because the slots strictly between them on either arc are paired
internally. There is nothing to colour when $R$ is empty.

Importantly, any two residual slots consecutive around the original
$A$ or $B$ cycle are consecutive in the restricted order, possibly
in reverse. Indeed $\rho J_E$ agrees with $\rho$ on a residual
slot. For $B$ use the reversed direction. The join at $s$ affects
only adjacencies with one of $u_s,v_s$, so the same conclusion
applies to all residual-residual adjacencies of $K$.

## The omitted sites

Let $S$ contain $z_i$ for $i\in T$, $u_s$ at $s$, and one fixed
colour on all slots of the residual chords. This omits one site
per $X$ triple. If the successor $K u_s$ is a residual slot,
choose the colour to retain it. Otherwise the successor is
retained automatically, including when it is $v_s$.

The incidence graph of $K$ cycles and $X$ triples on the remaining
sites is a tree. The rows of $T$ subdivide the positive spanning
tree. In every other row a positive endpoint and a negative
endpoint remain. These rows attach each negative vertex exactly
once as a leaf path, since $T$ meets every matched pair once.

There are no adjacent omissions at the negative cycles, nor at any
positive adjacency avoiding $u_s$. In particular an omitted singleton
is impossible. The sole possible consecutive pair is
$$
                            K^{-1}u_s,\quad u_s .
$$
If inserting a pin $o$ immediately before $u_s$, retain the pin.
This separates even that pair, and adds just one leaf to the
incidence tree at the new singleton row of the extended $X$.

## Obtaining the exact type with one extra matched pair

Choose any original index $i$. Add two new indices $h,l$, matched
to each other. Make $h$ a singleton of $A$ and insert $l$ immediately
after $i$ in $A$. Insert $h,l$ consecutively after $i$ in $B$.
Use the resulting $A',B',\pi'$ with parameter $q+1$.

The product equation at the new pair gives exactly $a_h=a_i$.
All old equations survive. The cycle counts and transitivity
persist in the required form. In detail, $A'(B')^{-1}$ extends
$AB^{-1}$ by the two-cycle $(h\,l)$. In $A'\pi'$ the old step
from $\pi i$ to $Ai$ now passes through $l,h$. In $B'\pi'$ the
old step from $\pi i$ to $Bi$ now passes through $h$, and $l$ is
fixed. Each pair is connected since the insertions attach the new
sites to the old action. The two new sites can be deleted to
recover the input.

Now choose $s=h$. The successor of $u_s$ in the joined cycle is
$v_s$. Its only other neighbour is $v_i$. Choose the residual
colour to retain $v_i$ if necessary. This gives no consecutive
omissions anywhere.

Write $n$ for the resulting number of triples. As in the doubling,
let $P$ be first return of $K$ off $S$, fixing $S$. The cycles
of $KP^{-1}$ are the omitted runs followed by one retained site.
With no consecutive omissions they are $n$ doublets and $n$
singletons. Hence $K_0(+i)=-Ki,\ K_0(-i)=+P^{-1}i$ has $n$
four-cycles and $n$ doublets. The ordinary split at any omitted
site replaces one four-cycle by a singleton and a triple.

## The split without padding

If there is one exceptional pair $a,b=Ka$ of omitted sites, put
$c=Kb$ and $d=P^{-1}c$. Here $c,d$ are retained and may coincide.
There is one six-cycle
$$
                    (-a,\ +a,\ -b,\ +b,\ -c,\ +d)
$$
of $K_0$. Exchange the outputs at $-a,+b$, giving
$$
                    (-a,\ -c,\ +d),\qquad (+a,\ -b,\ +b).
$$
All other cycles have lengths two or four. The type is exactly
$2^{n+1}3^2 4^{n-2}$. There are still just two sign-preserving
arrows. The face proof of the [doubling](two-cut-doubling.md)
uses only that the transposition of outputs joins a plus site
in $S$ to a minus site. Here it is $(+a\;\;-c)$, so the proof
and the marked-letter condition are unchanged.

For clarity, on minus sites use letters $x_i$. The initial
equalities are now $x_i=x_{Ki}$ on $S\setminus\{a,b\}$ together
with $x_a=x_c$. The plus letters are $x_{Ki}$ except at $+b$,
whose letter is $x_b$. Root the retained incidence tree at the
triple of $a$. At every other row the omitted position has
identical letters on the two copies, including row $b$. At a
$K$ vertex the equalities to be proved are the ordinary ones
around the cycle with $b$ bypassed, using $x_a=x_c$ in place
of its two steps. The same leaf induction therefore gives
$x_i=x_{Ki}$ on every retained site. The root comparison now
gives $x_a=x_b$. These are exactly the old relations and the
converse substitution is immediate.

In either split, at fixed $K,V$ send $S,XS$ and the two output
sites of the exchange with their images under the doubled $X$.
This is at most exponential. The other coordinate system also
works by naming the plus tree as in the doubling. The balanced
input bound and the free cubic comparison give (1).

[Checks of the tree order, both colour choices and the two splits](verify_short_cut_cycles.py).
