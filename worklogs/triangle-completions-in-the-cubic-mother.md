# Completing coset arrows in the cubic mother

Use the [index-six subgroup of $\Lambda=S_3*_{C_2}S_3$](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md).
Fix $Y,Z$ and a nonempty family $\mathcal F$ of permutations on $n$ names with
$$
                   K^2=YKZ,\qquad \langle K,Z\rangle\text{ transitive}.
$$
Use rightmost-first composition. Passing means that the native group
$G_K=\langle x_i\mid x_i x_{Ki}=x_{Zi}\rangle$ is trivial.
In particular the binary matrix $T_K$ with rows $(i,Ki,Zi)$,
counting occurrences modulo two, is invertible on a pass.

Here are bounds on **named** extensions. They can use any fixed
superset of the actual triangles as a dictionary. The dictionary,
like the coefficients, is common to the family. All record costs
below are in bits.

## Three roles for the same arrow

For each $K,i$ take the triangle
$$
                (i\to u,\quad u\to v,\quad Zi\to Y^{-1}v),
               \qquad u=Ki,\quad v=K^2i.                          \tag{1}
$$
Let $d_r(e)$ count distinct dictionary triangles having arrow $e$
in role $r=1,2,3$. A dictionary of all observed triangles uses only
the family being counted. One can instead start with all possible
$i,u,v$ and prune by algebraic constraints below.

On the actual $K$ make the bipartite multigraph of its $n$ arrows
and $n$ triangles, with the three incidences in (1). Give each incidence
the cost $\lceil\log_2 d_r(e)\rceil$. Let $p_K$ be the least cost
of a perfect matching. One exists by taking any single role throughout.

**Triangle bound.** We have
$$
            \log_2|\mathcal F|\le O(n)+\max_K p_K.                \tag{2}
$$
To see this, assign each triangle to its matched arrow. Draw directed
arcs from that owner to the other two occurrences. Every vertex has
indegree two and outdegree two, even with repeated occurrences.
The underlying graph is connected, since within each triple $i,Ki,Zi$
all three sources communicate without orientations. Hence it is
strongly connected. Indeed the vertices reachable from one vertex
have no arcs leaving, hence by balance none entering.

Send the role of each arrow at its own triangle in source order
and the value of $K$ at one fixed name. Queue each new arrow once.
On processing an arrow its role is known, so one dictionary index
recovers the whole triangle and gives two more arrows. Process in a
fixed queue order. This reaches the whole action and costs at most
$p_K$ further bits. If another occurrence is already known and its
role specified, the third is forced. A constant-size flag per query
suffices to say whether the index can be omitted, since the known
arrow gives one endpoint of each of the other two arrows.

### A bound using the remaining binary ranks

For $l\ge1$ let $H_l(K)$ be the matrix of $T_K$ keeping only
occurrences with cost **at least** $l$, then reducing modulo two.
If $T_K$ is invertible,
$$
                p_K\le\sum_{l\ge1}\operatorname{rank}H_l(K).      \tag{3}
$$
In particular, if the remaining ranks above some fixed cost
are uniformly $O(n/\log(2n))$, the count is exponential.
There are only $\lceil\log_2 n\rceil$ levels. When no row repeats
a source, it suffices to check the first of these ranks up to a
factor of three. A row basis covers the nonzero columns and each
basis row covers at most three. With repetitions two occurrences
may cancel at one level but separate later.

Here are details of (3). Write $c_{ij}$ for incidence costs with
triangle index $i$ and arrow index $j$, using the least in case of
repetition. Relabel to make a minimum matching diagonal. There
exist integers $u_i,v_j$ with $u_i-v_j\le c_{ij}$ at every incidence,
with equality on the diagonal. Indeed put an arc $j\to i$ of length
$c_{ij}-c_{ii}$ at each incidence. A negative simple cycle would
give a cheaper matching. Take $v_i$ to be shortest distances from
an additional source joined to every vertex by a zero arc, and
$u_i=v_i+c_{ii}$.

Order rows by decreasing $u$ and columns by increasing $v$. For
any binary matrix in these orders take the ranks of its northwest
rectangles. In a given row the increase in rank from adding that
row is either zero or one and is nondecreasing with the number of
columns, since independence persists on extending the rows.
Mark the first column where it becomes one, if any. The marks
in each rectangle count its rank by telescoping. There is at most
one per column by considering all rows, and the marks form a
permutation for an invertible square matrix.

For any mark of $T_K$ with $u_i-v_j\ge l$, every incidence in the
whole northwest rectangle ending there costs at least $l$. Thus
the mark is also present in $H_l(K)$. Summing over $l$ counts
at least the sum of the positive parts of $u_i-v_j$ at the marks
of $T_K$. The signed sum there is $\sum_i u_i-\sum_j v_j=p_K$,
proving (3). The marks need not themselves be nonzero entries.

### One supplied arrow per missing triangle

A partial matching missing $r$ triangles leaves $r$ unmatched arrows.
If $T_K$ is invertible, a matching of cost at most $a$ per matched
occurrence suffices for the bound
$$
             \log_2|\mathcal F|\le O(n)+na+\log_2(r!).            \tag{4}
$$
Here $r$ can be a uniform upper bound. More precisely the $na$ term
can be replaced by the maximum total cost of the chosen matchings.
A nonzero minor after retaining the low-cost occurrences gives
one such matching.

Again direct arcs from the owner of each matched triangle to its
other two occurrences. Take the strongly connected components in
the resulting digraph of arrows. For each component $W$ take the
block of $T_K$ on its owned triangles and its columns. Call it
deficient if it has rank less than $|W|$. Otherwise it is square
and invertible, since a component can own at most $|W|$ triangles.

Select the deficient components having no strict deficient ancestor
in the acyclic graph of components. Let $I$ consist of these and
all their ancestors. The selected components are sinks within $I$.
Each strict ancestor has an invertible diagonal block. No matched
triangle owned outside $I$ touches any variable in $I$, by closure
under predecessors.

There are at most $r$ selected components. Indeed on the columns
in $I$, first assign arbitrary vectors in the kernels of their
selected blocks, independently. Solve for the strict ancestor
variables in reverse topological order, possible by invertibility
on each block. Extend by zero off $I$. These vectors solve every
matched row and have dimension at least the number of selected
components. The $r$ unmatched rows must kill this space, proving
the claim.

Supply one arrow per selected component by giving two bitmaps of
sources and targets and the bijection between them. This costs
$O(n)+\log_2(r!)$ bits. Propagation along owned triangles reaches
every descendant, including every deficient component.

All remaining components have invertible blocks. Take them in
reverse topological order. In each $W$ select one arrow $s\to Ks$.
A binary sum of at most $|W|$ of its owned triangles isolates $s$
on $W$, and all other nonzero variables of the sum are already
installed. The [Schreier path identity](recovering-the-cubic-extension-by-schreier-paths.md#an-adaptive-row-bound)
therefore gives a word of length at most $5|W|$ from $s$ to $Ks$
using $Y,Z$, installed arrows and their inverses. Explicitly, in
each selected triangle add the edges $i\to Zi$ and
$Y^{-1}v\to v$. Their binary boundary is the sum of the boundaries
of the three arrows in (1). Add the installed arrows having odd
coefficient in the sum. The only boundary left is that of the
desired arrow, so a path exists, with the empty path allowed
for a loop. After this one read, propagation recovers all of $W$.

The path words cost $O(n)$ bits since the components are disjoint.
Write them at their sources with end markers. Mark the owner roles
at all names, using a separate mark for unmatched arrows. Repeatedly
take an available word read or the next unprocessed known owner
in a fixed order. A word waits if it requires a missing arrow.
An owner consumes its dictionary index using the length determined
by the already known arrow and role. The encoder uses this same
order to write the indices. Every completed read is correct, and
the component order proves that no proper partial result can stall.
No decomposition or order has to be transmitted.

## A dictionary from the stabilizer quotient

Fix a reference $Q$ satisfying the square and let $\pi=Q^{-1}K$.
Use $j=\pi i$, $k=Z^{-1}\pi Zi$. The square at $Q$ and $K$ gives
$$
                        \pi Qj=Qk.
$$
Thus in relative coordinates the three arrows of (1) are
$$
             (i,j),\qquad (Qj,Qk),\qquad (Zi,Zk).                \tag{5}
$$
Start with any common set $E$ of allowed relative arrows. Include
the triples with all three arrows in $E$, discarding any incompatible
with a partial permutation. Take a letter $h_{ab}$ for each allowed
arrow, with diagonal letters set to one. Use the relations
$$
                  h_{ij}\, h_{Qj,Qk}=h_{Zi,Zk}                   \tag{6}
$$
for all retained triples. Every assignment satisfying these relations
in any group is trivial on every arrow of a passing $K$. Indeed
$x_i=h_{i,\pi i}$ satisfies $x_i x_{Ki}=x_{Zi}$. Thus any arrow
nontrivial in the presentation (6) can be deleted, along with
all its triangles. The argument can be repeated on the smaller
dictionary. No decision procedure for general groups is needed
for the counting statement.

There is a finite version using every solution over $\mathbb F_2$
at once. Delete all coordinates not identically zero on the solution
space, recompute and repeat until stable. This also works when the
test on $K$ is just binary invertibility. In particular suppose binary
strings distinguish all names and on every nonconstant allowed
triangle the earliest bit differing on any of the three arrows
differs on exactly two. At the earliest remaining differing bit
give each arrow the difference of the two endpoint bits. This is
a solution of (6) in additive notation. Each pass of this kind
deletes all arrows differing at that bit, eventually leaving only
the diagonal. The linear version does not require that the values
on arrows be differences of labels.

If $C$ is a colouring preserved by all relative permutations, put
$A_i=C_i,\ B_i=C_{Qi},\ D_i=C_{Zi}$. One choice of $E$ is all
pairs of the same colour. The row at $(i,j,k)$ needs
$$
               A_i=A_j,\qquad B_j=B_k,\qquad D_i=D_k.            \tag{7}
$$
A specified first, second or third arrow determines respectively
$(i,j),(j,k),(i,k)$. The missing name therefore lies in a single
cell of $(B,D),(A,D),(A,B)$ respectively. The three cell sizes
bound the three dictionary degrees separately. For instance one
may take as $C$ the orbits of the subgroup generated by all
$Q^{-1}K$ in the family. One can use the remaining triangles after
(6) for the finer estimates (2)–(4).

## Disjoint choices when $Y$ is an involution

Suppose $Y^2=1$ and $Z$ has no fixed point, as in the
[universal symmetric coefficient problem](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md).
Put $m=|\operatorname{supp}Y|$. For each name $u$ put
$$
                P(u)=(C_{Q^{-1}u}, C_u).
$$
Then
$$
 |\mathcal F|\le 2^{O(n)}
     \max_J\ \prod_{p}|J\cap P^{-1}(p)|! ,                       \tag{8}
$$
where $|J|\le\lfloor m/4\rfloor$ and the pairs
$\{Z^{-1}u,u\}$ for $u\in J$ are disjoint. In particular, even
when the relative orbits have unbounded size, bounded overlaps
between those orbits and their $Q$-translates give an exponential
bound. The same follows if the log of the product is $O(n)$
uniformly for the indicated sets $J$.

Use only the third role in (1). Write $M=Z^{-1}K$, an involution
with $Y=(KZ)M(KZ)^{-1}$, so it moves $m$ names. Every time an
arrow $s\to t$ is installed, install the entire pair
$s\leftrightarrow Z^{-1}t$ of $M$. Give the fixed sets of $M$ and
$K$ by bitmaps and install all corresponding arrows before starting
the queue. Use one starting arrow as before.

In processing the third arrow we know $i$ and $v$ and need the
middle name $u$. If the image of $i$ or the preimage of $v$ is
installed, $u$ is determined. Otherwise the two pairs
$$
               i\leftrightarrow Z^{-1}u,\qquad
               u\leftrightarrow Z^{-1}v
$$
are new and nontrivial. They are distinct. Equality would mean
$i=u$ or $Z^{-1}u=u$. The first would already have been installed
and the second is excluded by hypothesis. Thus this choice uses
four new moved names.

Mark by a bitmap the set $J$ of middles at these choices. They
satisfy the restrictions in (8). At every such step both $i$
and $k=Q^{-1}Y^{-1}v$ are known, so (7) gives the required cell
$P(u)=(C_i,C_{Qk})$. Supply the order of the marked middles in
each cell. The decoder knows which cell to read next. This proves
(8) without sending a query order or a list of triangles.

With one colour this recovers the $m/4$ leading coefficient of
the [entropy bound](one-sided-entropy-of-relative-cubic-trades.md).
It does not force the product in (8) to be exponential for
arbitrary passing families. A superexponential family must retain
large overlaps even on sets of disjoint $Z$ edges, and by (3)
must include actions with an unbounded sum of the remaining ranks
per name.

[Checks of propagation, weighted matchings, binary deletions and the middle-name record](verify_cubic_triangle_completions.py)

## Necessary ambiguity on a large family

There is a probabilistic strengthening of (4). Take $K$ uniform in
any family $\mathcal F$ with binary invertibility, and write
$f=n^{-1}\log_2|\mathcal F|$. Given an actual arrow $e$ in a role
$r$, let $p$ be the conditional probability of its actual triangle
given that arrow, in this family. The conditioning makes sense
since an arrow has exactly one triangle at each role. For
$f$ tending to infinity, all but a fraction at most $2^{-nf/4}$
of the roots have the following property.

There are a set $U$ of arrows and a set $V$ of triangles in the
root with
$$
 |U|+|V|-n\ \ge\ \frac{nf}{4\log_2 n}.
$$
Every incidence between $U$ and $V$ has $p\le 2^{-f/4}$.
Moreover $T_K[V,U]$ has binary rank at least $|U|+|V|-n$.
So this obstruction involves a full-rank minor of simultaneous
low-probability completions. The statement concerns marginal
conditional probabilities, without an independence assertion.

Indeed set $a=\lceil f/4\rceil$. Keep as cheap exactly the
incidences with conditional probability greater than $2^{-a}$.
There are at most $2^a$ such choices given any arrow and role,
so they have a common $a$-bit index. Apply the proof of (4)
using these lists to roots with cheap matching deficiency
$r<nf/(4\log_2 n)$. Their number is at most $2^{nf/2+O(n)}$.
This proves the exceptional fraction for all sufficiently large $f$.

In any remaining root, take a maximum cheap matching and start at
all its unmatched arrows. Reach triangles along cheap incidences
and arrows back along matched incidences. No unmatched triangle
can be reached, since a shortest such path would enlarge the
matching by exchanging its edges. Take $U$ to be the reached
arrows and $V$ the unreached triangles. Then $|U|+|V|-n=r$.
There is no cheap incidence across this rectangle. Thus every incidence there has
$p\le 2^{-a}\le 2^{-f/4}$. Finally, deleting $n-|U|$ columns
and $n-|V|$ rows of $T_K$ costs at most their total number in
rank. This proves the last assertion.
