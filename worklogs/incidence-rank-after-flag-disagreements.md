# Incidence rank after flag disagreements

Use the [two incidence graphs and disagreement theorem](disagreement-cycles-of-extensions-in-the-flag-mother.md)
for the mother
$$
 \Gamma=\langle a,b,t\mid a^3=b^3=(ab)^2=t^2=(at)^2=1\rangle,
 \qquad u=ab,\quad v=at,\quad p=uv=b^{-1}t .
$$
Take a transitive action on $12N$ names with free restrictions to
the two factors and with the return matrix $M$ surjective onto the
binary cycle space of $Q$. As there, $Q$ has $N$ vertices (the
$A_4$ packets) and $2N$ edges (the $S_3$ packets, called rows).
The edges of $P$ are the alternating $u,v$ circuits. Each $v$-pair
is a slot of a row, labelled by its edge of $P$. Use all three
slots with multiplicity. Both $P$ and $Q$ are connected.

Let $I$ be edges of $P$ whose $u$-pairings are given. Assume that
**no row has exactly two supplied slots**. One may add a forced
third slot until this holds. All quantities below use the resulting
set $I$, including its cycle rank $k=\beta(I)$. Write
$\beta(G)=|E(G)|-|V(G)|+c(G)$ with $c$ the component count.
Isolated vertices are allowed.

Call a row active, binary or supplied according as it has zero,
one or three slots in $I$. Write $Q_0$ for the subgraph of active
rows. Below we omit its isolated vertices. A graph $J$ will
record how the components of $Q_0$ meet the classes linked by
binary rows, and a graph $K$ will record the supplied rows. We prove
$$
                    \beta(J)+\beta(K)\le k-r_I,                    \tag{1}
$$
where $r_I$ is the restricted pairing rank in the disagreement
theorem. In particular both graphs are forests for a forest $I$.
When $I$ connects $P$, the components of $Q_0$ consisting entirely
of degree-two packets add at most $\beta(J)$ further pair
specifications after the other components have been accounted for.

## Packet counts and the graph of binary rows

Model each $A_4$ packet by four abstract letters. Its four
$a$-orbits are the triples of letters, one per omitted letter.
The $u$-pairs join each two orbits once, so label each such pair
by the two letters common to those orbits. Indeed the three
$u$-images of the three names in one orbit lie in three distinct
other orbits by the regular action and
$\langle a\rangle\cap u\langle a\rangle u^{-1}=1$.
The three pairs on any triple give exactly the three slot labels
of the corresponding row at this packet end.

Declare two letters equivalent when equal or when their pair
has label in $I$. Transitivity follows from the exclusion of
two supplied slots on a triple. Denote the five packet counts by
the symbols in the table.

| Count | Block sizes | Active ends | Binary ends | Supplied ends |
|---|---|---:|---:|---:|
| $A$ | $1,1,1,1$ | 4 | 0 | 0 |
| $B$ | $2,1,1$ | 2 | 2 | 0 |
| $C_{22}$ | $2,2$ | 0 | 4 | 0 |
| $C_{31}$ | $3,1$ | 0 | 3 | 1 |
| $D$ | $4$ | 0 | 0 | 4 |

Put $q=c(Q_0)$. Thus $\beta(Q_0)=A+q$. Form a multigraph $L$
on the $m$ edges of $P$ outside $I$, joining the two unsupplied
slots of every binary row by one edge. Keep loops. Its components
are the **classes**. Their number $d$ is the dimension of the
space of edge values zero on $I$ with $Mz$ supported on $Q_0$,
since a binary row just equates two values. Let $c_I$ count
components of $I$ on the whole vertex set of $P$. Then
$$
 \begin{aligned}
 m &= N+c_I-k, &
 |E(L)|&=B+2C_{22}+\tfrac32 C_{31},\\
 d &= c_I-1 + A+q-r_I, &
 \beta(L)&=|E(L)|-m+d .                                      \tag{2}
 \end{aligned}
$$
Here $|E(P)|=N+|V(P)|$ by the return rank hypothesis. To recall
the rank correction, for cycles $x$ on $I$ and $y$ on $Q_0$
pair $x$ with $y$ by $x^{\mathsf T}z$ for $Mz=y$. The ambiguity
in $z$ is a cut of $P$. It can make $z$ vanish on $I$ precisely
when $y$ pairs to zero against every $x$, since a cut on $I$
extends to $P$. This gives the formula for $d$ with $r_I$ the
rank of that pairing, including the $c_I-1$ cuts vanishing on $I$.

## Alternating walks and two graphs

On the names belonging to unsupplied edges of $P$ keep $u$.
Define a second matching $w$. At active rows keep the three
$v$-pairs. At binary rows join the two unsupplied names **at
each end separately**, giving two local pairs. Decompose $u,w$
into alternating circuits, including circuits of two coinciding
pairs. Write $s$ for their number. A circuit uses only one
class of $L$, since a local pair crosses the corresponding
edge of $L$ and all other steps preserve the label.

We have
$$
                              s\le d+\beta(L).                    \tag{3}
$$
Project a circuit to the binary edge vector on $L$ by counting
its local pairs. This is a circulation, as it comes from a
closed walk after stationary steps are suppressed. A subset of
circuits sums to zero exactly when at each binary row it uses
both local pairs or neither. In that case its names are closed
under the original $v$ as well as $u$, hence contain complete
original labels. They are closed across the binary joins, so
form a union of entire classes. Conversely any such union gives
zero. There are exactly $d$ independent relations, one per class.

At a $B$ packet the two active triples are connected by three
routes. One uses the $u$-pair of their common two letters. The
other two each use a local pair in a binary triple between two
$u$ steps. Thus a walk entering by an active row leaves by the
other active end. At a $C_{22}$ packet all four unsupplied
letter pairs form one local circuit, since the binary triples
join them around a square. At $C_{31}$ the three unsupplied
pairs similarly give one circuit around a triangle. These are
all the circuits missing active rows.

Define $J$ with the $q$ components of $Q_0$ on one side and
the $d$ classes on the other. Each circuit using an active row
gives **one edge** between its component and class. This is
well defined since its only steps between packets use active rows.
Keep all parallel edges. Thus
$$
                 \beta(J)=s-C_{22}-C_{31}-q-d+c(J).              \tag{4}
$$
In a component of $Q_0$ consisting only of $B$ packets, the
three routes at each step permute the three slots after one
circuit of that component. The edges of $J$ here correspond to
cycles of this permutation. In particular every distinct class
appearing in a row there gives at least one incident edge of $J$.
We do not need the permutation to be the identity.

Assign each $A,B$ packet to the component of $J$ containing its
$Q_0$ component. Every unsupplied label there has its class in
that same component by the local routes. Assign each $C$ packet
to the component of its single class. Each active or binary row
has both ends assigned to the same component of $J$. Every
component of $J$ occurs, including an isolated class, since
every class has some unsupplied name. Form $K$ by identifying
the packets assigned to each component of $J$, keeping each
$D$ packet separately and retaining just the supplied rows as
edges. This graph is connected by connectivity of $Q$. Hence
$$
             \beta(K)=\tfrac12 C_{31}+D-c(J)+1 .                 \tag{5}
$$
Substituting (2), (4), (5) and
$A+B+C_{22}+C_{31}+D=N$ gives the identity
$$
           \beta(J)+\beta(K)+\big(d+\beta(L)-s\big)=k-r_I .
$$
Now (3) proves (1).

**Forced pairings need no allowance in the bound on $J$.** Let
$I_*$ be the initial set, enlarged to $I$ by successively adding
the last slot in a row with two supplied slots. Restrict $M$ to
the rows now supplied in full. Each column there is a circulation
on $K$. Indeed summing the original circulation equations over
each packet group cancels every omitted row, since its two ends
are in the same group. The successive forcing rows on the newly
added columns form a triangular minor with diagonal ones. Each
such row uses its own new edge once and no later edge. Consequently
$$
     |I|-|I_*|\le\beta(K),\qquad
     \beta(J)\le\beta(I_*)-r_I .                                \tag{6}
$$
The second bound follows from (1), since each added edge raises
cycle rank by at most one. Agreement on $I_*$ forces agreement on
$I$ by the two-slot rule in the disagreement theorem.

## Eliminating components with only degree-two packets

Suppose $I$ connects $P$. Let $q_A$ count the components of
$Q_0$ meeting an $A$ packet. For fixed numbered $b,t$ and given
pairings on $I_*$, the number of passing extensions with
$A+q_A+\beta(J)\le h$ is at most
$$
                               2^{O(N)}h! .                       \tag{7}
$$
All graphs and choices may depend on the reference extension.
The record uses one pair of $p$-cycles with offset per specified
class, as in the disagreement count.

First handle every class $X$ for which some active row has all
three slots in $X$. One true pairing in each such class can be
recorded at **linear total cost**. Choose one such row with
raw labels $e_1,e_2,e_3$, and add the binary rows on a simple
path in $L$ from $e_2$ to $e_3$, empty if these coincide.
Only $e_1$ has odd unsupplied multiplicity. In each chosen row
take one of the two $a$-cycles, read as three successive
$b^{-1},u$ steps. Keep the $b^{-1}$ links and the supplied $u$
steps. Leave one unsupplied occurrence of $e_1$ with its two
ends free. Pair all other unsupplied occurrences by equal raw
label. For each such pair of occurrences join their ends within
the two $p$-cycles of that label, using powers of $p$. This is possible
because each $u$ step has one end on each cycle.

On separate copies of the links, before expanding the powers
of $p$, the only two loose ends are those of the designated
$u$ step. Hence there is a path between them. Give the start by
a bitmap on names and the path by a literal word in $b^{\pm1}$,
$p^{\pm1}$ and supplied $u$ steps. Its endpoint specifies the
true mate. In comparing two completions, every supplied step
on this literal path agrees by the two-slot rule, even when only
$I_*$ was recorded. Each raw label occurs at most five times among the
unsupplied slots used for its class, by simplicity of the path
in $L$. Thus the total length of the powers is at most a constant
times the sum of the $p$-cycle lengths, since the classes are
disjoint. The other steps are linear as well. No path in $L$
or list of rows is sent.

Now restrict $M$ to functions constant on each class and zero on
$I$, with one variable per class. On the active rows the resulting
matrix has column rank $d$, since the kernel would be a cut
vanishing on a connected spanning set. Among its rows take those
in components consisting only of $B$ packets. Their rank is at
least $d-(A+q_A)$, since the other components support a circulation
space of dimension $A+q_A$. Keep a column basis for this submatrix
and specify one pairing for each omitted class. Also choose a
spanning forest of $J$ and specify each class meeting a nonforest
edge. This last step uses at most $\beta(J)$ more pairings.

For two extensions with the same record, disagreement is constant
on classes and zero on all the specified classes, including the
ones recovered by literal words. Suppose the set $F$ of classes
with disagreement is nonempty. The rows in any one component of
only $B$ packets have the same multiset of classes by the three
local routes. Let $t_0$ count these components whose common row
over $\mathbb F_2$ is nonzero on the columns in $F$. The column basis property
gives $t_0\ge |F|$. In each such component there are at least
two **distinct** classes in $F$. One changed slot is impossible
by the disagreement theorem, two equal changed slots would give
a zero restriction, and three equal slots were handled by the
literal words. The subgraph of $J$ on these $t_0$ components and
$F$ therefore has at least $2t_0$ edges. It is a forest by the
nonforest prescriptions, so it has fewer than $t_0+|F|$ edges,
a contradiction.

The bitmap, pairing and offset count in the disagreement theorem
now gives (7). In particular, when all active packets have degree
two in $Q_0$, a connected spanning $I_*$ of cycle rank $k_*$ leaves
at most $2^{O(N)}(k_*)!$ possibilities, regardless of the number of
degree-two circuits. For general $I$ the term $A+q_A$ still
requires control.

[Checks of the incidence identity, forced closure and degree-two elimination](verify_flag_disagreement_incidence.py)
