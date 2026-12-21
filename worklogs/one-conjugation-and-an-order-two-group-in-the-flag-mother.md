# One conjugation and an order-two group in the flag mother

Work with the flag mother $\Gamma=A_4*_{C_3}S_3$ and its
[one matching reduction](one-free-involution-in-the-flag-mother.md).
Use rightmost-first composition. A plane pair $P,Q$ is transitive
and satisfies $c(P)+c(Q)+c(PQ^{-1})=m+2$ on $m$ sites.

Fix a plane pair $F,D$ on $m$ sites and let a perfect matching $N$
vary. Count it if $(F,NDN)$ is plane and the following group is
$C_2$. Use $y$ constant on $F$ cycles, $x$ constant on $D$ cycles,
one $x$ pinned and relations
$$
                      y_i x_i y_{Ni} x_{Ni}=1.                 \tag{1}
$$

Let $M_m$ be the maximum over the fixed pairs of this count in
their given names. Then for $n=12k$, $m=2n+2$,
$$
    S_k\ \le\ 4^{4n}\operatorname{Cat}_{n/2} M_m,\qquad
    M_l\ \le\ 192 l^4 S_{4l} \quad(l\text{ even}).                 \tag{2}
$$
In the first inequality one may **require a cycle of $F$ longer
than half the sites**. Thus this test with the large cycle has the
same exponential versus superexponential alternative as the whole
sphere count.

The right inequality follows from the
[index-two subgroup construction](a-matching-between-two-plane-registrations-with-an-order-two-quotient.md).
A simultaneous conjugacy class accounts for at most $l$ matchings
in the prescribed names because the centralizer of a transitive
pair acts freely. We prove the other direction.

## The two copies and the two extra sites

Start with $A,B,C$ on $n$ sites in the one matching reduction,
where $C$ is a perfect matching and the three pairs are plane.
Choose $j$ and a [common full cycle](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions)
$U$ for $B,C$. Thus $B,C$ are prefixes of $U$ in transposition
length. In particular $U,B$ and $U,C$ are plane pairs.

Add a hatted copy of every old site and two new sites $e,h$.
Let $N$ exchange $i,\hat i$ for every $i$, and exchange $e,h$.
Construct $D$ by taking $B$ on the old sites, inserting $e,h$
in that order after $j$, and taking $\hat C$ on the hats.

To specify $F$, write $A_j$ for the cycle of $A$ through $j$
listed from $Aj$ through $j$, and use the same convention on
$U$. Replace the cycle $A_j$ by the single cyclic list
$$
                   (A_j,\ e,\ \widehat{U_j},\ h).               \tag{3}
$$
Keep all other $A$ cycles. This new cycle has length at least
$n+3$.

## The two plane equalities

Two elementary permutation operations suffice. Inserting the same
new site after a given site in both permutations of a plane pair
adds one to the cycle count of their difference, preserving the
two separate cycle counts. Indeed the old arrows of the difference
are unchanged and the new site is fixed. Also, on disjoint plane
pairs one may concatenate a cycle of the first rotation from each
pair. This merges two cycles of the first rotation and two of the
difference and makes the pair transitive. Both operations therefore
preserve plane equality on the resulting component.

For $F,D$ first insert $e,h$ after $j$ in $A,B$. Concatenate
the first rotation with that of $\hat U,\hat C$ in the gap between
$e,h$. This gives exactly (3).

For $F,NDN$ start instead with $\hat U,\hat B$ and insert
$h,e$ after $\hat j$. The new order is reversed because $N$
interchanges the extra sites. Now concatenate the first rotation
with that of $A,C$ between $h,e$. The resulting cyclic list is
$(\widehat{U_j},h,A_j,e)$, the same cycle (3).
This proves the two required equalities including connectivity.

## A free product identity

Pin $x_j=1$ and put $r=y_j$. Write $u_i=r^{-1}y_i$ and $w_i=x_i$
on the old sites. Then $u_j=w_j=1$. The two new sites have
$y=r,x=1$, giving $r^2=1$. On hats $y=r$ and the $x$ letters
are new variables $z_i=z_{Ci}$. The other equations are exactly
$$
                          r u_i w_i r z_i=1.
$$
Eliminate each $z_i$ using one of its two appearances. The remaining
equation from that pair is $u_i w_i=u_{Ci}w_{Ci}$. Thus including
the case of a failed input the new group is precisely
$$
                  C_2 * G(A,B,C),
$$
where $G$ denotes the pinned group of the original one matching
test. This proves equivalence of the full group requirements.

## Recovering the old matching

Mark just $e$ on the output triple. Its mate is $h=Ne$.
The open forward interval from $e$ to $h$ on its $F$ cycle
is the entire set of hats. Everything else outside the two
new sites is old. Restrict $F,D$ by first return to those old
sites to get $A,B$, and read $NDN$ there to get $C$. The old
$j$ is $F^{-1}e$. In particular the choice of the common full
cycle needs no record in the decoding.

For the quantitative bound we can even keep the old names.
The original reduction gives $S_k\le4^{4n}$ times the maximum
number of passing $C$ for a fixed named $A,B$. Take such $A,B$
and fix $j$. For each $C$ choose one $U$ above and number the
hats in their $U$ order ending at $\hat j$. Now $F$ is fixed,
including its long cycle. The only variation in $D$ is a
noncrossing matching on the $n$ hats since $C$ is a prefix of $U$.
There are at most $\operatorname{Cat}_{n/2}$ possibilities.
For any one choice the old named $C$ is read from $NDN$ on the
prescribed old names, hence there are at most $M_m$ such $C$.
This proves (2).

[Checks](verify_universal_signed_matching.py) test both plane
pairs, the relators as free words, the single-mark recovery
and the reverse index-two construction.
