# The square of $sr$ in the commuting mother

Use $\Gamma=\langle r,s,v\mid sv=vs\rangle$ and the
[return subgroup](all-finite-quotients-of-the-commuting-register-mother.md)
on $r,H=vrs,K=Hr,h=vs^{-1}$. Put $w=sr$, so
$$
                   K=h w^2,\qquad r=s^{-1}w .
$$
The permutations act rightmost first. We count transitive
degree-$m$ coset actions up to names, assuming only that the
stabilizer modulo its return subgroup has finite abelianization.

**Theorem.** If the transposition length $|K|=m-c(K)$ is at most
$k$, the number of actions is at most $C^m(2k)!$ for an absolute
$C$. This gives an exponential bound for $k=O(m/\log(2m))$
independently of the number of joint orbits of $r,H$.
For arbitrary $K$, the induced permutation of $s$ on the $h$
cycles gives orders in which the ordinary pairs of $w$ defined
below form a noncrossing partial matching.

## Separating the cycles changed by $K$

Use the $n=c(h)$ cycles of $h$ as vertices. Commutation makes
$s$ act on the vertices by a permutation $S$. The orbits of
$h,w^2$ are also the orbits of $h,K$. Let $D$ be the union of
those orbits on which $K$ is nonidentity. Suppose that there
are $d$ such orbits with $f$ cycles of $h$ and $l$ cycles of
$w^2$ in total. The cycle inequality on these orbits gives
$$
                     f+l\le |K|+2d\le3k .
$$
Indeed the product is $K$, and each such orbit costs at least
one unit of $|K|$. Also $l\le 2k$ since $f\ge d$.

On the complement of $D$, $w^2=h^{-1}$. The permutation $w$
permutes the $w^2$ cycles by an involution. Enlarge $D$ to
$A=D\cup wD$ to keep entire $w$ cycles together. This adds
at most $l$ cycles, each a whole cycle of both $h$ and $w^2$.
Thus $A$ consists of $p\le3k$ vertices and contains at most $4k$
cycles of $w^2$. Call its vertices exceptional. Let $q$ be the
number of orbits of $h,w$ on $A$, zero for $A$ empty.
Each such orbit meets $D$, so $q\le d\le k$.

On the other vertices $w$ induces an involution. Extend it by
the identity on the exceptional vertices and call the result
$J$, with $j$ transpositions. Let $o=o(S,J)$. Transitivity of
the original action gives
$$
                             o\le 1+p-q .                       \tag{1}
$$
Indeed joining the exceptional vertices within each of their
$q$ orbits makes the graph of $S,J$ connected, since the
generators $s,w,h$ generate the original action.

## An additive character on the coset graph

Give each $s$ arrow an arbitrary rational value depending only on
its source vertex, and give all $h$ arrows value zero. Give the
$w$ arrows from the two ends of each $J$ transposition opposite
values, constant on each source vertex and otherwise arbitrary.
Use zero on all remaining $w$ arrows. Use negative values on
reverse arrows. These $n+j$ parameters respect every relation
of the mother, since in the generators $s,h,w$ the only relation
is $sh=hs$. All $K$ arrows already have value zero, so a step
of $H=Kr^{-1}$ has the value of the inverse $r$ step at the same
starting site.

Write $R=S^{-1}J$, and let $c_0$ count its cycles avoiding the
exceptional vertices. Vanishing on all $r,H$ returns costs at
most $c_0+p$ linear conditions. On an ordinary source vertex an
$r$ step projects to an $R$ step with a value depending only on
the vertex. Applying $K$ only affects sites in $A$. Outside $A$
the sequences of $r$ steps project to paths from $S^{-1}A$ to
$A$ or to cycles avoiding $A$. Here $A$ in a vertex expression
denotes its set of vertices.

For each cycle avoiding $A$ impose zero sum. For each exceptional
vertex $i$ take the $R$ step to $S^{-1}i$, then follow $R$ until
the first visit to an exceptional vertex. Use the value of the
inverse $s$ step from $i$ for the first step and the actual
projected values for the rest. Impose zero sum on each of these
$p$ lists. An $r$ step leaving $A$ starts one of these lists,
indexed by the vertex of the site reached by $w$ before the
inverse $s$ step. An $H$ walk reads the same lists backwards,
possibly changing sites by $K$ at their ends. Cyclic shifts of
the lists do not change the sums. This proves the claimed cost.

The remaining assignments are differences of site potentials.
Indeed they define additive homomorphisms on the stabilizer
killing all the return words and their conjugates along access
paths. Finite abelianization makes these homomorphisms zero.
Integrating along any path from one root gives the potentials.
They are constant on each $h$ cycle and on each of the $q$
exceptional orbits since $w$ also has zero values there.
In addition the two endpoints of every exceptional list have
equal potentials. In fact the list starting with the inverse
$s$ step from $i$ is realized starting at a site of vertex $i$
and then following the specified $r$ steps. All the imposed sums
are zero. Merge the $q$ orbits by identifying these endpoints,
and write $q_0$ for the number of remaining classes. Thus
$$
             n+j-c_0-p\le n-p+q_0-1,\qquad c_0\ge j+1-q_0 .
$$

Write $a=c(R)-c_0$. Form the graph on the $o$ joint orbits
of $S,J$ and the $q_0$ classes, one edge per $R$ cycle meeting
the exceptional set. Its exceptional vertices all belong to one
class by the endpoint identifications. The graph is connected
by transitivity of $h,w,s$. Thus $a\ge o+q_0-1$. If the
exceptional set is empty this still holds with $o=1$.
The cycle inequality now gives
$$
 0\le n+2o-c(S)-c(J)-c(R)
   \le o+j-c_0-a\le o+q_0-1-a\le0.                            \tag{2}
$$
Hence the graph is a tree and $c(S)=o$. Equivalently $S$ is
full in each orbit and $J\le S$ in transposition length.

There is a further restriction if the return quotient itself
is finite. At most one ordinary vertex can be fixed by $J$.
Indeed use one independent involution per such vertex in a free
product. Give $w$ arrows based there this involution, and all
other $w$ arrows identity. Give $h,r$ arrows identity. Then
$s=w r^{-1}$ has labels depending only on the source $h$ cycle,
since $w$ preserves each of these distinguished vertices and
$s$ takes entire $h$ cycles to $h$ cycles. Thus commutation holds.
The $K$ and $H$ arrows have identity labels, so all the required
returns vanish. Each involution occurs on a loop at a chosen
root. To see this, remove those $w$ arrows from the access graph
of $r,w,h$. It remains connected since each removed arrow stays
within one $h$ cycle. We can therefore approach and leave its
endpoints by identity-labelled paths. This gives a surjection
onto the free product, proving the restriction.

## Recovering the action

On ordinary vertices the $h$ cycle lengths and one phase per
vertex recover $w$ from $J$. A transposition of $J$ interleaves
two equal cycles of $h^{-1}$ using one offset, while a fixed
vertex uses the unique internal square root. The pair $S,J$
on each joint orbit costs linear bits by (2). Record lengths
in unary and mark the exceptional vertices. Once all the $h$
cycles have names in cyclic order, one phase per vertex gives
$s$ since $s$ commutes with $h$. The phases cost linear bits in all.

On $A$ record $h,w$ independently, initially up to names.
Write $p_2=o(h,w^2)|_A$ for the number of joint orbits there
and $e_*,l_*$ for the even and odd cycle counts of $w$ there.
Put
$$
 2g_* = |K| + 2p_2 - p - 2e_*-l_*,\qquad
 a_*=e_*+q-p_2 .
$$
By the [pair and square root count](counting-the-commuting-mother-by-cycles-missing-fixed-cosets.md#recording-the-permutations),
the cost is at most $\exp(O(m))(2g_*)!a_*!$.
Here $2g_*$ is the cycle defect of $h,w^2$ on $A$, using
that $K$ is the identity outside $A$, and $a_*$ counts pairs
outside a spanning forest of the $p_2$ orbits.

It remains to identify the $p$ exceptional vertices with these
$h$ cycles. Use the connected graph on the $o$ orbits of $S,J$
and the $q$ orbits of $h,w$ on $A$, one edge for each exceptional
vertex. Encode its spanning tree using local slots for the
incidences and the previous local descriptions on first arrival,
marking parent slots and traversing children in local order.
This leaves $p-q-o+1$ slots on either side to match. The sum of
the three factorial arguments is
$$
         2g_*+a_*+p-q-o+1=|K|+q-a_*-l_*-o+1\le2k,
$$
since $q\le k$. This also covers $A$ empty with just one orbit
of $S,J$ and no other vertices. Now $s,h,w$ recover $r,v$,
proving the theorem.

[Checks](verify_square_of_sr.py) compare the path sums with the
original return words and test the two rank inequalities.
