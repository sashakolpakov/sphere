# Affine extensions of one three-colour action

There are four inequivalent nine-phase registrations on 15 sheets with the same two visible permutations and **actual** filled group \(Q_8\times C_5\). In arbitrary odd column degree \(k>1\) with every prime divisor one modulo four, one fixed visible tree admits exactly \(4^{\omega(k)}\) affine registrations, where \(\omega(k)\) counts its prime divisors. Every affine registration has a filled quotient onto \(Q_8\times C_k\).

Use the [nine-phase words](two-permutation-words-from-a-periodic-sheet-action.md) and let \(P(j,z)=(j+1,z)\) for three roles \(j\) modulo three. The action \(\sigma(j,z)=(j,S_j z)\) and \(\lambda=\sigma^{-1}P\) gives
\[
       Q(j,z)=(j,q_j z),\qquad q_j=S_j^{-1}S_{j+2}S_{j+1}^{-1}S_j^2 .
\]
Set \(q_0=1\), \(q_1(z)=-z\), \(q_2(z)=1-z\) on \(\mathbb Z/k\). The two reflections each have a single fixed site and together generate the unit translation. Their transpositions form a connected path with \(k-1\) edges, giving the required visible tree on the \(P\)-triples. These data have no nonidentity simultaneous centralizer. A commuting permutation sends the visible three-colouring to a translate by its uniqueness. Only role zero is fixed everywhere by \(Q\), so the translation is zero. On the columns it then commutes with both the unit translation and negation, forcing it to be the identity for odd \(k\).

Write \(U=q_1,V=q_2,e=VU\). Solving \(q_0=1\) gives \((S_0,S_1,S_2)=(bt,b,t^{-1})\). The two remaining equations are
\[
                U=t^2 b^2,\qquad V=t b t^{-1}b^{-1}t^{-2}.
\]
The same elimination holds for open lifted edge words. Collapse each open \(P\)-edge by changing the free basis from \((\lambda,\sigma)\) to \((P,\sigma)\). In any group label each remaining \(S_j\)-arrow, multiplying labels along paths. A row and all its labels compose and invert as a single element of the wreath product of this group by the column permutations. The word for \(q_0\) is the identity element once all its open labels are killed, so \(S_2=S_0^{-1}S_1\) in that wreath product. This eliminates precisely one role. Thus the native presentation now has one letter at each starting column of each of \(b,t\), and kills the open labels of \(U,V\) at all columns.

## Counting the affine registrations

Write \(t(z)=az+h\), \(b(z)=cz+d\) with unit slopes. The slopes of \(V,U\) first give \(a^2=-1\), then \(c^2=1\). Work modulo an odd prime power dividing \(k\). Here \(c=\pm1\), and both \(a+1\) and \(a-1\) are units. Their product is \(-2\).

* If \(c=-1\), then \(b^2=1\), so \(t^2=U\) forces \(h=0\). The equation \(e=tbt^{-1}b\) then reads \((a-1)d=1\).
* If \(c=1\), the constant terms of \(U,V\) give \((a+1)h=2d\) and \((a+1)d=1\). Equivalently \(h=-a\) and \(d=(1-a)/2\).

These substitutions also suffice. At each prime power there are the two square roots of minus one and two independent signs for \(c\). The Chinese remainder theorem gives the asserted count. In the subfamily where \(b\) is an arbitrary involution the affine calculation is exhaustive even without a hypothesis on \(t\). Indeed \(e\) is a product of \(tbt^{-1},b\), so \(b\) reverses the full cycle \(e\) and has the form \(b=e^dU\). As \(t^2=U\), the equation for \(e\) reduces to \(te^dt^{-1}=e^{d+1}\). Hence \(\gcd(d,k)=\gcd(d+1,k)=1\), and \(t\) normalizes the regular cyclic group and fixes the unique fixed site of \(U\). Thus \(t(z)=az\).

## A cyclic quotient of every affine filling

At each prime power give the \(t,b\) arrows out of \(z\) the following additive labels in its cyclic ring, respectively:

| Slope of \(b\) | \(T(z)\) | \(B(z)\) |
|---|---|---|
| \(-1\) | \(z^2+d^2/2\) | \(-az+(ad-d^2)/2\) |
| \(1\) | \(4(z-1)^2-a\) | \(4az+1\) |

The open sum along \(U\) is \(B(z)+B(bz)+T(b^2z)+T(tb^2z)\). Along \(V\), set \(x=t^{-2}z,\ y=b^{-1}x,\ w=t^{-1}y\). The open sum is \(-T(t^{-1}z)-T(x)-B(y)-T(w)+B(w)+T(bw)\). Substitution of either row and the constants above gives zero in both expressions, using \(a^2=-1\). Combine the labels across prime powers. The difference \(B(1)-B(0)\) is a unit at each factor, so their image generates \(C_k\). Independently the visible colouring gives the [quaternion quotient](finite-quotients-exclude-uniform-first-word-orders.md). The joint image is the full product by the coprime orders.

## Four finite fillings at five columns

Relabel the columns so \(U=(0\,1)(2\,3)\) and \(V=(1\,2)(3\,4)\). The four affine registrations have the following zero-based image lists. The [GAP certificate](verify_four_finite_extensions_of_a_ternary_tree.g) constructs both open word systems on the 30 original \(\lambda,\sigma\) arrows and checks that the full group in each row is isomorphic to \(Q_8\times C_5\).

| \(S_0\) | \(S_1\) | \(S_2\) |
|---|---|---|
| 3,2,0,1,4 | 4,2,3,0,1 | 4,1,0,2,3 |
| 2,1,3,4,0 | 4,3,2,1,0 | 3,2,0,1,4 |
| 4,1,0,2,3 | 1,3,0,4,2 | 1,4,2,0,3 |
| 4,1,0,2,3 | 0,2,1,4,3 | 2,3,1,0,4 |

For example the third native presentation simplifies to \(\langle a,b\mid a^{-2}b^2,\ a^3ba^5b\rangle\). Here \(a^2=b^2\) is central and \(bab^{-1}=a^{-9}\), so \(a^{20}=1\) by squaring. Every word is \(a^i b^j\) with \(0\le i<20\), \(0\le j<2\). The quaternion and order-five quotients already give 40 elements. All four cases therefore supply a finite flag-kernel lift of multiplier 40. At growing \(k\), the order lower bound \(8k\) prevents this arithmetic multiplicity from giving an unbounded rate by that transfer.
