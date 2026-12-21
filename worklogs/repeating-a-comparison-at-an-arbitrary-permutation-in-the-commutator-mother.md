# Repeating a comparison at an arbitrary permutation in the commutator mother

Use the [three returns](powers-on-each-cycle-of-the-commutator-mother.md)
$B,T^e B^{-1},[T,B]$ in the free mother $F(T,B)$, on $em$ cosets in $e$ successive blocks of $m$ names.
Use the identity for all $T$ transports except the wrap by $L$.
Here $L$ is any permutation. Products act on
the right in traversal order.

Here is a sufficient condition for the lower bound. Choose
**any transitive pair** $p,v$ on the $m$ names. Set $L=v^{-1}p$,
so $v=pL^{-1}$. There is no restriction on the cycle defect
$m+2-\nu(p)-\nu(v)-\nu(L)$.
Use group-valued labels $x_i$ on $p$. Say $x$ is admissible if
it has product one on every $p$ cycle and every $v$ cycle.
For a second permutation $q$ likewise require $y$ admissible at
$q$. Compare the two by one further list of cycle conditions
$$
       D=q p^{-1},\qquad
       \prod_{i\ {\rm along}\ Z}y_i x_{iD}^{-1}=1
                            \qquad (Z\text{ a cycle of }D).       \tag{1}
$$
Let $A_m$ be the largest number of $q$ at one fixed pair $p,v$ satisfying
both of the following for **every group**.

1. For any given $y$ at most one admissible $x$ works.
2. When $x$ is identically one, $y$ must be identically one.

The first condition only compares solutions that exist. It
does not require existence for an arbitrary $y$. The second
is a test at a single input.

For an absolute $C$ and every integer $t\ge1$, some $e\le 12m+2t$
with $e\ge2t$ satisfies
$$
               A_m^t\ \le\ C^{em}\sum_{j\le 15em} S_{4j}.       \tag{2}
$$
Thus $\log(1+A_m)/m$ unbounded suffices for the desired sphere
lower bound. One can take $t\ge m$. This uses the same fixed
pair throughout the independent choices. The essential
fact is that **every** $p$ occurs in a passing chain. We give
a construction by transpositions.

## Chains

A chain is a list of permutations with an admissible labelling
at each and (1) on neighbours. The comparison is symmetric
since exchanging the neighbours inverts the labelled permutation.
Take a chain beginning and ending at the identity permutation.
There is one layer per term, retaining both ends. The block test
of the three-return calculation requires that all labels in
this chain be removable by site changes of coordinates. Indeed the
first identity kills its own labels and forces the $L$ return pure by the second word.
Normalize $L$ on each cycle so that all its labels are one.
Then the cycle returns of $L p^{-1}$ are equivalent to
purity of the inverse $p L^{-1}$ with labels $x$. The wrap
comparison uses $L\,1\,L^{-1}$ against the last identity and is
automatic. The residual changes of coordinates are constant on
$L$ cycles. We will remove these on the first term after the
initial identity, fixing the basepoint throughout.

For a transposition $s$ the step from $p$ to $sp$ multiplies
both $p,v$ on the left. Label $s$ by a value and its inverse
at its two ends and by one elsewhere. This is exactly (1),
with the new labels those of the product $sp$. When the step
splits a cycle, its two return equations determine the new
value uniquely given the previous labels. Indeed one equation
contains the value once and the other follows by purity of
the old cycle. A merge imposes no condition by conjugating
one of the two old products. Thus a step splitting one cycle
and merging one cycle gives a bijection on admissible lists,
preserving the all-one list. Call such a step mixed.

## Two paths with a common endpoint

Suppose three sites $a,b,c$ occur in one cycle in order $a,b,c$
for $p$, and in one cycle in order $a,c,b$ for $v$. Let
$H=(a\,c\,b)$. Use two paths from $p$ to $Hp$, each of two
transpositions. Use $(a\,b)$ on the first step of one path and
$(a\,c)$ on that of the other, then use the unique transposition
making the total multiplier $H$. Both steps split on $p$.
On $v$ the first splits and the second merges.

If both paths are admissibly labelled starting with the same
$x$, the two endpoints have **identical labels**. Indeed the
product multiplier has labels only at $a,b,c$. The permutation
$Hp$ separates them into three cycles, each containing one of
these sites. The three products uniquely determine the
multiplier labels from $x$.

Moreover if this common endpoint is all one, the starting
labels are all one. Outside the triple this follows since the
multiplier fixes all other sites with label one. For the first
path the $(a\,b)$ step isolates $b$ from the other two on the
$p$ side and $a$ on the $v$ side. The two products at these
isolated sites force $x_a$ and $x_b$ to be inverses, since
they occur with opposite labels of the transposition. Thus
$x_c=1$ by the initial $p$ product. The other path gives
$x_b=1$ in the same way, and hence $x_a=1$. All intermediate
labels are forced as well. This works without any commutation
assumption on the group.

## Finding the three sites and terminating

The integer
$$
                        h=\frac{m+2-\nu(p)-\nu(v)-\nu(L)}2
$$
is nonnegative by transitivity and the cycle inequality. Mixed
steps preserve it. The preceding two-step paths both reduce
it by one. Mixed steps preserve transitivity since any function
constant on the new pair is constant on the merged cycle, so is
also invariant under the transposition and hence under the old
pair. The three-site move preserves transitivity as well. The
three sites are in the same cycle of $Hv$, so a function constant
on the resulting pair is invariant under $H$.

First make $p$ full by mixed steps. While it has multiple cycles,
some $v$ cycle meets two of them by transitivity. Exchanging
one site in each of the two merges on $p$ and splits on $v$.
If $h=0$ we stop at this full permutation and append the
identity as the final step.

Suppose $h>0$. If some $v$ cycle disagrees with the cyclic order
of the full $p$, take three sites witnessing this. Otherwise
two cycles of $v$ alternate in $p$. Indeed if there is no
alternation then $v$ is a noncrossing prefix of $p$, so
$\nu(v)+\nu(v^{-1}p)=m+1$ and $h=0$, a contradiction.
Write the alternating sites as $a,b,c,d$ in $p$ order, with
$a,c$ in one $v$ cycle and $b,d$ in another. Make the mixed
step $(a\,b)$. Now $a,c,d$ occur together in that order on
the first side and together in order $a,d,c$ on the second.
Thus we can always apply the two paths.

Recursively continue from their common endpoint, using the
same mixed steps on both paths out from the original $p$.
When they reach $1$, concatenate one reversed path and the
other forward path, with a single copy of $p$ in the middle.
To check the labels, start at the middle. The two paths agree
at every common stage by the forward uniqueness above.
Let $w$ be their common last full permutation, at defect zero.
Its labels are pure on $w$ and $wL^{-1}$. Since the $L$ labels
are one, the [minimal product argument](two-minimal-permutation-products-in-the-quaternion-action.md#eliminating-each-tour)
on $w,L^{-1},(wL^{-1})^{-1}$ shows they are differences of a
single potential constant on $L$ cycles. Use the residual changes
of coordinates to set these labels to one on both copies. Returning
through the common stages forces every label to one by the
reverse assertion.

There are at most $m-1+2h$ steps making the first permutation
full on each path in total. Indeed each reduces its cycle
count by one, and only the two-step reductions can raise that
count, by two each. There are at most $h$ extra mixed steps
exposing triples, $2h$ steps performing the reductions and one
step at the end. These bounds use the initial $h$.
Since $2h\le m-1$, the combined list has length at most $12m$.

## Independent insertions

In the middle repeat $p,q,p$ with the end $p$ of each copy
the start of the next. Choose $q$ independently each time.
The two $p$ labels across each visit to $q$ agree by condition
1. Thus removing the insertions leaves a solution of the
original chain. Its labels can all be set to one. Condition 2
now forces each removed $y$ list to be one as well. The full
action is transitive since $p,L$ are transitive. This shows
that the point stabilizer is generated by the stated returns.

Each chain gives $B$ on the $em$ sites. At most $em$ named
choices lie in one simultaneous conjugacy class. Indeed the
map to the $e$ successive blocks is determined by one image by
transitivity. The nonwrap transports then identify names up
to simultaneous renaming, and at a designated position $p,L$
are fixed and transitive together. Only $m$ choices remain.
In (1) of the three-return calculation the total exponent cost
is $e\nu(L)\le em$ since $T$ has one cycle per $L$ cycle.
The comparison with $S_{4j}$ there proves (2), absorbing the
polynomial factor. No bound on the number of $L$ cycles is
required.

## The converse

In fact $\sup_m\log(1+A_m)/m=\infty$ is **equivalent** to
unbounded normalized sphere counts. Use the
[strict matching reduction](a-single-strict-matching-in-the-free-mother.md#two-choices-of-the-moving-matching)
on $m$ names with pair $P,R$ and matching $Q$ in its
left-action convention. Take $p,v$ to be the functions
$P^{-1},R^{-1}$ and set $D=Q$. Thus $q,q L^{-1}$ are the
functions $P^{-1}Q,R^{-1}Q$ in the left convention.
The cited reduction gives transitivity of both pairs and
the cycle equality for $p,v$. It also gives triviality of the
positive presentation on $q,q L^{-1},D$. This is condition 2.

For condition 1, admissible $x$ are simultaneous gradients
$x_i=f_i^{-1} f_{ip}$ with $f$ constant on $L$ cycles by
the same minimal product argument, now at $p,v$. Changing
coordinates by this potential makes $x$ identically one while
preserving (1). Thus $y_i=f_i^{-1} f_{iq}$ by condition 2.
Since $q,L$ are transitive together, $y$ determines $f$ up
to a common left multiplier. This determines $x$. Therefore
$A_m$ dominates the strict count at size $m/2$ edges and
the cited equivalence gives the converse.

## A subgroup test for reuse

Let $G$ be presented on $x,y$ by the admissibility and comparison
words of a single step. Write $X,Y$ for the subgroups generated
by the two lists. The two conditions become
$$
                   Y=G,\qquad \langle\!\langle X\rangle\!\rangle_G=G.
$$
For the first, if $Y$ is proper, the two natural maps from $G$ into
its free product with another copy of itself amalgamating $Y$ agree
on $Y$ but disagree outside $Y$ by the normal form theorem. The
converse follows by generation. For the second take the quotient by
the normal closure. In particular one may exhibit words expressing
$x$ in $y$ and separately eliminate $y$ after setting $x=1$.

[Checks](verify_commutator_comparison.py) construct the paths,
verify the cycle counts and test the normalized relators by
integral abelianization and assignments to the symmetric group
on three letters.
