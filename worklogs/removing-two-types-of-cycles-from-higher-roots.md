# Removing two sorts of cycles from higher roots

Use the [higher-root presentation](higher-permutation-roots-in-the-commuting-mother.md).
Write $m_C=|C|/d_C$ on an $X$ cycle $C$, so it contains $d_C$
cycles of $W$ each of length $m_C$. Call the instance reduced if
$$
                       d_C\ge2,\qquad m_C\ge2
$$
on every $X$ cycle. One can test unbounded logarithmic rate
using only reduced instances. More precisely, let $A_N$ count
simultaneous classes of $X,Y$ and the divisors admitting a pass at cost
$n+\sum|t_J|\le N$. Write $B_N$ for the reduced count at this cost.
There is an absolute constant $K$ with
$$
         B_N\le A_N\le K^N
          \max_{\substack{s_j\ge1\\\sum s_j\le 2N}}
              \prod_j\max(1,B_{s_j}).
$$
The product can be empty. On a pass the reduction splits the group into independent
factors. There are also restrictions
on the residual actions. For example $Y$ fixes at most two sites
in each $W$ cycle of a reduced action, regardless of the powers.

Write $S|_E$ for restriction when $E$ is invariant and write $S_E$
for first return on a subset. We use two elementary facts. In a pair
of permutations satisfying the rotation equality, taking first returns
of both rotations to the same subset gives the equality on every
remaining component. To see it, delete one edge at a time in the
incidence graph of the cycles. If the edge is a bridge, its deletion
splits one circuit and one component, ignoring isolated vertices. If it
is not a bridge, both end vertices survive, and the only possible
change in circuit count is by one. The rotation inequality forces a drop.
Here with difference convention the rotations are $W,Q^{-1}$ or
$P^{-1},W$, using $W=PQ$.

Also, in any residual presentation (1), even without mixed
transitivity, $X$ must preserve the joint $P,Q$ orbits on a pass.
Otherwise give each such orbit its own letter $g$, and put
$h_i=g_i^{-1}g_{X^{-1}i}$. The reverse products for $r_i$ telescope
to one by $W$-invariance. All $Y$ words telescope as well since
$g_{X^{-1}i}=g_{Yi}$. This gives a nontrivial solution. The assignment
works over the binary field too.

## First remove the fixed sites of W

Let $C=\operatorname{Fix}(W)$, $E$ its complement, and
$K=X|_C$. A subscript zero indicates the reduced data
$$
       X_0=X|_E,\quad W_0=W|_E,\quad Q_0=Q_E,\quad
       P_0=W_0 Q_0^{-1},\quad Y_0=Q_0 X_0^{-1}.
$$
When $E$ is nonempty, this comparison is connected since deleting
sites fixed by $W$ bypasses only stretches of $Q$. The rotation
equality follows as above. For the moment suppose $E\ne\emptyset$.
Let $\widetilde X$ fix $C$ and agree with $X$ on $E$. Set
$H=Q\widetilde X^{-1}$. Its first return on $E$ is $Y_0$. Every
cycle of $H$ visits $E$ as $H=Q$ on $C$.

On $C$ use the incidence graph with cycles of $K$ and $Y_C$
as vertices, one edge per site. Each $Y_C$ cycle belongs to one
original $Y$ cycle. Mark the corresponding vertex inactive if this
cycle was inactive. This graph must be a forest and each tree has
at most one inactive vertex. In fact put all $h$ off $C$ at zero
in the additive $G_0$ test. There remains an independent variable
at every site of $C$, and precisely its incidence sums at all
vertices except the inactive ones. A cycle or a path between two
inactive vertices gives a nonzero binary solution.

We have $H_C=Y_C K$, since $H=YK$ extending $K$ by identity.
On each tree their product has exactly one cycle by leaf deletion.
Thus the trees correspond to the $H$ cycles meeting $C$. Given
the rest of the action and $Q$, the permutations $K$ cost only
exponentially many choices in $|C|$. Indeed $H_C$ is known and
$K$ is a shortest transposition prefix of $H_C$ by the tree
equality, with at most $4^{|C|}$ choices.

The power rule uses one tree per $Y_0$ cycle, taking the tree to
be a single $Y$ vertex if $C$ is avoided. Inactivate this cycle
if its tree contains an inactive vertex. Otherwise activate it with
$$
               t_0=\sum_{\text{$Y$ vertices}} t_J
                        -\#\{\text{$K$ vertices}\}.
$$
The reduced presentation gives precisely the same group when the
forest and inactivity conditions hold.

To prove this over arbitrary groups, keep the $r_i$ on $C$
temporarily as symbols defined by their products. Those products
are each the whole reverse $K$ cycle at its indicated start.
Consequently $r_{K^{-1}i}=h_i^{-1}r_i h_i$ there. Combining
with the $Y$ transport gives exactly $r_{Qi}=r_i$ for $i\in C$.
Thus for these sites $r_i$ is prescribed by the first $E$ site
along $Q$. The $Y$ transport at the sites of $E$ now reads
$r_{Y_0 i}=h_i^{-1}r_i h_i$.

The visited $r$ values along an $H$ cycle are conjugate, so one
inactive vertex makes them all one, equivalently inactivating the
reduced cycle. Use the forward $Y$ products at active vertices,
and for a $K$ vertex use the forward product of inverse letters
$h_i^{-1}$ equal to $r_{K^{-1}i}^{-1}$ when started at $i$.
Each step carries its initial $r$ to its final $r$ by conjugation
with its letter. In particular $h_i$ for $i\in C$ carries $r_i$
to $r_{K^{-1}i}$ and $h_i^{-1}$ takes the reverse path. Within
one $K$ cycle the transports and one product equation recover
all the defining products, by cyclic conjugation.

Eliminate a leaf equation away from the inactive vertex, or
toward an arbitrary last vertex when all are active. Each leaf
solves for the one unknown joining letter. Its transport follows
automatically from the equation and the transports of all the
other steps, since a power of the initial $r$ commutes with it.
Thus the inverse lift from any solution downstairs is unique.
At a tree with an inactive root there is no equation left.
For an all-active tree this procedure adds the exponents when
splicing two cyclic products. In detail, at opposite traversals
$h,h^{-1}$ of a common edge the equations read $hU=r^a$ and
$h^{-1}V=(h^{-1}rh)^b$, giving $VU=r^{a+b}$. The remaining steps
run in the order of $YK$ after bypassing the deleted sites.
Indeed after entering a deleted $Y$ step at $i\in C$ the splice
uses the next step of the $K$ order, whose index is $Ki$,
then continues at $YKi$ when that inverse step is cancelled.
Hence the single remaining equation uses exactly the $Y_0$ order
with exponent $t_0$, proving the assertion.

If all sites are fixed by $W$, transitivity makes $Q$ full. The
forest test already gives the exponential count, with $H=Q$.
In this case the group test on any such tree reduces by the
same argument to a single cyclic group. Indeed $r_i$ is a common
value by $Q$-invariance. An inactive vertex forces one, and
otherwise the last product reads $1=r^{\sum t_J-c(K)}$.
Every joining letter is a power of this central element.

## Now remove the orbits with divisor one

After the first step, reuse the original notation and let $C$
be the union of the $X$ cycles with divisor one, $E$ its complement.
On these sites $R=1$ and $r_i=h_i$. Transport gives $r_{Yi}=r_i$.
Thus on a $Y$ cycle meeting $E$ every deleted letter $h_i$ equals
the $r$ at the next retained site, and all transports reduce to
the transports of $Y_E$. An inactive cycle stays inactive. An
active one keeps its product with exponent $t_J-|C\cap J|$,
by moving all the inserted powers to the initial site via the
retained transports. A whole $Y$ cycle in $C$ contributes just
one cyclic free factor, trivial if inactive and with sole relation
$h^{|J|-t_J}=1$ otherwise.

Numerically one now uses $P_E$, $X|_E$, $Y_E$, and $W|_E$.
Indeed $P_E=(R|_E)(Y_E)^{-1}$ as $R$ fixes $C$. Taking first
returns of $W,P^{-1}$ retains the rotation equality, possibly
on several components. On a pass both $X|_E$ and $Y_E$ preserve
these components by the initial observation. The presentations
split as a free product. This also handles $E=\emptyset$.

## Cost and reconstruction

The two deletions cost at most one extra unit of absolute exponent
per removed site. To reconstruct the action, send the original
plane pair $P,Q$ and mark the sites in the two deleted sets. This
costs $O(n)$ bits. Both reduced comparisons and their component
lists are now prescribed. For each final component in a deterministic
order, send its anonymous reduced action. Align it by one site image,
propagating along its two transitive mixed generators. The product
of the component sizes costs $O(n)$ bits. The second deletion
requires no other registration, since $X=W$ on that deleted set.
For the first deletion use the prefix of $H_C$ recorded above.
Finally $Y=QX^{-1}$. The total reduced cost is at most $2N$,
and ordering the component costs uses only a composition.
This proves the count.

## A restriction on all residual cycles

For every $W$ cycle $U$ in a reduced action and any $W$ cycle $V$
of the same size, the restriction of $Q$ to sites sent from
$U$ into $V$ cannot agree three times with an order-preserving
bijection of the two circuits if $U\ne V$. Indeed, keep three
such sites and their images. Let $L=(0\,1\,2)$ denote the induced
order on each set. The restriction by first return of $Q^{-1}$
sends each target back to its corresponding source, and sends
the sources to targets by some permutation $\sigma$. The two
cycle counts of this permutation on six sites and of its product
with the restricted $W$ are $c(\sigma)$ and $c(L^2\sigma)$.
The rotation equality forces their sum to be six, impossible.
In particular the fixed sites of $Y$ on a $W$ cycle come from
an alignment by $X$ with its distinct predecessor and number
at most two.

[Checks of both reductions and the noncommutative lifts](verify_higher_reduction.py).
