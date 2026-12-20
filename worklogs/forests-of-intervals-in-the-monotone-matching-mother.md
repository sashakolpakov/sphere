# Forests of intervals in the monotone matching mother

The [multiple-gap matching](multiple-gap-cycles-in-the-monotone-matching-mother.md)
has a compression by consecutive intervals. Each edge of the
matching joins two intervals. **The resulting graph is a forest**
for the cuts below, including when the gap order has several cycles.
The compressed form allows arbitrary permutations. Conversely they
can always be expanded using just paths.

## The permutation test

Use $b\ge1$ positions in the full order $\alpha=(0\,\ldots\,b-1)$,
a permutation $M$, and integers $\tau_a$ with
$$
             \tau_{a+b}=\tau_a+b,\qquad
                   \tau_a\le a,\qquad \tau_a\le\tau_{a+1}.
$$
Positions are reduced modulo $b$ when used as letter labels.
Write
$$
             H_0=M\alpha^{-1},\qquad
             W_a=z_{\tau_a}\cdots z_{a-1}.
$$
In each $H_0$ cycle traverse the gaps $j$ in that cycle order.
At each gap append all integers $a$ with $\tau_a=j$ in
**decreasing** order, then reduce the appended labels modulo $b$.
The nonempty lists are cycles of a permutation $\beta$. Check

* Every gap cycle has a marker, $\langle M,\beta\rangle$ is
  transitive and
  $$
                 c(M)+c(\beta)+c(M\beta)=b+2.                \tag{1}
  $$
* The following group is trivial.
  $$
             \big\langle z_a\ \big|\ W_a z_a=W_{M a}
                                 \quad(0\le a<b)\big\rangle.   \tag{2}
  $$

The product in (2) is read forwards. Permutations compose
rightmost first. In particular $\beta$ uses the marker order
itself in (1), without inversion.

As in the matching argument, (2) alone forces the two connectivity
requirements. Give a vertex to each $H_0$ cycle. Join the vertices
of $\tau_a,\tau_{M a}$ for each $a$. If the graph is disconnected,
use a free letter for each component except a base component,
where the value is one. Assign the component value $h_i$ at gap
$i$. The assignment $z_i=h_i^{-1}h_{\alpha i}$ satisfies (2)
because $h_{\alpha i}=h_{M i}$ and $h_{\tau_i}=h_{\tau_{M i}}$.
It generates the component letters by walking along $\alpha$.
Connectivity requires every gap cycle to be used and is then
equivalent to transitivity of $M,\beta$.

Let $E(b,d)$ count numbered inputs passing both tests, for
$d=\min_a(a-\tau_a)$. For some absolute $A$,
$$
 \begin{aligned}
      E(b,d)&\le A^{b+d}\sum_{j=1}^{34b+2d} S_{4j},\\
         S_N&\le A^N \max_{2\le b\le 820N} E(b,1).
 \end{aligned}                                                \tag{3}
$$
One may restrict the second line to inputs without fixed points.
Indeed taking $M$ to be a perfect matching and using
$\tau_a=a-1$ recovers the universal family of the multiple-gap
test. In (2) the two equations on a pair imply inverse letters
by telescoping, and one equation together with that identification
implies the other. Condition (1) is then the matching cycle count.

## Cutting a matching and calculating first returns

Start with a passing matching on $m=2q$ sites, with full order $P$,
matching $R$, starts $s_i$, gap order $H=RP^{-1}$ and marker
order $K$ as in the multiple-gap test. The letters satisfy
$y_{Ri}=y_i^{-1}$. Put $Q_i=y_{s_i}\cdots y_{i-1}$.
Cut just before every site in the following union, taken modulo $m$,
$$
                 \{i:s_{i-1}<s_i\}\ \cup\ \{s_i:i\in\mathbb Z\}.
$$
Any additional cuts are also allowed. Call the consecutive pieces
atoms. Write their starts in increasing lifted order as $\ell_a$,
where $\ell_{a+b}=\ell_a+m$. Choose $\ell_0$ to be the least cut
in $[0,m)$. On atom $a$ the starts $s_i$ are all equal to one
lifted cut $\ell_{\tau_a}$. This defines the monotone $\tau$
of the permutation test, with no ambiguity even when an interval
makes several turns.

Let $T$ rotate each atom forward. A hat denotes a permutation of
the atom starts extended by the identity on other sites. Then
$$
                 H=RT^{-1}\widehat{\alpha^{-1}}.
$$
Every $RT^{-1}$ cycle meets a cut. Otherwise it is an $H$ cycle
with no marker, because all starts are cuts. Define $M$ by
first return of $RT^{-1}$ to cuts. Hence $c(M)=c(RT^{-1})$ and
$H_0=M\alpha^{-1}$ is the first return of $H$ with every
cycle represented.

In the marker order each atom contributes a single run in
reverse order. More precisely if several atoms have the same
lifted start, both the atoms and the sites inside each atom
are read in decreasing lifted order. A marker at a gap $\ell_j$
uses all lifts with $\tau_a=j$, regardless of the original
choice of origin. Thus
$$
           K=T^{-1}\widehat\beta,\qquad c(K)=c(\beta)=c(H),
                  \qquad c(RK)=c(M\beta).                   \tag{4}
$$
For the last equality take the first return of
$RT^{-1}\widehat\beta$ to cuts.

## Exact group compression

Give atom $a$ the variable $z_a$ equal to the product of all
its $y$ letters in forward order. Place a potential immediately
before the first letter of the atom, initially $W_a$, and update
it by multiplying on the right by each letter. The terminal value
is $W_a z_a$. Inside the atom the potential before site $i$
is exactly $Q_i$. The gap at a cut has **two** potentials,
one for the preceding terminal and one for the new start.

The relations $Q_i y_i=Q_{Ri}$ identify the potential after $i$
with that before $Ri$. This works in both directions on a pair.
Starting from the end of atom $a$, follow these identifications
backwards through the preceding letter at every internal gap.
The visited sites are the successive images under $RT^{-1}$
starting at $\ell_a$, since the first preceding letter is
$T^{-1}\ell_a$. The first cut reached is $\ell_{M a}$. Thus the
required equality is $W_a z_a=W_{M a}$. All internal gaps are
on these paths, since every $RT^{-1}$ cycle meets a cut.

Conversely start with any solution of (2). Set the potentials
at starts and terminals as above and propagate on each path.
There is no choice or consistency condition left. At every
letter take the inverse of its preceding potential times the
following one. The two values on each pair are inverses by
the two identifications. Their product along an atom is $z_a$
by telescoping, so the intervals really give the prescribed
potential at every site. This proves mutually inverse substitutions
over every group.

## The forest and its recovery

By (4) and the matching count $c(H)+c(KR)=q+2$,
$$
                      c(\beta)+c(M\beta)=q+2.
$$
Transitivity proved from (2) gives $c(M)\le b-q$ by the
permutation cycle inequality. But $T^{-1}$ has $b$ cycles
and multiplication by $R$ uses $q$ transpositions, so
$c(M)\ge b-q$. Equality proves (1), and every transposition
must join two distinct cycles. The cycles after any partial set
of joins are precisely the connected components of the atom
graph with those edges. Thus this graph is a forest, with one
tree per $M$ cycle and no isolated vertices. In particular $M$
has no fixed points, $b\ge q+1$ and the number of distinct
starts is at least $(q+1)/2$ for the specified union of cuts,
since the number of changes per period equals the number of
distinct starts modulo $m$.

For a single $H$ cycle, even cutting only at changes gives a
forest. In this case every $RT^{-1}$ cycle still meets a cut,
since otherwise it would be a proper cycle of the full $H$.
The marker order still consists of reversed atoms, so write
$K=T^{-1}\widehat\beta$ with $\beta$ a single cycle. It need
not be computed from an atom start function now. We have
$c(M\beta)=q+1$ and $c(\beta)=1$, giving the same conclusion
without using group compression. This gives at least $q+1$
distinct starts for that case.

The compression loses only exponentially many choices. For
each prescribed $M$ cycle store its tree with the rotation of
the incident darts at each atom and the first dart marked.
Root it at the least atom of that cycle and its first dart.
Rooted ordered tree shapes cost at most $4^j$ for $j$ edges,
for example by a parenthesis traversal. The extra first-dart
marks cost at most the product of the degrees, bounded by
$2^{2q}$ over the forest. The rotations now determine the
$RT^{-1}$ traversal of this tree. Beginning at the marked
root dart assigns the atom names in their given $M$ order,
so no permutation of names or of trees is paid. The degrees
give the atom lengths. One choice of original cyclic origin
then recovers the sites, their matching and the starts from
$\ell_{\tau_a}$.

## Path expansion

Conversely suppose $M$ has no fixed points. Choose a list
$a_1,\ldots,a_t$ in forward cyclic order on each $M$ cycle.
Use one incoming site in atom $a_j$ if $j>1$ and one outgoing
site if $j<t$, in that order. Pair the outgoing site in $a_j$
with the incoming one in $a_{j+1}$. Concatenate atoms in
$\alpha$ order and set $s_i=\ell_{\tau_a}$ throughout atom $a$.
The result has $m=2(b-c(M))$ sites. On first return of $RT^{-1}$
to starts, every nonlast atom goes to the next immediately.
At the last one the path follows the outgoing sites backwards
to the first atom. This exhausts the sites and recovers $M$.

Thus (4) and the proof of group compression apply. From (1)
the matching has $c(H)+c(KR)=m/2+2$ and it passes the group
test. Each atom has at most two sites, so the matching minimum
is at most $2d$. Marking the cuts and the first atom recovers
$M,\tau$ with exponential cost. In particular the lifted start
at each cut gives the full integer $\tau_a$.

## Fixed points and cost

If $M i=i$, equation (2) at $i$ forces $z_i=1$. Delete all
fixed positions if there is at least one other position.
Write the retained positions $j_h$ in increasing lifted order,
with $j_{h+b'}=j_h+b$ where $b'$ is the new size. Keep the
restriction of $M$ and put
$$
                    \tau'_h=\min\{a:j_a\ge\tau_{j_h}\}.
$$
This skips exactly the deleted letters in every product of (2).
The order of the markers is the old one with the deleted markers
removed. Indeed a deleted letter at $i$ merges the two adjacent
gaps. The gap at $i+1$ goes directly to the gap at $i$ under
$H_0$, so their lists are combined with the later gap's markers
first. This is decreasing lifted owner order because $\tau$ is
nondecreasing. Iterating gives the formula above, including
across the period boundary.

For one deletion $H_0$ loses no cycle since the two adjacent
gaps were in the same cycle. The removed marker cannot have
formed a singleton $\beta$ cycle by transitivity with $M$.
Removing it preserves transitivity and both $c(\beta)$ and
$c(M\beta)$, since $M$ fixes that marker. As $b,c(M)$ both
decrease by one, (1) persists. The minimum on the retained list
is at most $d+b$. Indeed take the first retained position at
or after an original minimizing index. Its old length is at
most $d+b$ by monotonicity, and skipping deleted letters cannot
increase it.

For fixed $b,d$ the schedule alone has at most $b\,4^b$ choices
by specifying one minimizing position and the weak composition
of $b$ by consecutive increments of $\tau$. Thus all deleted
positions, their starts and their padding have exponential
cost. If every position is fixed this already bounds the entire
count and can be absorbed into (3). Indeed the
[four-site example](monotone-intervals-on-one-matching-in-the-free-mother.md)
has three main occurrences and three missing bundles, giving
a transfer of length 15 even without substitutions.
Otherwise the path expansion
has $m\le 2b$ and matching minimum at most $2(d+b)$. The
[multiple-gap transfer](multiple-gap-cycles-in-the-monotone-matching-mother.md)
at length $16m$ plus this minimum proves (3) after absorbing
the possible sizes and markings into the exponential factor.

[Checks of both substitutions, markers, tree paths and suppression](verify_monotone_interval_forests.py)
