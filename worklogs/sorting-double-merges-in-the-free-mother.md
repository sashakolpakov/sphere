# Sorting double merges in the free mother

Write the four matching arrows of the free mother as
$E_0=I,E_1=A,E_2=B,E_3=C$, acting on $n$ names with products
rightmost first. Fix $A,B$ transitive as a pair with
$c(A)+c(B)+c(A^{-1}B)=n+2$, where $c$ counts cycles.
Let $C$ run over the
[contracted completions of full rational return rank](the-joint-cycle-event-for-a-fixed-schreier-pair.md).
In particular $c(C)=c(A^{-1}B)$.

Read a reduced transposition factorization of $C^{-1}$ from
left to right, multiplying both $A,B$ on the right. A step
either merges two cycles or splits one cycle on each side.
Let $h(C)$ be the minimum possible number of steps merging
on both sides at once. For an absolute constant $K$,
$$
                     \#\{C:h(C)\le k\}\le K^n n^k.             \tag{1}
$$
One may even minimize over all choices of the four matching
arrows as explained below. In particular $k=O(n/\log(2n))$
suffices for exponential growth.

## Three consecutive blocks

For a prefix $\tau$ of the word put $|\tau|=n-c(\tau)$ and
$r_A(\tau)=c(A)-o(A,\tau)$, with $o$ counting joint orbits.
Call these orbits the coarse blocks on the $A$ side. They are
obtained by joining the original cycles along the transpositions
read so far, because the word is reduced. By the
[intermediate prefix formula](all-parallel-classes.md#every-intermediate-prefix-of-genus-zero),
$$
                   c(A\tau)=c(A)+|\tau|-2r_A(\tau).
$$
Hence the next transposition merges cycles exactly on the sides
where its endpoints are in distinct coarse blocks. The quantity
$r_A+r_B-|\tau|$ rises by one at each double merge, falls by
one at each double split and is unchanged at mixed steps.
It starts and ends at zero, since the final ranks are $c(A)-1$
and $c(B)-1$ and $|C|=c(A)+c(B)-2$.

**Sorting lemma.** The word can be put in the form
$$
 C^{-1}=H M T
$$
with all double merges in $H$, all mixed steps in $M$ and
all double splits in $T$, preserving the two types of each
step through the exchanges. In particular $|H|=|T|$.

Use the exchange $tu=u(utu)$ on two adjacent transpositions.
If $u$ is a double merge then its endpoints are in distinct
blocks on both sides even after $t$, so it is a double merge
before $t$. If $t$ is a double split, it changes no coarse
block on either side, so again $u$ keeps both its types.
In either case $utu$ inherits both types of $t$ by the net
change in each cycle count. Each exchange preserves length
and product, hence reducedness, and leaves every later prefix
product unchanged. These two cases cover every inversion of
the desired three blocks, proving the lemma.

## Counting the three products

Let $j=|H|$. There are at most $\binom nj n^j$ choices for $H$.
Build its cycles by inserting names in increasing order. Exactly
$j$ names are inserted after a smaller name, with at most $n$
possibilities each. The others start new cycles. Deleting the
largest name in succession gives this description for every $H$.

After $H$ the coarse blocks on each side are precisely the
cycles of $AH,BH$ on that side, since every step merged on
both sides. Each step in $M$ splits one cycle and merges two
in distinct coarse blocks on the other side. Thus the
[chain bound](tight-chains-of-prefixes-in-the-free-mother.md#the-two-merge-forests-and-the-layers)
for arbitrary starting permutations gives at most $K_0^n$
products $M$ once $H$ is known. It is essential that this
version allows $AH,BH$ to have positive permutation genus.

Finally put $U=AHM$. Since all steps in $T$ split cycles of
$U$ successively, $|UT|+|T^{-1}|=|U|$. Thus $T^{-1}$ is a
suffix of $U$ in transposition length, equivalently a prefix
by conjugation of the complementary factor. Its restrictions
to the cycles of $U$ are noncrossing partitions in their induced
orders. This gives at most $4^n$ products $T$. Summing the
bounds over $j\le k$ proves (1).

For example a chain of tight prefixes of length at least
$|C|-k$ leaves at most $k$ steps in which equal numbers of
double merges and double splits occur. This improves the
exponent $2k$ in the direct suffix count to $\lfloor k/2\rfloor$.
The sorting lemma also handles factorizations whose first step
already merges twice.

## Choosing the common matching

The bound (1) may be applied after any permutation of the four
matching arrows. Indeed write $E_0=I,E_1=A,E_2=B,E_3=C$.
For any ordering $p,q,r,s$ use
$$
           A'=E_p^{-1}E_q,\quad B'=E_p^{-1}E_r,\quad
           C'=E_p^{-1}E_s.
$$
The four connected plane conditions are invariant under this
change. The three return lists at any distinguished matching
have full rank, by the [three equal minors](the-joint-cycle-event-for-a-fixed-schreier-pair.md)
and the original return assumption. In particular one may
take $C'=A^{-1}B$, reversing the roles of the two opposite
columns.

For a fixed named original pair $A,B$ count its partners for
which some such choice has $h(C')\le k$. Record the choice and
the new transitive plane pair $A',B'$ up to renaming in $O(n)$
bits. Apply (1) to the new names. Undoing the four-arrow change
recovers the original triple up to simultaneous relabelling.
There are at most $n$ identifications with the original named
pair by transitivity. Hence the same bound holds with a changed
absolute constant after minimizing over all the choices.

[Exchange and decoding checks](verify_sorted_double_merges.py)
use all 24 orderings of the arrows on each of 60 recursively
generated triples. Among 1,440 words, 1,225 have nonempty outer
blocks. The checks include 7,067 exchanges bringing a double
merge forward and 8,227 moving a double split back. They compare
the two cycle changes with the coarse ranks, decode the middle
product and verify the prefix length identities on both sides.
