# Removing every prescribed arrow in the short square

In the universal [two-shore chart](positive_shores.md) of the flag mother,
a constant substitution removes every fixed site of the unknown matching.
Consequently the [prescribed-arrow equation](one-permutation-with-prescribed-arrows-in-the-flag-mother.md)
can use no prescribed arrows, with the two coefficients still of the
same cycle type on the universal inputs. Products act rightmost first.

## Criterion with two ordinary permutations

On $q$ names take two permutations $A,C$ of cycle lengths two or three
such that
$$
 \langle A,C\rangle\text{ is transitive},\qquad
             c(A)+c(C)+c(AC)=q+2.                             \tag{1}
$$
At fixed $A,C$ count $v$ satisfying
$$
            v^2 C=A v,\qquad
 \left\langle x_i\ \middle|\ x_{C^{-1}i}=x_i x_{v i}
                            \text{ for all }i\right\rangle=1 . \tag{2}
$$
Let $M_q$ be the maximum over the choices in (1), zero if none.
Then for $q\ge3$ and an absolute $K$,
$$
     M_q\le48q\,S_{6q},\qquad
     S_N\le K^N\max_{1\le h\le N+3} M_{336N+16h-8}.                  \tag{3}
$$
Here $f=15N+2h-1$ by the [exact count of insertions](ordered-paths-in-the-prescribed-square.md#why-the-restrictions-preserve-the-comparison).
For each term of the maximum on the right one may require **both**
coefficient permutations to have cycle type
$$
                    2^{72N+f}3^{24N+2f}.
$$

Indeed (1) puts $A,C^{-1}$ on a
[common clock](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions).
With $D=v,Y=A,Z=C^{-1}$ the
[three-block comparison](a-twisted-square-in-the-three-block-mother-action.md#cyclic-generator-of-order-three)
gives the first bound for the one fixed pair. For the converse
we derive a chart on the original pair indices in which the two
permutations are everywhere defined.

## Closing a fixed site on a bridge

In the two-shore chart let $B$ pair $L_i,R_i$ and let $Z$ rotate the
two shores separately. A fixed site $s$ of $B$ lies in a cycle
$(R_j,s,R_k)$ of $Z$, on the negative shore. Write $D=BZ$ and
$Y=DBD^{-1}$. The conditions are transitivity of $Y,Z$,
$c(Y)+c(Z)+c(YZ)=n+2$ on the $n$ sites, and triviality of the group
$$
                a_i a_{ZBi}=a_{Zi},\qquad a_{Bi}=a_i^{-1},
               \qquad a_s=1\text{ at every fixed site}.
$$
Only one equation per pair is needed.

Use eight fresh local indices $0,\ldots,7$, with $R_0=s$, leaving
the old $Z$ cycles unchanged. Pair $L_i$ with $R_i$ by $B$ on
these indices. Thus the number of new sites is fifteen. Give $Z$
the additional rotations
$$
 p_*=(0\,1\,2)(3\,4)(5\,6\,7)\quad\text{on }L,\qquad
 r_*=(1\,5)(2\,3)(4\,7\,6)\quad\text{on }R_1,\ldots,R_7 .       \tag{4}
$$

Put $z_i=a_{L_i}$. The equations for the seven pairs with indices
$1,\ldots,7$ read
$$
\begin{array}{lll}
 z_1=z_2z_5,&z_2=z_0z_3,&z_3=z_4z_2,\\
 z_4=z_3z_7,&z_5=z_6z_1,&z_6=z_7z_4,\\
 z_7=z_5z_6.&&
\end{array}
$$
The second and third give $z_4=z_0^{-1}$, so
$z_7=z_3^{-1}z_4$ and $z_6=z_3^{-1}z_4^2$. Then
$z_1=z_0z_3z_6z_1=z_0^{-1}z_1$, giving $z_0=1$.
Consequently $z_4=1$ and $z_7=z_6=z_3^{-1}$, so $z_5=1$ and
$z_1=z_2=z_3$. Conversely these values solve the seven equations
for arbitrary $z_1$. The pair at zero requires $z_0 a_{Zs}=z_1$,
uniquely setting $z_1$. In particular $a_s=z_0^{-1}=1$ as before.
This is a reversible substitution over every group.

## The two changes to the coefficient chart

Write $h=Y s$ and $u=D s$ in the old chart. Here $h=R_{p j}$
with $ZL_j=L_{p j}$, and $u=L_k$ is fixed by $Y$.
For the new matching $Y$, the old pair $(h,s)$ is replaced by
$(h,L_0)$, and $u$ is paired with $R_1$. Indeed the old $D$
changes on old inputs only at $R_j$, where it now has value
$L_0$. The former singleton $s$ of $B$ is paired with $L_0$,
whose new $D$-image is $R_1$. The seven further $Y$ pairs are
$(R_{p_* i},L_{r_* i})$ for $1\le i\le7$.

For a direct cycle check take just these seven pairs on the sixteen
local sites, leaving $L_0,R_1$ fixed. Use (4) with $R_0$ a singleton
in the local $Z$. The local $YZ$ cycles are
$$
\begin{array}{l}
 (L_0,R_6,L_2),\quad (L_1,R_4,L_4,R_0,L_3,R_7),\\
 (L_5,R_5,R_1,L_6,R_3),\quad (L_7,R_2).
\end{array}
$$
Each line is one joint orbit of the local $Y,Z$, as seen by
applying the rotations in (4). Thus one orbit joins $L_0$ to
$R_0=s$, the other contains $R_1$. This preserves transitivity since
the old pair from $h$ to $s$ can be followed through the first
orbit and the second orbit attaches at $u$.

For (4) we use the fact that $(h,s)$ is a bridge in the coefficient
graph, whose vertices are $Z$ cycles and whose edges are $Y$ pairs.
In particular, undoing this pair and fixing both ends splits its
$YZ$ cycle into two since a cycle that crosses the cut must cross back,
and the only two crossing steps end at $h,s$. So the number of
cycles first increases by one. Adjoin the local chart by identifying
its $Z$ singleton with $s$. This splices the local $YZ$ cycle through
$s$ into the current one through $s$, increasing the count by three.
Now pairing $h,L_0$ joins distinct cycles since $L_0$ is on a separate
local cycle. Pairing $u,R_1$ joins distinct cycles as the local orbit
of $R_1$ is separate. The net change of $c(YZ)$ is $+2$, while
$c(Y),c(Z)$ change by $+7,+6$, adding up to the fifteen new sites.

### Why all the required pairs are bridges

Before fixed-site insertion the
[universal table](universality-of-the-pure-twisted-square-in-the-flag-mother.md#two-ways-to-eliminate-a-letter)
has $o$ joint orbits of $Y,Z$. Insertion I inserts $s$ into a $Z$
cycle and moves one end of an existing $Y$ edge to $s$, leaving the
old end fixed. The $o-1$ moved edges are distinct. Indeed they move
ends $Di$ indexed by the chosen darts $i$, and the two ends of a
single edge would come from opposite $B$ darts, never both selected
by the [insertion table](an-involution-and-short-cycles-in-the-universal-twisted-square.md#insertion-i-throughout).
Deleting all moved edges leaves at least the original $o$ components.
The new graph is connected. Thus the moved edges join the components
as a tree and each is a bridge. The three-step change in the
two-shore construction only subdivides edges in the coefficient
graph, possibly inserting a path at a fixed site of $Y$. In its
chart conjugated by $B$ the inserted site $s$ is fixed by $B$ and is
never an endpoint of a chosen black connector. Its incident edge
therefore remains a bridge, or becomes the first part of a subdivided
bridge. Closing one such pair leaves the others bridges because one new
connected piece joins the original endpoints and the other attaches
at a single site. Hence the construction works successively at all
fixed sites.

## Passing to the single square

The result has only nonfixed pairs of $B$. Use $p,r$ for the two
complete rotations read on the pair indices. There are now
$q=216N+8f$ pairs. Each closing adds one transposition and two triples
on the positive shore. On the negative shore, in comparison with
the original $\bar r$ obtained by bypassing the fixed sites, the
selected transposition is now a triple and (4) adds two transpositions
and one triple, the same total change.

In the [prescribed-arrow theorem](one-permutation-with-prescribed-arrows-in-the-flag-mother.md)
take the prescribed set empty. Explicitly, on pair indices use
$$
       A=p^{-1}r p,\qquad C=r^{-1}p r,\qquad v=p^{-1}r .
$$
Here the sites $\ell_i=L_{r i},e_i=R_{p i}$ are paired by $Y$,
and $Z$ acts on them by $C,A$, respectively. Thus transitivity
becomes transitivity in (1) and each $YZ$ cycle alternates shores
with second return $AC$ on the $\ell$ shore. This gives exactly
(1). Also $v C v^{-1}=p$, $v p=A$ and hence $v^2 C=A v$.
Putting $x_i=a_{\ell_i}$ turns the pair equation into
$x_i=x_{C i}x_{v C i}$, as required.

Conversely $v,C$ recover $p=v C v^{-1}$ and $r=p v$. The old
record costs at most exponentially many markings. Flag each of
the eight roles in (4) at the added indices. The two local rotations,
ignoring the old negative cycle through zero, connect all eight
indices, so no grouping information is necessary. Remove each
gadget and restore its $R_0$ as a fixed negative site. This recovers
the two-shore input up to simultaneous naming. The pairs in (1)
cost at most $16^q$ choices up to simultaneous naming by the common
clock. Together with the two-shore bound this proves (3).

## Optional replacement without the bridge hypothesis

There is a slightly larger substitution for arbitrary two-shore
inputs, retaining equality of the two cycle types if they started
equal. Instead of (4) take eleven indices $0,\ldots,10$ with
$$
 p_*=(0\,1\,2)(3\,4)(5\,6\,7)(8\,9\,10),\qquad
 r_*=(1\,5\,8)(2\,9\,6)(3\,7)(4\,10).
$$
Now each closing adds one transposition and three triples per shore.
As before $R_0=s$. The ten internal equations give
$$
 z_{10}=z_7^{-1}\quad\text{from rows }3,4,\qquad
 z_9=z_{10} z_6=z_2\quad\text{from rows }6,9 .
$$
Hence $z_0=1$ by row 2. Row 10 gives $z_8=z_3^{-1}$ using
$z_4=z_3z_{10}$. Comparing $z_5=z_7z_3^{-1}$ from row 7 with
$z_5=z_6z_8=z_7z_2z_3^{-1}$ gives $z_2=1$. Hence
$z_1=z_5=z_8$, $z_7=z_{10}=z_6=1$, $z_4=z_3=z_1^{-1}$,
and these substitutions solve all ten rows for arbitrary $z_1$.
Row zero again sets $z_1=a_{Zs}$.

With the same conventions as before the local $YZ$ cycles are
$$
\begin{array}{l}
 (L_0,R_9,L_8,R_0,L_9,R_3,L_2),\quad
 (L_1,R_7,L_{10},R_6,L_5,R_{10},L_7,R_2),\quad (L_6,R_4),\\
 (L_3,R_8,R_1),\quad (L_4,R_5).
\end{array}
$$
The lines again give the two local orbits. This time $L_0,R_0$
are on the same cycle. After undoing $(h,s)$, identifying the
local singleton with $s$ adds four cycles. Pairing $h,L_0$
exactly reverses the cycle-count change of undoing $(h,s)$,
regardless of whether that split or joined cycles. Pairing $u,R_1$
then joins two cycles. Thus $c(YZ)$ increases by three, while
$c(Y),c(Z)$ increase by ten and eight, giving the required total
of twenty-one.

[Local substitutions, bridges, square equations and words](verify_closing_shores.py).
