# Two coefficient forests for an odd cycle in the twisted cube

In the [two-tree bound](two-trees-on-alternating-coefficient-cycles-in-the-twisted-cube.md)
keep $c(y^{-1}z)=1$ and remove the fixed-site hypothesis.
The block action $t$ has exactly one odd cycle by the same orbit
inequality. Let its support be $\Omega$, of size $r$. Neither
$r$ nor the other cycle lengths need be bounded.

For either alternating class $\mathcal C$, put $s=|\mathcal C|-(b-r)/2$.
Then $1\le s\le r$. With the notation of the two-tree bound,
the number of solutions for fixed system and $t$ is at most
$$
                f\,(f!)^{r-s}
                  \prod_{i\in\mathcal C}\binom f{k_i} f^{k_i}.
                                                                    \tag{1}
$$
Take the better of the two bounds. The two values of $s$ sum to
$r+1$. Thus one can use at most $(r-1)/2$ full permutations in
addition to the first-return conjugates. The bound is exponential
when $(r-s)\log(2f)=O(b)$ and
$(\sum_{\mathcal C} k_i)\log(2f)=O(bf)$ for some choice of class.
In particular no extra permutation is needed if $s=r$.
The [one-return orbit count](two-orbit-counts-for-the-unrestricted-twisted-cube.md#first-count)
on the blocks covers the choice of $t$ in exponential cost.
The [same count upstairs](two-orbit-counts-for-the-unrestricted-twisted-cube.md)
already gives $C^m c(Y^{-1}Z)!$ without the extra assumptions.
The aim of (1) is to show precisely how much can be determined
by one alternating class and the products on the odd cycle.

## Both coefficient pairs are transitive

We first give a fact on the original names with no block
hypotheses. Suppose $h^3=YhZ$, $Y,Z$ are transitive together,
$m$ is odd, and $I+P_h+P_{h^2}+P_Z$ has binary nullity one.
Then the pair
$$
                  Z,\qquad Y'=h^{-4}Yh^4=h^{-1}Z^{-1}h^3        \tag{2}
$$
is transitive and $c((Y')^{-1}Z)=c(Y^{-1}Z)$. In particular
it has the same cycle sum as $Z,Y$. This is the inverse
coefficient pair for $h^{-1},Z^{-1}$, whose relation matrix
is the transpose.

For a binary function $p$ invariant under (2) we have
$p(h^{-1}Z^{-1}i)=p(h^{-3}i)$. Put $g_i=p(i)+p(h^{-1}i)$.
Then
$$
                g_i+g_{h^{-1}i}+g_{h^{-2}i}+g_{Z^{-1}i}=0 .
$$
Thus $g$ is constant by left nullity. Its sum vanishes, so
odd $m$ forces $g=0$. The function $p$ is invariant under $h,Z$
and hence constant. For the cycle count, $(Y')^{-1}Z=h^{-3}ZhZ$
is a cyclic rearrangement of $Y^{-1}Z=hZh^{-3}Z$.

## Deleting the odd slots

This argument applies on blocks by the determinant restriction.
Each of the incidence graphs for $z,y$ and $z,t^{-4}y t^4$
is a tree. Its vertices are the cycles of its two permutations,
and each site joins its containing cycles. Indeed both graphs
are connected and have $cy+cz=b+1$ vertices and $b$ edges.

Use the same alternating colours $\mathsf L,\mathsf R$ as in
the [two-tree argument](two-trees-on-alternating-coefficient-cycles-in-the-twisted-cube.md#alternation-on-the-block-action).
All sites of $\Omega$ have one colour since $t^2$ is transitive
there. Away from $\Omega$, $t$ reverses colour. Put $u=z$
on the left and $u=zt^{-2}$ on the right.
A class $\mathcal C$ consists of the left $u$ cycles and the
images by $t$ of the right $u$ cycles. They are cycles of $z$
and $y$ respectively, with order reversed for $y$.
The opposite colouring gives the complementary class.

Delete the $r$ edges indexed by $\Omega$ from either incidence
tree. Each forest splits into two parts on the two classes,
identifying a $t^{-4}yt^4$ cycle with its image by $t^4$.
Specifically, a remaining edge indexed by a left site $i$
joins the left $u$ cycle at $i$ to the right $u$ cycle at

* $t^{-1}i$ in the original incidence graph, since this slot
  represents the $y$ cycle of $i$,
* $t^3 i$ in the second graph, since it represents the $y$
  cycle of $t^4 i$.

These are exactly the reverse and forward matchings of the
two-tree proof away from $\Omega$. The part on the chosen
class has $(b-r)/2$ edges and hence $s$ components in either
forest. Every component contains an odd slot, since it must
have met a deleted edge and the slots of its endpoints are in
$\Omega$. This proves $1\le s\le r$. Both forests have $r+1$
components overall.

## The forward calculation

Root each component of the forward forest at a chosen odd slot.
Use that slot at its root cycle and the parent-edge slot in every
other cycle as the distinguished slot. Normalize the coefficient
coordinates by omitting one arrow per coefficient cycle exactly as in
[the two-tree calculation](two-trees-on-alternating-coefficient-cycles-in-the-twisted-cube.md#coefficient-coordinates).
In traversal order for fibre permutations the equations are
$$
 \begin{array}{lll}
    S_i=X_{ti}X_{t^2i},&
    X_i S_i=L_i X_{ui}R_i & (i\in\mathsf L),\\
    P_j=X_j X_{tj},&
    P_j X_k=L_j X_{uk}R_j & (k\in\mathsf R,\ j=t^{-2}k).
 \end{array}                                                     \tag{3}
$$
The symbols $L_i,R_i$ denote the known transports of $Z,Y$
at $i,tzi$ respectively.

Give the product at each of the $r-s$ odd slots other than the
chosen roots. On every forward edge one product is shared,
$S_i=P_{ti}$. Processing each tree from its leaves now gives all
products from the same charged conjugates as before. Indeed
the nondistinguished left rows in a cycle give
$X_\ell=X_{u\ell}R_\ell S_\ell^{-1}$, and the nondistinguished
right rows give $X_\ell=P_j^{-1}L_j X_{u\ell}$ for $j=t^{-2}\ell$.
At a distinguished slot specify $X_i^{-1} L_i X_i$ on the left,
or $X_k R_j X_k^{-1}$ on the right, and (3) yields the remaining
product. Each specified conjugate contributes its factor in (1).


## Odd closure and reverse propagation

For every $i\in\Omega$ we now know $D_i=X_i X_{ti}$.
These products are the $S_{t^{-1}i}$ or the $P_i$ according
to the colour. Start at a chosen odd slot $a$ with $T=X_a$.
The recursion
$$
                          X_{ti}=X_i^{-1}D_i                     \tag{4}
$$
expresses all odd transports as $F T^{\pm1} G$ with known
outside factors. Since $r$ is odd the closing equation is
$T=A T^{-1} B$ for known $A,B$. With $W=T B^{-1}$ this is
equivalent to
$$
                           W^2=A B^{-1}.                         \tag{5}
$$
Using $W^{-1}=W(W^2)^{-1}$, every odd transport has the form
$F_i W G_i$ with known $F_i,G_i$.

In each reverse component start at any one odd slot and propagate
this form throughout. Within each cycle use the nondistinguished
rows, which connect it by a path. Across a reverse edge joining
$i\in\mathsf L$ to $j=t^{-1}i$ use $P_j=X_j X_i$ to solve for
either side from the other, using (5) again for inverse powers.
Each component can have other odd slots. Equate their two
expressions, from (4) and the reverse propagation. Equality
$F W G=F' W G'$ is precisely the known conjugation
$$
                     W^{-1}(F^{-1}F')W=G(G')^{-1}.
$$
The charged conjugates specified in the forward calculation
also give known conjugations by $W$. On the left,
$X_i^{-1} L_i X_i$ determines $W^{-1}(F_i^{-1}L_i F_i)W$.
On the right, if $N=X_k R_j X_k^{-1}$ then
$W^{-1}(F_k^{-1} N F_k)W=G_k R_j G_k^{-1}$.

Let $\mathcal D$ list the inputs of all these conjugations.
The group $\langle W,\mathcal D\rangle$ is transitive by
the binary kernel test. In detail, give $W$ any binary labels
invariant under $W$ and $\mathcal D$, adding labels along
successive images, and give every known factor zero labels.
Then (5) and all the conjugations still hold. Therefore (4)
closes, the odd transports agree with the reverse propagation,
and all products at the reverse edges retain zero labels.
The nondistinguished rows hold by construction. In a left
cycle the distinguished row reduces to the specified conjugate
times known factors by substituting the other rows, as in
the forward calculation. The same holds on the right. Hence
the distinguished rows also hold. Thus the labels on the $X_i$
belong to the original binary kernel. They recover those on $W$
at $T=W B$, so the latter must be constant by nullity one.

Finally $\langle W^2,\mathcal D,W^{-1}\mathcal D W\rangle$
is a known normal subgroup of index at most two in this
transitive group. It is transitive by odd $f$. The known
conjugations and (5) determine conjugation by $W$ on all its
generators. One image under $W$ suffices by Schreier propagation,
proving (1).

[Checks for odd closures and the two coefficient forests](verify_odd_cube_forests.py)
