# Projecting cycles onto pairs of earlier blocks in the free mother

In the [arbitrary cycle block code](reading-arbitrary-return-cycles-block-by-block-in-the-free-mother.md)
take the four arrows $I,U,V,W$ on $n$ sites with rightmost-first
products. We assume the same four connected plane conditions and
full binary return rank. For the entire contracted count modulo
simultaneous renaming,
$$
 \log(1+T_n)\ \le\
 \left(\frac29-\frac{1}{16326}\right)n\log n+O(n\log\log(3n)).
                                                               \tag{1}
$$
The saving uses some independent links beyond the single link
allowed per cycle by the determinant expansion. It applies at
the degree of the free mother.

## The block records

Choose the ordering of the four arrows for which
$q=c(W)=c(E)$ is smallest among the three opposite pairs, where
$E=U^{-1}V$. Thus $3q\le n+2$. Write
$$
 L=n-3q,\qquad
 u(P)=\sum_{C\text{ cycle of }P}\frac{(|C|-3)^2}{9|C|},
 \qquad
 h=\sum_{C\text{ cycle of }E}(2|C|-6)_+ .
$$
In particular $L\ge-2$. At either $P=E,W$ the reciprocal sum
$w(P)=\sum_C 1/|C|$ equals $2q/3-n/9+u(P)$.

We use the same partition of the sites into blocks of size at most
$k=\lceil\log^2(3n)\rceil$ for the graph of $U,E$ with
$s=O(n/\sqrt{k})$ cut steps. Write $[i]$ for a cycle of $E$,
and use the links $G_i:[i]\to[U^{-1}i]$. The binary incidence
sums $z_C$ of links in cycles $C$ of $W$ have rank $q-1$.
Their total vanishes, so each proper subset is independent.
Discard the at most $s$ cycles having a link with sites $i,U^{-1}i$
in different blocks. Among the retained cycles of length three,
call a cycle good if its links are nonloops in three different
blocks. Let
$$
 \begin{aligned}
 g&=\#\{\text{good cycles}\},\qquad b=q-g,\\
 t&=\#\{\text{retained triples that are not good}\},\\
 p&=\#\{\text{distinct unordered triples of blocks of good cycles}\}.
 \end{aligned}
$$
A split $E$ cycle meets several blocks and has its identification
supplied in advance. A good cycle may use split vertices.

In all estimates we specialize to the numerical parameters in
use, costing at most exponentially many parameter lists. Let $M$
be the corresponding count of simultaneous classes and measure the
saving in units of a site name by
$$
       \Delta=\frac{2n}{9}-\frac{\log(1+M)}{\log n}.
$$
Write $\gtrsim$ for an inequality $\ge$ allowing a subtracted error
of order $O(n\log\log(3n)/\log n)$, and similarly for $\lesssim$.
All plane pair inventories, cut costs, port choices and local block
numbers fit in this error. We can fix a named representative of
each pair $U,V$ and its partition before applying the estimates.
The opposite chart is the same class problem after changing the
base arrow to $U$, with arrows $I,U^{-1},U^{-1}W,U^{-1}V$.
The reciprocal estimate there needs no restrictions on $g,b,t,p$
in the new chart. It bounds our subclass by the whole count
with this $q$ and $u(E)$, giving
$$
                   \Delta\gtrsim L/9+u(E).                     \tag{2}
$$

In the chosen chart we can sharpen the reciprocal estimate to
$$
                   \Delta\gtrsim L/9+u(W)+t/6.                 \tag{3}
$$
For retained triples omit the loops when taking the last block
and its sites. A triple with all three links loops gives zero
column and may be omitted, occurring at most once by rank.
In all other triples the omitted links contribute zero to every
block sum. A triple counted by $t$ now has at most two eligible
blocks, so the probability of selecting its determinant witness
is at least $1/2$ instead of $1/3$. The loss for discarded columns
and the one rank omission is $O(s+1)$.

For clarity, write $X=U^{-1}W$ and let $\phi$ be the identification
with the anonymous opposite chart having permutations
$\widehat X,\widehat E$. Record the first return of $W$ to
the retained sites of the last block in each cycle as in the
block code. In the walk from $i$ to this return the step
$\widehat X$ gives $\phi(U^{-1}Wi)$ from $\phi i$.
At an intermediate visit $j$ we need to go from
$\phi(U^{-1}j)$ to $\phi j$. On an omitted loop mark this fact
in the walk. When its $E$ cycle has size at most $k$, record the
exponent taking $U^{-1}j$ to $j$ by powers of $E$ and take the
corresponding step by $\widehat E$. Larger cycles are split,
with all their images supplied, so use the known inverse at
$\phi(U^{-1}j)$, followed by $U$ and $\phi$. All other
intermediate visits are in earlier blocks. Each step works in
reverse too. This adds only $O(n\log(2k))$ bits and proves (3).

There is also a direct address bound
$$
 \Delta\gtrsim \frac{2n}{9}-2p-(n-3g)
            = \frac{2q}{3}-\frac{7L}{9}-3b-2p.                \tag{4}
$$
Disclose $W$ on every site outside the good triples.
In each block group its good sites according to their triples
of blocks and mark each group with its position among the three
in increasing block order. All the grouping and internal numbering
uses $O(n\log(2k))$ bits. Match the $p$ groups in the first
position with those in the other two positions in at most
$(p!)^2$ ways. Specify cycles by local indices and direction
bits. This recovers the whole permutation.

## Projection onto the earlier block pairs

Duplicate each split vertex $[i]$ once per block that it meets,
using a copy only in its own block. This adds at most $s$ vertices.
For each block $a$ take the graph $F_a$ of links of good cycles there
on these vertices. Each link is labelled by the unordered pair of
other blocks of its good cycle. Given a uniformly random block order,
a label is active if both its blocks are earlier than $a$.
Use $r$ for binary graphic rank and write
$$
 r_a=r(F_a),\qquad D_a=\sum_l r(F_{a,l})-r_a
$$
where $F_{a,l}$ is its graph of links of label $l$.
Write $d_v$ for the degree at a vertex. We claim
$$
 \mathbb E\,r(F_a^{\rm active})\ \ge\
 \frac{r_a}{3}+
 \frac{D_a-\sum_{v\in F_a}(d_v-6)_+}{60}.                     \tag{5}
$$

To see this, map the binary cycle space of $F_a$ to the list
of parities of incident cycle links at each vertex separately
by label. The kernel is the direct sum of the individual label
cycle spaces, so the image has dimension $D_a$. For the cycle
space on the active links the projected image is supported on
active coordinates. Its kernel has expected dimension one third
of the original kernel dimension, since each label has probability
$1/3$ of being active.

Order the vertices arbitrarily. At vertex $v$ let $T_v$ be the
space of possible parity lists there from cycles with all earlier
vertex lists zero. The dimensions $f_v=\dim T_v$ sum to $D_a$,
and all these spaces have even parity. The corresponding space for
active cycles lies in the intersection of $T_v$ with the vectors
supported on active labels. Choose $f_v$ pivot coordinates so
projection onto them is an isomorphism on $T_v$. The dimension of
the intersection is at most the number of active pivots, of mean
$f_v/3$.

If $f_v>0$, choose a pivot $l$ and take the vector giving the unit
list there on the pivots. By even parity it has a nonzero entry
at another label $l'$ outside the pivots. When $l$ is active and
$l'$ inactive, the dimension bound drops by at least one, because
this unit list is unavailable. The probability of this event is
at least $1/12$. In fact it is $1/3-1/4$ or $1/3-1/5$ according
as the two unordered label pairs share one or no blocks.
Since $f_v\le d_v-1$ when positive,
$$
  \frac{\mathbf 1_{\{f_v>0\}}}{12}
     \ \ge\ \frac{f_v-(d_v-6)_+}{60}.
$$
Summing bounds the expected dimension of the active cycle space
by one third of the full dimension less the indicated gain.
The expected number of active links is one third of the total.
Subtracting these dimensions proves (5).

## Ranks of the groups of triples

Put $r_*=\sum_a r_a$ and $D=\sum_a D_a$. Each good column $z_C$
is a projection of a sum of three links of the block graphs.
Thus $r_*\ge g-1$. For a fixed triple of blocks supporting $j$
good cycles, the sum of the three individual label ranks is
at least $j$, by the same argument restricted to these $j$
independent $z_C$. If $j=q$, allow one exception of one rank.
For $j=1,2,3$ it is at least $j+1$ when $q\ge4$. Indeed each of
the three ranks is positive. For $j=3$ equality to three would
require all links in each graph to have the same binary column,
making the three $z_C$ equal. There are at least $(4p-g)/3$
groups with $j\le3$, so
$$
                    r_*+D\ \ge\ g+(4p-g)/3-O(1).
$$

The sum of degree excesses in (5) is at most $h$. Indeed each
original $E$ vertex has at most twice its length in incidences,
which are then distributed among its copies. Each active link is
itself the last block return link in the block code, since this
good triple visits that block just once. Upon identifying the
duplicated vertices the total rank can fall by at most $s$.
Hence some order gives at least
$$
 \frac{r_*}{3}+\frac{D-h}{60}-s
      \ \ge\ \frac{g}{3}+\frac{4p-g-3h}{180}-O(s+1)
$$
independent recovery links. With one name per component this gives
$$
        180\Delta\gtrsim 40L+4p-q-59b-3h.                       \tag{6}
$$

## Combining the bounds

Twice (4) plus (6) yields
$$
              182\Delta\gtrsim n/9+115L/3-65b-3h.              \tag{7}
$$
For every integer $j\ge1$ one has
$$
 \begin{aligned}
 \mathbf 1_{\{j\ne3\}}&\le
            24(j-3)^2/(9j)+(j-3)/3,\\
 (2j-6)_+&\le 24(j-3)^2/(9j)+4(j-3)/3.
 \end{aligned}
$$
Both hold with equality at $2,3,4$. Sum the first over $W$,
including the possible losses from the discarded triples and $t$,
and the second over $E$. By (2) and (3),
$$
 \begin{aligned}
 b&\le 24u(W)+L/3+t+s\ \lesssim\ 24\Delta-7L/3,\\
 h&\le 24u(E)+4L/3\ \lesssim\ 24\Delta-4L/3 .
 \end{aligned}
$$
Substitution in (7) and $L\ge-2$ give
$(182+65\cdot24+3\cdot24)\Delta\gtrsim n/9$, proving (1).

[Checks of the loop bypass, block projections and arithmetic](verify_cubic_projection.py).
