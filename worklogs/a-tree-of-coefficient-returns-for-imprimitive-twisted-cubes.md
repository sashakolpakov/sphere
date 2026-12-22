# A tree of coefficient returns for imprimitive twisted cubes

In the [three-letter test in the flag mother](three-letter-square-root.md)
fix $Y,Z$ generating transitively on $m$ sites with
$cY+cZ+c(Y^{-1}Z)=m+2$. Count $h$ with
$$
    h^3=YhZ,\qquad
    \big|\det(I+P_h+P_h^2-P_Z)\big|=2,\qquad (P_gx)_i=x_{gi}.
$$
Suppose $Y,Z,h$ permute a common system of $b$ blocks of size $f$,
$m=bf$, and that $h^4$ preserves each block. There is **no order
restriction within the blocks**. Bars denote permutations on blocks.

Then $\bar h$ is unique, has exactly one fixed block, and all its
other cycles are edges of a tree described below. If its height from
the fixed block is at most $L$, the number of solutions, summed
over choices of such systems, is at most
$$
                  C^m f^{16(f-1)(L+1)}\lfloor f/2\rfloor! .     \tag{1}
$$
In particular this is exponential in $m$ if
$(L+1)\log(2f)=O(b)$. One can use the depths of the actual
nonidentity coefficient returns in place of the maximum depth.
The estimate leaves unrestricted the case in which most
of the coefficient changes occur at depth comparable to $b$.

## The block action

The integral exponent matrix preserves the block-constant lattice,
which is primitive by extending each indicator to a basis within
its block. The determinant on this lattice divides the determinant
upstairs. It is even by the row sums. Thus its absolute value is
two. By [fourth-power uniqueness](uniqueness-for-fourth-powers-in-the-twisted-cube.md),
$\bar D=\bar Z\bar Y^{-1}$ is a full odd cycle and
$$
                  \bar h=\bar Z^{-1}\bar D^{(b+1)/2}.
$$
In particular $b$ is odd.

We use the permutation inequality
$cA+cB+c(AB)\le n+2o(A,B)$ on $n$ sites, where $o$ counts
joint orbits. Indeed concatenate minimal transposition words
of $A,B,(AB)^{-1}$. At least $n-o(A,B)$ transpositions
merge graph components and hence permutation cycles, with the
same number of cycle splits needed to finish at the identity.
The cycle sum has the parity of $n$. Each cycle downstairs lifts
to at most $f$ cycles. Thus the cycle equality upstairs forces
the same equality downstairs, since a sum at most $b$ would
give at most $bf$ upstairs. Consequently $c\bar Y+c\bar Z=b+1$.

Put $V=h^2,\ P=h^{-1}Yh$, so $PZ=V$. Use the joint orbits of
$\bar P,\bar Z$ as vertices. Equivalently these are orbits of
$\bar V,\bar Z$. Every even $\bar h$ cycle gives two $\bar V$
cycles, and we join their vertices by one edge. With $a$ four-cycles,
$t$ transpositions and $p$ fixed blocks of $\bar h$, this graph is
connected since $\bar h,\bar Z$ generate a transitive group.
If there are $q$ vertices, the permutation inequality gives
$$
               b+1+(b-2a)\le b+2q,\qquad q\le a+t+1.
$$
Substituting $b=4a+2t+p$ forces $p\le1$, hence $p=1$ by parity.
Both inequalities are equalities. Thus the graph is a tree,
and the permutation inequality is an equality in each vertex
separately. Root the tree at the vertex containing the fixed block.

## Moving points in the fibres

For any base cycle of a permutation preserving blocks, use the
defect $f-c(\pi)$ of its first return $\pi$ on one of the fibres.
It is zero precisely for identity transport. At a vertex $v$
let $d_v$ sum the defects over the $\bar Z,\bar P$ cycles there.
These are known from the coefficients, since the cycles for
$\bar P$ are transported by $\bar h$ to those for $\bar Y$
and their returns are conjugate. We have
$$
             \sum_v d_v=f(b+1)-cY-cZ=f-2+c(D)\le2(f-1),
                     \qquad D=ZY^{-1}.
$$
For each tree edge $e$ let $a_e$ be the defect at either one
of its two $\bar V$ cycles. They agree since $h$ interchanges
them and commutes with $V$. Let $a_*$ be the defect of $V$
on the fixed block of $\bar h$.

At any vertex each individual defect for $\bar P,\bar Z,\bar V$
is at most the sum of the others **at that vertex**. To see
this, let the lifted $P,Z$ have $q_v$ joint orbits over this
vertex. Each such orbit meets every block of the vertex.
Each defect is thus at most $f-q_v$. The total of the defects
is at least $2(f-q_v)$ by subtracting the lifted permutation
inequality from $f$ times the equality downstairs.

Apply this at a nonroot vertex to its parent edge and induct
from the leaves. Then $a_e$ is at most the sum of $d_v$ in the
subtree below $e$. At the root use the same argument on $a_*$.
Hence
$$
             a_*+\sum_e a_e
                 \le R:=\sum_v (1+\operatorname{depth}(v))d_v .
$$
In particular a subtree with no coefficient changes contributes
no moving sites of $h^4$. Over the two or four blocks of an
edge, the fourth power acts in each block by a conjugate of
a power of the corresponding $V$ return. A permutation of
defect $a$ moves at most $2a$ points, as does every power of it.
The fixed block contributes at most $2a_*$. Therefore
$$
                  |\operatorname{supp}(h^4)|\le8R.              \tag{2}
$$

## Counting

For fixed coefficients the block of one specified point determines
the whole system by transitivity, at cost at most $2^m$. Once
the system is known the tree and $R$ are known. By (2) a support
bitmap and an image **inside its own block** at each moved point
specify $\alpha=h^4$ in at most $2^m f^{8R}$ ways.

The remaining unknown $s=Zh$ satisfies
$$
                          s^2=D\alpha .
$$
The right side induces a full cycle on the blocks, so has at most
$f$ cycles. Any square root permutes these cycles by an involution.
A fixed cycle admits at most one internal square root, and a pair
of equal cycles of length $l$ admits at most $l$ interlacings.
The product of the lengths costs at most $2^m$. Marking the
two sides of the paired cycles and giving a bijection costs
at most $3^f\lfloor f/2\rfloor!$. This recovers $h=Z^{-1}s$.
Substituting $R\le2(f-1)(L+1)$ gives (1).

[Checks of the block tree, defects and fourth powers](verify_cube_block_tree.py)

## Exact noncommutative test on the blocks

In fact for the original transitive coefficients satisfying the
cycle equality and $h^4=1$, the following are equivalent.

1. $G_h=C_2$.
2. Its abelianization has order two.
3. $s=Zh$ is a single odd cycle.

Only the implication from 3 to 1 remains. The construction of
the rooted tree above needs only this numerical condition
once $h^4=1$ is given. Apply it with one site per block.
At a nonroot leaf the sites there are exactly one side of
the incident $h$ cycle. Its other side lies at the parent.
Write the defining equations as $x_{Zi}=W_i$, where
$W_i=x_i x_{hi}x_{h^2i}$.

* For $(a\,b)$ with $a$ at the leaf, $Za=a$. Its row gives
  $x_a=x_b^{-1}$ and the other row becomes $x_{Zb}=x_b$.
* For $(a\,b\,c\,d)$ with $a,c$ at the leaf, if $Z$ fixes
  them then $x_c=x_b^{-1}$ and $x_a=x_d^{-1}$. The other rows
  become $x_{Zb}=x_d,\ x_{Zd}=x_b$.
* If $Z$ exchanges $a,c$, then $x_a=x_b^{-1}$ and
  $x_c=x_d^{-1}$. The other rows become $x_{Zb}=x_b,\ x_{Zd}=x_d$.

After eliminating the leaf letters put $g=(b\,d)$ in the second
case only, and $g=1$ otherwise. For each parent-side site $j$
of this cycle the simplified equation is $x_{Zg j}=x_j$.
Erase the whole $h$ cycle, restricting $h$ to $h'$ and taking
$Z'$ to be the first return of $Zg$ on the remaining sites.
This indeed eliminates the parent-side letters too. For
a parent-side site $j$, two steps of $s$ send $j$ to $Zg j$,
via the leaf. An orbit staying among the erased sites would
contradict fullness since the root has a fixed site of $h$
outside them. Thus each chain of equalities ends at a surviving
site, and the other equations become precisely those for $Z',h'$.
Also $Z'h'$ is the first return of $s$ and is full.

The old component partition minus the leaf still works. Each
remaining part is nonempty and closed under $Z',(h')^2$.
No part can split into more orbits, since the remaining tree
edges would then be too few to connect them under $h',Z'$.
Continue to the root. Its single site gives $x=x^3$, hence
$C_2$ as claimed. This calculation includes noncommuting
labels and is reversible at every leaf.
