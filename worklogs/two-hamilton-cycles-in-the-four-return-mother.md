# Two Hamilton cycles in the four-return mother

Use the mother
$$
                G=\langle a,x,y\mid x^2=y^2=1\rangle
                   =\mathbb Z*C_2*C_2 .
$$
Permutations act rightmost first. Count conjugacy classes of
torsion-free subgroups $H$ of index $2m$ satisfying
$$
      H=\langle H\cap g\langle w\rangle g^{-1}:
            g\in G,\quad w\in\{a,ax,ay,ayx\}\rangle .           \tag{1}
$$
Write $A,X,Y$ for the permutations on the cosets, $D=AY$,
$Z=AYA^{-1}$. Impose the following restrictions.

* Both $(X,Y)$ and $(X,Z)$ act transitively.
* All four pairs $(A,D),(AX,DX),(A,X),(D,X)$ act transitively.

Write $L_m$ for this count. Torsion-freeness means $X,Y$ are
fixed-point-free involutions by the free-product normal form.
Thus the first restriction specifies two alternating polygons.
Each acts as a regular dihedral group. The case $m=1$ uses the
two-element image.

For $m_0=6N+V-1$ we have
$$
 S_{N,V}\le C^N\sum_{m_0\le m\le12m_0-11} L_m,\qquad
                         L_m\le48 S_{4m}.                       \tag{2}
$$
In particular these restrictions simultaneously retain the
unrestricted growth question. The four return words themselves
already occur in the [opposite matching construction](four-tetrahedra-per-square-schreier-site.md).
Here the extra restrictions allow a test with only one cyclic
list of signed square equations. A single alternating polygon is
treated in the [dihedral comparison](four-return-families-on-one-fixed-dihedral-polygon.md).

## Numerical form

On $u_i,v_i$ for $i\in\mathbb Z/m$, fix
$$
         X=\prod_i (u_i\,v_i),\qquad
         Y=\prod_i (v_i\,u_{i+1}).
$$
Choose one permutation $A$ of the $2m$ sites. Let $\lambda$ take
both $u_i,v_i$ to $i$, and put
$$
           p_i=\lambda(A v_i),\qquad q_i=\lambda(A u_{i+1}).
$$
Here are all the tests.

1. The unordered edges $\{p_i,q_i\}$ form a single cycle on the
   $m$ indices. Allow the one-loop and two-parallel-edge cases.
2. With $c$ counting cycles, require
   $$
             c(A)+c(AX)+c(AY)+c(AYX)=2m+4 .                     \tag{3}
   $$
3. Pin $z_0=1$. Require the following presentation to give the
   trivial group.
   $$
               z_i z_{p_i}^{-1} z_{i+1} z_{q_i}^{-1}=1
                             \quad(i\in\mathbb Z/m).            \tag{4}
   $$

Each list of ordered edges meeting test 1 has exactly $2^m$ choices
of $A$ by assigning the two occurrences of each index to its two
sites. The remaining simultaneous renaming costs at most $2m$ since
the image of one site determines a permutation commuting with $X,Y$.
Thus unbounded logarithmic rate is equivalent to unbounded rate for
the number of ordered edge lists passing (4) and admitting some
choice for (3). There is no further test on the orders. In particular
we can start with any second Hamilton cycle and any bijection of
the first cycle's edges to the second cycle's edges, choosing which
end of each image is $p_i$. The [simultaneous parity test](choosing-the-two-names-at-each-hamilton-vertex.md)
checks existence of a choice for (3) in quadratic time. The
[switch bound](two-spanning-trees-after-switching-the-four-return-action.md#rows-with-a-common-endpoint)
gives at most $C^m m^{2k}$ passing classes if only $k$ rows
have disjoint input and output edges.

### From first returns to the three tests

Use the [six-word criterion](a-single-imprimitive-target-for-sphere-triangulations.md#counting-on-one-block-with-six-words)
on the four matching coordinates $(1,A,D,X)$. In the free group on
the three nonidentity entries make the basis change $y=a^{-1}d$.
The two differences $x,y$ have first returns exactly their squares
with all access paths. Killing those gives the stabilizer in $G$.
The remaining four first returns are precisely (1) up to cyclic
rotation or inversion, using $x=x^{-1}$. This proves the upper
estimate on $L_m$ in (2), with the [48 readings](fixed-closed-manifold-groups-in-the-six-return-count.md#uniform-recovery-cost)
for the colours and shore. The named coordinates recover $Y$.

The stabilizer before (1) is free of rank $2m+1$. Its Schreier graph
uses $2m$ directed $a$ arrows and $m$ undirected edges for each
involution, since the squares have been filled. The four return
families have the same total binary row sum individually. Each
uses every $a$ arrow once and every involution edge it uses twice.
Hence there are at least three independent row dependencies.
Equation (1) forces the sum in (3) to be at least $2m+4$.

For each of the four transitive pairs in the second restriction
the cycle inequality gives a sum of at most $m+2$ on the
corresponding two entries among $A,D,AX,DX$. For example $A,D$
differ by the matching $Y$ and $A,AX$ by $X$. Hence all four
sums are $m+2$ and (3) follows. In particular $(A,D,X)$ is a
[balanced triple](minimum-crossing-rank-in-the-modular-mother.md#balancing-the-input),
with all three pairs compatible.

The [free-involution presentation](one-free-involution-in-the-flag-mother.md)
uses potentials on the $A,D$ cycles. Give the bipartite graph of these
cycles the rotations $A,D^{-1}$ with one edge per site. Each edge
label $l_i$ is a difference of its two endpoint potentials, with
$l_{Xi}=l_i$ and one label pinned. The graph is connected and plane by
compatibility. Its circuits, turning to the next incident edge at
each arrival, have alternating site lists
$$
                         i,\ A i,\ Y i,\ A Y i .
$$
Indeed the two-step return at the first shore is $D^{-1}A=Y$.
The corresponding alternating products are exactly the conditions
for integrating the labels to potentials, by spanning tree and
dual tree elimination. Pinning the label at one site allows both
endpoint potentials there to be normalized to 1. This is the
[square test](double-quadrangulations-and-the-two-wheel-pairing-systems.md#the-square-test-on-opposite-corners)
in the convention $l_i=b_i a_i^{-1}$, with potentials $a_i$ on the $A$ shore
and $b_i$ on the $D$ shore. Taking the input site to be $v_j$ in the
numerical polygon and $l_i=z_{\lambda(i)}$ gives (4). The second
polygon is exactly test 1 by contraction of $X$.

### Why test 3 supplies the joint transitivity conditions

For the converse suppose (4) passes. Work additively over the
binary field. Any function constant on the orbits of $(A,X)$ solves
the equations before pinning. The same holds for $(D,X)$ since
$D$ exchanges the two targets of $A$ on each $Y$ pair. Thus both
pairs act transitively.

The $m$ binary rows of (4) have rank $m-1$ before pinning. For any
orbit of $(A,Y)$ sum the rows over its $Y$ pairs. Every site in
that orbit occurs once as an input and once as a target. Thus
each orbit gives a dependency and there is only one. This gives
transitivity of $(A,Y)$, equivalently of $(A,D)$. Replace $A$ by
$AX$ and $Y$ by $XYX$. Taking the new input site $Xi$ gives the
same row since $l_{Xi}=l_i$. This proves transitivity of $(AX,DX)$
as well. Now (3) forces all four pair equalities. The square
substitution reverses, giving (1) and proving the numerical test.

## A reversible split of one permutation cycle

We prove the first inequality of (2). Begin with the balanced
triple on $2m_0$ sites from the
[tree reduction](minimum-crossing-rank-in-the-modular-mother.md#balancing-the-input).
Until all faces have length four only $X$ must be a matching.
Use rotations $A,D^{-1}$ on the two shores.
A corner is named by the site on which one arrives, before
taking the successor. A circuit of corners is a face.
Initially there are $m_0$ faces, of total length $4m_0$.
Use corner occurrences, including repeated visits to one vertex.

Denote the rotation on the shore to split by $p$, the other by $q$.
Choose corners $a,b$ at one $p$ vertex on distinct faces $F_0,F_1$
respectively. Choose a $q$ corner $z$ on $F_0$. Add a new $X$ pair
$u,v$. Change these steps, with old successors on the right.

| Shore | New steps |
|---|---|
| $p$ | $a\to u\to p b,\quad b\to v\to p a$ |
| $q$ | $z\to v\to u\to qz$ |

Names on opposite shores may coincide. The $p$ vertex splits in
two and the $q$ vertices are unchanged. The new equation on $u,v$
identifies the two new vertex potentials exactly, since the other
shore gives them the same potential. This recovers every old
equation with the original order of factors. A solution before
the step extends uniquely after the step, up to the same two
normalizations.

In the pair $(p,X)$ the new edge joins the two parts, and contracting
it restores the old rotation. In $(q,X)$ the new edge gives adjacent
ends at one vertex. Thus transitivity and the plane equalities persist
in both pairs. Equivalently the number of circuits is unchanged on
the split side and increases by one on the other. Inverting a
rotation has no effect on this test since $X$ is involutive.

For $(p,q)$ the old $F_1$ gains two steps through $v,u$.
If the forward distance on $F_0$ from $a$ to $z$ is $r$, its two
new faces have lengths
$$
                       r+1,\qquad |F_0|-r+1 .                   \tag{5}
$$
Indeed $a$ continues through $u$ to the old continuation of $z$,
and $z$ continues through $v$ to the old continuation of $a$.
The graph remains connected since both parts are joined through the
opposite vertex at $z$. The extra face and vertex preserve the plane
equality with two new sites. Balance persists at every step.

## Making the relative permutation a matching

Choose one $A$ cycle as a distinguished vertex. While some face
misses it, take an edge separating a face $F_0$ meeting it from a
face $F_1$ missing it. Such an edge exists because crossing edges
and following face steps reaches every corner of a connected
rotation system. At the $D^{-1}$ end of the edge take the two
corners bordering it on $F_0,F_1$. Use the split with those
corners and with $z$ at the distinguished vertex on $F_0$.
Both new faces replacing $F_0$ and the enlarged $F_1$ now meet
the distinguished vertex. The number of missed faces drops by one.
After at most $m_0-1$ splits every face meets it.

Now require just that every face of length different from four
meets the distinguished vertex. The average length is four. So
unless finished, both digons and longer faces of length at least
six occur. In the distinguished rotation, ignoring corners on
quadrangles, choose consecutive $a,b$ with $a$ on a long face and
$b$ on a digon. Split this rotation using $z$ three steps forward
from $a$ on the long face. Equation (5) replaces that face by
a quadrangle and a face two steps shorter. The digon becomes a
quadrangle. Keep the vertex containing $a$, since the shortened
face contains $a$ and the old open sector from $a$ to $b$ lost
from that vertex contained no unbalanced corner.

Each such split removes exactly one digon. There were at most
$2m_0-2$ digons after the first phase, since there were at most
$2m_0-1$ faces of average length four. Thus the result has
$n\le4m_0-3$ pairs, every face a quadrangle. This is precisely
the condition that $Y=A^{-1}D$ be a fixed-point-free involution.

## Joining two alternating components while preserving the other partition

Opposite corners on the two shores are paired respectively by
$Y$ and $Z=AYA^{-1}$. Suppose $X,Y$ have several joint orbits.
Some $A$ cycle contains sites $a,b$ of different orbits since
$(A,X)$ is transitive. The next two steps return to quadrangles.

1. Split on the $A$ shore with corners $a,b$ and opposite corner
   $A(Ya)$. Call the new pair $u,v$. The digon has corners $a,u$,
   and the hexagon, starting on the first shore, is
   $b,v,u,Ab,Yb,A(Yb)$.
2. Split on the $D^{-1}$ shore with corners $v,u$ and opposite
   corner $Yb$. Call the new pair $r,s$. The distance is three,
   so the digon and hexagon become three quadrangles.

The affected opposite pairs before and after are as follows.
All names on the right except the new sites use the old
permutations. Parentheses denote unordered pairs.

| Shore | Before | After |
|---|---|---|
| First | $(a,Ya),(b,Yb)$ | $(a,s),(r,b),(u,Yb),(v,Ya)$ |
| Second | $(Aa,AYa),(Ab,AYb)$ | $(u,r),(v,AYb),(Ab,s),(Aa,AYa)$ |

These lists follow by reading every second corner of the four
resulting quadrangles, including the unchanged part of the
first split. The table applies even if the same site occurs on
both shores in the selected faces.

With $X$ extended by $(u,v),(r,s)$ the first line effectively
pairs $a$ to $b$ and $Ya$ to $Yb$. It joins exactly the chosen
two components. In the second line the path
$Ab,s,r,u,v,AYb$ replaces a single old pair. No components merge
or split on that shore. Interchanging the shores exchanges
$Y,Z$ since both are involutions. Thus after connecting $(X,Y)$
we can connect $(X,Z)$ as well.

### Size and inverse

Before these mergers, a binary function constant on $X,Y,Z$
orbits satisfies every square relation, since the two opposite
pairs in each square have equal weights. The square test applies
before either polygon is connected, by the same potential proof
with one label per $X$ pair. Thus $X,Y,Z$ act transitively.
In the $n$-dimensional space of functions on $X$ pairs, the
subspaces constant on $(X,Y)$ and $(X,Z)$ orbits intersect just
in the constants. Their dimensions sum to at most $n+1$.
There are at most $n-1$ mergers costing two pairs each, for a
final size
$$
                    m\le 3n-2\le12m_0-11 .
$$

Give each $X$ pair one of three tags, original, split on the
first shore or split on the second. The tags alone recover the
balanced input. For each rotation, on reaching an added site
cross to its partner before continuing if it was a split on
this shore, and otherwise skip it in the rotation. Keep just
the original sites. For one insertion this is the inverse of the
displayed table. For a sequence of insertions one can first
shortcut the two most recent added sites in this walk, which
restores exactly the preceding walk. Induction proves the reading
without storing the order. The output determines $D=AY$, and
$X$ restricts to the old matching. Thus the tags cost at most
$3^m$, proving the first inequality of (2) with the balancing
bound.

In the [two full orders](one-matching-in-two-full-schreier-orders.md)
this also forces $P^{-1}QX$ to be a matching and $P^{-1}Q$ to
have exactly two cycles, both of length $m$. Indeed $P^{-1}QX=RYR$
and $R$ commutes with $X$, so the two matchings form a single
alternating polygon.

[Split, merger and inverse checks](verify_quadrangulate_matching.py) ·
[Four returns and signed squares](verify_two_hamilton_returns.py)
