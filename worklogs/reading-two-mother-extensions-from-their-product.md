# Reading two mother extensions from their product

Fix $Y,Z$ in the [cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md).
Products act rightmost first. At degree $n$ in the fibre the
unknown matching $B$ and the extension $K=BZ$ satisfy
$$
       B^2=1,\qquad ZBZ^{-1}=BYB,\qquad K^2=YKZ.                  \tag{1}
$$
Here $Y^2=1$. A pass requires the stabilizer quotient
$\langle x_i\mid x_i x_{Ki}=x_{Zi}\rangle$ to be trivial.
The following comparison applies to arbitrary numerical solutions.
In particular it applies to [the same fixed image on nine
blocks](one-fixed-commutator-image-on-nine-blocks.md) in
$C_6*C_6$ after reversing the product convention.

## The two unknown involutions

Let $h$ be prescribed. We seek **both** $B,C$ in (1) with $BC=h$.
Define
$$
        A=YhY,\qquad D=ZhZ^{-1}h^{-1},
        \qquad H=\langle h,A,D\rangle .
$$
Form the Schreier graph with these three ordered generators.
On this graph we have to find an involution which reverses the
first generator and interchanges the other two.

Precisely, take any involution $B$ satisfying
$$
       BhB=h^{-1},\qquad BAB=D,\qquad BDB=A.                    \tag{2}
$$
Test (1) just for $B$. This gives the full answer with $C=Bh$.
Indeed $C^2=1$ is exactly the first identity in (2). Given (1)
for $B$, the equation for $C$ is equivalent to
$$
           ZhZ^{-1}= (BYB)(CYC)=B(YhY)B h .
$$
The last relation of (2) follows from the middle one. The group
tests on $B,C$ remain separate. For an ordered tuple of any size
with ratios $h_j=B C_j$, simply put all the corresponding triples
of generators in the same graph. The proof applies simultaneously.

This is an extension problem for the free group on three letters
per ratio by an automorphism of order two. The map on words
$\tau$ inverts each first letter and exchanges each second and
third letter. A choice of image $j$ for a point $i$ in (2)
is possible on its orbit exactly when their free-group point
stabilizers satisfy
$$
                   \tau(\operatorname{Stab}(i))=
                                  \operatorname{Stab}(j).
$$
Indeed $w i\mapsto \tau(w)j$ is then a well-defined bijection
of the two orbits, forced by that one choice. For a self-map
require also that $j$ map back to $i$, which forces its square
to be the identity throughout. On two different orbits take the
inverse as the return map.

For a transitive graph there are at most $n$ ordered pairs at the
given $h$. Prescribing one image of $B$ gives at most one pair.
In particular one common fixed sheet suffices. Such a sheet can
be required in the universal reduction by the inserted fixed names.
The transitivity here is of $H$, which can split even for symmetric
coefficient image.

## Removing orbits and counting the rest

Start with any known arrows of $B$, for instance a prescribed
fixed set. Close under reversal, (2) and the following deductions.
Writing $Bi=j$, use
$$
     B(Zi)=k\ \Longrightarrow\ B(Zj)=Yk,\qquad
     B(Yj)=l\ \Longrightarrow\ B(Z^{-1}i)=Z^{-1}l.              \tag{3}
$$
These follow from $ZBZ^{-1}=BYB$ evaluated at $Zi$ and $i$.
Stop on a conflict. Each remaining component is a whole $H$-orbit.

Classify remaining transitive free-group actions by isomorphism
type $T$, preserving the generator names. Let $\bar T$ be the
type with names changed by $\tau$. Let $m_T$ count the components
of type $T$, $s_T$ their size, $a_T$ the order of their automorphism
group, and $b_T$ the number of self-maps satisfying (2) and squaring
to one on a single such component. Both $a_T,b_T$ are at most
$s_T$ by propagation.

The exact number $J$ of completions of (2) with the arrows
already installed is a product of the following factors. Further
checks of (1), fixed sets and the group may reduce it.

* For each unordered pair $T\ne\bar T$ the multiplicities must
  coincide, or the answer is zero. The factor is $m_T!a_T^{m_T}$.
* For $T=\bar T$, writing $m=m_T$, the factor is
$$
      \sum_{j=0}^{\lfloor m/2\rfloor}
         \frac{m!}{(m-2j)!\,2^j j!}a_T^j b_T^{m-2j}.
$$

In fact the component permutation is involutive. On a transposed
pair of components every compatible map is one chosen map
composed with an ordinary automorphism. Fixed components give
$b_T$ choices. This proves the product. If the entire fixed set
was prescribed at the start, use only fixed-point-free self-maps
in $b_T$ on the remainder to include that restriction exactly.

For $r$ remaining components we have
$$
        J \le 2^n 4^r \lfloor r/2\rfloor! .                      \tag{4}
$$
Indeed the product of component sizes is at most $2^n$. Choose
two disjoint shores of the same size and a bijection between
them to specify an involution. The type formula is exponential
already if $\sum_T m_T\log(1+m_T)=O(n)$, even with linearly many
different components. Orbits of size at least $\log(2n)$ cost
only exponentially since there are at most $n/\log(2n)$ of them.

For a stock of $u$ passing extensions with one fixed set, take
$r(h)$ after (3) and the corresponding product $J(h)$. For any
collection $\mathcal D$ of relative products we therefore have
$$
   \#\{(B,C)\text{ in the stock}:BC\in\mathcal D\}
             \le\sum_{h\in\mathcal D}\min(u,J(h)).               \tag{5}
$$
This is a second moment bound. If a fraction at least
$\exp(-O(n))$ of pairs falls in a class where $J(h)\le\exp(O(n))$,
that class contains at least $u^2\exp(-O(n))$ different products.
Conversely $R$ distinct realized products at one coefficient
pair give at least $\sqrt R$ extensions. The identity product
itself can have multiplicity $u$, so one cannot assume a uniform
small multiplicity in using (5).

## A factorial ambiguity removed by one deduction per copy

Use the [fifteen-sheet pair](three-moved-letters-in-the-cubic-matching-comparison.md#linear-defect-can-occur-on-the-same-symmetric-image)
on $r$ copies. In local coordinates it is
$$
\begin{aligned}
 Y&=(0\,7)(1\,8)(2\,14)(3\,10)(4\,11)(5\,12)(6\,13),\\
 Z&=(0\,1\,14)(2\,3)(7\,9\,8\,11\,12)(10\,13),\\
 B&=(0\,9)(1\,11)(2\,12)(3\,13)(4\,8)(5\,10)(6\,7),\\
 C&=(0\,9)(1\,10)(2\,13)(3\,8)(4\,12)(5\,7)(6\,11).
\end{aligned}
$$
As in the linked construction send $14$ to $0$ of the next
copy cyclically in $Z$, inserting two new names along one of
these steps and fixing both under $Y,B,C$. Both extensions pass,
the coefficients are transitive with cycle sum $15r+4$, and
for $r\equiv3\bmod10$ the coefficient image is symmetric.

Take the ordered product with $B$ first in every copy. The new
wiring does not change $h,A,D$ on the old names, since it permutes
the tails of $Z$ only among fixed points of $h$. On each copy
the three orbits are
$$
       L=\{0,2,3,4\},\qquad
       M=\{1,5,6,7,10,11,14\},\qquad
       R=\{8,9,12,13\}.
$$
For example on $L$ the three permutations are $(2\,3\,4)$,
$(0\,3\,4)$, $(2\,3\,4)$, whereas on $R$ they are $(8\,13\,12)$,
$(8\,12\,13)$, $(8\,9\,13)$. Thus $L,R$ have different types
exchanged by $\tau$, each with trivial automorphism group
(the fixed point of $h$ is unique there). Fixing $14$ installs
the entire map on $M$ by (2), and the two new names are fixed.

There are consequently **exactly $r!$** possibilities under (2)
with that fixed set. Yet in each copy $B6=7$, $Z6=6$, $Z7=9$
are already known. Equation (3) gives $B9=Y7=0$ on that same copy.
This forces the entire map on $R$ and $L$. Just one ordered pair
remains for this $h$, for every $r$.

One may independently reverse the ordered pair on selected copies.
The new $h$ is the old inverse there,
$A$ becomes $A^{-1}$ and $D$ becomes $h^{-1}D^{-1}h$.
These generate the same orbit partition. The orbit $M$ is still
installed from $14$. With $C$ first, use $C1=10$, $Z1=14$ to
get $C13=Y14=2$. Thus all $2^r$ products with a change on every
copy have unique ordered readings at the prescribed fixed set.
Allowing unchanged copies gives $3^r$ distinct products within
the binary family, with $2^{r-j}$ ordered readings **within this
family** for each product changing $j$ copies.

[Checks of propagation and both multiplicities](verify_mother_extension_products.py)
