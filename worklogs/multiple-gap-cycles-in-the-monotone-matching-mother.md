# Multiple gap cycles in the monotone matching mother

Use $m=2q>0$ numbered sites, $P=(0\,\ldots\,m-1)$, a perfect
matching $R$, and signed letters $y_{Ri}=y_i^{-1}$. Choose
$s_i\le i$ with $s_i\le s_{i+1}$ and $s_{i+m}=s_i+m$.
Put $Q_i=y_{s_i}\cdots y_{i-1}$ and $d=\min_i(i-s_i)$.
As in the [one-cycle calculation](monotone-intervals-on-one-matching-in-the-free-mother.md),
use one relation per pair
$$
                        Q_i y_i=Q_{R i}.                         \tag{1}
$$
The two choices of end give equivalent relations.

**Allow every cycle type** of $H=R P^{-1}$. For each cycle
of $H$ list its gaps $j$ in that order. At gap $j$ append all
integers $i$ with $s_i=j$ in decreasing order, then reduce the
appended indices modulo $m$. This works for any representative
of $j$. The nonempty cyclic lists together define a permutation
$K$ of the $m$ markers. Use rightmost-first compositions.

The two tests are triviality of (1) and
$$
                         c(H)+c(KR)=q+2.                         \tag{2}
$$
Let $D(m,d)$ count the numbered choices satisfying both tests.
For an absolute $A$,
$$
 \begin{aligned}
    D(m,d)&\le A^{m+d}\sum_{j=1}^{16m+d} S_{4j},\\
       S_N&\le A^N\max_{2\le m\le820N,\ m\ {\rm even}}D(m,1).
 \end{aligned}                                                  \tag{3}
$$
Thus this matching formulation is universal for the growth
question. In the second inequality even $s_i=i-1$ suffices.

## Connectivity from the group equations

Put one vertex at each $H$ cycle. Join the vertices of gaps
$s_i$ and $s_{Ri}$ for every pair. If this graph has $b$
components, the group (1) surjects onto a free group of rank
$b-1$. For each gap $j$ put $h_j$ equal to a letter for its
component, taking the value one on one component. Set
$$
                    y_i=h_i^{-1}h_{P i}.
$$
Indeed $h_{P i}=h_{R i}$ since $H P=R$. This gives opposite
values on a pair, and $Q_i=h_{s_i}^{-1}h_i$ by telescoping.
Thus (1) holds by construction. The values generate all the
letters by following $P$ from the base component. In particular
triviality of the group, or even nonsingularity of its exponent
matrix, forces connectivity. Then every gap cycle carries a
marker, so $c(K)=c(H)$. This includes a single gap cycle since
$m$ is positive.
## Counting and the free mother

Use the same signed end rotations as for one cycle, including
the added freely trivial words for missing bundles. After discarding
the adjacent loops and reducing each bundle to one link we have a
cycle per orbit of $H$, with the marker links in one specified
circuit per cycle. This includes one-edge loops and two-edge
cycles. For a missing loop the two pairs of new slots at its
single end are consecutive, with links joining the inner two
and the outer two. Discarding the inner link leaves one loop
in the required gap. The order at the opposite end is reversed
as for any other bundle.

Connectivity follows from the preceding paragraph. Following
a circuit on the unused side of each cycle gives $c(H)$ circuits.
On the marked sides the paths alternate between a matched link
and the next marker, giving $c(KR)$ circuits. Reading in reverse
gives the same count since $R=R^{-1}$. The reduced graph has
$m$ ends as vertices and $m+q$ links, so the plane equality is
exactly (2). Restoring the discarded links preserves it.

There is one detail about compression when consecutive sites
are inverse letters. Before the
[two sweeps](monotone-intervals-on-one-matching-in-the-free-mother.md#compressing-the-intervals),
give each signed site $i$ used in the intervals a fresh letter
$u_i$ and replace all its interval occurrences by this letter.
Add the word $y_i u_i^{-1}$. This leaves the connectors and
the missing-bundle words untouched. At both ends split off
the consecutive list of replaced occurrences to a new vertex,
leaving one link to that vertex where the block was. These
two links are exactly the turns of the definition. The orders
at the two new ends are opposite, and contracting the links
restores the previous rotations. Thus connectivity and the
plane equality persist. This is applicable independently to
the two signs since their lists are disjoint. Now the original
sweeps use distinct letters at neighbouring positions even if
$Ri=P i$. They cost the previous $14m+d$ plus at most $2m$
for the copies. Mark these definitions separately and recover
the signed words by expanding them last. The recovery argument
uses the single order $P$, regardless of how many cycles $H$
has. The [signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
in the free mother on $t,p,q'$ with six returns
$t,p,q',pt,q't,q'p^{-1}$ proves the first inequality of (3).

Conversely take a numbered matching $M$ in the
[full cubic clock](one-perfect-matching-on-the-full-cubic-clock.md),
whose successor is $L$. Reverse the numbering so that $P=L^{-1}$,
put $R=M$, and set $s_i=i-1$. Then $H=M L$ and
$K=L^{-1} H L$. Conjugation by $L$ takes $K,R$ to
$H,L M L^{-1}$ respectively. This gives exactly the two
cycle counts of the cubic test. Inverting each old signed
letter gives (1), since inversion of
$y_{L i} y_i=y_{L R i}$ reads in the opposite order.
The conversion is injective with a fixed origin, giving
the second inequality of (3).

## A matrix identity including jumps and ties

Orient the pairs $(a,b)$ and let $E$ have columns $e_a-e_b$.
Use $W_{ij}=[j<i]$ on the numbered order and let $T_{ij}$
count occurrences of $j$ modulo $m$ in $[s_i,i)$. Put
$$
              A=I+E^\top W E,\qquad M=I+E^\top T E.
$$
Here $A$ is signed interlacement and $M$ has the relation rows
of (1). Over every field in which $M$ is nonsingular put
$X=M^{-1}-M^{-\top}$. Then
$$
         \operatorname{rank}(A-A X A)=q+2-c(H)-c(KR).           \tag{4}
$$
This extends the [successor matrix identity](the-successor-matrix-and-signed-interlacement-on-the-cubic-clock.md).
For a trivial group it suffices to check $A X A=A$ modulo two.

Insert a marker for $i$ just before the site $s_i$ modulo $m$.
In the original order place ties by increasing lifted index.
The markers have the same cyclic order as the sites by monotonicity.
Match the sites by $R$ and the markers separately by $R$. The
signed interlacement matrix with marker columns first is
$$
        \mathcal A=\begin{pmatrix}
                      A&A-M\\
                     -(A-M)^\top&A
                    \end{pmatrix}.
$$
Indeed the marker-to-site prefix at $i$ counts sites strictly
before $s_i$, giving $W-T$ up to full turns. These are constant
rows and vanish on multiplying by $E$. Signed interlacement
within either set is invariant under cyclic change of origin.

By the [matching nullity formula](matching-expansion-of-the-commuting-registers.md#a-signed-crossing-matrix),
$\operatorname{rank} A=q+1-c(H)$. The doubled order with
just the original pairs active traverses the inserted markers
in the $K$ cycles. Each gap cycle meets a marker by the
connectivity argument. Switching on the marker matching thus
gives $c(KR)$ cycles. Consequently $\mathcal A$ has nullity
$c(KR)-1$.

Subtract the first block from the second, in both rows and
columns. This gives
$$
               \begin{pmatrix} A&-M\\ M^\top&M-M^\top\end{pmatrix}.
$$
The upper equation determines the second variable as
$M^{-1}A v$ from the first variable $v$. Substitution in the
lower equation gives $(I-X A)v=0$ after multiplying by
$M^{-\top}$. The map $v\mapsto A v$ identifies this kernel
with the kernel of $I-A X$ on $\operatorname{im}A$, with
inverse $u\mapsto X u$. The dimension is therefore
$\operatorname{rank} A-\operatorname{rank}(A-A X A)$.
This proves (4) without inverting $A$.

[Checks of connectivity, rotations, cyclic orders, compression and ranks](verify_multiple_gap_cycles.py)
