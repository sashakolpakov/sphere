# Many fourth-order permutations with prescribed square and full commutator

Write products rightmost first. On $d=4k+1$ sites modulo $d$ let
$\rho(i)=i+1$ and $D(i)=-i$. For every sufficiently large $k$ there
are
$$
           \exp(\Omega(k\log k))\quad\text{distinct }\sigma
     \quad\text{with}\quad
       \sigma^2=D,\qquad \rho^{-1}\sigma\rho\sigma^{-1}
                         \text{ a full cycle}.                    \tag{1}
$$
The count remains superexponential up to simultaneous renaming with
$\rho$, since its centralizer has size $d$.

## A pair of matchings

Use names $0,\pm1,\ldots,\pm2k$. Put $B=D\rho$ and
$F=\sigma B\sigma^{-1}$. The edges of $B$ are
$e_i=(i,-(i+1))$ for $0\le i<2k$, with singleton $2k$.
The edges of $F$ are $f_i=\sigma e_i$ with the displayed endpoint
orders. Since $\sigma$ commutes with $D$, the commutator in (1)
is $BF$. It is full exactly when the two matchings together give
one path. In fact each component is preserved by $BF$, and on a
single path the product traverses every other site in one direction
and the remaining sites on its way back.

Specify $\sigma$ by pairing the positive positions in twos. For
each pair $s,t$ use the cycle $(s,t,-s,-t)$ or its inverse, and
fix zero. These are exactly the square roots of $D$.

## Inserting a pair

Given a path, take a binary alternating coloring $c$ of its sites.
Define
$$
                 \delta_i=c(i)+c(\sigma i)\pmod2.
$$
The same formula at the other endpoint of $e_i$ gives the same
bit because both $e_i$ and $f_i$ change color.

Choose two gaps $i,j$ with opposite bits. Insert fresh positive
positions $s,t$ in the gaps after $i,j$ respectively, including
the option of the gap after zero. Retain all old partners and
signs under the increasing relabeling, also relabeling negatives
accordingly. Pair $s,t$. **At least one of the two cycle directions
keeps a single path.**

Indeed cut $e_i,e_j,f_i,f_j$. After suppressing the new sites the
replacement joins the two ends of $e_i$ to those of $f_j$, and the
ends of $e_j$ to those of $f_i$. In the direction $(s,t,-s,-t)$
the first pair joins first to second and second to first, while
the other joins first to first and second to second. This follows
by following the new $B$ edges through $-s,s$ and $-t,t$ into
their $F$ edges. Reversing the cycle exchanges these rules.

Orient the old path. Its $B$ edges all start at the same color
and its $F$ edges start at the opposite color. Thus among $e_i,f_i$
the parity of the reversals from their displayed orders to path
orders is $1+\delta_i$. Since $\delta_i\ne\delta_j$, an odd
number of the four orders reverse. In path order the two pairs
therefore use the same rule, and we may choose which.

* If the pairs of cuts do not interlace, join first to first
  and second to second. The first replacement reverses a segment
  of the path. Both remaining cuts have their directions unchanged
  or both reversed, so the second replacement again gives a path.
* If the pairs interlace, join first to second and second to first.
  The first replacement gives one path and one circuit. The other
  cuts lie one in each, so the second replacement joins them.

## Keeping many possible insertions

Start with $n$ consecutive blocks of six positive positions each.
Use the following cycles, translating absolute values inside each
block and retaining the signs,
$$
                   (1,2,-1,-2)(3,5,-3,-5)(4,-6,-4,6).
$$
For a single block the path starting at 6 is
$$
                  6,5,-6,3,-4,-3,2,1,-2,0,-1,-5,4.
$$
Deleting zero gives two paths from the two input ends $-1,\sigma(-1)$
to the output ends $6,\sigma(6)$ in some order. Appending a block
joins the old output ends to the new input ends by the new $B,F$
edges, hence keeps one path.

Except for the last block, each block whose six positions are still
consecutive has both bits among its seven incident $B$ gaps. Otherwise
$c(v)+c(\sigma v)$ is constant on all twelve signed sites of that
block. Applying this twice shows $c(v)=c(-v)$. The $B$ edges then
give alternating colors in increasing positive order there. The
pair of positions 1 and 2 forces the constant to be one, and the
pair 3 and 5 forces zero.

Take $n=\lceil4k/13\rceil$ and make $a=k-3n$ insertions. Here
$a=\Theta(k)$ and $a\le n/4$. Each insertion spoils consecutiveness
in at most two blocks. Each gap belongs to at most two surviving
blocks. Thus at every stage there are $\Omega(n)$ gaps of each
bit, giving $\Omega(n^2)$ choices of a pair. Use one successful
direction deterministically. From the final signed pairing, a choice
of the inserted pairs in reverse chronological order recovers all
choices by deletion and compression. There are at most $k^a$ such
lists. This gives $(\Omega(n^2)/k)^a$ distinct outputs, proving (1).

## A signed transfer on four local types

Here is the plane test where (1) applies. Take permutations $p,H,J$
on $m$ names with $p,H$ having only even cycles. Write
$$
               X=J^{-1}p^{-1}H,\qquad T=pJp.
$$
Assume $J,X$ are transitive together and
$c(J)+c(X)+c(JX)=m+2$, using $c$ for cycle count. Form the group
$$
 \left\langle x_i\ \bigg|  \prod_{i\in U}x_i=1 \ (U\text{ a }p\text{ or }H\text{ cycle}),\quad
  \prod_{i\in V}(x_i x_{pi})=1 \ (V\text{ a }T\text{ cycle})
                              \right\rangle ,                   \tag{2}
$$
using forward order. Up to simultaneous renaming the number of
such triples for which (2) is cyclic of order two is bounded by
$$
                            C^m S_{48m}.                         \tag{3}
$$

To prove this, introduce $y_i$ and the words $x_i y_i^{-1}$.
Replace the $H$ products by products of $y_i$ and the $T$ factors
by $x_i y_{pi}$. At the single vertex of the directed loops the
four local types are $Q=x^-,P=x^+,R=y^+,S=y^-$, where plus means
outgoing. The turns are
$$
 Q_i P_{pi},\quad S_i R_{Hi},\quad Q_i R_{pi},\quad
 S_i P_{pJi},\quad Q_i S_i,\quad R_i P_i .
$$
At $P,Q$ use the cyclic order of occurrences
$(p,T,\text{link})$ and at $R,S$ use $(H,T,\text{link})$, with
link denoting the two-letter identification. These are the four
orders of a plane $K_4$. On lifting its four triangular circuits
the return permutations, up to conjugacy and inversion, are

| Triangle | Return |
| --- | --- |
| $QRP$ | $1$ |
| $QSP$ | $J$ |
| $QSR$ | $p^{-1}H=JX$ |
| $PSR$ | $H(pJ)^{-1}$, conjugate to $X$ |

For example $Q_i,S_i,P_{pJi}$ leads to $Q_{Ji}$. Thus the graph
is connected and has $4m$ vertices, $6m$ edges and $2m+2$ circuits.

The two ends of each original loop have equal orders. Pass to the
action on two sheets in which every letter switches sheets, lifting
each word from both sheets. Every word has even length. Reverse
all local orders at one of the two vertices. This preserves the
plane counts and gives opposite orders at the ends of every edge.
The based walk group upstairs is the kernel of the parity map
from (2) onto $C_2$. Indeed the lifted closed walks read precisely
the words of even parity, with deletions of the defining words
available on both sheets. The hypothesis on (2) makes this kernel
trivial. The [signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
on $12m$ occurrences now gives $48m$ tetrahedra and at most 48
readings.

For recovery there are at most $24m$ candidates for the sheet
interchange. It preserves the turn and edge-occurrence pairings
and reverses the local rotations. The image of one slot determines
it on all slots by these three moves. They connect all slots since
the two local graphs are connected and the edges go between them.
Take the quotient and mark the four end types at exponential cost.
The links recover the matching of the $x,y$ indices. The other four
turn types give $p,H,pJ$, proving (3).

## A factorial set meeting the plane test

Take $I=\{+,-\}\times\mathbb Z/d$ and let $\mu_f$ be the matching
sending $(+,i)$ to $(-,fi)$ for a permutation $f$ of $d$ names.
Use
$$
                \alpha=\mu_1,\qquad \beta=\mu_\rho,\qquad
                \pi=\mu_\sigma.
$$
On $m=4d$ names $a_i,b_i$ for $i\in I$ put
$$
 \begin{array}{ll}
 p(a_i)=b_i,& p(b_i)=a_{\pi i},\\
 H(a_i)=a_{\alpha i},& H(b_i)=b_{\beta i},\\
 J(a_i)=a_{\pi i},& J(b_i)=b_i.
 \end{array}
$$
The return of $JX=p^{-1}H$ to the $a$ names is $\beta\pi\alpha$.
This reverses signs and its square on positive indices is
$\rho^{-1}\sigma\rho\sigma^{-1}$. Consequently $JX$ is full by (1).
The return of $X$ to those names is $\pi\beta\pi\alpha$. Its
restrictions have cycle counts $c(\rho\sigma^{-2})$ on each sign.
As $\rho D$ is a reflection with one singleton,
$$
             c(J)=3d,\qquad c(X)=d+1,\qquad c(JX)=1.
$$
These are plane triples. The moved set of $J$ recovers the $a$
names, and $p$ identifies their $b$ mates. Thus one recovers all
three matchings. Since $\alpha,\beta$ act transitively together,
renaming on $I$ with them fixed costs at most $2d$ choices.

For these particular triples (2) is free of rank $(d+1)/2$.
In fact $T$ fixes the $b$ names and pairs $a_i$ with $a_{\pi i}$.
The fixed-site equations give $x_{b_i}=x_{a_{\pi i}}^{-1}$,
after which the $p$ and other $T$ words cancel. The remaining
letters on $a$ are inverted by both $\alpha$ and $\pi\beta\pi$.
Their graph is bipartite and has $c(\pi\beta\pi\alpha)/2=(d+1)/2$
components, each with one free letter. Thus the factorial count
here concerns the plane part of the test.

[Checks of the gap insertions, rotations and residual group](verify_reflection_commutator.py)
