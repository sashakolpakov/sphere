# A universal cyclic three-block action with a matching for its cube

Every orientable triangulation on $N$ tetrahedra gives a three-block action from [the cube identification theorem](identifying-letters-by-the-cube-of-a-mother-generator.md) on at most $420N-1$ indices per block. The block-cycling generator has order dividing six. Its cube on the first block is a matching, each pair containing a fresh point fixed by both transports $B,C$. The native filled stabilizer is the group of the input triangulation. The inverse on unmarked records costs at most exponentially many choices in $N$. Thus superexponential growth on this restricted family is equivalent to superexponential growth for all spheres.

Before applying the matching, the data already solve the twisted square with two planar prefixes. On a sphere their group is free of explicitly determined rank. The construction below uses the matching to kill exactly those free generators. It does not bound the unrestricted count by the pure order-three subfamily.

## From a four-colour action to two permutations

Take the rank-flag four-colour graph of the input, with $m=12N$ chambers on each shore and colours $a,b,c,d$. The [flag construction and inverse](pure-triple-origamis-encode-sphere-triangulations.md) give its group by filling all two-colour circuits.

Split each black chamber into nodes 0 and 2 joined by a path $u$ of length one. Split each white chamber into nodes 1 and 3 joined by a path $v$ of length two. Colours $a,b$ now join nodes of types 0 and 1. Colours $c,d$ join types 2 and 3. Subdivide each old colour edge into a path of length three. There are $15m$ edges and $30m$ darts. Let $B$ reverse each edge. Let $C$ rotate the incident darts at its ends. Use the cyclic orders
$$
            (a,b,u),\quad (a,v,b),\quad (c,d,u),\quad(c,v,d)
$$
at nodes $0,1,2,3$, respectively, and the transposition at each subdivision vertex. Set
$$
 D=CB,\qquad Y=CBC^{-1},\qquad Z=B^{-1}CB,\qquad W=Y^{-1}Z.
$$
Then $D^2=YDZ$, and $\langle B,C\rangle$ is transitive.

The table below gives all cyclic walks of $W$ on the one-black, one-white base, grouped by their $\langle Y,Z\rangle$-component. Capitals denote reversed paths. Read $a,b,c,d$ from black to white and the connecting paths $u,v$ from the lower to higher numbered node. Cyclic origins are immaterial.

| Component | $W$-walks |
|---|---|
| 0 | $avCU, AucV$ |
| 1 | $Ab, vDUa, BudV$ |
| 2 | $Ba, Ab$ |
| 3 | $vDUb, BucV, Cd$ |
| 4 | $Dc, Cd$ |

This is a finite substitution on named arrows. A turn of $W=CBC^{-1}BCB$ traverses an edge and rotates by $+1$, traverses another and rotates by $-1$, then traverses a third and rotates by $+1$. The groupoid on $B,C$ after filling their first returns is the edge-path groupoid of the subdivided graph up to contraction of its vertex rotations. Indeed the $C$-cycles are filled disks, and the $B$-digons make opposite traversals inverse. Contract $u,v$ and suppress the subdivisions. The table then gives each of the six old two-colour circuit types, with multiplicities $3,2,1,1,2,3$ for $ab,ac,ad,bc,bd,cd$. Lifting a repeated circuit gives the same family of based relators. Thus the $B,C,W$ based returns on all sheets present precisely the original fundamental group $\Pi$.

Every visible component, meaning an orbit of $\langle Y,Z\rangle$, is planar. On the base the five ribbon components are spheres. Euler's formula verifies this separately for each component. Each two-face component has equal numbers of edges and vertices, and each three-face component has one more edge than vertices. In the lift the $Y,Z$ boundary cycles transport trivially on their fibres because they are conjugate to $B,C$. A two-face component with attaching words $s,s^{-1}$ therefore lifts as a union of spheres, one per cycle of the corresponding two-colour return. For a three-face component contract one of its three old colour edges in the base dipole. In this free basis two of its peripheral images are conjugates of distinct signed basis letters, and the third is conjugate to their two-letter comparison. These assertions concern cyclic words at possibly different basepoints. To align them, take based peripheral representatives with product one in the planar base chart after the trivial monochrome returns. The translation axes of the first two elements in the Cayley tree meet: disjoint axes at distance $s>0$ give their product translation length $2+2s$, whereas the third has length two. At a common vertex the two moves are exactly the two signed basis letters. Thus the subgroup on the fibre is conjugate to the old three-colour comparison subgroup; each peripheral has exactly the indicated comparison cycles there. Consequently each connected branch cover has the same Euler characteristic as that old three-colour ribbon chart, namely two by the flag vertex-link equality. More explicitly, its Euler characteristic on a degree-$h$ orbit is the sum of the three comparison cycle counts there minus $h$, since all other base boundary monodromies are trivial. The number of visible components is
$$
  o=c_{ac}+c_{ab}+c_{cd}+v_{abd}+v_{bcd},
$$
where $c_{ij}$ counts two-colour circuits and $v_{ijk}$ counts three-colour residues in the input table.

## The exact excess group and its removal

For *any* transitive $B,C$ with planar visible components, start from the groupoid of the free two-generator Schreier graph. Adjoin $Y,Z$ arrows equal to their transport paths. Collapse each connected visible chart to one vertex, imposing that all of its arrows are identities. This kills exactly its based loops. The first returns of $Y,Z,Y^{-1}Z$ normally generate those loops, because its capped chart is a sphere. The first two families are conjugates of the $B,C$ returns. Thus the resulting connected groupoid has $o$ objects and vertex group $\Pi$, the filled $B,C,W$ stabilizer.

Identifying its $o$ objects freely gives the material presentation
$$
                    \langle x_i\mid x_i x_{Di}=x_{Zi}\rangle .
$$
Indeed the $D$-arrows generate with $Y,Z$ collapsed, by $B=DZ^{-1}$, $C=Y^{-1}D$, and $D^2=YDZ$ is the sole defining relation on the three formal arrows. The arrow $x_i$ goes from the visible component of $i$ to the component of $Ci$, since $Di=YCi$. Thus this group is $\Pi*F_{o-1}$. A spanning tree of the graph of these $x_i$-arrows selects $o-1$ distinct indices. Equating the selected $x_i$ to the identity gives exactly $\Pi$, by the groupoid spanning-tree presentation.

For each selected $i$ add a fresh singleton $j_i$ to $B,C$, and let $R$ interchange $i,j_i$, fixing the other names. Its new material letter satisfies $x_{j_i}^2=x_{j_i}$, hence is one. The extra equations $x_i=x_{Ri}$ impose precisely the selected tree equations.

There is a common full clock meeting both cube-prefix tests. Relative to the old planar ribbon map on the cycles of $Y$ and $Z$, the new sheet $j_i$ in $ZR$ inserts after $i$ in its $Z$-cycle. In $YCRC^{-1}$ the same sheet inserts after $Ci$ in its $Y$-cycle. This adds one ribbon edge joining the two old components at the specified corners. These new edges join the components along the chosen tree, so the result is a connected plane ribbon map. The [planar common-clock construction](realizing-selected-permutation-cycles-in-the-six-word-action.md) gives $ZR,YCRC^{-1}\le L$. The insertion of distinct singletons gives $Z\le ZR$ and $Y\le YCRC^{-1}$. The cube theorem now identifies the native group with $\Pi$, with $p^3=R^{-1}$ on the first block.

The final width is $n=30m+o-1\le35m-1$. Each of the five base components has at most $m$ lifts. The native output has $6n$ tetrahedra. A marked reading recovers $R,B,C$ from the cyclic transports. Remove their added singletons. The dart permutations read the subdivided graph. Marking its constant list of path and endpoint types recovers the named old four-colour graph by contraction, at a cost exponential in its dart count. The flag graph recovers the triangulation. The common-clock and colour readings are handled by the cube theorem. Conversely every passing member counts toward the sphere inventory there.

## A deletion available inside the pure square

One can also impose a tree equation while dropping a specified old row without using an $R$-pair. Insert a new $C$-fixed site after each $i\in U$ in its $B$-cycle for any subset $U$. Then $D$ inserts the new site after $i$, and $Z$ exchanges each old label $i\in U$ with its new site in the original cycles, leaving $i$ fixed. The row at $i$ kills its new letter. In the remaining rows, indexed by their old indices, the first and right-hand occurrences of every $x_i, i\in U$, have disappeared. Its single remaining occurrence is the second input of row $D^{-1}i$. Eliminating these private letters gives exactly the old presentation with the selected letters set to one and the rows $D^{-1}U$ omitted. Dually, inserting a $B$-fixed site after each $Bi, i\in U$, in its $C$-cycle inserts a new site after $i$ in both $D,Z$. The old row there kills $x_i$, and the new letter then occurs in only the replacement row. This sets the same letters to one while omitting the rows $U$. Turning the matching construction above into a pure order-three construction would follow if a tree could be chosen whose corresponding omitted rows are redundant and whose modified visible chart is planar.

[The checker](verify_visible_component_pins.py) reconstructs both rotation systems and tests the tree on the base and on rank flags of a sphere, a lens space, the sphere bundle and the three-torus. On the one-tetrahedron sphere it pins 16 of 360 old darts and simplifies the material presentation to zero generators. On the three other fixtures it recovers respectively $C_5$, $\mathbb Z$ and $\mathbb Z^3$ in abelianization.
