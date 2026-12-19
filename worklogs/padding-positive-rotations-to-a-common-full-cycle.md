# Padding positive rotations to a common full cycle

Use right path products on a nonempty set of $n$ sites. Given $U,V$, put
$$
 F=V^{-1}UV,\qquad D=U^{-1}F=U^{-1}V^{-1}UV,\qquad E=D^{-1}.
$$
Write $c(W)$ for the number of cycles including singletons and $|W|=n-c(W)$ for transposition length. A prefix $A\le B$ means $|A|+|A^{-1}B|=|B|$. Assume $\langle U,F\rangle$ is transitive, the permutation map $(U,F^{-1})$ is planar, and $c(U)=c(V)=s$. Thus its face count is $f=c(D)=n+2-2s$. The faces can be indexed by cycles of $D$, since the map face permutation $UF^{-1}$ is conjugate to $D^{-1}$.

Let $H_{AB}=|A\cap B|$ for a $U$-cycle $A$ and a $V$-cycle $B$. The positive presentation has a generator $x_A$ for each $A$. A $V$-cycle $(i_1,\ldots,i_h)$ has the cyclic relator $x_{[i_1]_U}\cdots x_{[i_h]_U}$.

**Padding theorem.** If $H$ is nonsingular over the rationals, one can enlarge $U,V$ to permutations on at most $n+6f-4$ sites with the same positive group, the same incidence determinant up to sign and the same number of faces. Their plane map is still connected and their numbers of cycles still agree. On this enlargement there exists a full permutation $P$ such that
$$
                      U, V^{-1}UV\le P^{-1},\qquad c(PUV)=1 .
$$
The old marked set recovers both original permutations by first returns. In particular the construction preserves triviality of the full positive group.

## An exact common spanning tree criterion before padding

Take as ground set all unordered pairs of distinct sites on a single cycle of $D$. These are chords of the individual faces. A chord gives an edge of a graph on $U$-cycles via its endpoints, and also one on $V$-cycles. Allow parallel edges and loops. Under the initial connectedness, planarity and equal cycle count assumptions, the required $P$ exists **if and only if these two graphic matroids have a common spanning tree**. No determinant assumption is needed for this criterion.

Indeed write $L=P^{-1}$, $q=U^{-1}L$. For $U,F\le L$ full one has $|q|=|L^{-1}F|=s-1$. Planarity gives $|D|=2(s-1)$, so $q(q^{-1}D)=D$ is shortest. A prefix of $D$ is a noncrossing partition of each $D$-cycle, with every block cycled in face order. One way to see this is to run a shortest transposition path backwards from $D$. Every transposition splits one current cycle into two cyclic intervals. Conversely any noncrossing partition can be obtained by peeling off interval blocks. Draw a chord tree inside each block of $q$. The $s-1$ chords must join the $U$-cycles in a tree since $Uq=L$ is full. They must also join the $V$-cycles in a tree since $PUV=q^{-1}V$ is full.

For the converse, first uncross a common spanning tree. On each face use distinct equally spaced points on a circle, in its cyclic order. Among the common spanning trees minimize total straight chord length. Suppose a pair $(a,c),(b,d)$ crosses. Removing both edges from either spanning tree leaves three components in that tree. Its middle component contains one endpoint from each removed edge; the other two endpoints are in the two different outside components. Here the endpoints are sites, and tree memberships refer to their images as $U$- or $V$-vertices.

If the two sets of middle endpoints are equal or complementary, one of the two uncrossed pairings joins each outside component to the middle in both trees. This strictly shortens the total by the triangle inequality at the crossing. Otherwise the sets meet in a single endpoint, say $d$ after cyclically renaming the crossing. The other three endpoints represent all three components in both trees. Retain $(a,c)$ and join $b$ to the nearer of $a,c$. To see that this is shorter than $(b,d)$, follow a shortest circular arc from $b$ to $d$. It encounters one of $a,c$ strictly before $d$, and straight chord distance strictly increases with minor arc length. Both replacements contradict minimality.

The resulting chords are a forest even on the actual sites, since a site circuit projects to a closed trail using distinct edges in a spanning tree. On each face their connected components form a noncrossing partition because two disjoint connected chord trees cannot join alternating pairs of boundary points. Cycle each component in face order to obtain $q\le D$ of length $s-1$. A shortest transposition factorization of each block can use a star on that block. After replacement by these stars the $U$-cycle graph remains connected, since the sets joined by each block stay the same, and it still has $s-1$ edges. The same holds for the $V$-cycle graph. Thus each consecutive transposition in the factorization joins distinct current $U$-cycles when forming $Uq$. The same argument makes $Vq^{-1}$ full. Now $L=Uq$ is full, $U\le L$, and $q\le D$ gives $|L^{-1}F|=|q^{-1}D|=s-1$, so $F\le L$. Finally $q^{-1}V$ is conjugate to $Vq^{-1}$. Taking $P=L^{-1}$ proves the criterion.

A common tree need not exist on the original ground set, even with determinant one up to sign. For $U=(1\ 3\ 2)$, $V=(0\ 1\ 2)$ on $0,1,2,3$, the only chords are $(0,2),(1,3)$. The first is a loop on the $V$-cycles and the second a loop on the $U$-cycles.

## Two subdivisions and their effective cycle labels

For any old dart $j$ adjoin distinct sites $z_0,z_1$. In the first subdivision give $U$ the additional cycle $(z_0\ z_1)$. In $V$ fix $z_0$ and insert $z_1$ immediately before $j$ in its old $V$-cycle. Each permutation gains one cycle. The new generator $z$ occurs in the singleton relator $z$ and once in the old row through $j$. Eliminating $z$ restores exactly the old cyclic words. The incidence matrix gains one row with a one in the old column of $j$ and a one in the new singleton column. The old rows acquire a zero in that column.

Here is the full change in $D$. On the old $F$-cycles replace the name $j$ by $z_1$, and add the $F$-cycle $(z_0\ j)$. This follows from conjugating the $U$-cycles by the new $V$. For $D=U^{-1}F$ the result is to insert $z_1$ immediately before $j$ and $z_0$ immediately after $jU$, leaving the old cyclic orders on restriction. If those are the same gap $(jF=j)$, its order is $jU,z_0,z_1,j$, interpreted cyclically. Thus every old face persists with its name. In particular the enlarged $U,D$ action stays connected because the new $D$-cycles contain old darts and the first returns of $U,D$ to the old set are the old $U,D$. Euler's cycle equality still holds. The same argument preserves connectedness of $\langle V,D\rangle$ whenever it held previously.

Select any previously present $w$ on the face of $jU$. The new chord $(z_0,w)$ belongs to that face. In *each* cycle graph it attaches one fresh vertex to a previously present vertex. Contract this chosen edge in both graphs. Old effective vertex labels stay unchanged, whether or not some previous edges have already been contracted. The dart $z_1$ on the face of $j$ now has effective cycle labels
$$
                             ([w]_U,[j]_V).
$$
Here and below the displayed labels are interpreted after the previous contractions. In particular a chosen $U$-label can be copied across the face adjacency from $jU$ to $j$, retaining the $V$-label of $j$.

The second subdivision interchanges the roles of $U,V$. Give $V$ the new transposition, fix $z_0$ in $U$ and insert $z_1$ immediately before $j$ in its $U$-cycle. The new positive relator has the form $y x_{[j]_U}$ with $y$ private to it, so the original positive presentation is again restored by eliminating one generator. Use $D(V,U)=E=D^{-1}$ to read the same face calculation in reverse. The new $z_0$ is on the face of $jV$, and $z_1$ on the face of $j$. Choosing $(z_0,w)$ for a previously present $w$ on the face of $jV$ makes the effective labels of $z_1$
$$
                             ([j]_U,[w]_V).
$$
The two subdivisions preserve the face count, planarity and the incidence determinant up to row or column ordering.

## Copying the root labels on all faces

The face graph with directed arcs from the face of $jU$ to the face of $j$, for all $j$, is strongly connected. Its underlying graph is connected by transitivity of $\langle U,D\rangle=\langle U,F\rangle$, and each arc lies on a directed circuit by following the corresponding $U$-cycle in reverse. The analogous claim for $jV$ uses $\langle V,D\rangle$. To check its transitivity, any union $C$ of its orbits is $V$-invariant and $D$-invariant. The equation $D=U^{-1}V^{-1}UV$ implies $CU^{-1}$ is also $V$-invariant. The two sets meet every $U$-cycle in equal cardinality. As they are unions of $V$-cycles, their indicator vectors on the $V$-cycles have the same image under $H$. Nonsingularity forces $C=CU^{-1}$. Now $C$ is also invariant under $\langle U,D\rangle$, which is transitive.

The determinant expansion supplies a perfect transversal of $s$ old sites whose $U$-labels are all distinct and whose $V$-labels are all distinct. Choose one of its sites as the root. Starting at its face, transport the root $U$-label along an outward directed spanning tree of the first face graph. Each of its $f-1$ arcs is realized by the first subdivision at a dart $j$ specifying that arc and by choosing as $w$ a witness for the root label on the parent face. During this stage all old $U$-arrows remain unchanged, and the old face memberships persist, so the tree chosen at the start remains available. Do this also for the root $V$-label using a tree in the current second face graph and the second subdivision. Its old $V$-arrows remain unchanged throughout this second stage. Previous witnesses retain their labels.

On each face take a dart $j$ witnessing the effective root $V$-label. Subdivide it by the first operation, choosing a root $U$-witness on the face of $jU$. Now $z_1$ on the desired face carries *both* root labels after the selected contractions. This costs at most $f$ further subdivisions. The selected auxiliary chords form a forest in both cycle graphs, one edge attaching one new vertex at a time. In their contractions, join each original nonroot transversal site to the double-root witness on its face. These $s-1$ additional chords form a star in each contracted graph. Together the chosen chords are common spanning trees on the enlarged sites. The uncrossing argument applies to this ground set and can replace any of the auxiliary edges.

There were at most $3f-2$ subdivisions, each adding two sites. Mark the original subset on the output. Restrict both permutations by first return to this subset, discarding cycles disjoint from it. This undoes every subdivision on the original cycles regardless of the order of the moves. Consequently if $T_n$ counts input classes and $Q_m$ counts enlarged classes with their full $P$, both up to simultaneous relabelling, their counts satisfy
$$
                     T_n\le \sum_{n\le m\le 7n-4}\binom{m}{n}Q_m .
$$
The same statement holds with any prescribed input positive group if $Q_m$ counts that group as well. The argument gives a linear-cost transfer. A growth bound still requires counting the input presentations.

[Direct permutation and spanning tree checks](verify_positive_rotation_padding.py)
