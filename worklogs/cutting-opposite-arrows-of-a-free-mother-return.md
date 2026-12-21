# Cutting opposite arrows of a free mother return

Work in the free mother $F=\langle x,y\rangle$ on $n$ cosets with
transitive permutation pair $p,q$. Products act rightmost first.
Take the point stabilizer modulo the normal closure in it of the
based first returns of
$$
                      x,\quad y,\quad y^{-1}x^{-1}yx .
$$
Write $K=q^{-1}p^{-1}qp$. We count **simultaneous conjugacy classes**,
equivalently conjugacy classes of the index-$n$ subgroups. The bound
below uses only the abelianization of this quotient. This particular
three-word problem includes all sphere inputs by the
[three-layer flag action](pure-triple-origamis-encode-sphere-triangulations.md).
There the index is $36N$. The number of cycles longer than two
on the two sides is $4N$ and $12N$, respectively.

## A rank parameter for the whole action

Use any one field. Write $c$ for cycle count, and $[i]$ for the
$K$-cycle of $i$. Take coordinates $w$ on these cycles. Put
$$
 \begin{split}
 h_i(w)&=w_{[i]}-w_{[q^{-1}i]},\\
 (Mw)_i&=h_{p^{-1} i}(w)-h_i(w),\\
 \beta&=n-c(p)-c(q)+1,\qquad b=\beta-\operatorname{rank} M .
 \end{split}                                                       \tag{1}
$$
Thus $b$ is the dimension of the abelianized quotient over the field.

Select **one** $i$ on each $p$-cycle longer than two and take $H$
to consist of the selected $h_i$. Define
$$
 \begin{split}
 s &= b+\operatorname{rank}H-\operatorname{rank}(H|_{\ker M})\\
   &= \beta-\operatorname{rank}\begin{pmatrix}M\\H\end{pmatrix}
                                             +\operatorname{rank} H .
 \end{split}                                                       \tag{2}
$$
Minimize over the choices and allow exchanging $p,q$. Exchanging
the letters inverts the commutator. The same result holds with
the extra options below.

**Theorem.** The number of classes with $s\le d$ is at most
$$
                              \exp(O(n))\,d! .                     \tag{3}
$$
The implied constant is absolute. In particular at $b=0$ the count
is exponential if either generator has $O(n/\log(2n))$ cycles
longer than two. There is no bound on the number of its fixed
points or transpositions, or on the lengths of the other cycles.

Here are two ways to apply the finer estimate.

* Form the graph on the $K$-cycles with edges
  $[i],[q^{-1}i]$ for the selected sites. Its forest rank is
  $\operatorname{rank} H$. On $\ker M$ the $h_i$ are constant
  around each $p$-cycle. Thus the rank being **subtracted** in
  (2) is independent of the choices. In particular at full rank
  it suffices to find a transversal of small forest rank, or one
  whose forest rank is within $O(n/\log(2n))$ of that fixed rank.
  A loop imposes no condition.
* If every $p$-cycle is long, the simultaneous kernel in (2) is
  given by $h_i=0$ everywhere on $K$-cycle functions. These are
  the functions constant on the orbits of $\langle q,K\rangle
  =\langle q,p^{-1}qp\rangle$. With $o$ their number and $r$
  the forest rank of the selected edges, the exact parameter is
  $$
                       s=\beta-c(K)+o+r.                         \tag{4}
  $$
  This uses orbit counts and a graph rank alone.

## First returns in the incidence graph

Let $D$ have the $p$-cycles and $q$-cycles as its two sets of
vertices. Each site is an edge oriented from its $p$ vertex to its
$q$ vertex. After imposing the first two return families the
stabilizer quotient is the free group of $D$. Indeed replace each
step of $p$ by passage from its site to the cycle name and then
out to the next site, and likewise for $q$. The cycle return
telescopes. Conversely paths through any cycle name are read by
powers of its generator, with the exponent well defined modulo
that return. The two rules are inverse on based walks after
cancelling retraced edges. This is the incidence graph with its
edges subdivided at the sites.

At the start of a commutator step $i\to pi\to qpi\to p^{-1}qpi
\to Ki$ the walk goes from the $q$ side to the $p$ side at $i$.
The forward link $i\to pi$ has coefficient $w_{[i]}$. Its reverse
$pi\to i$ has coefficient $w_{[q^{-1}i]}$, since the next step
after that reverse link goes to $q^{-1}i$, starting the next
commutator. Thus the net forward coefficient on this adjacency
is $h_i$. The oriented crossing coefficient at site $i$ is
incoming minus outgoing on the $p$ side, exactly (1).
There is one such column per first-return orbit. They lie in
the cycle space of $D$, of dimension $\beta$. This proves the
formula for $b$.

## Keeping the rank after cuts

Use the [registration bound with signed turns](signed-rank-in-the-parallel-turn-decoder.md)
and its [component forest](the-seed-forest-on-disconnected-return-graphs.md).
We describe a new system with at most $4n$ sites of degree at
most three. Its registrations encode $D$ with the cyclic orders
at all its vertices.

First put one site for $i$ on each side and register these two
sites. On the $p$ side put two fixed links on the adjacency
$i,pi$, the forward and reverse links above. Do this for every
$i$, retaining even loops and all copies. Do the same for $q$.
Each site has four ports. The port bijection at a registration
comes from the transitions
$$
                  p^+\to q^+\to p^-\to q^-\to p^+ .
$$
For instance the incoming forward $p$ link continues into the
outgoing forward $q$ link. With these directions the alternating
circuits are precisely the $K$ returns. Orient each registration
from $p$ to $q$.

For each selected $i$ impose $h_i=0$ on $w$ and remove both
fixed $p$ links between $i$ and $pi$ belonging to that adjacency.
At each of their ends erase the two corresponding crossings,
joining their two $q$ ports locally. Concatenate the fixed $q$
links through these joins. The selected adjacencies have disjoint
endpoints. At either end the two removed crossings have opposite
directions and equal coefficients. Hence the local join respects
the direction and coefficient on every surviving walk for all
$w\in\ker H$. Any closed string without remaining crossings
can be erased. Each endpoint still has two crossings.

More explicitly, for each such $w$ the remaining directed links
carry coefficients constant along every new alternating circuit.
The vector of signed crossing sums is unchanged. Thus the new
column span contains $M(\ker H)$. This argument does not require
the new circuits to be in bijection with the old ones. In fact
$$
       \dim M(\ker H)
          =\operatorname{rank}\begin{pmatrix}M\\H\end{pmatrix}
            -\operatorname{rank}H=\beta-s.                       \tag{5}
$$

## Splitting the remaining four ports

At every uncut site on the $p$ side make two sites, one for
the forward ports and one for the reverse ports. Add a fixed
link between them. At the registered $q$ site make the
corresponding split by the port bijection and add the same link.
The two new registrations match the two parts separately,
matching the ends of the added links to one another. Both have
degree three. The two added links give an alternating circuit
with column the difference of the two registrations. Adding
the two new row coordinates recovers the old coordinate and
the new column spans the kernel of this addition. Each split
therefore raises the rank by one.

Use the original cycle names as owners. Every fixed component
stays within one owner. Check the minor condition on each side.

1. On a long $p$-cycle the two copies of the order have been
   opened at the same place. At the two ends the copies meet
   at the surviving degree-two sites. At the other positions
   corresponding vertices are joined by a single link. This
   graph has no $K_4$ minor. Suppress the two end sites, then
   remove parallel copies and suppress the exposed ends in
   succession. A two-cycle gives two parallel links in each
   copy and one link between copies at each position. A singleton
   gives two loops joined by a link.
2. On the $q$ side the split at an uncut site groups the two
   ports towards its predecessor and the two towards its
   successor. Indeed forward $p$ arrival and forward $p$
   departure correspond to forward $q$ departure and reverse
   $q$ arrival. A cut endpoint instead joins one predecessor
   port to one successor port, with the remaining two joined
   through the degree-two site. Suppressing these sites passes
   two parallel strands through each run of cut endpoints.
   With uncut sites present the result is a cycle with
   alternating single and doubled links, allowing coincidences
   in short orders. With only cut endpoints there are two
   strands around the cyclic order. They need not stay connected.

For that last case the local join at an endpoint uses either
the forward $q$ ports together or the reverse $q$ ports together.
This follows by applying the transition list to the two $p$
links of one adjacency. The remaining degree-two site is on
the other strand. If both kinds occur on the same $q$-cycle
this can leave **two** fixed components. Use the original
cycle as their common owner. In detail, keep its original
marked order as side information, which specifies the fixed
links and joins without the registration. Each owner's internal
links and wires stay inside the owner. The component-forest
proof only needs this containment, and connectivity of the
graph of owners joined by registrations. The latter graph is
exactly $D$ with one doubled edge per split, so is connected.
Equivalently the alternating columns are circulations in this
graph of owners even if actual fixed components are smaller.
Each strand alone is a cycle, or is erased if it has no sites.

Thus on using $c(p)+c(q)$ owners and $l$ splits the number
of rows is $n+l$, and (5) gives at most
$$
                         c(p)+c(q)-1+s
$$
rows beyond the rank. The elimination uses at most this many
seeds. The forest on owners absorbs exactly $c(p)+c(q)-1$.
Their local descriptions cost $O(n)$ bits in total. Include
the original directed orders, the bounded choices at each
position and which two sites arose by a split. After reading
the registrations, identify each original site on the $p$
side with its partner on the $q$ side, using either half
at a split. These identifications and the two orders recover
$p,q$ up to common renaming. This proves (3).

## More choices without changing the subgroup

One may leave some long $p$-cycles uncut and use the following
rule on each of those cycles $P$. Pick a permutation $\rho$ of
its sites for which $p\rho$ on $P$ is a noncrossing partial
matching in the $p$ order, with unmatched sites fixed. Append
to $H$ all the equations
$$
                      w_{[i]}-w_{[\rho i]}=0,\qquad i\in P.
$$
Use (2) with this enlarged list in place of the cuts on those
cycles. The number being subtracted in (2) can now depend on
$\rho$. The rank of $H$ is still a forest rank, including
edges $[i],[\rho i]$.

Indeed redirect just the forward $p$ links on $P$, sending
the outgoing port at $i$ to the incoming port at $p\rho i$.
The outgoing and incoming coefficients agree on $\ker H$.
The crossing sums are unchanged. The reverse copy of $P$
still gives its full order. In the forward copy there are
only loops and doubled pairs. Removing loops, parallel copies
and suppressing the forward vertices leaves the reverse order
with noncrossing chords. This excludes $K_4$ minors, by
successively using an innermost chord or a vertex without
a chord. The extra matching costs $O(|P|)$ bits in a
parenthesis code. Thus the argument proving (3) applies
unchanged. In particular on a triple any two positions on
the same $K$-cycle permit this operation for free, by using
their transposition for $\rho$.

The rank loss in (2) need not be the actual defect of the
modified registrations. New circuits can increase the rank.
The estimate controls the loss from restricting the original
coefficients, and need not be optimal.

[Checks of the signed return coordinates, cuts, redirections and ranks](verify_opposite_return_cuts.py)
