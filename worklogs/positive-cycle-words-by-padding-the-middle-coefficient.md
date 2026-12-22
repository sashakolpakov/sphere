# Positive cycle words by padding the middle coefficient

Use rightmost-first products. On $m\ge 1$ sites fix the clock
$V=(0\ 1\ \cdots\ m-1)$. Choose permutations $\pi,Q$ with
$$
 c\pi=cQ,\qquad
 \pi\le V,\qquad Q^{-1}\pi Q\le V,\qquad V\pi^{-1}Q\text{ full}.       \tag{1}
$$
Here $U\le V$ means $cU+c(VU^{-1})=m+1$, the noncrossing prefix
condition. Make a positive presentation $G$ on one generator $z_C$
for each cycle of $\pi$. For every cycle $(i_1,\ldots,i_s)$ of $Q$
impose
$$
              z_{[i_1]}\cdots z_{[i_s]}=1,                         \tag{2}
$$
where brackets denote the $\pi$ cycle.

The number of **labelled** pairs in (1) with $G=1$ is at most
$C^m S_{576(2m+1)}$ for an absolute constant $C$. In particular a
superexponential count here implies a superexponential sphere lower
bound. The group computation in the flag mother is exact even when
$G$ is nontrivial.

## Padding

Extend both permutations by the identity on $m+1$ idle sites and
extend the clock in order, appending these sites. Keep the symbols
$\pi,Q,V$ for the extensions and put $n=2m+1$. Set
$$
 T=V\pi^{-1},\qquad E=V^{m+1},\qquad F=QE,\qquad
 P=F^{-1}\pi F,\qquad R=Q^{-1}T^{-1}.                              \tag{3}
$$
The two bipartite incidence graphs of cycles for $(T,\pi)$ and
$(T,Q)$, with one edge per site, are trees. Indeed $T\pi$ and $TQ$
are full since padding just subdivides an arrow in each, and
$cT+c\pi=cT+cQ=n+1$.

All idle sites are consecutive in one $T$ cycle. The support of $P$
lies in that interval because $E^{-1}=V^m$ takes the original sites
there in order. By the second prefix in (1), $P$ is a prefix of this
$T$ cycle, fixing all remaining sites. Thus
$cP+c(PT^{-1})=n+cT$. Since $QR=T^{-1}$ and $cR=1$, the coefficient
triple is transitive and
$$
 cP+cQ+cR+c(PQR)=2n+2.
$$
Also $E^2Q E=V F=T F P=R^{-1} E P$. These are precisely the
permutation hypotheses of the [middle coefficient](cube-middle-coefficient.md).

## Exact group computation

The middle-coefficient group
$$
           \langle x_i\mid x_i x_{F i}x_{E F i}=x_{P i}\rangle
             \ \cong\ C_2 * G                                      \tag{4}
$$
has one additional independent involution. The padded list (2) has
the original group, since each new singleton generator is killed by
its own singleton word.

To prove (4), work with values in an arbitrary group. Put
$g_a=x_a x_{Ea}$. The equations are
$$
                x_{F^{-1}a} g_a=x_{F^{-1}\pi a}.
$$
Consequently the $g_a$ multiply to one in order on each $\pi$ cycle.
There is a unique choice of $h_i$ constant on $T$ cycles, normalized
to one on the cycle of 0, with $g_a=h_a h_{\pi a}^{-1}$. Use the
$(T,\pi)$ tree, solving $h_{\pi a}=g_a^{-1}h_a$ around each newly
reached $\pi$ cycle. Since $h_{\pi a}=h_{Va}$, the elements
$h_i^{-1} x_i h_{Ei}$ at consecutive $E$ sites are mutual inverses.
The cycle $E$ is full and odd, so there is just one value $b$ and
$b^2=1$.

Conversely set $x_i=h_i b h_{Ei}^{-1}$. Then
$g_a=h_a h_{\pi a}^{-1}$ automatically. Since $F^{-1}a$ and
$F^{-1}\pi a$ lie on the same $T$ cycle by (3), cancellation of
their common initial factor $h_{F^{-1}a} b$ leaves precisely
$$
        h_{Q^{-1}a}^{-1}h_a=h_{Q^{-1}\pi a}^{-1}h_{\pi a}.
$$
Thus $z_{[a]}=h_{Q^{-1}a}^{-1}h_a$ is well defined. These elements
satisfy (2) by telescoping. Conversely given (2), integrate
$h_a=h_{Q^{-1}a}z_{[a]}$ around each $Q$ cycle using the $(T,Q)$
tree, again with the same normalization. All substitutions are
mutually inverse. There are no remaining relations on $b$ apart
from $b^2=1$. This proves (4).

## Counting and comparison

For each coefficient triple up to simultaneous relabelling there are
at most $C_1^n S_{576n}$ passing $E$ by the middle-coefficient bound.
There are at most exponentially many such triples. For instance
list $P,Q,R,(PQR)^{-1}$ as four rotations. Form an incidence graph
with one black vertex per site in cyclic colour order $1,2,3,4$
and one white vertex for each cycle of each permutation. Rotate at
white vertices by the indicated cycles, reversing the colour order
at black vertices if needed so that following a face through four
colours applies $PQR(PQR)^{-1}$. This gives $n$ faces, $4n$ edges
and $3n+2$ vertices in a connected map. Euler equality gives a plane
map. Such maps with finitely many colours admit an exponential code
by a rooted spanning tree, the positions of the remaining edge ends
in its corners and a noncrossing pairing on its contour. The map
recovers the triple up to relabelling.

From the triple and $E$ recover $V=E^2$ and $\pi=F P F^{-1}$.
Choosing the origin of the clock in at most $n$ ways recovers the
original $m$ names and hence both input permutations. This proves
the stated count.

For comparison with the
[positive presentation rotation test](positive-presentations-and-binary-planar-rotations.md),
turns $i\to Qi$ have rotations $\pi$ and $(Q^{-1}\pi Q)^{-1}$ at
their outgoing and incoming vertices. The two prefixes in (1)
give a plane rotation by drawing their blocks on opposite sides of
the clock in its two opposite orientations. No degree restriction
or connectedness of the turn graph is required here. The last
full-cycle requirement is an extra condition on the chosen clock.
For example on four sites $\pi=(1\ 2\ 3)$ and $Q=(0\ 1\ 2)$ give
the trivial group by (2) and have a common prefix clock. But for any
such clock $U=V\pi^{-1}$ must be a transposition. Then
$U\pi Q^{-1}\pi^{-1}Q$ is also a transposition, so $U$ must be
one of the two factors of
$\pi Q^{-1}\pi^{-1}Q=(0\ 1)(2\ 3)$. Neither joins both the
$\pi$ cycles and the $Q$ cycles.

[Check of the permutations, binary ranks and noncommuting substitutions](verify_padded_positive_cycle_words.py).
