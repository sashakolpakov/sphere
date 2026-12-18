# Signed intersections of alternating coset cycles

Use the [two-forest elimination](eliminating-both-fibre-permutations-by-two-schreier-forests.md) in the three-block action of the flag mother $\Gamma=A_4*_{C_3}S_3$. On $m=2s+1$ numerical cosets take $A(i)=-i$, $B(i)=1-i$ and arbitrary involutions $X,Y$ each with one fixed point. Put
$$
               R=BYXA,\qquad 2g=m-c(R)
$$
in rightmost-first notation. The second number is even by sign. Let $\mathcal C$ be the alternating circuits of $B,X$, and $\mathcal D$ those of $A,Y$, retaining circuits on two parallel edges. Omit the single path from each bank.

On each circuit $C$ alternate the signs $+1,-1$ around its sites, and extend by zero off it to obtain a row $z_C$ of length $m$. Do likewise for $D$. Form the ordinary integer matrix
$$
               H_{CD}=z_C z_D^{\mathsf t}
                    =\sum_{i\in C\cap D}z_C(i)z_D(i).
$$
The initial sign choices do not matter. In particular modulo two only the two subsets of sites matter.

**Theorem.** Over every field $\operatorname{rank} H\le g$, with equality exactly when the abelianized Schreier presentation $G(X,Y)$ vanishes over that field. If the rational rank is $g$, then
$$
             |G(X,Y)_{\rm ab}|=\gcd_{|I|=|J|=g}|\det H[I,J]|.     \tag{1}
$$
Use the empty determinant 1 for $g=0$. In particular a passing pair needs $g$ circuits on each side and relatively prime maximal minors. This is an abelian test. The full group still has to vanish.

## The integer return matrix

On a circle list $X_i,Y_i$ in that order at each site $i$ in successive $AB$ order. It is a full cycle with step $-1$. Omit a slot fixed by its involution. For each transposition draw the chord in its own slots and orient it arbitrarily, putting $+1$ at its tail and $-1$ at its head. There are $n=m-1$ chords. Define the integral skew matrix $K$ by summing the signs of chord $f$ in the open forward interval from tail to head of chord $e$, for entry $K_{ef}$. Diagonal entries are zero.

Switching the continuation at every chord reads exactly the $R$ rows. Indeed a lap starting just before an $X$ step at $i$ takes $X$, then $Y$, then advances by $AB$ to the next $X$ step. The resulting permutation $ABYX$ is conjugate to $R$. No entire orbit misses the slots, since at a common fixed site the next lap advances to a different site.

Let $J$ be the matrix of signed $R$ rows on the $n$ chords. Then over the integers and over each field,
$$
             \ker K=\operatorname{im}J^{\mathsf t},
               \qquad \operatorname{rank}K=2g.                 \tag{2}
$$
To see this assign values to the circle gaps constant along each switched circuit. At the two ends of each chord, the incoming values are the outgoing values in the opposite order. The incoming minus outgoing jumps are therefore opposite. Calling the tail jump $v_e$, the signed row sum weighted by the circuit values gives exactly $v$.

Conversely integrate jumps $v_e,-v_e$ around the circle from any initial value. This closes, and the value just after one end equals that just before the opposite end precisely when the intervening jumps sum to zero. These are the equations $Kv=0$. Only constant assignments have all jumps zero, giving $\operatorname{rank}J=c(R)-1$ and (2). In particular the integer quotient of $\mathbb Z^n$ by the $R$ rows is free and $K$ induces a unimodular alternating form on it. Indeed complete a basis of the primitive kernel to an integral basis. The complementary block has rank $2g$ over every prime field by (2), hence determinant a unit.

## The remaining rows

Let $E$ be the signed exponent matrix of the alternating circuit words, with the first bank before the second. Choose $z_C$ positive at sites where the circuit leaves along its $X$ chord, and use $Y$ likewise. Then
$$
               E K E^{\mathsf t}
           =\begin{pmatrix}0&H\\-H^{\mathsf t}&0\end{pmatrix}.       \tag{3}
$$
Indeed, between any two rows the sets of occupied slots are disjoint. Total signed interlacement depends only on the signs placed on these slots. For each positive and negative end of the first row, subtract the respective prefix sums of the other row in the order negative minus positive. The prefix convention is immaterial as the other signed total is zero. So the same sum results upon re-pairing their ends by the corresponding $B$ and $A$ chords, orienting each from positive to negative. Each bank separately has no alternating pairs, since its involution is a reflection.

A $B$ chord and an $A$ chord interlace exactly when they share a numerical site. For a $B$ pair with ends $i,j$, the $Y$ slots strictly between its two $X$ slots have indices $i,i-1,\ldots,j+1$ modulo $m$. The reflection $A$ takes this list to the one with indices $i-2,\ldots,j-1$ in reverse, since $i+j=1$. The symmetric difference is the parity sum of $i,i-1,j,j-1$, namely $i,A j,j,A i$. This remains true for one-term or all-but-one lists by cancellation. Thus the separated $A$ pairs are precisely the nontrivial ones incident to $i,j$. At a shared site $i$ the order is $X_i,Y_i,X_{B i},Y_{A i}$ on the circle, so when both signs there are positive the contribution is $+1$. Reversing either orientation changes the sign. This proves (3), including fixed-site omissions since they never supply an end of a transposition.

Now in the free quotient in (2) let the rows of $E$ be represented by an integer matrix $F$ of width $2g$. The matrix in (3) equals $F K_0 F^{\mathsf t}$ for the unimodular complementary block $K_0$. Over any field this product has rank $2g$ precisely when $F$ has full column rank. Combining with (3) proves the rank assertion. In the full-rank case the gcd of absolute order-$2g$ minors of the product is the square of the gcd of maximal minors of $F$, since each is up to sign a product of two such minors. By the block form (3) it is also the square of the gcd on the right of (1). Taking square roots and using the index formula for a full-rank integer row lattice gives (1).

## No loss of logarithmic rate from requiring involutions

The same reduced groups occur if both original fibre permutations $P,Q$ are required to be involutions on the **same** $m$ sites. In the tree decoder of the two-forest elimination, each vertex must now have degree at most two counting the marked half-edge. A component with that mark has just one rooted tree, the path from the mark. For an alternating circuit with $2d$ sites, take a path of $d$ edges and choose the distinguished incidence up to reversal of the path. There are precisely $d$ choices, since reversal fixes no incidence. Thus replace the Catalan weight in each bank by the product of the $d$ over its circuits. This is at least 1 for every reduced input. The unrestricted count at each fixed $m$ lies between the involution count and $4^{m-1}$ times that count.

[Signed matrices and integer-index checks](verify_signed_coset_intersections.py)
