# Pricing both halves of a tight cut in the free mother

Use the six returns of $F_3$ in [the contracted test](removing-every-parallel-class-in-the-free-mother.md),
with arrows $1,A,B,C$ and rightmost-first composition. Write $o(P,Q)$
for the number of joint orbits and $c(P)$ for the number of cycles.
An empty set has zero orbits. As in that argument let $T_n$ count passing
simultaneous classes on $n$ sites and put
$$
             H_n=\max_{1\le d\le n}d^{-1}\log(1+T_d).
$$
The count below charges a factor on its retained sites **after**
removing all surplus pair components. All four choices of reference
and all three choices of last arrow are allowed.

Take a prefix $\tau\le C^{-1}$ in transposition length for which
$c(A\tau)+c(B\tau)=c(A)+c(B)$. Allow either endpoint. Put
$$
 (P_1,Q_1,W_1)=(A,B,\tau^{-1}),\qquad
 (P_2,Q_2,W_2)=(A\tau,B\tau,C\tau).
$$
Choose any $S_j\supseteq\operatorname{supp}(W_j)$. For the following numbers only,
take first returns of $P_j,Q_j,W_j$ to $S_j$ and write the resulting
permutations as $P,Q,W$. Put
$$
 \delta_j=o(P,W)+o(Q,W)-2o(P,Q),\qquad
 L=\sum_{j=1}^2(|S_j|-\delta_j).
$$

**Theorem.** Both $\delta_j$ are nonnegative. The logarithm of one
plus the number of contracted passes admitting such a cut with $L\le l$
is at most
$$
                           O(n)+ l H_n,\qquad l\ge0.              \tag{1}
$$
In particular at records where $H_n\to\infty$, the fraction admitting
$L\le (1-\eta)n$ tends to zero exponentially in $n H_n$ for
every fixed $\eta>0$. One may choose among all tight cuts in all
twelve charts. The two retained sets can overlap. Each site in both lists costs
one additional site before subtracting the component savings.

## Deleting transpositions

Select a **nonempty proper subset of the cycles of $C$** consisting
of $k$ transpositions. Require that the complementary set also
contains at least one nontrivial cycle. Let $S$ be the $2k$ selected
sites. Let $C_0$ equal $C$ except that these pairs become
singletons. Test
$$
                       o(A,C_0)+o(B,C_0)=k+2.                   \tag{2}
$$
Neither connectivity nor absence of isolated cycles in the restriction
needs to be checked for the general bound. Let $d$ be the number of
$A,B$ cycles altogether missed by $S^c$, and let $q$ count
components of the first-return pair $A,B$ on $S^c$. Then (2)
gives a choice with
$$
                        L\le n-k+d+2(q-1).                     \tag{3}
$$
In particular if every cycle is hit and that restriction is connected
this saves at least $k$ sites. No further test is imposed on the
pairing of the removed sites. A sharper count for this case is given
below.

To check (2), use plane equality componentwise on $A,C_0$ and $B,C_0$.
In the original plane incidence maps replace a transposition vertex
by two degree-one vertices. This gives exactly those pairs and
preserves plane equality componentwise. Equivalently, first restrict
off the selected sites and then reinsert them as leaves, also restoring
the missed cycles as stars. Consequently
$$
 c(AC_0^{-1})+c(BC_0^{-1})=c(A)+c(B)+
              2(o(A,C_0)+o(B,C_0)-2-k).
$$
Thus (2) is precisely tightness of $\tau=C_0^{-1}$. The first support
lies in $S^c$ and the second is $S$. Omitting the selected pairs
reduces the first sum of component counts by exactly $d$.
Use $S_1=S^c$ and $S_2=S$. This gives (3) directly, using only
$\delta_1$ on the first side.

## Why each factor gives smaller contracted passes

Use the positive cycle words $\mathcal P(P,Q,W)$ with one letter
per site, as in the [tight interval argument](a-single-strict-matching-in-the-free-mother.md#cutting-out-any-interval-between-tight-prefixes).
For the next paragraph take the full sets of sites.
For either factor the pair $P,Q$ is connected plane, and the
same is true for $X=P^{-1}W,Y=Q^{-1}W$. Indeed the possible pairs
are the original pair, its opposite pair, and the pair at the tight
cut up to conjugation and simultaneous inversion. For the latter,
joint transitivity follows since a function constant on the
$A\tau,B\tau$ orbits gives differences $f_i-f_{\tau i}$ summing
to zero on $A,B,C$ cycles, by the prefix condition.
Both $\mathcal P(P,Q,W)$ and $\mathcal P(X,Y,W)$ are trivial.
For the first factor split $C$ to $\tau^{-1}$ in the original
positive list. For the second split $C$ to $\tau C$ in the
opposite positive list, then conjugate by $\tau^{-1}$.
In each case splitting gives a quotient and the two choices of
moving arrow give the same group by plane integration.

One can now restrict each factor to **any** set containing its
moving support. All omitted letters are killed by singletons.
First return commutes with right multiplication by $W$, so both
positive tests still hold on this set. The pairs $P,Q$ and $X,Y$
retain plane equality on each component by restriction.

Here is the component check after restriction. A binary function
constant on $P,Q$ orbits has differences $f_i-f_{Wi}$ summing to
zero on $X,Y,W$ cycles. Thus $W$ preserves these orbits. Conversely
for $f$ constant on $X,Y$ orbits use $f_{P^{-1}i}=f_{Q^{-1}i}=
 f_{W^{-1}i}$, so $f_i-f_{W^{-1}i}$ sums to zero on $P,Q,W$ cycles.
This shows that $W$ preserves the $X,Y$ orbits too.
The two partitions coincide. Each component can be tested separately
and has trivial positive groups, by killing all other letters.

In one component of size $m$ put $e=c(P)+c(Q)+c(W)$ and
$v=1+o(P,W)+o(Q,W)$. The matrix of the three cycle-indicator lists
has rank $m$. Its row dependencies include the incidence rows of
the connected graph on the $v$ pair components having one edge for
each cycle, joining the two incident components. Indeed each site
uses two edges at each of its three vertices. Hence $v-1\le e-m$.
On the other hand $c(X)+c(Y)+c(P^{-1}Q)=m+2$ by the opposite
plane test. Summing the three pair inequalities for $P,Q,W$ gives
$2e+m+2\le3m+2v$. This forces equality throughout. In particular
all pair graphs are plane by components and $e=m+v-1$.

Join all $P,W$ components using adjacent steps in $Q$, then all
$Q,W$ components using $P$, by [component amalgamation](removing-every-parallel-class-in-the-free-mother.md#joining-components-with-one-fewer-site-per-join).
A step joining two $P,W$ components uses $i,j=Qi$ in different
components. It merges the two $P$ cycles and the two $W$ cycles
at those names, deletes $j$, and bypasses it in $Q$.
The component proof there is local. It applies even if the
$Q,W$ pair is disconnected, since the two $W$ cycles are in a
common $Q,W$ component. The other pair component counts stay
unchanged. The words in the triangle presentation also give a direct
check in this case. The $P$ edges of $i,j$ run from their common
$P,Q$ vertex to the two distinct $P,W$ vertices. They extend to a
spanning tree and can both be pinned. As $Q$ is common, the two
triangle equations now equate the $W$ letters. Merge the two
$P,W$ vertices and their two pinned edges, leaving one pinned edge.
This is still a spanning tree. The duplicate triangle disappears
and the presentation is unchanged. For the second round interchange
$P,Q$. This is just the triangle presentation for the six returns
because the three pairs have plane equality componentwise.

At the end all three pairs are connected and the number of sites
is $m-(v-3)$. Each step decreased $e$ by two, so the sum of the
cycle counts is now two more than the number of sites. The
unchanged group is trivial. Thus these are contracted passes.
Summing $v-3$ over the original components gives $\delta_j$.


## Decoding

Give the initial pair $A,B$ anonymously as a rooted plane map, the
two retained masks, and the lists of sizes before and after each round of
contraction of the components of each factor. All size lists have total sum $O(n)$, so
these data require $O(n)$ bits.
When $P,Q$ are known on a retained set, their components are known.
List them by least site. For each component recover its three
permutations up to naming by first giving the contracted pass and
then reversing the two rounds of amalgamations. No ordering of the
joins is required. For one round eliminating $r$ sites from $m$
the inverse uses a positive composition followed by two prefixes
of colength $r$ on the expanded lists. It costs at most
$\binom{m-1}{r}\binom{2m}{2r}^2$ choices by the
[inverse-prefix proof](removing-every-parallel-class-in-the-free-mother.md#inverse-without-a-history).
The initial connected pair on that component fixes the actual
names upon prescribing the image of one site. These roots cost
at most $\prod m\le 2^{\sum m}$ choices.
Recover the first factor and hence $\tau$ before using this argument
for the second factor. The second pair is therefore also known in
the required coordinates. Extend the recovered $W_j$ by the identity
outside their lists. Their product $W_2 W_1$ recovers $C$.
These costs and the definition of $H_n$ prove (1).

In the connected case of (3) with $d=0$ the bound sharpens to
$$
               (n-k) H_n+O(k\log(en/k)),\qquad k\ge1.           \tag{4}
$$
Indeed the first contracted output has size $n-3k$. Give it
directly and reverse the two rounds on one anonymous representative.
The cost of the rounds together is $O(k\log(en/k))$. Reinsert the
$2k$ sites in the first two permutations. No old vertex is missing,
so two weak compositions specify how many new edge ends lie in
each old rotation gap. The paired ends in each old face are
noncrossing, costing only $4^{2k}$ choices over all faces.
For the combinatorial verification insert one edge at a time.
Each increases the edge count by one at fixed vertex and component
counts. Thus it splits a face, and later splits cannot cross it.
The matching of these new edge ends names the sites, and fixes the
placements of all old sites in $C_0$ as well. From this point on the
second retained set has size $2k$, so the remaining inverse and
root costs are $O(k)$. This proves (4), including the marks for the
choice of chart.

A direct version of (4) replaces the first term by
$\log(1+T_{n-3k})+2k H_{2k}$. This count allows arbitrary nontrivial
layers inside either factor. The proof gives no saving where there
is no useful tight cut.


## The exact optimized cost and the dual graph

The optimal retained sets in (1) have an explicit description.
Use $D=A^{-1}B$, $f=c(D)=c(C)$ and $\lambda_j=|W_j|$ in
transposition length. Assume for this formula that neither factor
is the identity. In the full pair $P_j,Q_j$ draw the bipartite
incidence graph on its cycle vertices. Let $G_j$ consist just of
the moving edges of $W_j$ in this graph, with cycle rank $\beta_j$.
A loop in a graph contributes one to its cycle rank. The plane dual
has vertices indexed by $P_j^{-1}Q_j$ cycles. Let $r_j$ be the
graphic rank in this dual of the edges **fixed** by $W_j$.
Then the minimum over retained sets is
$$
 \min L=\sum_j(\lambda_j+1+\beta_j)=n+f-r_1-r_2.                 \tag{5}
$$

To see this, the calculation $e=m+v-1$ applied on each component
above gives
$$
 |S_j|-\delta_j=\lambda_j+c(P^{-1}Q)
$$
on the retained set. The last cycle count is the number of faces
there. For a plane graph with $q$ nonempty components and cycle
rank $\beta$ it equals $q+\beta$. One can attain $\beta_j+1$.
Contract all components of $G_j$ temporarily, and use a tree of
the full connected graph after contraction to connect them. Adding
the corresponding edges to $G_j$ does not increase its cycle rank.
No retained superset can have smaller cycle rank, proving the first
equality.

The indicator vectors of the dual vertices, differenced across the
edges, give precisely the binary circulation space of the full
graph. In detail, for $E=P_j^{-1}Q_j$ the dual edge at $i$
has endpoints $[i]_E,[P_j^{-1}i]_E$, since
$[P_j^{-1}i]_E=[Q_j^{-1}i]_E$. Differences of a potential
at these endpoints sum to zero on every cycle of either bank.
The dual graph is connected by joint transitivity, and the plane
equality makes the dimensions equal. Requiring this circulation
to vanish on the fixed edges imposes exactly $r_j$ conditions.
Thus $\beta_j=f-1-r_j$, proving (5).

Take now a **nonempty proper set of the cycles of $C$**, assigning
those cycles to one factor and all other cycles to the other.
Require that **each side contain at least one nontrivial cycle**
and that the corresponding cut be tight. In particular the two
permutations have disjoint supports. If $m_j$ is the number of
assigned cycles, counting singletons, then
$$
 r_1\ge m_2,\qquad r_2\ge m_1,\qquad
 \min L=n-(r_1-m_2)-(r_2-m_1).                                 \tag{6}
$$
This always costs at most the original size. Every excess unit
of either rank gives a saving of one.

Indeed write $d_i=e_{[i]_D}-e_{[A^{-1}i]_D}$ over $\mathbb F_2$.
The vectors $\mu_Z=\sum_{i\in Z}d_i$ indexed by $C$ cycles $Z$
have precisely one dependence, their total sum. A potential
annihilating all of them gives a circulation on $A,B$ also summing
to zero around $C$. Hence the circulation vanishes by the positive
rank test, and the potential is constant. There are $f$ vectors
and the rank is $f-1$. The fixed edges of $W_1$ include every
cycle assigned to $W_2$. For the second dual graph, transport its
face names to $D$ cycles by $\tau$, since its difference is
$\tau^{-1}D\tau$. Its edge vector at $i$ becomes
$e_{[\tau i]_D}-e_{[A^{-1}i]_D}$. On each cycle assigned to $W_1$
the sum is still $\mu_Z$. Those edges are fixed by $W_2$.
Independence on every proper subset proves (6).

For the deletion of $k$ transpositions assume again that these
are a nonempty proper collection and that some nontrivial cycle
of $C$ remains. Then in the notation of (3) the dual rank
$r_1\ge 2k-d-q+1$. The rank of the $2k$ selected dual edges
is exactly $2k-d-q+1$ by subtracting the cycle rank of the incidence
graph on their complement from the original cycle rank. Original
singletons of $C$ can add further fixed edges. Consequently
$$
                       \min L\le n-k+d+q-1.                     \tag{7}
$$
Here $q$ need not be one. All bounds use only the original
merger counts, the cut test and the dual incidences.


[Checks](verify_pricing_tight_cuts.py) compare both positive systems
over $S_3$, all pair identities, the two rounds and the inverse
prefixes. The deterministic sample through seven sites includes
overlapping supports, disconnected restrictions and examples
requiring both rounds.
