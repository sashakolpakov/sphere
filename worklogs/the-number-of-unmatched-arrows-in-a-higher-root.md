# Two ways to recover a higher root from the mixed permutations

Use the [higher roots in the commuting mother](higher-permutation-roots-in-the-commuting-mother.md).
Thus $W=X^d=PQ$, $Q=YX$, and $P,Q$ form a transitive plane pair.
Each $d_C$ divides the length of its $X$ cycle. The induced permutation
$\pi$ of $X$ on the $w$ cycles of $W$ has one $d_C$ cycle per $X$ cycle.
Write $x=c(X)$ and $[i]$ for the $W$ cycle through $i$.

Use one column per $W$ cycle. A row of the first kind sums the columns
on one cycle of $\pi$. A row of the second kind sums $[i]$, with
multiplicities, along one $Y$ cycle. The quotient $G_0$ in the cited
test implies that on every pass these rows have **full binary column
rank**, even if we just take the active $Y$ cycles. Below we may add
any other $Y$ rows for counting. The statements hold assuming the
rank alone.

## First recovery by propagation

The following number $f$ gives an upper bound $C^n f!$ for the
number of simultaneous classes at fixed $n,f$. It is computed on
the original action, before encoding.

* Start with all columns unknown. If a row has just one unknown
  occurrence, mark its column known. Continue to closure. Count
  occurrences literally, even on a row visiting a column several times.
* On the remaining columns join the two unknown occurrences of
  each row having exactly two. Include isolated vertices. Let $f$
  count the resulting components, with zero for no vertices.

Use **all** $Y$ rows for this algorithm. Let $h$ count rows with
at least three remaining occurrences. Then
$$
       f\le h\le\#\{C:d_C\ge3\}+\#\{J: J\text{ a }Y\text{ cycle},\
                                                       |J|\ge3\}. \tag{1}
$$
Indeed put a common bit on each component and zero on the known
columns. Only these $h$ rows can see any of the bits. Their map
on $f$ bits is injective by full rank.

For the inverse, send $P,Q$ in their plane code and use the resulting
numbering. Mark one origin per $Y$ cycle, with its length in unary.
Mark one $W$ cycle per cycle of $\pi$, with the length $d_C$ of that
$\pi$ cycle in unary. Neither the $Y$ cycles nor the $\pi$ cycles
are transmitted. These data cost $O(n)$ bits.

Knowing $X^{-1}i$ is equivalent to knowing $Yi$, since $Y=QX^{-1}$.
Moreover $X^{-1}$ commutes with $W$, so a single image determines
both outgoing maps on a whole $W$ cycle. Store all installed arrows
also as inverse lookups. For $Y$, from a site with unknown outgoing
arrow trace backwards through known arrows. If the resulting chain
contains the marked origin of that cycle and the number of sites is
its recorded length, close the cycle. A single unknown occurrence
in a $Y$ row always allows the step.

On $W$ cycles follow the known induced arrows of $X^{-1}$ backwards.
As soon as a chain contains the marked $W$ cycle and has $d_C$
vertices, the missing arrow is determined on every slot. The $d_C$
steps compose to $W^{-1}$, so the known $d_C-1$ steps determine the
last one. This includes $d_C=1$.

The rules implement the first closure. Supply one extra image of
$X^{-1}$ per remaining component. Mark the sources and the targets
as two subsets and specify the bijection for $f!$ choices. Each
edge joining distinct columns now propagates a known column to the
other by the same single-occurrence rules. This recovers every
arrow, proving the bound. In particular for involutive $Y$ the
bound is exponential if the number of $X$ cycles with $d_C\ge3$
is $O(n/\log n)$. This allows those divisors to be arbitrarily
large.

## Second recovery using a subset of arrows

For any $E$ of the $n$ sites make a graph $\Delta_E$ on the $W$
cycles. Edge $i\in E$ goes from slot $Q^{-1}i$ to slot $i$, using
the cycles of the slots as its endpoints. Allow isolated vertices.
Assume each $X$ cycle is contained in one component of $\Delta_E$.
This is automatic for any spanning tree of the full graph, which
is connected by transitivity of $W,Q$.

Now use the very same edges on the $X$ cycles. At each site in
$X$ order put the incoming end and then the outgoing end, skipping
absent ends. On the nonisolated vertices denote this rotation
by $\rho$ and let $\tau$ interchange the two ends of each edge.
With $b$ nonisolated components define
$$
                   j(E)=|E|+2b-c(\rho)-c(\rho\tau).
$$
The count at a given **minimum** $j(E)$ over all permitted $E$ is
at most $C^n n^{\min j(E)}$. The empty rotation contributes zero.

To see this, send the mixed pair $P,Q$ and a mask for the chosen
$E$. This names the components of $\Delta_E$. In their order
send the anonymous rotations on $X$ with their edge pairings and
directions. Passing from each edge to two half edges with a
bivalent vertex gives a permutation pair $\rho,\tau$ on $2|E|$
ends with total cycle deficit $j(E)$. The
[rotation count](higher-permutation-roots-in-the-commuting-mother.md#a-count-for-the-higher-roots)
costs at most $C^n n^{j(E)}$. Components agree on the two graphs
because each $X$ cycle merges only $W$ vertices already together.
Mark which consecutive ends belong to the same site and give
empty site gaps in unary. This restores $X$ in those records,
including any site carrying only one end. For an isolated component
one has just one $W$ cycle and $X=W$ there. Supply the $d_C$
as before, recovering $W$. All these marks have exponential cost.

Each record now has the two permutations or partial permutations
$W$ and the selected directed arrows on slots. Specify one slot
image in the corresponding named component and propagate along
these arrows and their inverses. This recovers the entire bijection,
since there is at most one incoming and one outgoing selected arrow
per slot. All origin choices together cost at most $2^n$ since the
component sizes sum to $n$. This determines $X$ in the original
numbering, then $Y=Q X^{-1}$.

## Which masks can be used

Take $E$ a union of any $l$ cycles of $Y$ giving full rank with
the $x$ first-kind rows. For instance one may minimize over bases
of size $w-x$ from the entire second list. These masks **always**
meet the component requirement. Put a bit $z_{[i]}$ constant on
each component of $\Delta_E$, with independent values on different
components. Then
$$
                  h_{[i]}=z_{[i]}+z_{[X^{-1}i]}
$$
is well defined on $W$ cycles and sums to zero on each $\pi$
cycle. For $i\in E$ we have $X^{-1}i=Q^{-1}Yi$, so its second
term equals $z_{[Yi]}$. Every selected $Y$ sum vanishes too.
By rank the bits $h$ must be zero for every choice of $z$,
proving the assertion. With $G_0=1$ the same proof works in
arbitrary groups with $h_{[i]}=z_{[i]}^{-1}z_{[X^{-1}i]}$
and the reverse $\pi$ order.

For $E$ proper, let $\delta+1$ count the components containing
a $P$ vertex in the incidence graph of $P,Q$ on the omitted
edges. Let $t$ count $Q$ cycles contained in $E$. Write $T$ for
first return of $X$ to $E$, $Y_E$ for the restricted permutation,
and $\lambda=c(Y_E T)-t$. Then
$$
       \boxed{\quad\delta=(l-w+x)+(\lambda-b)+j(E).\quad}         \tag{2}
$$
All three terms are nonnegative. This extends the simultaneous
inactivity calculation to arbitrary masks of full rank.

Indeed with $c$ components of $\Delta_E$, including isolated ones,
its cycle space has dimension $|E|-w+c=t+\delta$. The cut-space
proof of (9) in the higher-root test applies because there are
$t+\delta+1$ components in the omitted incidence graph.
There are $c-b$ isolated $X$ vertices. At the other vertices
the outgoing end at $X^{-1}i$ immediately precedes the incoming
end at $i$ for each $i\in E$, since $Qi'$ lies in $E$ exactly
when $Xi'$ does. Thus the two sets of circuits of $\rho\tau$
are $Y_E^{-1}$ on incoming ends and $Y_E T$ on outgoing ends
indexed by the next incoming site. The latter include all $t$
full $Q$ cycles. Each nonempty component has at least one
further circuit there. Otherwise its set of sites in $E$ would
be closed under $Q$ and $Y$, impossible for proper $E$ by
transitivity. This gives $\lambda\ge b$. Substituting
$c(\rho)=x-(c-b)$ and $c(\rho\tau)=l+t+\lambda$ gives (2).

The [connected examples](higher-roots-without-plane-spanning-trees.md)
show that minimizing over bases or over spanning trees can
still give linear $j$. The first recovery above uses different
information from these rotations.

[Checks of the two decoders and the deficit identity](verify_higher_root_arrows.py).
