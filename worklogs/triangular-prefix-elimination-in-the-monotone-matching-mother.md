# Triangular prefix elimination in the monotone matching mother

Use the [interval forest formulation](forests-of-intervals-in-the-monotone-matching-mother.md)
on $n$ numbered sites. Thus $\alpha$ is the increasing cyclic order,
$M$ is a permutation and the lifted starts satisfy
$$
       \tau_{i+n}=\tau_i+n,\qquad \tau_i\le i,\qquad
       \tau_i\le\tau_{i+1}.
$$
Put $H=M\alpha^{-1}$. For each $H$ cycle list its gaps $j$ in
that order. At $j$ list the markers $i$ with $\tau_i=j$ in
decreasing lifted order, then reduce the names modulo $n$. The
nonempty cyclic lists give $\beta$. We use the numerical test
$$
                   c(M)+c(\beta)+c(M\beta)=n+2 .               \tag{1}
$$

Write $p_i=W_i$ for the prefix before site $i$. Substituting
$z_i=p_i^{-1}p_{M i}$ gives the equivalent presentation
$$
             p_i=\prod_{j=\tau_i}^{i-1}p_j^{-1}p_{M j}          \tag{2}
$$
in forward order. Indeed (2) recovers the prefixes of the
substituted letters, and conversely $W_i z_i=W_{M i}$ gives
the substitution.

Start with all letters unknown. In a **literal elimination** one
may set $p_i=1$ whenever all letters on the right of (2) have
already been set to one. In a **free elimination** one may also
cancel adjacent inverse letters after these substitutions, and
set $p_i=1$ if the resulting word is empty. Neither rule uses
the left side for cancellation. Each is sufficient for triviality
if it reaches all letters. Further substitutions preserve every
available step.

For fixed $n$ and $d=\min_i(i-\tau_i)$, at most $C^n$ numbered
inputs satisfy (1) and have complete free elimination, for an
absolute $C$ independent of $d$. The proof includes arbitrarily
many full turns. For $M$ without fixed points it gives the
following dichotomy.

* With an empty window, complete free elimination is equivalent
  to complete literal elimination.
* Without an empty window, complete free elimination implies that
  the entire one-period word $\prod_{j=0}^{n-1}p_j^{-1}p_{M j}$
  freely reduces to the identity.

The conclusion concerns these elimination rules only. In
particular a remaining equation can identify two unknown letters
without being an elimination step.

## When an empty window exists

Assume first that $M$ has no fixed points. If $\tau_a=a$ then
every length is less than $n$ by looking from $a$ to $a+n-1$.
If $H i=i$, then $M(i-1)=i$. At a nonempty window of $i$ the
right side of (2) contains one positive $p_i$ and no negative
$p_i$. Thus in a complete free elimination every $H$-fixed site
is an empty window.

Suppose literal elimination has stopped with a nonempty remaining
set $D$. Put $T=D\cup M^{-1}D$. For every $j$ outside $D$ the
interval $[\tau_j,j)$ misses $T$. If $i\in D$ then that
interval for $i$ meets $T$. Take its first such position $k$.
Every $k<j<i$ lies in $D$, since $\tau_j\le\tau_i\le k$.

Consequently the right side at $i$, after erasing all known
letters, is nonempty. Starting at $k$ each position contributes
its negative letter followed optionally by a positive one,
except that $k$ itself may contribute only a positive letter.
An adjacent inverse pair would require $M j=j$ at one position
or $M j=j+1$ at two neighbours. The first is excluded, and
the second would give an $H$-fixed site $j+1$ in $D$. Thus no
free step is possible on $D$. This rules out every complete free
elimination, since erasing the letters outside $D$ in advance
would preserve the first such step on $D$.

## Without an empty window

Continue to assume $M$ has no fixed points. If the first free
step is at a window of length $k n+r$ with $k\ge1$ and $0\le r<n$,
write its raw word as $(A B)^k A$ using a full period starting
at that window's start, with $A$ its first $r$ factors. The full
period has zero exponent sums. Hence $A$ has zero exponent sums
as well. Each letter occurs once in each sign per period, so $A$
and $B$ use disjoint alphabets. Projecting separately gives
$A^{k+1}=B^k=1$ in free groups. Thus both words reduce to the
identity. The same holds after cyclically shifting the period.

It remains to exclude a first free step at $i$ of length strictly
between zero and $n$. Its word must have an adjacent cancellation
initially. This requires some $H$-fixed site since $M$ has no
fixed points. At any $H$-fixed site $h$, a complete elimination
requires the length $h-\tau_h$ to be divisible by $n$. Otherwise
the occurrences of $p_h$ on its own right side have net exponent
one, even after every other letter has been erased. In particular
$i$ is not fixed by $H$.

Let $h$ be the next $H$-fixed site after $i$ in the lifted order.
Then $i<h<i+n$ and
$$
                i-n<\tau_i\le\tau_h\le h-n<i .
$$
Set $b=\tau_i+n\le h$. The interval $I=[i,b)$ contains no
$H$-fixed site. Since the first free step uses exactly the
complement of $I$ modulo $n$, exponent balance forces $M$ to
preserve $I$. Thus $|I|\ge2$.

Project to just the unknown letters on $I\setminus\{i\}$.
For $i<j<b$ we have $b-n\le\tau_j<i$. After the projection the
word at $j$ consists precisely of the factors at $i,\ldots,j-1$
with $p_i$ erased. The first contributes $p_{M i}$, and each
later position contributes its negative letter followed optionally
by a positive letter. There is no adjacent cancellation, since
$M$ fixes no site and $H$ fixes none in $I$. Thus no first
elimination on $I\setminus\{i\}$ can occur. This proves the
second part of the dichotomy.

When the full period reduces to the identity, the inverse
occurrences form a noncrossing matching on its $2n$ slots.
Indeed adjacent cancellations produce nested or disjoint pairs,
and each slot has just one inverse mate. This matching recovers
$M$ since the negative slots have their numbered order. There
are at most $4^n$ choices.

## Recovering a literal elimination

By [connectivity from the interval equations](forests-of-intervals-in-the-monotone-matching-mother.md#the-permutation-test),
triviality makes every gap cycle carry a marker and makes
$\langle M,\beta\rangle$ transitive. The simultaneous class of
$M,\beta$ therefore costs only exponentially many choices under
(1). For clarity, the bipartite incidence graph has one edge per
marker and rotations $M,\beta$ at the two kinds of vertices.
Choose a spanning tree. The rooted ordered tree and the positions
of all remaining ends in its corners cost exponentially many
choices by parenthesis and weak composition codes. The tree has
one rotation circuit by deleting leaves. Reinserting each removed
edge changes the circuit count by one in absolute value. Since
(1) requires the maximal final count $c(M\beta)$, each insertion
splits a circuit in every insertion order. Thus the remaining
ends are paired noncrossingly in the tree circuit, since two
alternating pairs inserted first would give a join. This also
costs only exponentially many choices.

In this record the markers have names, with no prescribed order
$\alpha$ yet. Use three further records.

* Divide each $\beta$ cycle into the nonempty lists carried by its
  occupied gaps, marking the beginning of every list. Insert the
  numbers of empty gaps between successive lists. This gives
  anonymous gaps with their permutation $H$ and the gap $\nu(i)$
  holding each marker $i$.
* On each marker $j$ give the increment
  $\delta_j=\tau_{j+1}-\tau_j$. These are nonnegative and sum
  to $n$.
* Mark the markers with empty windows.

The bit sets and weak compositions cost exponentially many
choices. Write $\gamma(i)$ for the anonymous gap immediately
before the site named by marker $i$. Recover this bijection as
follows. First place every marked empty window by
$\gamma(i)=\nu(i)$. Whenever $j,M j$ are both placed there is
a known arrow of the increasing order on gaps,
$$
           \gamma(j)\longmapsto H^{-1}\gamma(M j).
$$
Its target is the gap of the successor of $j$.

To identify that successor's marker, start at $\nu(j)$ and
follow $\delta_j$ such arrows. Wait if an arrow is unavailable.
For a positive increment the desired marker is the **last**
marker of the destination list, since it has the least lifted
index of the new tie. For a zero increment it is the marker
immediately **before** $j$ in its own list. These instructions
also work across the cyclic origin, since the lists use lifted
indices. Assign this successor marker to the target of the
arrow out of $\gamma(j)$. Every step is forced on a genuine
record.

Repeat all possible steps. To prove completion, use any literal
elimination order for the original assignment. For a nonempty
window at $i$ let $j=i-1$. Both $j,M j$ have been eliminated
earlier. Every site $k$ in $[\tau_j,j)$ and its $M$ image have
also been eliminated earlier, by the step at $j$. By induction
their placements are available. These give all the needed
arrows from gap $\tau_j$ to gap $\tau_i$, since $\tau_i\le i$.
So the step from $j$ recovers the placement at $i$. There is
no need to record an elimination order.

The completed placements recover $\alpha$. One cyclic origin
recovers the numbering. The increments determine all lengths
up to a common additive constant, which $d$ fixes.

## Fixed sites and the schedule

Fixed sites of $M$ can be dropped by
[fixed-point suppression](forests-of-intervals-in-the-monotone-matching-mother.md#fixed-points-and-cost).
In (2) their factors always cancel. The products for the other
sites after suppressing them are precisely the products for the
shortened schedule, including full turns. Thus a complete free
elimination restricts to one on the remaining sites. Conversely
one can eliminate those sites first and then all fixed sites.
The numerical test is preserved when some sites remain.

For fixed $n,d$ the original schedule costs at most $n4^n$
choices, by its increments and a minimizing index. With a mask
of fixed sites this determines the shortened schedule and its
minimum. Apply the bound there and restore the fixed sites.
When all sites are fixed there is only the schedule to give.
This completes the count.

[Checks of the eliminations, windings and placement decoder](verify_triangular_prefix_elimination.py)
