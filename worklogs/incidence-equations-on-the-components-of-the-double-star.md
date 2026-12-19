# The incidence test on every component of the double star

Start with the [double-star test](a-double-star-of-four-element-orbits-in-the-free-mother.md#one-permutation-of-the-leaves).
Write $n$ for the number of names. Permutations act rightmost first.
We use only that
$$
 a^2=D^2=1,\qquad D=u v^{-1},
$$
and that $(a,u),(a,v)$ are transitive plane pairs. Fixed points
are allowed in both involutions. The universal version has just
one fixed point of $a$. Write $r,m$ for the numbers of transpositions
of $a,D$ respectively. Set
$$
                   A=u,\qquad C=a u^{-1}.
$$
Here $CA=a$. Write $k_A,k_C$ for the numbers of components of
$(A,D),(C,D)$ respectively. For pairs with second member an
involution, either product or difference gives the same plane test.
For $(A,C)$ use the product. Thus
$$
                  c(A)+c(C)=r+2 .
$$

## Exact test

The double star passes if and only if both steps below hold.

1. The pairs $(A,D),(C,D)$ are plane in every component, and
   $k_A+k_C=r+2-m$.
2. Give each $A$-cycle a letter $h$, each $C$-cycle a letter $f$,
   and each $D$-cycle a letter $g$. Pin one $h$ in every $(A,D)$
   component and one $f$ in every $(C,D)$ component. Require
   $$
                        h_{[i]_A}=g_{[i]_D} f_{[i]_C}
                           \qquad (1\le i\le n)                   \tag{1}
   $$
   to force all letters to one in every group.

Here $[i]_B$ denotes the cycle of $B$ containing $i$. There are
exactly $n$ unpinned letters in step 2. If $n=2r+1$ and $D$ has
just one fixed point, step 1 forces both pairs transitive. Then
(1) coincides with the incidence equations reached by
[leaf elimination for three plane permutations](three-coupled-plane-permutations-in-the-three-step-mother.md#a-nonabelian-leaf-test).
In this double-star test the equations are exact even without
any available leaf.

Equation (1) can also be viewed as a common gradient condition.
On each transposition $i\leftrightarrow Di$ it says
$$
                        h_i^{-1}h_{Di}=f_i^{-1}f_{Di},
$$
where a subscript on $h$ or $f$ abbreviates its cycle name.
The [common-gradient criterion](nonabelian-common-gradients-in-paired-plane-graphs.md)
uses connected charts. We derive the component pins here and
give an additional reduction separating the sites moved by $D$.

## Derivation in the free group

The letters of the double-star presentation are $z_i=z_{ai}$
with one $a$-orbit pinned. Put
$$
                        y_i=z_{u^{-1}i}^{-1}z_i .
$$
Since $v^{-1}=u^{-1}D$, its words are exactly
$$
        y_{Di}=y_i^{-1}\quad(i\ne Di),\qquad
        y_i=1\quad(i=Di).                                        \tag{2}
$$
For a transposition, cyclically rotate the four-letter row to get
$y_i y_{Di}$. A singleton gives just $y_i$.

The possible $y$ from the pinned $z$ are exactly those satisfying
$$
                   W(A;y),\qquad W(C^{-1};y),                    \tag{3}
$$
where $W(B;y)$ sets the product on each forward $B$-cycle to one.
Indeed, give the $a$ arrows label one and the $u$ arrow from $j$
label $y_{uj}$. Their pure and mixed returns reduce to (3), since
$a$ then $u$ acts by $ua=C^{-1}$. By
[plane pair elimination](five-returns-for-directed-walks-in-the-free-mother.md#extracting-the-smaller-group)
these labels are potential differences for unique pinned $z$.
This is an invertible substitution in arbitrary groups.

After (2), the $m$ transpositions give $m$ generators. In (3) the
binary sum of rows in each $(A,D)$ component vanishes for the
first family. The same holds on $(C,D)$ components for the second
family. The dependencies on the listed rows have disjoint
supports. A pass needs
$$
                       m\le r+2-k_A-k_C.
$$
On the other hand
$$
 \begin{aligned}
 c(A)+c(D)+c(AD)&\le n+2k_A,\\
 c(C)+c(D)+c(CD)&\le n+2k_C .
 \end{aligned}
$$
Here $c(AD)=c(v)$ and $CD=a v^{-1}$. Thus $c(AD)+c(CD)=r+2$
by the other given plane pair. Using $c(D)=n-m$ in the sum
gives the reverse inequality. This proves necessity of step 1,
including componentwise equality.

Assume step 1. On $(D,AD)$ put labels $y$ on the $D$ arrows and
one on the others. The mixed word, first $D$ then $AD$, acts by
$A$ with labels $y$. This is a plane pair on every $(A,D)$
component by the first equality. Hence the first family in (3)
together with (2) is equivalent to
$$
                       y_i=t_i^{-1}t_{Di},
             \qquad t\text{ constant on }AD\text{ cycles}.
$$
There is one free left multiplier per component. Similarly use
$(D,C^{-1}D)$ for the second family. This gives
$$
                       y_i=s_i^{-1}s_{Di},
             \qquad s\text{ constant on }DC\text{ cycles}.
$$
The two readings agree if and only if $t_i s_i^{-1}$ is constant
on $D$-cycles. Pinning one potential on each corresponding
component leaves exactly (1) for the **dual** pair $AD,DC$.

Finally interchange $u,v$ in the input and conjugate all three
permutations by $D$. This preserves the double-star test because
it interchanges two colours in the
[original four-colour table](a-double-star-of-four-element-orbits-in-the-free-mother.md#recovering-the-unrestricted-count).
It sends $(A,C,D)$ to $(AD,DC,D)$, since $v=Du$.
The component sets are unchanged, and the two plane equalities
are preserved. Applying the dual calculation to this interchanged
input gives (1) itself. This proves the test with all pins.

## Separating the moving sites

Form the plane bipartite chart on the $A$-cycles and $C$-cycles
with edge $i$ joining its two cycle names. The pair is transitive
because $CA=a$ and $(a,u)$ is transitive. **Erase** the edges fixed
by $D$ and then the isolated vertices. Denote the remaining graph
by $K$. The erased $g$ letters in (1) can always be solved for
individually, and an isolated vertex had its own pin.

A pass forces $D$ to preserve every connected component of $K$.
In fact choose a different group element for each component,
putting it at all the $h$ and $f$ vertices of the component. Then
$h_i f_i^{-1}=1$ at every active site. This solves the unpinned
system. If a pair crosses between components, the two $h$ values
at its ends are different, which cannot be removed by their common
left multiplier. The $f$ pins are independent of these multipliers,
since the transformations on the two types send each $g_i$ to
$p g_i q^{-1}$ for the corresponding choices $p,q$.

Suppose $D$ preserves all components. For each $K_j$ form a
connected bipartite graph $L_j$ as follows.

* Its left vertices are the $(A,D)$ components in $K_j$, and its
  right vertices the $(C,D)$ components.
* Each transposition of $D$ gives one edge with these endpoints.

Thus there is a graph map
$$
                         \pi_j:K_j\longrightarrow L_j
$$
preserving shores and sending exactly two edges to each edge. The
components used here may equivalently be computed with the cyclic
orders restricted to the active slots. Let $m_j=|E(L_j)|$.

**Component criterion.** Subject to step 1 and component preservation,
a pass is equivalent to normal generation of the based free group
of $L_j$ by the projected closed walks of $K_j$, separately for
each $j$. All access paths are allowed. On a pass the map induces
an isomorphism on integral cycle lattices. In particular
$$
  |V(K_j)|-|V(L_j)|=m_j,\qquad
  g_j:=m_j-|V(L_j)|+1=2m_j-|V(K_j)|+1.                            \tag{4}
$$

Indeed orient edges from left to right. An edge label $g$ on $L_j$
satisfies (1) for some $h,f$ exactly when its pullback to $K_j$
is a potential difference, with potentials $h^{-1},f^{-1}$.
This is equivalent to vanishing of the projected closed products.
The two types of multipliers at the vertices of $L_j$ are precisely
changes of these labels at vertices. To be trivial after the pins
is exactly to be a potential difference already on $L_j$.
This proves the group assertion. For the rank claim, normal
generation implies integral surjectivity on cycle lattices. The
source and target ranks summed over $j$ agree by step 1, since each
isolated erased vertex subtracts one from both total vertex counts.
Thus the ranks agree on each component, proving (4) and integral
injectivity. For $g_j=0$ the group assertion is automatic. For
$g_j=1$ integral surjectivity suffices, because the target group
is infinite cyclic.

## Conversely, start with any connected plane chart

The moving-site problem can be used directly as a lower-bound
input. Take a connected bipartite plane map $K$ on $2m$ edges
with rotations $A,C$ and $m\ge1$. Take a fixed-point-free matching
$D$ of its edges. Require

* componentwise planarity of $(A,D),(C,D)$,
* $k_A+k_C=c(A)+c(C)-m$,
* the pinned group test (1), equivalently normal generation in
  the graph $L$ obtained above.

There is no face length restriction on this $K$. These data extend
to a passing double star on at most $4m-1$ names. Erasing the fixed
sites of the resulting $D$ recovers the input. Thus for the
anonymous count $B_m$ of these systems, the double-star bound gives
$$
                     B_m\le\exp(O(m))\sum_{r\le 2m-1} A_r .
$$
Here $A_r$ is the maximum over the two fixed plane pairs in the
double-star test. Conversely, every nonempty moving component in
that test satisfies these three conditions by the component
criterion. In particular bounded exponential growth for $B_m$
would imply an exponential bound for all the original double-star
systems. To see this last implication, fix the original plane chart
and the fixed point mask. For each named $K_j$ a counted anonymous
system identifies with it in at most $|E(K_j)|$ ways, by the
connected rotations. Multiply the bounds over the components.
All the fixed charts, masks and roots together cost only
$\exp(O(n))$.

For the extension, keep the notation $A,C,D$ as sites are added.
Every extra edge is fixed by $D$. A face with $2l$ sides,
$l\ge3$, can be split into a quadrangle and a shorter face by
joining corners three steps apart. This is the operation of
inserting one new slot at the two indicated vertex corners of
opposite colours, also for a nonsimple facial walk. Repeat until
all faces have two or four sides. If there was no digon, create
one by doubling an existing edge on one side. Keep one
digon and add a pendant edge into each other digon, increasing
its boundary length to four. Initially, if $b$ is the number of
digons, $|V(K)|+b\le 2m+2$ by the plane equality and also
$|V(K)|\le 2m+1$. Thus the final vertex count is at most $2m+1$.
The permutation $CA$ has become an involution $a$ with one
fixed point, since a product cycle of length $l$ gives a face of
length $2l$. For the final vertex count $v_0$ the number of sites
is $2v_0-3\le4m-1$.

The two componentwise plane tests persist. New slots at an old
vertex simply give leaves of type $D$ in the respective pair
charts. A new pendant vertex gives one additional isolated pair
component and one additional pin. Hence the equality on $k_A+k_C$
and (1) persist too. Put $u=A,v=DA$. The pair $(a,u)$ is plane
and transitive by construction. The two local plane equalities
and $k_A+k_C=c(A)+c(C)-m$ imply
$$
                      c(v)+c(av^{-1})=c(A)+c(C).
$$
It remains to justify transitivity of $(a,v)$.

Eliminate all $g$ from (1) over the binary field. The resulting
matrix has one row per transposition $i,Di$, with the incidences
of its two ends in the $A$-cycles and in the $C$-cycles, omitting
the pins. It is square and invertible by hypothesis. Suppose
$(AD,DC)$ were disconnected. Take nonconstant binary values $t_i$
constant on its components. Put $y_i=t_i+t_{Di}$. This vector
is zero on fixed sites and constant on each transposition. It
is nonzero somewhere, since otherwise $t$ is invariant under
$D,AD,DC$, hence under $A,C$. As $t_{Di}=t_{Ai}=t_{C^{-1}i}$,
the $y$ sum is zero on each $A$ and $C$ cycle. This contradicts
invertibility of the transpose. So $(AD,DC)$ is transitive, and
conjugation by $D$ identifies its orbit partition with that of
$(a,v)$. The exact test now applies.

## Counting the remaining matchings

Fix $A,C$ and mark which sites are fixed by $D$. For passing
involutions the number of choices is at most
$$
                         \exp(O(n))\prod_j g_j! .                  \tag{5}
$$
Here the $g_j$ can be computed directly from $K$ by (4). The fixed
point mask and the connected plane $A,C$ chart together have
only exponentially many anonymous choices.

To prove (5), at each vertex of $L_j$ retain the corresponding
component of the $A,D$ or $C,D$ chart after dropping fixed sites.
It is a connected plane bipartite map, with degree two at every
$D$ vertex. Its $D$ vertices give the slots for incident edges of
$L_j$. Record such a chart anonymously, rooted to give canonical
names inside it. This takes linear bits in its size by the plane
tree and noncrossing matching encoding in the
[three-chart count](three-coupled-plane-permutations-in-the-three-step-mother.md#how-much-of-the-registration-remains).

Choose a spanning tree of $L_j$. Root it at a vertex and send
the charts in tree order. Mark the parent slot at each nonroot,
the child slots in their canonical order, and the remaining slots
by bitmaps. Attach the child charts at those slots in the recorded
order. This uses only linear bits, including the tree and the
sizes of the successive charts. There remain $g_j$ slots on each
shore. Match them at cost $g_j!$. For every matched pair of slots,
including tree edges, one bit specifies the correspondence of
their two sites. This reconstructs the active $A,C$ rotations and
$D$ jointly on anonymous names. To identify the result with the
given $K_j$, specify one edge image. The connected pair of
restricted rotations then forces the others. The product of these
root costs is at most exponential in $n$. Components are processed
in the fixed order of the named $K_j$, so no component permutation
is charged.

In particular there are only exponentially many passing matchings
if all $K_j$ have bounded cycle rank, or if their total cycle rank
is $O(n/\log(2n))$. For (5) only, a useful further reduction is
to send a subset of the nontree pairs as seeds and reconstruct
the rest from projected face rows.

## Singleton rows in the component count

Use all face walks of the connected plane $K_j$. They are the
cycles of its restricted product $CA$, with both traversals of
each edge accounted for. Count occurrences on $L_j$ modulo two.
Delete the spanning tree columns and any chosen seed columns.
If rows with a single remaining nonzero column can successively
delete all other columns, the cost $g_j!$ in (5) can be replaced
by $s_j!$, where $s_j$ is the number of seeds. The same statement
holds when only part of the rows are used.

In fact the two copies of each $L_j$ edge in $K_j$ give four
traversals in the facial walks. At the two slots to be matched
there are four ports each, two for each copy, distinguishing
arrival and departure. Turns at vertices of $K_j$ are fixed by
the recorded charts. The matching and the correspondence bit
install the four crossings between ports of the paired slots.
Mark the seed slots and send their pairing. For each other pair,
use its singleton witness row at deletion time. On this face
every other still unknown pair occurs evenly. Join the selected
ports at each of its slots locally in pairs. At the target, leave
one selected port free at each slot and join the rest locally.
For installed pairs use the actual crossings. The selected fixed
turns and these joins give a path between the two free ports.
It uses at most the length of the face in fixed turns.

As in the [forward decoder](linear-decoder-for-cubic-parity-pruning.md#witnesses-in-the-original-links),
give each such source a literal path, naming a starting port
and after each fixed turn either a local port, an installed
crossing or a stop. Scan repeatedly, waiting only when a requested
crossing is missing. Local instructions remain literal even after
a crossing there becomes available. Each completed path identifies
its true destination. The earliest outstanding deletion therefore
can always be read. No schedule is sent. Each witness row is used
once, so the total cost of the paths and correspondence bits is
linear. This argument uses only forward deletions and handles
the four occurrences per edge.

[Checks of signed products, component pins and cycle lattices](verify_double_star_incidence.py)
