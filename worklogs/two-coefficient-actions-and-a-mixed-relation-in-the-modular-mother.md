# Two plane coefficient pairs with the same return in the modular mother

Use $M=\langle b,z\mid b^2=z^3=1\rangle$, $t=bz$ and $w=t^3z$.
Let $V_r$ count the torsion-free conjugacy classes at index $m=6r$
with $c(w)=r+2$ and normal generation by all the $w$ returns, as
in the [one-return reduction](one-return-in-the-modular-mother.md).
Write $X,Z$ for the permutations of $b,z$ with rightmost-first products,
so $X$ is a perfect matching and $Z$ consists of triples. Set
$$
        Q=XZ,\qquad Y=QXQ^{-1},\qquad F=YZ,\qquad q=c(F)=r+2 .
$$
We have
$$
       \log(1+V_r)\le \frac{m}{9}\log m+O(m\log\log(3m)).       \tag{1}
$$
The bound holds also at prescribed $Y,Z$ for the number of
named extensions, or at prescribed full $Q$ for the
[one-cycle count](one-full-cycle-and-only-triples-in-the-modular-mother.md).
No condition on the cycles of $Q$ is used for (1).
These are bounds at modular degree.

## Reflecting the two generators

The one-return reduction gives transitivity of $Y,Z$ and
$c(Y)+c(Z)+c(F)=m+2$. It also gives that the only binary labels
on $Q$ giving the lifted equation $\widehat Q^2=Y\widehat Q Z$,
with $Y,Z$ bare, are zero. Labels are added in traversal order,
so these are just $x_i+x_{Qi}=x_{Zi}$.

Consider the second matching and the second triple permutation
$$
                  B=YXY,\qquad A=XZX.
$$
They satisfy
$$
        BA=F,\qquad A=BF,\qquad
        YBF=BFYBY,\qquad X=YBY.                               \tag{2}
$$
Indeed $Y=XZXZ^{-1}X$, so $XYX=ZXZ^{-1}$ and
$BA=Y(XYX)ZX=YZ$. Substitution in $A=XZX$ gives the third equation.

The pair $B,A$ is also connected and plane with the very same $F$.
Here are the transitivity details. Replacing $z$ by $z^{-1}$
is an automorphism of the modular mother. It sends $w$ to a
conjugate of $w^{-1}$, by the two cyclic words
$bzbzbz^{-1}$ and $bz^{-1}bz^{-1}bz$. Hence the reflected action
passes at the same return count. Put
$$
            Q'=XZ^{-1},\qquad Y'=Q'X(Q')^{-1}.
$$
The pair $Y',Z^{-1}$ is transitive by the same one-return reduction.
Now $Y'Z=Q^{-1}FQ$ by cyclically shifting $XZXZ^{-1}XZ$, and
$QZQ^{-1}=A$. Thus $QY'Q^{-1}=B$. This proves the assertion,
since $c(B)=m/2,\ c(A)=m/3$.

We can therefore supply $Y,Z$ and $B,A$, each up to its own
renaming, in $O(m)$ bits by the connected plane pair code. On the
second copy denote the given matching by $\bar B$ and the common
return by $\bar F$. It suffices to specify an identification
$\phi$ of the sites with this copy intertwining $F,\bar F$.
Indeed $B=\phi^{-1}\bar B\phi$ recovers $X$ by (2).
An image for one site on an $F$ cycle fixes every site there.
Already this gives an upper count $C^m q!$, since the product
of the possible phase counts is at most exponential.

## A mixed word of full incidence rank

Use the identity
$$
                         Y B F Y B Y F^{-1} B=1               \tag{3}
$$
from (2), once from each starting site. On the $q$ vertices
$[i]$ given by the $F$ cycles, each $Y$ or $B$ step gives a
binary incidence column with the two endpoint vertices. Loops
give zero. In each walk (3) the sum of the three $Y$ columns
equals the sum of the three $B$ columns. The $F$ steps do
not change vertices.

These $m$ common columns have rank $q-1$. Let a binary function
$f$ on the vertices annihilate all of them. Put the labels
$f([i])+f([Bi])$ on $B$ and keep $F,Y,Z$ bare. The lifted
$\widehat B$ remains an involution and (3) holds on the lifts.
Thus with $\widehat X=Y\widehat B Y$,
$$
  \widehat X^2=1,\qquad
  \widehat B F=\widehat X Z\widehat X .
$$
The second equality follows from
$Y\widehat B F=\widehat B FY\widehat B Y$ and $Z=YF$.
Since $\widehat B=Y\widehat X Y$, it yields
$Y=\widehat X Z\widehat X Z^{-1}\widehat X$.
In particular $\widehat Q=\widehat X Z$ satisfies
$\widehat Q^2=Y\widehat Q Z$. The binary test forces its labels
to vanish, hence the labels on $\widehat X,\widehat B$ vanish.
Transitivity of $B,F$ makes $f$ constant, as claimed.

## Reading the three steps in blocks

Take $k=\lceil\log^2(3m)\rceil$. The graph of $F,Y$ on the sites
is plane of degree at most four counting the two directions of
each permutation. Indeed use the plane incidence rotation with
orders $Y,F$, whose product is $Z$, and join consecutive sites
in these rotations. As in
[the arbitrary return block code](reading-arbitrary-return-cycles-block-by-block-in-the-free-mother.md),
fix a partition into blocks of size at most $k$ cutting
$s=O(m/\sqrt{k})$ permutation steps. There are at most $s+1$
blocks by connectivity. Supply one $\phi$ image per split $F$ cycle
and an order of the blocks, costing $O((s+1)\log(2m))$ bits.

Discard the walks (3) containing a cut $Y$ step. There are at
most $3s$, since at any of the three positions each oriented
$Y$ step occurs once over the walks. Every other walk has each
$Y$ step wholly inside one block, with at most three different
blocks per walk. Choose at least $q-1-3s$ walks with independent
common columns. Split their columns into partial sums, one per
block of their $Y$ steps. By multilinearity of a nonzero square
minor, there is a choice of one partial sum per selected column
retaining independence. For a uniform order of the blocks, each
chosen partial sum comes from the last block of its walk with
probability at least $1/3$. Hence for some order the partial
columns from last blocks have rank at least $(q-1-3s)/3$.
This does not require that the last-block events be independent.

For each retained walk and its last block, divide the cyclic
list at the $Y$ steps of that block. For every such step record
a path from its **end** to the **start** of the next such step,
excluding the two delimiting steps themselves. A single last
step gives one path back to its own start. Use the two local
site indices and the intervening word on $Y,B,F,F^{-1}$.
There are at most $3m$ paths of bounded length, so storing all
lists in block order costs $O(m\log(2k))$ bits. Their endpoint
incidence columns sum within a walk to the partial sum used above.

Read the blocks in order. Knowing an image at either end of
one recorded path determines the image at the other. Traverse
$B,F$ or their inverses in the anonymous copy by
$\bar B,\bar F$ and their inverses. Every intervening $Y$ step
lies in an earlier block. Use the already known inverse of
$\phi$ there, follow $Y$, and apply $\phi$ again. These rules
work in either direction. Within each block propagate through
all connected components of the recorded paths on $F$ vertices,
giving one image for a deterministic site in each component
without a known image. Include isolated vertices. As the split
vertices were supplied initially, the number of new images is at
most the number of components on the original $q$ vertices,
hence at most
$$
                         q-(q-1-3s)/3.
$$
This gives the claimed bound since $q=m/6+2$.

For fixed named $Y,Z$, any recovered class has at most $m$
identifications with this pair by transitivity. The same holds
for a prescribed full $Q$ since it has only $m$ commuting
permutations.

[Tests of the two plane charts, rank, and recovery along both
directions of the paths](verify_modular_faces.py).
