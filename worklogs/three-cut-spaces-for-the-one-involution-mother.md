# Three cut spaces for the one-involution mother

Use the [tree switch count](two-switch-choices-on-a-tree-of-the-one-involution-mother.md)
for $\Lambda=C_2*\mathbb Z$. Assume the retained returns normally
generate the stabilizer. It suffices that the full list spans after
binary abelianization. Use all circuits when forming the three graphs,
including any whose relations were omitted.

Write $X_F\subseteq\mathbb F_2^q$ for the cut space of $G_F$. Then
$$
       X_V^\perp=X_W+X_D,\qquad X_W^\perp=X_D+X_V,\qquad
       X_D^\perp=X_V+X_W.                                          \tag{1}
$$
All pairwise intersections coincide and have dimension
$\delta=a+w+d-q-3$. In particular each graph has bicycle dimension
$\delta$, where a bicycle is both a cut and a cycle.

**The entire optimized rank in the tree switch count depends only on
the three cut spaces with their common coordinates.** There is no
need to know the permutations or even the vertex names in the graphs.

## From local turns to the cut spaces

Colour the circuits of $F$ by bits. At each $B$ pair add the two
bits assigned to its two $F$ turns, giving one coordinate of a cut.
For different families, multiply their cut coordinates. Because
their turns are two distinct perfect matchings on four ends, this
is the sum over the four ends of the products of the incident bits.
Summing over the pairs gives zero. Each arrow contributes the same
product at both ends.

Take any even binary edge colouring of the collapsed graph on the
$B$ pairs. At each vertex record the difference across either turn
of $F$. Both turns give the same bit by evenness. This defines a
map $\partial_F$ into $\mathbb F_2^q$. The kernel is the colourings
constant along $F$ circuits, of dimension $c_F$. The image lies in
$X_F^\perp$ by summing differences along each circuit. It equals
$X_F^\perp$ by dimension, since the connected collapsed graph has
cycle dimension $q+1$ and $\dim X_F=c_F-1$.

On colourings constant along $G$ circuits, for $G\ne F$, the image
is precisely $X_G$. Normal generation makes the three spaces of
circuit colourings span all even colourings. Applying $\partial_F$
therefore proves (1). The pairwise intersections have dimension
$\delta$ by (1) and the dimensions. They agree since, for example,
$x\in X_W\cap X_D$ is orthogonal to both $X_W$ and $X_D$, hence
lies in $X_V$. Also $X_V\cap X_V^\perp$ equals that intersection.
Indeed if $x=x_W+x_D$ lies in $X_V$, then $x_W$ is orthogonal
to $X_W$ and to $X_V$, so is in $X_D$, and likewise for $x_D$.

## Exact formula on the common set of edges

For $F=W,D$ let $G$ denote the other of those two letters. For
$A$ any subset of the edges put
$$
    Z_F(A)=\mathbb F_2^A\cap X_F^\perp,\qquad
    \rho_F(A)=\dim(X_F|_A)=|A|-\dim Z_F(A).
$$
Here the intersection uses extension by zeros and the vertical bar
denotes projection. For $z,z'\in Z_F(A)$ decompose
$z=z_V+z_G,\ z'=z'_V+z'_G$ using (1), and define the symmetric form
$$
                   B_{F,A}(z,z')=z_V\cdot z'_V.
$$
It is independent of both decompositions by orthogonality and the
common intersection. Put $b_F(A)=\operatorname{null}B_{F,A}$.

Choose **any** two sets $A,E$ whose symmetric difference is a spanning
tree $S$ in $G_V$. This condition can itself be read by testing
whether restriction $X_V\to\mathbb F_2^S$ is bijective. Then the
tree switch count has exact defect
$$
       e=\rho_W(A)+\rho_D(E)-\delta-b_W(A)-b_D(E).                   \tag{2}
$$
Indeed $S_D=A\setminus E,\ S_W=E\setminus A$ and the extra
switches are $A\cap E$. Thus $A$ is precisely where the $W$ system
takes the $D$ turn, and $E$ where the $D$ system takes the $W$ turn.
Every choice in the tree switch count occurs this way.

Here is a direct proof for any permutation of family names.
Switch from $F$ to $G$ on $A$ only. In an even colouring write
$z=\partial_F$ and $x=\partial_V$ for the two vectors of differences.
At each vertex the three differences sum to zero. So a colouring
constant along the switched circuits is characterized by
$$
                      z=x\text{ on }A,\qquad z=0\text{ off }A .
$$
In particular $z\in Z_F(A)$. For prescribed $z=z_V+z_G$, colour
$V,G$ circuits to give these two cuts and add the colourings.
This gives difference $z$ for $F$ and $z_G$ for $V$. The full
freedom with prescribed $z$ is to add any $F$ circuit colouring,
changing $x$ by an arbitrary element of $X_F$. Hence the switched
condition can be fulfilled exactly when
$$
        z_V|_A\in X_F|_A
        \quad\Longleftrightarrow\quad
        z_V\cdot z'=0 \quad(z'\in Z_F(A)).
$$
The right side is precisely the radical condition defining $b_F(A)$.
For each successful $z$, the choices have dimension $c_F-\rho_F(A)$.
The number of circuits after switching is therefore
$c_F-\rho_F(A)+b_F(A)$, the dimension of the switched colourings.
Applying this twice gives (2).

## A bound from one graph

For a tree $S$ put $K=X_V\cap\mathbb F_2^S$ and $r=\dim K$.
Thus $r$ is the number of components of $G_V$ on the complementary
edges, minus one. Write $h$ for the rank of the dot product
restricted to $K$, computable from the graph obtained by contracting
all complementary edges. Then one can achieve
$$
                 e\le a-1-\delta-2r+h.                              \tag{3}
$$
Take $A=\varnothing,\ E=S$. Now $K\subseteq Z_D(S)$ and on $K$
the form $B_{D,S}$ equals the ordinary dot product. Extending a
basis from $K$ to $Z_D(S)$ increases rank by at most twice the
number of new vectors. Hence $\dim Z_D(S)+b_D(S)\ge 2r-h$,
giving (3). The same argument works with any subspace of $K$.
In particular each of $k$ nonempty even cuts contained in $S$
saves two units if their supports are disjoint.
The bound $C^q e!$ is understood with an upper bound on $e$ fixed
across the class being counted.

[Checks against the switched circuits](verify_three_return_cut_spaces.py)
