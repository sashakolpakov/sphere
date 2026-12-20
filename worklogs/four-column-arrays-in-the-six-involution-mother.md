# Four-column arrays in the six-involution mother

Let $M$ be the free product of six groups of order two. Name the
involutions $s_{ij}=s_{ji}$ for the pairs from $\{0,1,2,3\}$. Use
the twelve words $s_{ij}s_{ik}$ with distinct $i,j,k$, taking one
order for each pair of involutions. A pass is a transitive bipartite
coset action in which the intersections with all conjugates of the
twelve cyclic subgroups generate the point stabilizer $H$. Denote
the subgroup they generate by $J$. We use the
[six-involution comparison](nonuniform-digons-and-six-matchings-in-three-pairs.md).

## The two arrays and the subgroup count

Take two arrays $A,B$ with four columns. Each contains every ordered
pair of symbols exactly once on any two columns, with $n$ symbols
per column. Each array has $m=n^2$ rows. Equivalently, after naming
the cells by columns zero and one, each array is a pair of orthogonal
Latin squares.

Each $s_{ij}$ matches a row of $A$ to the row of $B$ with the same
entries at $i,j$. For each $i$ and symbol $x$, require the three
involutions $s_{ij}$ incident to $i$ to be transitive together on
the $2n$ rows with entry $x$ there. Call this the line condition.
It implies transitivity on all rows, since all pairs occur.
Conversely the line orbits read off the columns of the arrays. If
$L_n$ counts ordered pairs of arrays on named symbols with this
condition and $H=J$, disregarding the order of rows within each
array, then
$$
                  L_n\le 2(n!)^4\,110592(2m) S_{192m}.             \tag{1}
$$
Indeed the two shores are determined up to exchange, and ordering
the $n$ orbits per column gives the only remaining choices. Thus
even after accounting for isomorphic coset actions, an unbounded
logarithmic rate per cell here would suffice.

## Testing the full quotient without computing a subgroup basis

There are two checks under the line condition.

1. At each line, the sum of the three numbers of alternating
   circuits of its pairs of involutions must be $n+2$.
2. Form the complete four-partite graph on the symbols, keeping
   the column as part of each symbol name. Orient its edges, use
   inverse labels on reverse traversals, and pin a spanning tree.
   Require the product around each triangle in each of the $2m$
   row cliques to be one. The resulting group must be trivial.
   Three triangles through a fixed corner of each clique suffice.

These checks together are equivalent to passing. The first is
necessary by the binary dependence count in the six-involution
comparison. Under the first check the group in the second check
is exactly $H/J$.

To see this, label the arrows of the coset graph in any group,
using inverse labels on the two directions. The twelve types of
return impose precisely the products around all alternating
circuits on the lines. Their equalities in the first check give
plane rotations on the three-colour components, taking opposite
colour orders on the two shores. Hence the labels integrate to
potentials on each line. This follows by pinning a tree and
eliminating the remaining labels along the complementary tree
of circuits. Conversely potentials make all these products one.

Write $u_{a,i}$ for the potential at row $a$ on its line of type $i$,
so the label from $a$ to $b=s_{ij}a$ is
$u_{a,i}^{-1}u_{b,i}=u_{a,j}^{-1}u_{b,j}$. Equivalently
$$
            u_{a,i}u_{a,j}^{-1}=u_{b,i}u_{b,j}^{-1}.
$$
Use this as the label of the corresponding symbol edge from $i$
to $j$. It is well defined since the two rows are the only
occurrences of this symbol pair. All clique products telescope.
Conversely, the clique triangles recover these potentials at each
row up to a common right multiplier, exactly a row change of
coordinates. A common left multiplier on a line is a symbol
change of coordinates. Fixing one incidence as basepoint and using
tree paths in both graphs therefore gives mutually inverse word
transformations of the based presentations. Without the plane
test this still gives a quotient of $H/J$, by imposing trivial
products on all the loops of each line.

## An obstruction stable under changes to many cells

Fix columns zero and one as the address. Partition the symbols of
columns two and three into $r,s$ classes, respectively. On the
$m$ addresses let $a,b$ count disagreements of the two arrays
after these projections, separately for columns two and three.
Let $d$ count addresses with a disagreement in at least one column.
For every field $k$ one has
$$
 \dim_k\operatorname{Hom}(H/J,k^+)
 \ \ge\
 n^2+2n(r+s)+rs-(2n+r+s)+1-3n^2-a-b-d .                       \tag{2}
$$
The estimate is simultaneous for all partitions and all choices
of address columns.

Indeed use a single edge variable for each pair of projected
symbols in different columns. This leaves $n^2+2n(r+s)+rs$ variables.
Each projected row of $A$ uses at most three conditions. At a row
of $B$ with no disagreement all conditions have been imposed. With
just one disagreement, one triangle is shared and at most two new
conditions are needed. With two disagreements the cost is at most
three. The total increment is at most $a+b+d$.

Pull a solution back to the original symbol graph. If the pullback
comes from vertex potentials, those potentials must agree at any
two vertices identified by the projection. Compare their edge
values to one common vertex in an unchanged column. Thus the
kernel after passing to based labels has dimension exactly
$2n+r+s-1$. This proves (2) using the quotient above. The same
argument in arbitrary groups shows that the projected presentation
is a quotient. For example one can pin all symbols in the last
three columns along edges to a single symbol in column zero, then
the remaining symbols of column zero to one in column one. This
tree projects to a tree after merging duplicate edges.

In particular take any two involutions on the last two alphabets
and partition by their orbits. Even if the second array differs
from the prescribed pair of substitutions on $e$ cells, $a,b,d$
are all at most $e$. Since $r,s\ge n/2$ and the right hand side
is increasing in both sizes, a pass requires
$$
                   3e\ge n^2/4-3n+1.                             \tag{3}
$$
Thus changing $o(n^2)$ cells of such a reflected pair cannot
work. The conclusion applies to the whole class of first arrays.
For exact substitutions by arbitrary permutations with $r,s$
cycles the necessary inequality becomes
$$
                  (2n-1)(r+s)+rs\le 2n^2+2n-1 .
$$
For example a fixed-point-free involution paired with cycles of
length three escapes this particular inequality. The two checks
above still apply.

The [checker](verify_four_column_mother.py) compares the character
ranks directly on coset edges and symbol edges, tests the
projections, and checks the two-way label calculation over a
noncommutative group.

## An independent test on all three-column projections

For each three-element set of columns take the number of joint
orbits of the three involutions indexed by its pairs. Let $h$ be
the sum over all four sets. On any pass with the line condition
one has
$$
                                h=4n.                             \tag{4}
$$
In fact, with $r_0$ alternating circuits in total the star Euler
counts give $r_0\le 4m+8n$. The other four triples of involutions
give $r_0\le4m+2h$. The eight sets of dependences from the
[six-matching proof](nonuniform-digons-and-six-matchings-in-three-pairs.md#necessity-of-eight-local-equalities)
have rank $4n+h-1$. The binary character dimension is therefore
at least $4m+4n+h-r_0\ge |h-4n|$.

A common projected row contributes a singleton on each shore in
its own orbit. A projection with $j<m$ common rows thus contributes
at least $j+1$ to $h$, and an identical projection contributes $m$.

As an application take two affine arrays over a finite field,
each with two independent parameters and four affine coordinate
functions, every pair of linear parts independent. If their four
projected pairs have different direction planes on all four
triples, each projected pair meets in an affine line of $n$ rows.
For $n>1$ these rows alone use up the entire allowance in (4).
Under the line condition the remaining orbits give at least four
independent binary characters, for every choice of intercepts.
