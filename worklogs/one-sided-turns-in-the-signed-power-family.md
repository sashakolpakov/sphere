# One-sided turns in the signed power family

In the [variable signed runs](variable-powers-in-two-signed-runs-of-the-free-mother.md)
put $A=L$ and allow any positive left run length on each $g$-cycle.
On each $f$-cycle take one step plus any nonnegative number of whole
turns. The entire sector has an exponential upper bound, even with the
[once-per-cycle cost](charging-the-two-signed-runs-once-per-cycle.md).
The proof only needs full binary rank.

## Statement and cancellation

Permutations act rightmost first. Write $L=fg$ for the numerical
successor on $n\ge1$ sites starting with zero, and $c(w)$ for the
number of cycles of $w$. At $i$ use $r_i\ge1$ constant on each
$g$-cycle, and $s_i=1+p_K|K|$ for $i$ in an $f$-cycle $K$,
with $p_K\ge0$ integral. In a power of $g$ the exponent $r$ is
evaluated on the starting cycle. Define
$$
             \pi=g^{1-r},\qquad \tau=g^{-r}.
$$
The permutation test for $A=L$ is
$$
     B=f^2 g L^{-1} g^{-1} g^{r+1}=f g^r=L\pi^{-1},
     \qquad f=B\tau .
$$
Require $B$ a prefix of $L$, meaning $c(B)+c(\pi)=n+1$.

At $j=g^r i$ the original left word
$u_{gi}\cdots u_{g^r i}$ ends in $u_j$. The right word starts at
$f^{-1}Bi=j$ and ends in $u_j$ too. Cancel those last letters.
Writing $K$ for the $f$-cycle of $j$, the remaining equation is
$$
 \prod_{a=1-r_j}^{-1}u_{g^a j}
       =\left(\prod_{a=0}^{|K|-1}u_{f^{-a}j}\right)^{p_K}.       \tag{1}
$$
Read products in increasing index order, including the empty product
when $r_j=1$ or $p_K=0$. A pass means that the presented group is
trivial.

**Bound.** The number of different numbered $(B,f,g)$ occurring on
passes is at most $C^n$ for an absolute $C$, allowing all these
lengths at once. Including the lengths themselves, the number at
fixed
$$
        h=\sum_{J\text{ of }g}r_J+\sum_{K\text{ of }f}s_K
$$
is at most $C^{n+h}$ after increasing $C$. Both statements hold
whenever the exponent matrix of (1) has full rank over the bits.
A pass implies this rank condition because any nonzero binary
solution gives a nontrivial homomorphism onto the group of order two.

## A rank loss for each independent circuit

Set
$$
 P=c(\pi),\quad T=c(\tau),\quad k=c(g),\qquad
 c=\#\operatorname{Orb}(B,\tau).
$$
Use one vertex for each $g$-cycle and one for each joint orbit
of $B,\tau$, called a component. Join them by one edge per
$\tau$-cycle, incident to its containing vertices. This multigraph
is connected. Indeed taking steps of $B$ or $g$ preserves its
connected parts. Each site reaches its $\pi$ image by steps of
$g$, so each part is closed under the full cycle $L=B\pi$. Hence
$$
                        \beta=T-k-c+1\ge0.                       \tag{2}
$$

In each component use the bipartite rotation graph with vertices
the $B$-cycles and $\tau$-cycles, one edge per site and rotations
given by those permutations. On the $B$ side each circuit of the
edge flip followed by the rotation reads $B\tau=f$ after two
steps. The component cycle inequality gives
$$
         \delta=n+2c-c(B)-T-c(f)\ge0.                            \tag{3}
$$
Indeed contracting a spanning tree leaves one vertex. Each tree
edge contraction splices two rotations at the deleted ends and
bypasses these ends in the circuit lists. The remaining
edges contribute at most one extra circuit each, since each
edge flip is a transposition. Count one circuit at a vertex
left with no edges. Equality means all components are plane.
By the prefix condition, $c(f)=2c+P-T-1-\delta$.

Over any field consider values $x_i$ constant on each $\pi$-cycle.
On each $g$-cycle impose one zero sum of the values on its
$\pi$-cycles, counting each of these cycles once. This gives
dimension $P-k$. On a $g$-cycle of length $l$ there are
$q=\gcd(l,r-1)$ such cycles, the residue classes modulo $q$
in $g$ order. Every left sum in (1) is zero because $q$ divides
$r-1$. Every $\tau$-cycle there has sum zero as well, since
$-r\equiv-1\bmod q$ and hence visits all $q$ classes equally.

The right sides on this space factor through the $c(f)$ ordinary
$f$-cycle sums before multiplication by the $p_K$. Within every
component those sums add to zero by the $\tau$-cycle calculation.
Thus their rank is at most $c(f)-c$, including when some
multipliers vanish. The nullity of the whole exponent matrix is
at least
$$
           P-k-(c(f)-c)=\beta+\delta.                             \tag{4}
$$
On a pass, (2) and (3) must both be equalities. In particular the
multigraph is a tree, excluding parallel attachments, and the
individual components have plane rotations.

## Recovering the registrations

A component on $e$ sites with one distinguished site has a code
of $O(e)$ bits up to renaming. Here are details to include
degree-one vertices and multiple edges. Choose a spanning tree
containing the distinguished edge, root it at its $B$ end and
visit that edge first. Order the children at other vertices
starting just after the incoming edge. Keep the two ends of
each extra edge as separate stubs in their positions in this
ordered tree. The tree with stubs uses a finite alphabet and
linear length in a depth-first traversal. If $a>0$ edges remain
outside the tree, contraction gives their $2a$ stubs in that
traversal's cyclic order $\theta$. Their pairing $\gamma$ obeys
$c(\theta\gamma)=1+a$ by equality in (3) on the component.
Crossing pairs would contradict this equality. Multiply $\theta$
by the two crossing transpositions first. The first splits one
cycle and the second joins those two cycles. Even a split at every
remaining transposition would then fall short. Thus ordinary
opening and closing parentheses on the stubs recover the pairing.
For $a=0$ the tree already suffices. The two rotations are recovered
with the distinguished site, since the vertex types alternate
starting at the root.

Root the multigraph of (2) at the component containing site zero,
distinguished at zero. Every other component will be distinguished
at a site of the $\tau$-cycle leading to its parent. Read its rooted
code and order all outgoing $\tau$-cycles by first discovery from
the distinguished site, exploring $B$ before $\tau$ in breadth-first
order. For each such cycle take its first discovered site $i$.
It leads to a new $g$-cycle. Record its length $l$ and the residue
of $r$ modulo $l$.

Put $b=\gcd(l,r)$. The $b$ incident $\tau$-cycles at this new
vertex are the residue classes modulo $b$ in $g$ order from $i$.
The class zero is the incoming edge. Read its $b-1$ child
components in the order $j=1,\ldots,b-1$, distinguished at $g^j i$.
This determines the entire $g$-cycle because in class $j$ we have
$$
         \tau^a(g^j i)=g^{j-ra}i,\qquad 0\le a<l/b.               \tag{5}
$$
These positions cover the class without repetition, also for
$j=0$ on the parent. There is no extra ordering of the children
or cyclic offset to supply. A child component has a single
incoming edge by (2), so all these rooted choices are compatible.

The component sizes sum to $n$ and the $g$-cycle lengths sum to
$n$. Their codes, including unary lengths and residues, cost
$O(n)$ bits. Recursion has known arities from the component
rotations and (5). Recover $f=B\tau$ and use the full cycle
$fg$ from the distinguished starting site to restore every
numerical name. To retain the lengths, write their positive
values in unary in order of the least numbered site on each
cycle, using $O(h)$ further bits. This proves both bounds.

For $g$ a product of six-cycles and $r=3$, the three $\tau$-pairs
of each six-cycle therefore lead to three distinct components.
The two triples of $\pi$ and their registration are already
recovered by (5).

[Direct word, rank and recursive decoding checks](verify_one_sided_signed_turns.py)
