# Two alternating-group actions registering the same matching

Let $P,R$ be permutations of $n$ names and $Q$ a perfect
matching. Suppose the following binary rank condition holds.
If $f$ is constant on $P$-cycles, $g$ constant on $R$-cycles
and $f+g$ constant on $Q$-pairs, then $f,g$ are both constant.
This follows from the signed presentation on a
[connected strict matching](connecting-both-projections-of-a-strict-matching.md).
Indeed $c(P)+c(R)=n/2+2$ and the stacked incidence matrix has
rank $n/2$ over $\mathbb F_2$.

Let $\lambda,\rho:A_k\to S_n$ be homomorphisms such that
$\lambda_a$ commutes with $P$ and $\rho_a$ commutes with $R$.
Fix $\epsilon\in\{1,-1\}$ and assume
$$
        Q_a=\lambda_a Q\lambda_a^{-1}
               =\rho_{a^\epsilon}Q\rho_{a^\epsilon}^{-1}
                 \qquad(a\in A_k).                             \tag{1}
$$
Then for $k\ge15$ and $n<\binom{k}{2}$ both actions are trivial.
There is no assumption that their images commute. The same
construction over $S_k$ therefore gives at most two matchings
in this size range, by restriction to $A_k$.

## Natural copies

First suppose $k\ge6$, $n<k^2$, and each action separately
is a union of natural $k$-letter actions and fixed points.
On an active copy the label of a site is the corresponding
element of $\{1,\ldots,k\}$. The two actions can have different
copies and labels. Write $X,Y$ for their respective moved
sets. We claim $Q$ preserves $X\triangle Y$.

Take $x_i\in X\setminus Y$, writing its $\lambda$-copy as
$x_1,\ldots,x_k$. Put $y=Qx_i$. The permutation
$\rho_{a^\epsilon}^{-1}\lambda_a$ commutes with $Q$, so at $y$
the equality
$$
                  \lambda_a y=\rho_{a^\epsilon} y
$$
holds exactly when $a(i)=i$. In particular $y$ is active on
at least one side. If it is active on both, its two labels
must both be $i$. Indeed for permutations fixing $i$, if one
of the labels is $i$ then the other is also $i$. If neither
is $i$, one can move $i$ while fixing both.

Suppose toward a contradiction that $y$ is active on both.
Since $x_i$ is $\rho$-fixed, (1) gives
$$
               \lambda_a Q x_{a^{-1}(i)}
                        =\rho_{a^\epsilon} y .                  \tag{2}
$$
In the following arguments one can prescribe images of up
to three distinct labels as arbitrary distinct targets,
since there are two spare labels for adjusting parity.

For $\epsilon=1$, fix $v\ne i$ and take $a(v)=i$ while
$a(i)$ varies over all labels other than $i$. The right side
of (2) varies injectively with $a(i)$. Therefore $Qx_v$ is
$\lambda$-active with label $i$. A fixed site or label $v$
would give a constant, and any other label could be moved
while holding $a(v),a(i)$ fixed. The $\lambda$-copy containing
$Qx_v$ is independent of $v$, since the right sides range
over the same sites for every $v\ne i$. This assigns several
distinct $Qx_v$ the same label in one copy.

For $\epsilon=-1$ let $y_1,\ldots,y_k$ be the $\rho$-copy
of $y=y_i$. Equation (2) says $\lambda_a Qx_v=y_v$
whenever $a(v)=i$. For each $w$ choose $b_w(i)=w$.
If $a(v)=w$, apply the preceding rule to $b_w^{-1}a$.
This gives
$$
       Q_a x_w=\lambda_{b_w} y_v=:z_{v,w},\qquad
       \rho_a z_{v,w}=Q\rho_a x_w .                            \tag{3}
$$
For each fixed $w$ the $k$ sites $z_{v,w}$ are distinct.

If $x_w$ is $\rho$-active with label $j$, take $v\ne j$ and
$a(v)=w$. The right side of (3) varies injectively with
$a(j)$, so $z_{v,w}$ must have $\rho$-label $j$. The argument
is the same as for $\epsilon=1$. Moreover all such $z_{v,w}$
belong to one $\rho$-copy, by the common range of the right
side. This contradicts distinctness. Thus every $x_w$ is
$\rho$-fixed.

Now for each $w$, (3) says $\rho_a z_{v,w}=Qx_w$ for all
$a(v)=w$. The $k$ distinct sites $z_{v,w}$ therefore form a
single natural $\rho$-copy, with label $v$ at $z_{v,w}$.
As $w$ varies, the sites $z_{i,w}=\lambda_{b_w}y$ are
distinct by the $\lambda$-label of $y$. They all have
$\rho$-label $i$, so their $k$ copies are disjoint. This
requires at least $k^2$ sites, a contradiction.

Thus $Q$ carries $X\setminus Y$ into $X\triangle Y$.
Exchanging the actions and replacing $a$ by $a^\epsilon$
proves the claim. The functions $\mathbf1_X,\mathbf1_Y$ are
constant on the respective $P,R$ cycles because the actions
commute with these permutations. Their binary sum is constant
on the $Q$ pairs, so both functions are constant. In fact if
$k\ge7$ and $n<(k-1)^2$, apply this result to the subgroup
$A_{k-1}$ fixing a label. Each original natural copy now has
both moved and fixed sites. This rules out every such copy,
proving triviality in the natural case.

## Why small actions have only natural copies

For completeness let $k\ge15$. Any subgroup $H<A_k$ of
index $d<\binom{k}{2}$ must be a point stabilizer. Here is
an elementary verification using simplicity of alternating
groups. If $H$ is intransitive its smallest orbit must have
size one, since the stabilizer of a set of size between
two and $k/2$ already has index at least $\binom{k}{2}$.
Within that point stabilizer $A_{k-1}$ the remaining index
is $d/k<k-1$, forcing equality with $A_{k-1}$ by simplicity
and the order bound for a faithful permutation action.

Suppose $H$ is transitive. The stabilizer of a point in $H$
has index $d$ in the corresponding $A_{k-1}$. If $H$ preserves
a proper block system of block size $s>1$, this stabilizer
preserves a set of size $s-1$ among the remaining points.
As $s\le k/2$ and $\binom{k-1}{3}>\binom{k}{2}$, this forces
$s\le3$. But for $s=2,3$ the number of block systems is at
least $(k-1)(k-3)$, by choosing the block of one point and
then the block of the least remaining point. All are in one
$A_k$-orbit, since swapping two elements inside a block
adjusts parity. This contradicts the index. Hence $H$ is
primitive.

In fact $H$ is doubly transitive. Otherwise its point
stabilizer has an orbit of size at most two on the other
points by the same binomial bound. Taking the $H$ translates
of an ordered pair representing that orbit gives a directed
graph of outdegree at most two. The indegree is the same by
transitivity. The underlying graph is connected by primitivity
and has maximum degree four. Its automorphisms have at most
$k4^{k-1}$ possibilities, by following a spanning tree.
But $|H|>(k-2)!>k4^{k-1}$ for $k\ge15$.

Finally the $\binom{k}{2}$ transpositions lie in only $d$
odd cosets of $H$ in $S_k$. Two in one coset give a three-cycle
or a product of two disjoint transpositions in $H$. In the
latter case double transitivity supplies a conjugate with
exactly one common point of support. Indeed fix one support
point and take a random conjugator in its point stabilizer.
The expected number of other common points is $9/(k-1)<1$.
The commutator is a three-cycle. The supports of the conjugate
three-cycles form a connected hypergraph by primitivity.
Three-cycles on such a hypergraph generate the alternating
group. To check the last fact, adjoining a triple meeting a
previous set in two points adds the remaining point by
conjugation under its alternating group. If it meets in only
one point, first conjugate the triple by an old three-cycle
moving that point. The two triples now have two points in
common and generate the alternating group on their four
points, reducing to the previous case. This contradicts
$H<A_k$ and proves the assertion.

Apply the assertion to point stabilizers on each nontrivial
orbit of either action. These orbits are natural copies, and
$n<\binom{k}{2}<(k-1)^2$ finishes the proof.

## The quadratic array in the inverse argument

The local array in (3) can itself occur without imposing
the binary rank condition. Take $k$ names $x_i$ and $k^2$
names $z_{v,w}$. Pair $x_i$ with $z_{i,i}$ and
$z_{v,w}$ with $z_{w,v}$ for $v\ne w$. Let $\lambda$
move the $x$ indices and the second array index. Let $\rho$
fix the $x$ sites and move the first array index. Equation
(1) with $\epsilon=-1$ holds over all $S_k$. The mate of
$x_i$ is $z_{a^{-1}(i),i}$, so every permutation gives a
different matching. This example only concerns (1).

[Checks](verify_independent_symmetry.py) test the local image
choices in degree six and the array identity for all
permutations through degree six.

## Arbitrary subsets with aligned labels

There is a subset version with an additional condition on the
two actions. Take natural $S_k$ copies and fixed sites on each
side. Write $u,v$ for the numbers of copies of $\lambda,\rho$.
Let $\mathcal S\subseteq S_k$ be **any** family satisfying (1).
Assume $P,R$ are jointly transitive. Require the binary rank condition for each $Q_a$, $a\in
\mathcal S$, as holds on connected strict passes.

First consider two elements $a,b\in\mathcal S$. Put
$\sigma=\lambda_a\lambda_b^{-1}$ and
$\tau=\rho_{a^\epsilon}\rho_{b^\epsilon}^{-1}$.
If $\sigma$ and $\tau$ agree everywhere that both move,
then $Q_a,Q_b$ agree up to an automorphism of $P,R$.
Indeed $\tau^{-1}\sigma$ commutes with $Q_b$.
Its support is exactly the symmetric difference of the
supports of $\sigma,\tau$. Their indicators are constant
on the respective $P,R$ cycles, so binary rank makes them
both constant. The only possibilities are that one permutation
is the identity, or that both move every site and coincide.
In the latter case the common permutation commutes with
both $P$ and $R$. To count named matchings one can allow
at most $n$ possibilities in that case by the transitivity
of $P,R$. Up to simultaneous conjugation preserving $P,R$
there is just one.

Assume now that every site moved by both actions has the
**same label** in its two copies. At label $i$ record which
$\lambda$ copies identify their site with which $\rho$
copies. This is a partial matching of the two sets of copy
indices. Use it as a colour $d(i)$ from a palette of size
$$
                  D=\sum_j\binom uj\binom vj j! .
$$
For $\epsilon=1$, record the list $(d(a(i)))_{i=1}^k$.
If two lists agree, $ab^{-1}$ preserves all colours. Therefore
$\sigma,\tau$ agree on every site moved by both, by the very
definition of the colours. The preceding argument bounds the
number of distinct matching classes by $D^k$, and named
matchings by $nD^k$. In fact one can include the single image
$a(1)$ whenever there is an active copy, reducing the latter
factor $n$ to $k$, since both permutations can no longer move
every site when the images agree. With bounded copy counts
this is exponential in $k$ without any subgroup hypothesis
on $\mathcal S$.

For $\epsilon=-1$ the same argument applies within each
fixed square $a^2$. Indeed $a^2=b^2$ gives
$ab^{-1}=a^{-1}b$. Thus in the inverse case the named count is
at most $kD^k$ times the number of distinct squares in the family.

There is another subset bound with no alignment. Give every
site active on both sides an edge from its $\lambda$-label
to its $\rho$-label, in two separate copies of the label set.
At the vertices of any vertex cover record $a^{-1}(i)$ on the
left and $a^{-\epsilon}(j)$ on the right. Agreement of two
records ensures that no site is moved by both relative
permutations above. Hence one of those two permutations is
the identity, so the two matchings are identical. A cover
of size $d$ gives at most $k^d$ different matchings.
