# Two four-cycle rotations in the cubic mother

Here is a family of actual three-bank actions of $\Lambda=S_3*_{C_2}S_3$. On $4n$ marks $A_i,B_i,a_i,b_i$, take **any permutation** $\tau$ of the indices and any permutation $V$ of the marks. Subscripts $i^+, i^-, i^{--}$ mean $\tau i,\tau^{-1}i,\tau^{-2}i$. Define
$$
 U=\prod_i(A_i\,B_i\,a_{i^-}\,b_{i^-}),\qquad
 W=\prod_i(A_i\,b_i\,a_{i^-}\,B_{i^-}).
$$
Let $\nu$ advance the index by $\tau$ on $A,a$ and by $\tau^{-1}$ on $B,b$.

Require $(V,U)$ and $(V,W)$ to be transitive at the permutation Euler equality $c(X)+c(Y)+c(XY)=4n+2$. The two remaining tests are as follows.

1. Require $c(V\nu)=c(V)$, counting all cycles.
2. Place a group letter on each cycle of $V\nu$, normalized to one on any single cycle. Use the name of a mark for its cycle letter. Read the following labels in **reverse** order along each $V$-cycle. Require the resulting words to present the trivial group.
$$
\begin{array}{c|l}
 \text{mark}&\text{label}\\\hline
 A_i & a_{i^{--}}^{-1}b_i a_{i^-}^{-1}A_i\\
 B_i & A_i^{-1}B_i\\
 a_i & B_{i^+}^{-1}a_i\\
 b_i & b_{i^+}^{-1}a_{i^-}
\end{array}                                                     \tag{1}
$$

If $M_n$ counts passing data $(\tau,V)$ up to common permutation of the indices, then
$$
                     S_{18(13n+1)}\ge M_n\exp(-O(n)).
$$
In particular there is no further factorial for registering the four copies of the indices.

## The simultaneous table

Apply the [two matching construction](aligning-the-two-completed-returns-in-the-cubic-mother.md) directly. Insert four sites after each $A_i$, one after $B_i$ and two each after $a_i,b_i$ in the rotation $V$. Call the result $F'$ on $13n$ sites, denoting extra sites by a slash and the number in their interval. Leave all marks fixed in the following two involutions. List their three pairs at each $i$, with all remaining sites fixed.
$$
\begin{array}{c|ccc}
 C &(A_i/1,B_i/1)&(A_i/2,a_{i^-}/1)&(A_i/3,b_{i^-}/2)\\
 D &(A_i/2,b_i/1)&(A_i/3,a_{i^-}/2)&(A_i/4,B_{i^-}/1)
\end{array}
$$
For each $C$ edge and each $D$ edge there is precisely one shared endpoint with the other colour. Thus every alternating path outside the marks has three sites. The original involutions and rotation are
$$
                 P=C,\quad L=CDC,\quad F=F'DC.
$$
The first returns of $F'C,F'D$ on the marks are $VU,VW$ respectively. For example $F'C$ from $A_i$ first takes the step to $A_i/1$, then continues after $B_i/1$ at $V B_i$. The other three starting marks of that $U$ cycle run through the other three intervals in the displayed order. Every product cycle meets the marks, since on the cut intervals each set of three pairs joins four separate cycles in a tree. Transitivity is also equivalent to that of the marked pairs, because every site is in an $F'$ interval and the pairs connect exactly the sites of each corresponding four-cycle at the interval level. With $c(C)=c(D)=10n$ the full two Euler sums are exactly the stated marked tests.

For $F$ the paths between successive marks have the following extra sites, in order.
$$
\begin{array}{c|l|l}
 \text{start}&\text{intermediate sites}&\text{arrival}\\\hline
 A_i&A_i/1&V A_{i^+}\\
 B_i&B_i/1,\ A_i/2,\ a_{i^-}/2,\ A_i/4&V B_{i^-}\\
 a_i&a_i/1,\ b_{i^+}/2&V a_{i^+}\\
 b_i&b_i/1,\ A_i/3&V b_{i^-}
\end{array}
$$
These account for all sites, proving the cycle test. Label each site by the $V\nu$ letter at the start of its path. The increments at $C$ ends are $u_{Ci}^{-1}u_i$ by the three-site calculation. Multiplying them in reverse within each $F'$ interval gives (1). For instance the last three nontrivial factors for $A_i$, written in product order, are $a_{i^{--}}^{-1}b_i$, $a_{i^-}^{-1}B_i$ and $B_i^{-1}A_i$.

To recover the input, mark the four site types and their interval positions at exponential cost. The return of $F'$ gives $V$, and its comparison with the $F$ return gives $\nu$, hence the permutation $\tau$ on the $A$ names. From $A_i$ its first extra site is paired by $C$ to $B_i/1$, its second by $D$ to $b_i/1$, and the second at $A_{i^+}$ by $C$ to $a_i/1$. This identifies the four copies. The [three-bank inverse](dihedral-packets-with-one-open-return-in-the-cubic-mother.md#closing-the-three-bank-square) proves the claimed transfer.

## Where the orbit count matters

Put $l=c(\tau)$ and $b=\#\operatorname{Orb}(V,\nu)$. Once condition 1 holds, the summed Euler deficit for $(V,\nu)$ is
$$
                d=4n+2b-4l-2c(V)\ \ge0 .
$$
The number of data for fixed parameters is at most
$$
                     C^n d!\,(l!)^3 .                             \tag{2}
$$
Indeed the [ordered graph estimate](six-occurrences-in-the-index-six-cubic-subgroup.md#using-the-cyclic-orders-at-the-joint-vertices) applied on the individual orbits bounds the abstract pair by $C_0^n d!$ choices. One may take ordered lists of rooted descriptions, since the sizes and deficits cost only exponentially many compositions. Mark the four roles in the recovered pair. For each of the other three roles, assign its $\nu$ cycles to the $A$ cycles with matching lengths, costing at most $l!$ choices. On each such cycle one distinguished image determines all images by the required direction of $\tau$, and the product of lengths is at most exponential. This proves (2).

As $b\le4l$, there is an exponential bound whenever
$$
         l+\max(0,2n-c(V))=O(n/\log(2n)).
$$
Thus in the range $c(V)\ge 2n$ a lower construction in this table must use many cycles of the index permutation.

There is a second count $C^n(n-l)!$. Use the connected plane pair $(V,U)$ and label the four roles in each $U$ cycle. After choosing $\tau$ on the $A$ names all other identifications follow from $U$. The number of permutations on $n$ letters with $l$ cycles is at most $\binom{n}{l}n^{n-l}\le C_1^n(n-l)!$, by inserting letters in numerical order, either as singleton cycles or at one of the existing positions. This includes the opposite extreme $\tau=1$.

## One matching in a full cyclic order

Take the first, one-layer case of the [auxiliary matching construction](auxiliary-matchings-in-a-split-return-cycle.md). Thus $\tau$ is a full cycle on odd $n$, $\pi$ has one fixed point $f$, and $\pi,\tau^{-1}\pi\tau$ form an alternating path. Take $V=Sr$ from that construction. Before joining the two lists the four restrictions of $V$ are
$$
   \tau\pi\tau^{-1},\qquad\pi,\qquad \tau^{-1}\pi\tau,\qquad\pi
$$
in order $A,B,a,b$. The join interchanges the two images $A_{f^+}$ and $a_f$, joining distinct cycles in both $V$ and $V\nu$. Hence
$$
            c(V)=2n+1,\qquad c(V\nu)=4c(\pi\tau)-1 .
$$
Indeed each of the four products before the join is conjugate to $\pi\tau$ or its inverse. The cycle equality is exactly $c(\pi\tau)=(n+1)/2$, the noncrossing condition for $\pi$ in the $\tau$ order. This is where this alignment loses the factorial family, before testing any of the words in (1).

[Checks against the original three-bank words](verify_four_cycle_rotations.py)
