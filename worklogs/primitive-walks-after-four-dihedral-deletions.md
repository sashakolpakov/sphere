# Primitive walks after four dihedral deletions

The [odd-layer quotient](the-odd-layer-quotient-of-the-dihedral-table.md)
survives all additions preserving the old rotations. Here four
deletions allow a primitive integral choice of a replacement walk.
On the table of order three one such choice kills the full group.

## Opening the two layers

Use the [dihedral system](dihedral-tables-with-six-hamilton-families.md)
and the coordinates $u=x,v=-y,w=z$. Write $A_a(u),B_b(v),C_c(w)$
for the vertices, with $B$ indexed here by $v$. Fix $d\ne0$ and put
$$
 A=A_0(d),\quad A'=A_0(-d),\quad B=B_0(0),\quad B'=B_1(0),
 \quad C=C_1(d).
$$
In layers $001,010$ use the
[three reflected turns](three-reflected-turns-in-a-dihedral-face.md)
on $AB$. Require the $K$-side reflection at $A,A'$ to fix the slot
$v=0$ and at $B,B'$ to exchange $d,-d$. These are the centred choices
when the coordinate negations reverse the line cycles. Use the
path deletion rule. In particular the supplementary turn between
$d,-d$ at each of $B,B'$ belonged to a path and is absent. The
other two layers can use any compatible turns in their long faces.

Delete the $K$ triangles of the two specified layers at each of
$(d,0),(-d,0)$. Use three paths from $A$ to $B$,
$$
             e=AB,\qquad p=ACB,\qquad q=AB'A'B.
$$
Each of their edges has a slot at a deleted occurrence. Write
$\mu=ep^{-1},\ \lambda=eq^{-1}$.

For any relatively prime integers $a,b$ one may add a single walk
with signed path counts $(a+b,-a,-b)$ on $(e,p,q)$. It has length
$|a+b|+2|a|+3|b|$, and its abelianized row is $a\mu+b\lambda$.
Here and below a path in a row denotes the signed sum of its edges.

### Rotation check

At each of $A,A'$ the two deleted turns opened the same $L,K$
quadrangle to the two long-face regions on its sides. At each of
$B,B'$ they opened two different $L,K$ quadrangles into a common
long-face region. The region is common since the absent $K$-side
supplementary chord could have been inserted there by the reflection
rule. At the $C$ vertices each deletion joins a quadrangle to a
long-face region. These deletions always merge distinct faces, so
the local graphs stay connected and plane.

The three slots at $A$ and at $B$ occur in the **same** cyclic
order $e,p,q$. To check the sign, take the order $L,K,M$ on an
edge end pointing to the next class in $A,B,C,A$, with the additions
in the $K,M$ interval. Starting from the deleted $e$ slot at $A$
one follows the $001$ region to $p$ and then the $L$ edge to $q$.
At $B$ the order on the $AB$ end is reversed. One follows the first
opened quadrangle to $p$ and then the $001$ region to $q$. At $C$
the path $p$ uses the old turn, and $q$ uses the opened quadrangle
at $A'$ and the available supplementary chord at $B'$.

Use the absolute path counts as numbers of parallel copies. At
internal vertices pair copies in reverse interval order. This gives
opposite orders at the two ends of each path since an edge reverses
order and an internal turn reverses it again. The largest bundle has
size $L$ equal to the sum of the two smaller sizes. At both ends
pair it in reverse order against the consecutive smaller bundles.
All these turns are noncrossing. If the smaller sizes are $j,L-j$,
the return on the large bundle is a cyclic shift by $j$ or $-j$.
Indeed the two interval orders of the smaller bundles are each
reversed in transit while their cyclic order relative to the large
bundle is unchanged. Relative to a full reversal this interchanges
the two consecutive blocks. Since $\gcd(j,L)=1$, there is one walk,
also when a size vanishes and $L=1$. Orient the walk for the stated
signs.

In particular, if the pinned abelianization after deletion is infinite
cyclic, and $\mu,\lambda$ have relatively prime images in it, a
Bézout choice gives trivial abelianization. This criterion by itself
does not control the length or the nonabelian quotient.

## A full group check

Use $H=\mathbb Z/3$, $h=1$ and $d=1$. The following parameters specify
the turns. In each odd layer of bits $(\alpha,\beta,\gamma)$ put
$k=(1,2\gamma-1,-1)$, with indices $0,1,2$ for classes $A,B,C$.
Rotate the classes cyclically by $r$ places to order $X,Y,Z$.
Rescale the first two coordinates to
$U=-k_X k_Z x_X, V=-k_Y k_Z x_Y$, where $(x_A,x_B,x_C)=(u,v,w)$.
The $Z$ coordinate is $U+V$ for $K$ and $U+V+\delta$ for $M$, where
$\delta=-(1-2\alpha)k_Z$.

| Layer | $r$ | $s$ | $t$ | New $U$ at $Z$ |
|---|---:|---:|---:|---|
| 001 | 0 | 0 | 0 | $s-U$ |
| 010 | 0 | 0 | 0 | $V$ |
| 100 | 2 | 2 | 0 | $U+2V-t$ |
| 111 | 1 | 1 | $-2$ | $V$ |

Use $V\mapsto t-V$ at $X$ and $U\mapsto s-U$ at $Y$. At $Z$ keep
$U+V$ fixed. These are all reflections. Use the two supplementary
families on $XY$, reflecting $U,V$ about sums $s,t$ on the $K$ side
and $s-\delta,t-\delta$ on the $M$ side. Apply the four deletions
and add
$$
                         q^{-1}p e^{-1}p .
$$
This has $(a,b)=(-2,1)$. At the two repeated edges of $p$, read
their occurrences in displayed walk order at the end pointing to
the next class and in reverse at the other end.

The [checker](verify_primitive_dihedral_walk.py) builds all rotations,
checks each local graph for connectivity and the plane equality, pins
a tree, and eliminates generators occurring once in a relation until
none remain. The same check with $\mu$ or $\lambda$ alone gives
cyclic groups of orders $9$ and $19$ respectively. The primitive walk
gives the trivial group. This is a single small case and supplies no
asymptotic count.
