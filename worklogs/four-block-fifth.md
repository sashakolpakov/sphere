# The fifth power fixes the registration in the four-block comparison

Use the [four-block comparison](four-block-commutator-cube.md)
with three fixed involutions $R,H,K$ on $m$ sites. They generate
transitively and satisfy
$$
                |HK|+|R|+|K|+|HR|=2m-2,\qquad |g|=m-c(g).
$$
Take a numerical solution $V$, also an involution, of
$$
               (VK)^2 V (VK)^{-2}=H V R V H .                       \tag{1}
$$
Set $F=VK$ and $d=|\operatorname{supp}(F^5)|$.

* At $d=0$ there is at most **one** solution unless all three
  coefficients are fixed-point-free. Even then there are at most
  $m$ solutions.
* At fixed $d$ the number of solutions is bounded by
  $C^m(\lfloor d/2\rfloor!)^2$. In particular all $d=O(m/\log m)$
  together give an exponential bound.

This uses only permutations. The labelled group and binary rank
are unrestricted. This sector is distinct from the
[two power equations](four-block-walks.md), which assume $F^4=1$.

## The two known involutions

Put $D=HKH$. The alternating graph of $R,D$ consists entirely
of paths, including isolated sites, unless $R,H,K$ are all
fixed-point-free. In the latter case it is a single alternating
cycle. Count a doubled edge as a cycle.

To see this, let $o$ count joint orbits. The component formula
$|A|+|B|+|AB|=2(m-o(A,B))$ for involutions gives
$$
                     o(R,H)+o(D,H)=c(H)+1 .
$$
Make a bipartite graph whose vertices are these two kinds of
components and whose edges are the $H$ orbits. Each such orbit
joins the two components containing it. This graph is connected
by transitivity and is therefore a tree.

Start with the alternating paths and cycles at the vertices,
keeping separate copies of each site on opposite shores.
Along a tree edge for an $H$ pair, erase both copies of that
pair and identify corresponding endpoints. Along a tree edge
for an $H$ singleton identify its two copies at path ends.
This leaves precisely the alternating graph of $R,D$.

For the component claim attach successive vertices of the
rooted tree to what has been assembled. An attachment along
an $H$ pair splices two cycles into one, a cycle and path into
a path, or two paths into two paths. An attachment at an $H$
singleton joins two paths into a path. Thus the first occurrence
of a path leaves no cycles, and every subsequent attachment
preserves this property. If no path occurs, exactly one cycle
remains. This proves the claim.

## Reversals and fixed points

Since $KFK=F^{-1}$, equation (1) says
$$
                   V R V=D',\qquad D'=H F^5 K H.                    \tag{2}
$$
In particular $D'$ is conjugate to $V$, and so is $R$.
Thus the alternating graph of $R,D'$ has exactly
$$
                       m-|R|-|D'|=\#\operatorname{Fix}(V)
$$
path components. Equation (2) requires $V$ to exchange the
two colours on this graph. A path sent to itself has at most
one such map, its reversal, including the identity at an isolated
site. It contains at most one fixed point. A cycle sent to
itself contains at most two fixed points, by the dihedral
action on its cyclic order. For a doubled edge this is immediate.

When $d=0$ we have $D'=D$. If there are only paths, every path
must therefore contain one fixed point, so each must be reversed
in place. In the single-cycle case the image of one site
determines the map by the colour exchange. These are precisely
the bounds in the first assertion.

## Counting the exceptions

Suppose $d>0$. Send the set $H\operatorname{supp}(F^5)$ by a
bitmap. Outside it $D'$ agrees with $D$, and each preserves
this set because $K$ inverts $F$. Thus the remaining choice of
$D'$ is an involution on $d$ sites. It costs at most
$C^d\lfloor d/2\rfloor!$ possibilities, by marking its moving
sites and the first member of each pair and sending the
bijection between the two shores.

Every cycle of $R,D'$ contains a changed $D'$ pair. Otherwise
it would already be a cycle of $R,D$, hence the unique full
cycle and $D'=D$, contradicting $d>0$. Therefore the number
$z$ of cycles is at most $\lfloor d/2\rfloor$.

Let $p$ path pairs and $q$ cycle pairs be exchanged by $V$.
With $b$ paths the fixed-point count forces
$$
                       b\le b-2p+2(z-2q),
                  \qquad p+q\le z .
$$
Mark the components to be exchanged and the first component
of each exchange. Their matching has at most $(p+q)!$ choices.
For each exchange or cycle preserved in place one image suffices
to specify the colour exchange, since the two involutions
act transitively on a component. The product of these component
sizes is at most exponential. The remaining paths must reverse
in place. Multiplying the two bounds proves the second assertion.

[Checks of the component tree, colour exchanges and fixed-point bounds](verify_four_block_fifth.py)
