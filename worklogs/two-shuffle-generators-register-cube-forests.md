# Two fixed permutations recover binary cube coordinates

Let $n=2^h$, with $h\ge2$. On the integers $0,\ldots,n-1$ use the two named permutations
$$
 R(2u+\epsilon)=u+\epsilon n/2,\qquad T(x)=x\mathbin{\mathrm{xor}}1.
$$
The first rotates the $h$ bits and the second flips the least significant bit. At most two possible binary labellings of any additional named forest or matching survive simultaneous conjugacy. A third fixed permutation gives unique labelling and full symmetric image.

## The group inverse

The conjugates $R^{-j}TR^j$ flip the individual bits and generate the regular translation action of $(\mathbb Z/2)^h$. A permutation commuting with every translation is itself the translation by its value at zero. It also commutes with $R$ exactly when its translation vector is fixed by the bit rotation. The two fixed vectors give
$$
 C_{S_n}(R,T)=\{1,J\},\qquad J(x)=n-1-x.
$$
Adding $K=(0\;1)$ breaks this last symmetry. Its support has exactly one $R$-fixed endpoint, zero. Translations and rotations conjugate $K$ to the transposition of every cube edge. Those transpositions generate $S_n$ by connectedness.

## Tetrahedron counts for the fixed permutations

In numerical order $T$ is a list of disjoint adjacent swaps, $K$ is one such swap, and $R$ transposes the address order of an $(n/2)$-by-$2$ rectangle. Each has a two-bank permutation ball of $O(n)$ tetrahedra, including its boundary chart. Install the fixed balls on consecutive intervals of one rim. In the complementary ball a constant-width rectangular transpose groups the endpoints at each site. Join each group in its own bounded vertex ball. This gives a triangulated sphere containing a subdivision of the named directed graph. The same construction accepts a supplied $n$-strand permutation ball of cost $t$ in these coordinates for a combined cost $O(n+t)$. [Relative transposes](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order) · [Joining named permutations in a sphere](three-hamilton-returns-and-a-common-monodromy.md)

## Counting the additional matching

Let $M$ range over perfect matchings of the binary cube, viewed as involutions. Every simultaneous conjugacy class of $(R,T,M)$ has at most two such inputs. Transitivity identifies these classes with conjugacy classes of index-$n$ subgroups of $\mathbb Z*C_2*C_2$. With $K$ as another generator the group becomes $\mathbb Z*C_2*C_2*C_2$, the inverse is unique, and the image is $S_n$.

The cube is an $h$-regular bipartite graph with $a=n/2$ sites on each side. The permanent bound gives at least $h^a a!/a^a\ge(h/e)^a$ perfect matchings. The two fixed generators therefore retain at least $(h/e)^{n/2}/2$ unbased actions, with logarithmic count $\tfrac12 n\log h-O(n)$. [Permanent bound, Theorem 5](https://webspace.maths.qmul.ac.uk/l.h.soicher/designtheory.org/library/encyc/topics/sdr.html)

An edge in direction $j$ can be read by rotating to the least significant bit, crossing a $T$ edge and rotating back. Each rotation orbit has length at most $h$. Routing the matching through these orbits still requires disjoint connections between the chosen departure positions and their source sites. Several departures can coincide. The needed geometric estimate is a joint host of $o(n\log h)$ tetrahedra for sufficiently many matchings. The fixed ports account for $O(n)$ of that budget. [Binary-address matching construction](binary-address-matching-shortcuts.md)

For one-bit matchings, rotation alone suffices to fix all the exterior connections at linear cost, leaving one local cyclic order per long orbit. [Fixed necklace exterior](necklace-clocks-with-one-fixed-cabled-exterior.md)
