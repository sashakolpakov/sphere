# Cycle powers and a switched tree in the free mother

Use the [substitutions on packets](open-chains-of-matchings-and-four-permutation-substitutions.md).
All permutations act on $d$ names with rightmost products first.
Write $c$ for cycle count including fixed points, $|s|=d-c(s)$,
and $s\le S$ for a prefix in transposition length. Take $S$
full. Start with $q\le S$, pin its inverse arrows to the identity,
and use any number of moves of the first kind or their inverses.
On each cycle $C$ of $r$ let the signed number of forward moves
be $a_C$. Thus $p$ acts as $r^{a_C}$ there. Require
$q'=qp^{-1}\le S$ and pin its inverse arrows too. Set
$$
 t=S^{-1}q,\qquad u=r^{-1}qr,\qquad K=t^{-1}u.
$$

We give an exact test for the group quotient. In particular
when $p=1$ the count is exponential and the criterion is just
$$
   |a_C|_{\mathbb Z}=\#C\quad\text{for every }C,\qquad
                        c(K)=1+2|r| .                           \tag{1}
$$
Here the first absolute value is on integers. The second equality
forces $r^{-1}\le t^{-1}q$, a known full cycle at fixed $q$.
For a prescribed number $s$ of moves the choices of operation
and mask cost at most $2^{(d+1)s}$, and there are at most
$\operatorname{Cat}_d^2$ choices of $q,r$ at fixed $S$ in
this case. The general case below allows any $p$.

## From labels to a tree

For every $C$ put $g_C=\gcd(\#C,a_C)$, including $g_C=\#C$ for
zero exponent. Let $E$ be the set of cycles of $p$, and let
$\sigma$ be the permutation induced by $r$ on $E$. There is one
$\sigma$ cycle per $C$, of length $g_C$. Write $e(i)=[i]_p$.

Give the arrow of $r^{-1}$ leaving $i$ a label $b_i$.
The final pins say that all windows of length $|a_C|_{\mathbb Z}$
of these labels read along $r^{-1}$ multiply to one on that cycle.
For negative exponents use inverses and reverse the order, which
gives the same set of conditions. Comparing two adjacent windows
shows $b_i=b_{pi}$, valid also for length zero. Thus we have one
letter per $e\in E$. Use $x_e=b_{ri}^{-1}$ for $i\in e$, the
forward label of $r$. The pins are now exactly
$$
 \left(\prod_{e\text{ in a cycle of }\sigma} x_e\right)^{a_C/g_C}=1
                                                                   \tag{2}
$$
in cyclic order, up to inverting a whole relation.

Make a bipartite graph $T$ with sides the orbits of
$\langle t,p\rangle$ and $\langle q,p\rangle$ and one oriented
edge $e$ from its first orbit to its second. **It is a tree.**
It is connected since $qt^{-1}=S$. Let the two orbit counts be
$h_t,h_q$. We have
$$
  c(t)+c(q)=d+1=c(tp^{-1})+c(qp^{-1}).
$$
The two permutation Euler inequalities on $(t,p)$ and $(q,p)$
give $h_t+h_q\ge c(p)+1$. Connectivity gives the reverse.

Make $H$ by leaving the first end of $e$ in place and giving it
the second end of $\sigma e$. Keep the orientation. For each
cycle of $K$ read the following walk, two steps for each site
$i$ in that cycle,
$$
                     x_{e(i)}\, x_{e(ui)}^{-1}.                 \tag{3}
$$
The first traversal uses the edge $e(i)$ in $H$. Its second
endpoint is also the second endpoint of $e(ui)$ since
$rui=qri$. The next site $Ki=t^{-1}ui$ has the required first
endpoint. These are exactly the remaining return words. Indeed
$K=q^{-1}(Sr^{-1}qrq^{-1})q$, with both $q,S$ bare.
The label of $r^{-1}qr$ at $i$ is $b_{ri}^{-1}b_{qri}$.

## Exact group criterion

Let $h$ count components of $H$. The quotient is trivial if and
only if all three conditions below hold.

1. For every $C$, $a_C$ is a nonzero signed divisor of $\#C$.
2. $h=1+|\sigma|$, where $|\sigma|=\#E-c(\sigma)$.
3. In each component of $H$ pin a spanning tree to the identity,
   use one free generator per remaining edge and impose (3) for
   walks in that component. Each such group is trivial.

In particular even when the components are numerous the last test
has just $|\sigma|$ free letters in total. The component groups
can be tested independently.

First $h\le1+|\sigma|$. A transposition of two second endpoints
increases the component count by at most one. For example,
identifying those two vertices makes the before and after
partitions coincide after the identification. The exponent rows
of (3) are circulations, so their rank is at most
$\#E-(\#E+1)+h=h-1$, over every field. There are $c(\sigma)$
rows of (2). Thus triviality forces equality on components,
and no row in (2) may vanish over any prime field. This proves
the first two requirements.

## Why the component tests are independent over arbitrary groups

Suppose the first two conditions hold. There is a spanning
forest of $H$ containing exactly one edge of each $\sigma$ cycle.
Indeed the sums of the incidence columns on each such cycle are
unchanged from $T$. They are independent since the columns for
all the tree edges are independent. A nonzero minor of the sums
therefore expands to at least one nonzero choice of individual
columns. The chosen edges form a forest and their number is
$\#E+1-h$, as required.

Make an incidence graph between components of $H$ and cycles of
$\sigma$, with one edge per element of $E$. This is connected
because within each $\sigma$ cycle we can undo the endpoint
switch by joining the components it touches, and $T$ was connected.
There are $h+c(\sigma)=1+\#E$ vertices. Thus the incidence graph
is itself a tree. In particular each word (2) uses one edge in
each of several **distinct** components of $H$.

Orient a dependence from the component of the chosen forest edge
of each word (2) to every other component occurring in that
word. These dependences are acyclic by the incidence tree.
Process components with their dependencies first. In a new
component each of its forest edge labels is determined by (2)
and the values in the earlier components. These prescribed labels
are always admissible for (3). On an oriented edge $v\to w$,
the change $x_e\mapsto z_v^{-1} x_e z_w$ conjugates each closed
walk product. With one $z_v$ fixed to one in the component,
the other $z$ values set the forest labels to any prescribed
values, by recursion along its tree. Hence, for any target group,
solutions of (2) and (3) correspond bijectively to independent
solutions on the components with the forest pinned. The all-unit
solutions correspond. This proves the criterion, since a
nontrivial presented group has at least its own identity
representation with some nonunit generator.

## When the original permutation returns

Take $p=1$. Now $E$ consists of individual sites, $\sigma=r$,
and $h$ counts the orbits of $t,u$. The Euler inequality gives
$$
                      c(K)\le 2h-1\le 1+2|r|.
$$
The rows of (3) add to zero on each orbit. A group pass requires
their rank to reach $|r|$ by the proof above, so $c(K)-h\ge |r|$.
This proves necessity of (1).

Conversely let (1) hold. The first condition kills every cycle
product of the labelled $r$. Factor that labelled permutation
into $|r|$ labelled transpositions, each having inverse labels
at its two ends and unit labels elsewhere. This is possible
by writing the labels as vertex differences on each cycle
and applying the same change of labels to any shortest bare
factorization. The same applies to the inverse. Starting at the
bare full permutation $L=t^{-1}q$, multiply on the right by the
transpositions in the labelled expression
$$
                       L\,(q^{-1}r^{-1}q)\,r .
$$
Every transposition splits a current cycle by (1). Read backwards.
If the two new products are one, the old product is one by
concatenating the two arcs and cancelling the inverse labels
of the transposition. Thus all intermediate cycle products are
one. Reading forwards from the bare permutation, a split with
unit new products must have both transposition labels trivial
when the earlier arrows are bare. This kills all labels, proving
sufficiency over every group.

Finally $L$ is a conjugate of $S$. The equality
$|L(q^{-1}r^{-1}q)r|=d-1-2|r|$ implies
$|Lr|\le d-1-|r|$ by moving the middle factor past $r$ and
using the triangle inequality. The reverse inequality always
holds. Thus $|r^{-1}|+|rL|=|L|$, as claimed. Prefixes of a full
cycle are its noncrossing partitions in cyclic order. This gives
the Catalan estimate and includes all choices of cycle lengths.

[Window, forest, rank and finite-group checks](verify_switched_power_tree.py)
