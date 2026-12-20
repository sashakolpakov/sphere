# Two matching trees in the eight-return mother

Use the [rank-five free mother](eight-returns-without-full-cycles-in-the-free-mother.md)
$$
 \Gamma=\langle a,b,c,d,e,f\mid a=e c^{-1} f b^{-1}d\rangle,
 \qquad a,\ c,\ ba,\ bc,\ d,\ f,\ fe,\ ed .
$$
All permutations compose rightmost first, arrow labels multiply in
traversal order, and $\nu$ counts cycles including fixed points.
Call an action passing if all based first returns of the eight words
generate a point stabilizer.

The unrestricted growth problem survives the following restrictions.

* $a=b$ is an involution, $c$ is full, and $fe\preceq c$ in
  transposition length.
* $e^{-1}be=bfb$ and both triples $(a,b,c),(d,e,f)$ are transitive.

Let $A_m$ count passing actions with these restrictions up to
simultaneous renaming. Let $F_n$ count the numbered matchings
on [one full cubic clock](one-perfect-matching-on-the-full-cubic-clock.md)
with both tests there. For even $n\ge2$,
$$
        F_n\le n\binom{7n}{n} A_{7n},\qquad A_m\le384 S_{16m}.
$$
The second inequality is the eight-return transfer. The first,
with the inverse in the full-clock theorem, gives the comparison
in the other direction, at linear cost and exponential reading loss.
The construction works with only $2n$ fixed sites of $b$ on $7n$
names.

## The signed equations and the two graphs

Start with an involution $F$ and a permutation $D$ on the same
sites. Define
$$
 I=D^{-1},\qquad H=FD,\qquad b=H F H^{-1}=F D F I F,\qquad
 M=F I F D F.
$$
For $J=F,b$, let $G_J$ have the $D$ cycles as vertices. An
exchanged pair of $J$ gives one undirected edge, allowing loops,
and fixed sites give no edge. The two graphs have the same
numbers of vertices and edges. Consider the presentation
$$
 u_{Fi}=u_i^{-1},\qquad u_i=1\ (Fi=i),\qquad
                    u_i u_{I F i}=u_{I i}.                        \tag{1}
$$
We use the conditions that $G_F,G_b$ are connected and
$$
             \nu(D)+\nu(b)+\nu(bD)=n+2.                          \tag{2}
$$

The input clock $K$ has perfect matching $F$. Set $I=KF$.
Then (1) is its signed test. The coefficient permutations there
are $Y=I F D$ and $Z=F I F$. Since $F Y F=M$ and $F Z F=I$,
$\nu(YZ)=\nu(M I)=\nu(M D)=\nu(bD)$. The middle equality uses
the involution $M$ and the last cyclically permutes the factors.
Thus the clock gives (2). The clock itself gives connectivity
of $G_F$.

Here is why $G_b$ is also connected. On real vectors with
$x_{Fi}=-x_i$ the linearization of (1) is
$$
             (Lx)_i=x_i-x_{I i}+x_{I F i}.
$$
Its transpose on that subspace is
$(L^*x)_i=x_i-x_{D i}+x_{D F i}$ by the orthogonal projection
$(1-F)/2$ onto the subspace. Triviality implies $L$ invertible.
For a vector $v$ constant under $b,D$, put $x_i=v_i-v_{F i}$.
Then $x_{D i}-x_{D F i}=x_i$, since $F D i$ and $F D F i$
are $b$ mates. So $x=0$ and $v$ is constant by $G_F$.

## What a common refinement gives

On $m$ sites assume the two connectivity conditions and (2) with
$m$ in place of $n$. Suppose we can choose $C\preceq D$ such that
the cycle incidence graphs of $(C,F)$ and $(C,b)$ are both trees.
The sites are their edges. Define
$$
  a=b,\qquad c=b C,\qquad e=F D F,\qquad
  f=b F b,\qquad d=F C I F .                                    \tag{3}
$$
Then $e^{-1}be=F=bfb$, $fe=bD$ and $ed=H C H^{-1}$.
Also $f b d=c e^{-1} b$, giving the defining relation.
The tree $(C,b)$ gives $c$ full by successive leaf removal.
In particular $\nu(C)+\nu(b)=m+1$. By (2) and $C\preceq D$,
$$
 \nu(fe)+\nu((fe)^{-1}c)
   =\nu(bD)+\nu(D)+m-\nu(C)=m+1,
$$
so $fe\preceq c$.

Assume also that $M,D$ are transitive, which follows in the
application from invertibility of $L$ by the same difference
argument as for $b,D$, with $I,D$ exchanged and $L$ in place of
$L^*$. We claim the return quotient of (3) is precisely (1).
First the $a,c$ arrows can be made bare, of label one.
Indeed pin a path along $c$, use its return, and use the $ba$
returns to make $b$ the labelled inverse of $a$. The pure $a$
returns make these labelled arrows involutive, also killing the
singletons. The $bc$ returns now give one product per $C$ cycle,
using the $b$ labels at $c i=b C i$. These labels are the inverses
of those at $C i$. The $(C,b)$ tree kills them by leaf removal.

Conjugating $f,e$ by $H^{-1}$ gives $M,D$.
Thus $f,e$ are jointly transitive and satisfy
$\nu(f)+\nu(e)+\nu(fe)=m+2$ by (2).

The remaining return conditions, before imposing the mother
relation, say exactly that the labels of $d,e,f$ are differences
$z_i^{-1} z_{d i}, z_i^{-1}z_{e i}, z_i^{-1}z_{f i}$ for arbitrary
$z$ with one value pinned. Indeed conjugate $d,ed$ by $F$ to
$C I,D C I$. Their product $(D C I)(C I)^{-1}$ is $D$, and their
cycle counts sum to $m+\nu(D)$ by $C\preceq D$. Thus they have
an incidence tree on each $D$ cycle. Their pure returns allow
a temporary change of coordinates making $d,ed$, hence $e$,
bare there. For $f$, discard the fixed labels by the pure returns
and normalize one spanning tree of $f$ pairs joining the $e$
cycles. The remaining pairs are a tree on the $fe$ cycles, using
the two endpoints of each pair as its incidences. To see
connectivity, if a union of $fe$ cycles has boundary pairs only
on the chosen tree, every $e$ cycle meets an even number of such
boundary ends. Indeed its membership changes under $e$ exactly
when a boundary pair is traversed by $fe$. An even subgraph of
the tree is empty, hence the union is empty or full. The count
follows from the cycle equality. The $fe$ returns therefore kill
all remaining labels by leaf removal, since the $f$ starts on
a cycle of $fe$ are the $f$ images of its sites. Undo this
temporary normalization. Connectivity makes the pinned potential
unique.

Set $w_i=z_i z_{b i}^{-1}$. In coordinates where $d,e,f$ are bare,
the label of $b$ is $w_i$ and that of $c$ is $z_i z_{c i}^{-1}$.
The mother relation at $i=b e j$ is
$$
 w_{e j}^{-1}= w_{F C j}\,z_{c j} z_j^{-1}.
$$
Indeed $d i=b f c j=F C j$. With
$s_j=w_{F j}z_{b j}$ and $u_j=w_{H j}$ this becomes
$$
 s_{C j}=r_j s_j,\qquad
 r_j=w_{e j}^{-1} w_j w_{F j}^{-1}
           =u_j u_{I F j} u_{I j}^{-1}.                         \tag{4}
$$
The $w$ are independent inverse pairs under $b$ and one at fixed
sites, equivalently the $u$ have the same rules under $F$.
For given $w$, (4) requires the product of $r_j$ in reverse
order on each $C$ cycle to be one. These are sufficient too.
Each such cycle leaves one free right factor in the $s$, hence
one in the $z$ on its $b$ image. Each $b$ pair joins two such
cycles and its equation $z_i=w_i z_{b i}$ determines one right
factor from the other. The $(C,b)$ tree makes this unique
after the pin. Finally $r_{Fj}=u_j^{-1}r_j^{-1}u_j$ and $r_j=1$
at $F$ fixed sites. Thus the $(C,F)$ tree makes the reverse
products equivalent to every $r_j=1$, by the same leaf removal.
All eliminations use group words, giving the claim.

## Arranging the common refinement

For a subset $X$ of the $D$ vertices let $\beta_J(X)$ be the
cycle rank of the induced subgraph of $G_J$, including loops
and isolated vertices. Write $\beta$ for the common cycle rank
of the two connected graphs. We will ensure
$$
           \beta_F(X)+\beta_b(X^c)\le\beta
                      \quad\text{for every }X.                  \tag{5}
$$

**Why (5) suffices.** On each $D$ cycle take all chords between
distinct sites, including adjacent sites. Regard the same chords
as edges on $F$ cycles or on $b$ cycles. For $J=F,b$, the rank
(maximum forest size) of all chords on cycles in $X$ is
$$
         \sum_{v\in X}(|v|-1)-\beta_J(X).
$$
Indeed the $J$ cycles incident to $X$ number
$\sum_{v\in X}|v|$ minus the number of internal edges of $G_J[X]$,
and they form one component per component of that induced graph.

For completeness, two graph structures on one edge set admit
a common forest of size $h$ if the first rank on any subset
plus the second rank on its complement is at least $h$.
Here is the elementary exchange proof. Take a maximum common
forest $T$. Start at unused edges addable in the first graph
and seek an unused edge addable in the second. From an unused
edge follow arrows to edges of $T$ whose removal allows it
to enter the second forest, and from a used edge follow arrows
to unused edges that could replace it in the first. A shortest
path augments $T$ by toggling its edges. Indeed write the path
as $x_0,y_1,x_1,\ldots,y_k,x_k$ with $x$ unused. In the first
graph each $x_i$ for $i>0$ has a fundamental path containing
$y_i$ and no earlier $y_j$, or a shortcut exists. The incidence
vectors modulo two of those $x_i$ in the forest basis thus give
a triangular matrix on the deleted edges. Also $x_0$ is outside
the span. The reverse order works in the second graph. If
no path exists the unreachable edges have first rank precisely
the number of unreachable used edges, since every unused one is
spanned by those forest edges. The reachable edges have the
analogous second rank. Their sum is $|T|$, proving the assertion.

For any subset of chords, place a $D$ vertex in $X$ if its chosen
chords connect that entire cycle. At every other vertex the
complementary chords connect the cycle, since they include every
edge across the chosen components. The rank sum is therefore
at least $m-\nu(D)-\beta=\nu(F)-1$ by (5). Both forests can
be made spanning trees.

Choose such a common tree minimizing the sum of chord weights.
A chord splitting its cycle of length $l$ into arcs of $k$ and
$l-k$ steps has weight $k(l-k)$. There are no crossings. Indeed let
$pr,qs$ cross with $p,q,r,s$ in that cyclic order. Remove the
two chords. Each tree has three components, identifying exactly
one adjacent pair among the four endpoints, since both removed
chords join different components. If the two identified pairs
are equal or disjoint, one of the other two perfect matchings
avoids both identified pairs, reconnecting both trees. Its
total weight is strictly smaller. For gaps $x,y,z,w$ after
$p,q,r,s$ respectively, replacing by $pq,rs$ saves $2yw$ and
replacing by $qr,sp$ saves $2xz$. Otherwise rename cyclically,
reversing order if necessary, so the identified pairs are $pq,qr$. Keep $pr$
and replace $qs$ by either $ps$ or $rs$. Both work since $s$
is isolated from the other three endpoints in both forests.
The cheaper choice has strictly smaller weight than $qs$.
Indeed the weight from $s$ is strictly concave in the number
of steps along the cycle from $s$, so it cannot attain its
minimum on the arc $p,q,r$ avoiding $s$ at the interior site $q$.
This exhausts the cases.

Use the connected components of the chosen chords on the actual
sites, including isolated sites, as $C$ cycles in their $D$ order.
Two different components cannot interleave. If they did, a path
in one would have a chord separating two sites of the other,
forcing a crossing on their connecting path. Thus $C\preceq D$.
The chords form a forest already on sites, since they do after
identifying each $F$ pair. Consequently $\nu(C)=m-\nu(F)+1$.
The common tree gives connectivity of both incidence graphs,
so they are trees as required.

## Paying for every cut at once

Start on the perfect matching input with its two connected
graphs. For a proper nonempty $X$, let $r_J$ count edges across
the cut in $G_J$ and $k_J(X)$ count components on $X$. Since
$b=F D F I F$ crosses only at $F$ steps, $r_b\le3r_F$.
Indeed count changes of the indicator of $X$ over all starts
of the word, giving $2r_b\le3\cdot 2r_F$.
The common degree sequences before any insertions give
$$
 \begin{aligned}
 \beta_F(X)+\beta_b(X^c)-\beta
   &= k_F(X)+k_b(X^c)-1-(r_F+r_b)/2\\
   &\le (r_F+r_b)/2-1\le 2r_F-1 .
 \end{aligned}
$$
Each component in the first line meets a cut edge by connectivity.

For an ordered old matched pair $i,j=Fi$, insert three new
sites $x,y,h$ into $I$ as follows, using old targets on the right.
$$
    i\to x\to I i,\qquad j\to h\to y\to I j,\qquad
                F'|_{\{x,y,h\}}=(x\ y)(h).
$$
This is a [matched-pair insertion](long-coprime-changes-in-one-action-of-the-cubic-mother.md#forcing-the-full-symmetric-coefficient-action)
in the orientation of (1). The two affected pair rows become
$u_i=u_x$ and $u_x u_{I j}=u_{I i}$. Thus the presentation
is unchanged.

The $D$ vertices persist. The first graph gains an edge parallel
to the chosen one. The second gains **just one loop at the vertex
of $j$**. To verify the latter statement set $P=(i\ x)(j\ y)$.
The new $H'$ agrees with $P H$ on old sites and maps $x,y,h$
to $j,h,i$ respectively. Consequently, after renaming by $P$,
the new $D'$ inserts $x$ after $i$ and $h,y$ after $j$ in $D$,
while the new $b'$ extends $b$ by the pair $(h\ y)$ and fixed
$x$. In particular $\nu(b'D')=\nu(bD)+1$, so (2) persists,
as does connectivity. This also works with adjacent or singleton
old sites.

In (5) the slack therefore increases by one exactly if the
vertex of $j$ lies in $X$ and that of $i$ lies outside. In all
other cases it is unchanged. Perform two insertions in each
direction of every original pair. The slack gains $2r_F$ on
every proper nonempty cut, and the empty and full cuts always
give equality. The new size is $m=n+12(n/2)=7n$ with $2n$
fixed sites. This proves (5) and completes the construction.

Finally (3) recovers $F=b f b$ and $D=b f e$. A bitmap of the
original sites recovers the old $F$ by restriction and old $D$
by skipping inserted names. The original full clock $K=D^{-1}F$
has at most $n$ choices of origin. This gives the stated reading
bound without numbering any of the new sites.

[Verification of the insertions, cut ranks, common trees, uncrossing,
signed words and inverse](verify_two_matching_trees.py)
