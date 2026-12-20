# A test by two cycle spaces in the six-generator mother

Fix a full cycle $S$ on $d$ names. Choose arbitrary noncrossing
permutations $V,J\preceq S$ and **any** involution $X$, possibly with
fixed points. Use right actions. Put $x_{iX}=x_i^{-1}$ with unit on
fixed points. There is one free letter per transposition of $X$.
Read one product in these letters on each cycle of
$$
                             XV,\quad XJ,\quad XS.                \tag{1}
$$
This includes the [centralizer test](one-centralizer-in-the-six-involution-mother.md)
and is the matching case of the [four positive systems](crossing-parity-between-two-noncrossing-schreier-comparisons.md).
The new test below replaces the first two lists simultaneously by
cycle spaces. It also bounds the cost of naming the matching.

For clarity this whole test also follows directly from the
[six-generator turn orders](six-involutions-and-their-adjacent-returns-in-the-mother.md).
Drop the generator square relations, keeping pure returns. Set
$U=V^{-1}$, $P=(US)^{-1}$, $DE=J^{-1}S$ with $D,E$ the path
reflections in each cycle as in the centralizer proof. Use
$$
             (UX,\ X,\ J,\ D,\ E,\ P).
$$
The pure and adjacent returns and the product give unit labels
on $U,P,J,D,E$ just as in that proof. Indeed pinning $U,P$ uses
only their cycle products and $PU=S^{-1}$, with
$|U|+|P|=d-1$. No commutation of $X,U$ is needed.
The second generator carries $x_i$. At $i$ the first therefore
carries $x_{iUX}^{-1}=x_{iU}$. Its pure and last-to-first words,
starting at $iU$, read $XU$ and $XPU$ respectively. Thus we have
$XV^{-1},XS^{-1}$, equivalent to $XV,XS$ by reversing the walks
and changing the starting point to the next $X$ step. The other
nonconstant list is $XJ$. At fixed $S$ all successful triples
therefore count at most $2304d S_{96d}$ by recovering $S$ from
$PU$ and choosing the origin.

## Exact rank and necessary orbit equalities

Let $E$ be the binary vector space on the $m$ pairs of $X$. Write $K$
for their interlacement matrix in $S$ order and $2g$ for its rank.
For $C=V,J$ form the graph on the $C$ cycles with one edge per pair
of $X$, retaining loops and isolated vertices. Let $Z_C\subseteq E$
be its cycle space. Write $o_C$ for its component count and
$a_C=c(C)-o_C$. Define
$$
       2h_C=m+2o_C-c(C)-c(XC).
$$
With $b$ the dimension of the solution space of (1) over the binary
field,
$$
 b\ge h_V+h_J,\qquad
 b=0 \iff h_V=h_J=0\quad\text{and}\quad
             Z_V+Z_J+\ker K=E .                                  \tag{2}
$$
In particular after the two equalities one can forget the two
rotations in checking the binary span. Each $Z_C$ then also
gives an exact replacement over **arbitrary groups**: take the
ordered fundamental cycles on any spanning forest of its graph.
Keep the last list of (1).

### Integration in one numerical order

For $C\preceq S$ denote by $R_C$ the space of exponent rows of
$XC$ modulo two. Then
$$
                R_C=\operatorname{rad}(K|_{Z_C}).                 \tag{3}
$$
Indeed extend $z\in Z_C$ to the names by giving each end its edge
value and fixed sites zero. Integrate $p_{iS}=p_i+z_i$. The total
sum is even. In fact $p_{iC}=p_i+z_i$ too. For a nonsingleton
block the open interval from $i$ to $iC$ consists of whole other
blocks of $C$, each of even sum. Singleton blocks have $z_i=0$.
At the edge joining $i,iX$ the entry of $Kz$ is the sum in the
open interval between them, namely $p_{iX}+p_i+z_i$.

Being in the radical on $Z_C$ says precisely that $Kz$ is a cut
of this graph. Thus we can add constants to $p$ on its $C$ cycles
so $p_{iX}=p_i+z_i=p_{iC}$ everywhere. This says $p$ is constant
on $XC$ cycles. The resulting jumps $z_i=p_i+p_{iX}$ are exactly
the sums of rows of $XC$. Conversely these jumps from any function
constant on $XC$ have zero sum on every $C$ cycle. The function
agrees with its numerical integral up to $C$ constants and therefore
gives a cut as required.

The kernel of the jump map from the $XC$ constants is the space
of component constants. Thus $\dim R_C=c(XC)-o_C$ and
$\dim Z_C=m-a_C$. Their difference is $2h_C$, the rank of the
restricted alternating form. In particular $R_S=\ker K$.

In $E/\ker K$ the image of $Z_C$ has an alternating form of rank
$2h_C$, and its radical is the image of $R_C$. A maximal isotropic
subspace of this image has dimension $h_C+\dim\overline{R_C}$,
by taking one element of each symplectic pair together with the
radical. This cannot exceed $g$. As the first two lists together
must have rank $2g-b$ modulo the last list, this proves (2).
In particular when $b=0$ the two images $\overline{Z_V}$ and
$\overline{Z_J}$ are complementary Lagrangians. Equivalently, in
the plane case one needs rank $g$ in the cross-pairing of any two
ordinary graph cycle bases under $K$.

For the group statement, if $h_C=0$ pin tree edges temporarily
by vertex changes on the $C$ cycles. The other edges give a tree
on the $XC$ cycles in each component. Indeed the rows have full
cycle rank and restricting a cycle vector to nontree edges is
injective. The restricted matrix is the incidence matrix on the
$XC$ cycles, with one column per nontree edge. The rank and counts
force a tree. Leaf elimination kills all remaining labels.
Undoing the vertex changes says exactly that the original labels
are gradients. This is also the condition from the fundamental
cycle products. Applying the equivalence separately to each list
does not require simultaneous vertex changes.

## Counting by three ranks

For fixed $d,m$ and prescribed $a_V,a_J,g$ the count with $b=0$
is at most
$$
                 C^d\min\{a_V!,a_J!,(2g)!\}
                      \le C^d\lfloor 2m/3\rfloor! .              \tag{4}
$$
The coefficient choices cost at most $4^{2d}$. For $C=V,J$ a
forest in its graph costs at most $C_0^d a_C!$ choices. Mark its
ends and pair them, using $(2a_C-1)!!\le2^{a_C}a_C!$. Contract
the forest in the given rotations. The remaining pairs are
noncrossing in each resulting rotation since $h_C=0$.

Alternatively choose $2g$ edges giving a nonsingular principal
submatrix of $K$. Such a choice exists by alternating elimination
on two coordinates at a time. Mark and pair their ends as before.
Switch at those pairs only. The resulting order has one cycle,
by (3) applied to just these pairs with $C=S$. In this order the
remaining pairs are noncrossing. Indeed after all switches the
cycle count is $1+m-2g$ by (3), so every remaining switch must
split. This gives the third factorial. Finally $g\le m-a_C$ on
a pass by the Lagrangian dimension, proving (4).

If $V,J$ act transitively together and $X$ has no fixed points there
is an additional bound
$$
 C^d r!,\qquad r=m-o_V-o_J+1 .                                   \tag{5}
$$
Use the connected incidence graph of the two component lists
with one edge per pair of $X$. At each node encode the plane
rotation of that component up to naming. Root a spanning tree
and use the incoming pair as the root in each child map. Mark
child pairs, parent pairs and nontree pairs. Reading the child
maps in local pair order costs exponentially many choices in
total by the ordered tree code. To complete the assembly match
the $r$ remaining pairs of one type to the other and give
one end alignment per edge. This recovers $X,V,J$ up to simultaneous
conjugacy. The fixed coefficient pair restores the names up to $d$
choices. If $c(V)+c(J)=d+1$ as for a shortest product $VJ=S$,
then $2g\le m-r$ by adding the two cycle space dimensions.
Consequently the minimum in (4),(5) is at most $\lfloor m/2\rfloor!$.

These estimates concern the degree of the permutation input. In
particular the degree change in the universal reduction matters
when comparing coefficients for the original sphere count.

[Cycle, rank and group checks](verify_two_prefix_cycle_spaces.py)
