# Compressing one primitive word per orbit in the commuting mother

Use the [independent lattice words](independent-lattice-words-on-the-two-commuting-pairs.md)
in $\Gamma=\langle a,A,b,B\mid [a,A]=[b,B]=1\rangle$.
Take any transitive action on $n$ sites. Keep the three first-return
systems as in that construction. On each orbit of each commuting
pair choose a primitive stabilizer vector, with a loop at one site
and arbitrary access paths. Primitivity here is in its orbit lattice.
The cost below charges the Euclidean algorithm **once per orbit** in
a basis of this lattice. No transitivity of the mixed or pure pairs
separately is necessary.

## Coordinates and bound

For a commuting pair write $p,q$ in the order of the four end gaps
$p^-,q^+,p^+,q^-$ of the previous construction. On one orbit let
$m$ be the order of $p$, $\ell$ the number of $p$ cycles and
$0\le r<m$ the unique integer such that $p^r q^\ell=1$.
Indeed $q$ cycles the $\ell$ cycles transitively, and $q^\ell$
agrees with a power of $p$ at one site and hence throughout the orbit.
Every $p$ cycle has length $m$. The orbit size is $t=m\ell$ and a
basis of the lattice is $(m,0),(r,\ell)$. To see this, the second
coordinate of every return is a multiple of $\ell$, after which
the first basis vector accounts for the remaining power of $p$.

For the chosen vector write
$$
                 (u,v)=(mh+rk,\ell k),\qquad \gcd(h,k)=1 .
$$
For coprime integers define $e(h,k)$ by taking absolute values and
counting single subtractions of the smaller entry from the larger
until $(1,1)$. Use zero if an entry is zero. Let $E$ be the sum
of these costs over the two sets of orbits. The number of simultaneous
classes of actions and primitive vectors with these parameters
and trivial filled stabilizer is at most
$$
               C^{n+E}\sum_{j=1}^{28n+3E} S_{4j}.                    \tag{1}
$$
One may choose any independently specified basis per orbit in which
both vectors have $\ell_1$ length at most a fixed constant times
$t$, changing the absolute constants in (1). Here choices of basis
are auxiliary and need not be counted. See the comparison below.

## Adding two loops at one site

Start with exactly the $16n$ old steps and their end rotations
in the [local permutation calculation](independent-lattice-words-on-the-two-commuting-pairs.md#the-local-permutations).
At each site each commuting pair has a designated local face with
gaps in the order $p^-,q^+,p^+,q^-$. These are corresponding opposite
gaps at the two ends of each arrow. The two pairs have separate
faces. Use a base site $o$ per orbit and add two new loop edges
$P,Q$ there, with the two defining walks in traversal order
$$
                     p^m P^{-1},\qquad p^r q^\ell Q^{-1}.
$$
The letters in the runs refer to the actual arrows along the paths.
These additions preserve the old group by free elimination.

Here is the placement of the new turns in the designated faces.
Think of listing positions in each gap in forward face order.
At the base site attach each new loop end to the corresponding
old incidence by its defining turn. With $r=0$ the four new
ends are in the same order as the four old gaps. With $r>0$,
the common $p$ prefix has the $Q,P$ occurrences in that order
at each outgoing end, and $P,Q$ at each incoming end. At its
interior sites these link in opposite orders. At $p^r o$ the
incoming $P,Q$ lead respectively to $p^+,q^+$, again noncrossing
since $q^+$ precedes $p^+$ after $p^-$. At the base site the
$p^-$ arrival is $P$, the two $p^+$ starts are $Q,P$, and the
$q^-$ arrival is $Q$. Thus in both cases the new ends occur in
the same face in order
$$
                         P^-,Q^+,P^+,Q^- .
$$
All other turns have one link per visited site. Indeed the open
$q$ portion after leaving the chosen $p$ cycle uses $\ell-1$
distinct other cycles. The endpoint conventions also work for
$m=1$ or $\ell=1$, including when a generator arrow is a loop.
Every link drawn across a designated face splits that face, and
every new end attached at one position is a new leaf. This proves
the plane equality and connectivity at all sites so far.

Impose the one positive slope word in $P,Q$ after inverting
generators to make the two exponents nonnegative. Exchange the
two names if necessary so the displayed cyclic order of four ends
still holds. Call the resulting exponents $h,k$ temporarily.
They need not be written as two successive powers in the word.
The defining loops commute in the group with the old relations,
by the commuting squares. Hence any ordering with these counts
imposes the required slope and only that slope. Retaining the old
tree as the spanning tree is legitimate since no sites were added.

If a coordinate vanishes use one letter for the other coordinate.
Otherwise at the base site use levels $0\le i<h+k$, advancing by
$k$ modulo $h+k$. Read $P$ on $[0,h)$ and $Q$ on $[h,h+k)$.
There is one cycle by coprimality. Use increasing level order for
arrivals at each negative end and decreasing order for departures
at each positive end, in the gaps at the four new leaves. Arrival
levels are those after the step. The order at the two ends of
each loop is opposite because on each departure interval the
advance adds a constant. These turns are noncrossing. Below
$\min(h,k)$ the incoming $Q^-$ joins $P^+$, occupying adjoining
positions at that corner. From $\max(h,k)$ onward the incoming
$P^-$ joins $Q^+$ at the opposite corner. The middle range joins
two opposite ends in reverse orders. This verifies the hypotheses
of the [signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
before compression.

## One definition per subtraction

Use the [ordered substitution](charging-the-two-signed-runs-once-per-cycle.md#a-substitution-on-the-ordered-occurrences)
on the active slope word alone. At a stage let the two active letters
be $U,V$ and the current interval widths $a,b$, initially $P,Q$
and $h,k$. The active slots are in the order of levels at each
negative end and reverse order at each positive end, each a single
interval within its full rotation. The successor on levels is $+b$
modulo $a+b$. The two letters are distinct.

* If $a>b$, all occurrences of $U$ in $[a-b,a)$ lead to $V$ in
  $[a,a+b)$. Replace exactly these $UV$ by $D$ with the new
  defining word $UV D^{-1}$. Delete the second slots. The first
  return on $[0,a)$ is $+b$ modulo $a$, and the new words on the
  two intervals are $U,D$ with widths $a-b,b$.
* If $a<b$, all $U$ in $[0,a)$ lead to $V$ in $[b,a+b)$.
  Use the same substitution. The first return on $[0,b)$ is
  $+(b-a)$ modulo $b$, and the two intervals now carry $D,V$
  with widths $a,b-a$.

In each case the selected turns form a consecutive parallel set
in opposite orders. The replacement leaves a single turn of this
set in the definition, transfers a consecutive block at the two
remaining ends to the new letter, and adds one link at each of
those ends. Contracting the latter links and restoring the
parallel copies recovers the old rotation. This preserves the
plane equality and connectivity. The new letter's active
occurrences form one interval at both ends with the required
orders. At the other surviving letter we removed just a prefix or
suffix of its active interval, so no definition cuts the remaining
interval. This proves the invariant even if some of the older
definitions involve that letter. All operations are reversible
over groups by substituting the defining words.

After $e(h,k)$ such definitions the remaining word has length
two. Per orbit the total number of new steps is at most
$$
              m+r+\ell+2+3e(h,k)+2\le 2t+4+3e(h,k),
$$
since $2m+\ell-1\le2m\ell$. The two sets of orbit sizes sum to
$2n$ and there are at most $2n$ orbits. This gives $28n+3E$
steps in all, including the old $16n$. Orient and mark the old
arrows by generator type to recover the action. For recovery of
the slopes mark the two new loop types, the defining walks and
their directions, the defined occurrence in each definition and
the final slope walks. All these marks cost a constant alphabet
per occurrence. Expanding the acyclic definitions recovers each
slope's exponents in the two loop letters, hence $(u,v)$, without
recording the order of the substitutions. The walk count gives (1).

## Application to three power words

Let $x,y$ act transitively together on $n$ sites. On each $x$ cycle
choose relatively prime positive exponents $p,r$, and independently
on each $y$ cycle choose relatively prime positive exponents $q,s$.
For uniform choices the three words in traversal order are
$$
                   x^p y^q,\quad x^r y^s,\quad
                           x^{p+r} y^{q+s}.                     \tag{2}
$$
For variable choices use the powers at the current sites. Take all
based first returns. The count (1) applies with the following
vectors. Use $a=x^p,A=x^r$ and $B=y^q,b=y^s$. Then the vectors
are $(r,-p)$ in $(a,A)$ and $(q,-s)$ in $(b,B)$. Each is primitive
even in the ambient integer lattice. Inverting $y$ allows the
opposite sign convention.

Indeed on an $x$ cycle the orbits of $a,A$ generate that cycle by
Bézout. With commuting labelled arrows the selected loop relation
is valid at every site since one transports it there along the
commuting arrows. For $ip+jr=1$ the labelled transformation
$a^i A^j$ is the unique labelled $x$ with those two powers.
Raising it to $p$ or $r$ and using $a^r=A^p$ recovers $a$ or $A$.
This construction on each cycle is inverse to taking the two
labelled powers of $x$, including under changes of site coordinates.
The same holds on the other bank. The three mixed walks are now
exactly (2), with the third using commutation on each bank. This
also proves recovery, since the vectors give the exponents and
Bézout recovers the permutations.

No determinant-one condition is needed for this transfer. For
uniform exponents put $\Delta=ps-qr$. The quotient of $F(x,y)$ by
the three words themselves is cyclic of order $|\Delta|$, infinite
cyclic when $\Delta=0$. Indeed $x^p=y^{-q}$ and $x^r=y^{-s}$
express $x$ as a power of $y$, and abelianization gives the claim.
Thus on a pass the site stabilizer is contained in the kernel of
this quotient and nonzero $|\Delta|$ divides $n$. Conversely for
$\Delta\ne0$ its regular cyclic action does pass. The stabilizer
is precisely the normal closure of the words in $F(x,y)$ and
the based first returns include all these conjugates. For example
$p=s=1,\ q=r=2$ gives a passing degree-three action with both
permutations the same three-cycle.

## Which Euclidean algorithm is charged

Any change between the displayed basis and another lattice basis
with both lengths $O(t)$ has unimodular coordinate matrix with
entries $O(t)$, by the inverse matrix formula with denominator $t$.
Such a matrix is reduced to a signed permutation by $O(t)$ unit
row additions and sign changes. Indeed row and column signs make
all entries nonnegative since opposite products differ by one.
Except for a permutation matrix one row then dominates the other
entrywise, so subtract and repeat. A unit shear changes $e$ by
at most one. For opposite signs compare the absolute pairs
$(x,y)$ and $(|x-y|,y)$, which if $0<x<y$ both reduce in one
step to the same unordered pair. The cases $x\ge y$ and zero
coordinates follow directly. This proves the short-basis claim.

The orbit-basis cost can exceed the ambient cost substantially.
Write $F_j$ for Fibonacci numbers with $F_0=0,F_1=1$, take even
$j\ge4$, $t=F_j$ and lattice basis $(t,0),(1,1)$. For $b\ge1$
take the primitive vector $(u,v)=(F_{bj+2},F_{bj+1})$, with
$e(u,v)=bj$. Its coordinates are
$h=F_{bj}/t,\ k=F_{bj+1}$. Explicitly
$$
 \binom{k}{h}
 =
 \begin{pmatrix}F_{j+1}&t^2\\1&F_{j-1}\end{pmatrix}^{b}
 \binom{1}{0}.
$$
This follows by conjugating the $j$th power of the Fibonacci
matrix by $\operatorname{diag}(1,1/t)$. Since
$F_{j+1}F_{j-1}=t^2+1$, this matrix equals
$U^{F_{j+1}-1} D U^{F_{j-1}-1}$ for the upper and lower positive
unit shears $U,D$. The rightmost upper run fixes $(1,0)$ and the
first lower step gives $(1,1)$. All further steps add exactly one
to the cost. Thus
$$
               e(h,k)=b(F_{j+1}+F_{j-1}-1)-F_{j-1}.
$$
Taking $b=t$ shows that this argument does not bound the cost by
$O(t+e(u,v))$ in ambient coordinates. It still handles exponential
powers at low cost, for example pairs with successive Fibonacci
coordinates in the orbit basis. The calculation is only a comparison
of these two algorithms.

[Checks of the local rotations, substitutions and coordinates](verify_euclidean_lattice.py)
