# The 1440-block quotient carries the unrestricted count

Use the [modular mother](one-return-in-the-modular-mother.md)
$M=C_2*C_3=\langle b,z\mid b^2=z^3=1\rangle$ with
$w=(bz)^3z=bzbzbz^{-1}$. Let $U^{(3)}_r$ count conjugacy classes
of passing subgroups of index $6r$ with every return length
divisible by three. Then
$$
                         S_N\le U^{(3)}_{2880N}.                  \tag{1}
$$
Thus this branch alone carries the unrestricted growth question.
The [divisor theorem](first-return-divisors-in-the-modular-mother.md)
forces the regular $1440$-block projection and forces gcd exactly
three here. The construction needs unequal lengths. Its input on
the intermediate group of index $180$ consists of just two
permutations with the [quaternion words](three-quaternion-returns-in-the-six-block-mother.md).

## The intermediate quotient

Use right cosets and right multiplication by the generators in
traversal order. In the group $A_5$ itself compose permutations
as functions, rightmost first. Take
$$
    B=(1\,2)(3\,4),\qquad Z=(1\,3\,5),\qquad V=(BZ)^3 Z.
$$
Map $M$ to $C_3\times A_5$ by
$b\mapsto(0,B)$, $z\mapsto(1,Z)$. Write $K$ for the kernel.
The involutions
$$
                         b_i=z^i b z^{-i},\quad i=0,1,2
$$
have images $(0,B_i)$ with $B_i=Z^i B Z^{-i}$.
The $B_i$ generate $A_5$, as also checked by the traversal below,
and $V$ has order three. The quotient therefore has order $180$,
$w$ maps to $(1,V)$, and the regular action has $60$ cycles of $w$,
each of length three.

Contract each $z$ triangle to the site $(0,h)$ that it contains.
The vertex $h\in A_5$ has one undirected edge to $hB_i$ for each
$i$. Indeed its phase-$i$ site is $(i,hZ^i)$, whose $b$ neighbour
has phase-zero representative $(0,hB_i)$. This uses just the
$z^3,b^2$ relations. The graph has $60$ vertices and $90$ edges,
so $K$ is free of rank $31$. Starting at each phase-zero site, the
first return $w^3$ follows the nine edge types
$$
                             0,1,2,1,2,0,2,0,1.                    \tag{2}
$$
There is exactly one such start per cycle.

## Two free letters from 60 rows

The following elimination certificate specifies one epimorphism
$K\to F(u,r)$. Number the vertices $0,\ldots,59$ in breadth-first
order from the identity, scanning each vertex's neighbours in order
$0,1,2$. Keep the $59$ discovery edges as a tree. Orient the other
edges from lower to higher vertex number, sort them lexicographically
by their endpoints, and number the resulting letters $1,\ldots,31$.

Read (2) from each vertex, omitting tree steps, with inverse letters
on backwards steps. Each entry $(j,k)$ of the following list uses
the current word at vertex $j$ to eliminate letter $k$. Rotate the
word to $k^\epsilon R$ and substitute $R^{-\epsilon}$ for $k$ in
every word. Free and cyclic reductions of relators are allowed.
$$
\begin{array}{rrrrr}
 (0,3)&(1,2)&(2,5)&(4,1)&(6,7)\\
 (10,26)&(18,6)&(20,12)&(26,4)&(28,28)\\
 (36,14)&(50,29)&(57,31)&(5,30)&(7,10)\\
 (8,25)&(9,21)&(11,15)&(14,8)&(15,16)\\
 (16,9)&(22,13)&(23,11)&(24,22)&(30,20)\\
 (31,18)&(35,23)&(46,27)&(3,19)&
\end{array}
$$
Each selected letter occurs exactly once, counting both signs.
The two uneliminated letters are $u=17,r=24$. The final words up to
cyclic shift and inversion are
$$
\begin{array}{c|rrrr}
 \text{word}&1&r u^{-1}r u&r^{-1}u^{-1}r u^{-1}&u^2r^{-2}\\
 \text{multiplicity}&48&6&2&4 .
\end{array}                                                       \tag{3}
$$
The [checker](verify_modular_1440.py) also back-substitutes the
resulting two-letter images on all the original signed walks.

Write $\theta$ for this epimorphism. The $29$ selected words
normally generate its kernel in $K$, by the successive single-letter
eliminations. For any subgroup $D\le F(u,r)$ of finite index let
$H=\theta^{-1}D$ in $K$. The first returns of $w$ above the regular
quotient are exactly the first returns of its $60$ words under the
$K$-action, including all access paths. In particular each selected
word fixes every further sheet. The corresponding based returns
kill $\ker\theta$ in $H$. Indeed any conjugator in $K$ is the product
of an element of $H$ and an access representative, so every conjugate
of each selected word is included. After this quotient one has
precisely $D$ with the remaining first returns of (3). Cyclic shifts
change the access paths, inversions reverse traversals, and duplicates
do not change the normal closure. This proves equivalence of the two
passes in the full groups.

Filling the three quaternion words on the free group gives $Q_8$,
as in the [48-block proof](forty-eight-regular-blocks-in-the-modular-mother.md#the-forced-refinement).
Thus $K/N_3=Q_8$ for $N_3=\langle\!\langle w^3\rangle\!\rangle_M$.
Here the $60$ words with all $K$ basings are exactly the $M$
conjugates of $w^3$ up to choice of access paths. This recovers
the required $1440$-block projection.

## Reading both projections

Use the [four-colour transport table](forty-eight-regular-blocks-in-the-modular-mother.md#transporting-the-four-colours)
on the regular $Q_8$ graph of $u,r$. The input is a rank-coloured
flag table with $d=12N$ names per shore. After making its first
matching the identity, call the remaining three $p,q,s$. In the
red-to-blue coordinates
$$
  \text{red}=1,r^2,ru,r^3u,\qquad
  \text{blue}=u,r,r^2u,r^3
$$
the transports are
$$
 \begin{pmatrix}
  1&1&1&1\\
  1&1&p&p\\
  1&1&1&q\\
  1&1&1&s
 \end{pmatrix}.
$$
The quaternion return calculation there gives a transitive passing
action on $8d$ names. For each of the three nontrivial words of
(3), mark a quaternion site when the word acts identically on its
**whole** $d$-element fibre. The counts of marked sites are respectively
$3,3,4$ by direct substitution. Every nonempty comparison is between
distinct flag matchings, so none is identically trivial. In particular
each of the three words acts nontrivially on the $8d$ names.

First recover the projection of the $M$-action onto
$C_3\times A_5$. Mark a cycle downstairs if $w^3$ acts nontrivially
on the fibre at its phase-zero site. By (3) and the preceding paragraph
the marked vertex numbers are
$$
                      19,21,29,33,41,43,44,47,54,55,56,58.
$$
The entire set has trivial stabilizer in the deck group. Explicitly,
for $(j,h)\in C_3\times A_5$ the induced action on starting vertices
is $v\mapsto h v V^{-j}$, since after left multiplication we can
move back by $j$ steps of $w$ to phase zero. The checker tests the
$180$ possibilities and only the identity keeps the list. Two
equivariant projections of any transitive action to a regular action
differ by a deck transformation, as one site image determines a
projection. Thus the marked list identifies the projection uniquely.

The fixed tree and letters $17,24$ now give the action of $u,r$
up to simultaneous renaming. The projection of that action onto
the regular $Q_8$ is likewise determined. A deck symmetry would
preserve the first distinguished three-element set above. Its order
would divide three by freeness and eight by the group order.
It is therefore trivial. Normalizing the tree in the red-to-blue
table recovers $p,q,s$ up to common renaming, hence recovers the
original triangulation.

Finally the resulting index is $180\cdot8\cdot12N=6\cdot2880N$.
There is no multiplicity left from either projection, proving (1).
