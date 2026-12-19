# Cubes and binary rank on independent return cycles

Use the [common return](aligning-two-actions-on-the-same-return-in-the-cubic-mother.md)
of the cubic mother, with rightmost-first compositions,
$$
       W=Y^{-1}Z,\quad A=Z^{-1}YZ,\quad J=K^{-1}Z,\quad
       Y^2=1,\quad K^2=YKZ .
$$
Thus $A,J$ are involutions, $Z=WA$, $K=ZJ$, $WJ=KZK^{-1}$,
$JZJ=AJZ$ and $K^2=WJZ$. Let every cycle of $Z$ have length
two or three. Count solutions for which the binary matrix
$(T_K x)_i=x_i+x_{Ki}+x_{Zi}$ is invertible. Triviality of the
stabilizer quotient implies this hypothesis.

Fix $Y,Z$ and a union $U$ of $W$ cycles with
$AU\cap U=JU\cap U=\varnothing$. Fix just the pairs of $J$
wholly outside $U$, including fixed points there. Thus $C=JU$
is known. We allow arbitrary lengths in $U$.

**Bound.** Let $b$ bound the number of $K$ cycles lying wholly
in $U$ whose lengths are divisible by three. Then the number
of remaining solutions is at most
$$
                              6^{n/2} b! .                      \tag{1}
$$
In particular $b=O(n/\log(2n))$ suffices for an exponential
conditional count. This permits linearly many complete orbits
of lengths prime to three. The decoder uses bitmaps and one supplied
pair per uncovered component, defined below.

## What is determined before the group test

Let $g=JWJ$ restricted to $C$. Its inverse is known. For $x\in C$,
the $WJ$ orbit runs $g^{-1}x\to Jx\to Wx$. If $Wx\in C$
it must return on the second step, since $WJ$ takes $C$ into
$U$. Otherwise $g^{-1}x=WJWx$ is known. Thus each known pair
from $U$ determines all pairs at its $W$ cycle by $JW=gJ$ there.

Whenever $i,Ki,K^2i,K^3i$ lie in $U$,
$$
                     K^3i=W A g W A i .                       \tag{2}
$$
Indeed $W A i=Z i=J W^{-1}K^2i$ is in $C$, so $g W A i=J K^2i$.
Only the arrows of $K$ remain to be determined on an internal
orbit. Its cube is prescribed on the actual names. A cycle of
length prime to three is recovered just by powering its cube.
A cycle of length $3s$ interlaces three cycles of its cube
of length $s$. Treating their grouping as arbitrary would
charge two factorials for $b$ triples of one size.

## The support of variation

Take any nonempty family of solutions having the given outside
data. Let $L\subseteq U$ consist of the names with different
partners somewhere in the family. By the calculation of $g$,
$L$ is a union of $W$ cycles. Every member has the same $V=JL$,
and $S=L\sqcup V$ is exactly the set of names whose $J$ image
varies. All other pairs are known from the family. A counting
decoder may use the family itself, or enumerate it from its
defining conditions.

For each actual solution take the three occurrences in each
row $i,ZJi,Zi$. No row has exactly one occurrence in $S$.
Indeed any two of the actual arrows at those positions force the
third by $JZJi=AJZi$. This includes recovering the first arrow
from the other two by $Ji=Z^{-1}JAJZi$, where the second arrow
is read backwards from $AJZi$. Thus a single occurrence would
be common to the whole family.

Call a row full when all three occurrences lie in $S$. By the
[orbit argument](rigidity-of-short-common-returns-in-the-cubic-mother.md#a-difference-forces-a-whole-orbit-of-k),
full rows in $L$ form a union $D$ of whole $K$ cycles. For
clarity, full rows occur in $J$ pairs and have even count on
every $Z$ cycle since $x=\mathbf1_S$ satisfies
$x_{Ki}=h_{Ki}+h_{KZi}$ with $h=\mathbf1_L$. For full
$i\in L$, $Zi\in V$ and $J Z J i=A J Z i$ lies outside $U$,
so $Ki\in L$. The $Z$ cycle through $Ji$ contains at most
one name in $L$, and a full name in $V$ must immediately
precede such a name. Evenness now forces $Ki$ full.

In fact $D$ consists of **all** $K$ cycles contained in $L$,
since $K^2i=WJZi$ gives $Zi\in V$ on each such cycle.

## One independent equation per full orbit

Form an auxiliary graph with one vertex per $W$ cycle in $L$.
A position $p\in S$ names the vertex of its endpoint in $L$,
namely $p$ if $p\in L$, and $Jp$ otherwise. Each row meeting
$S$ twice joins its two named vertices. Loops do no harm.

Take any binary function $h$ constant on components of this
graph, extended by zero off $L$. Put $x_i=h_i+h_{Ji}$.
The map $h\mapsto x$ is injective since $x_i=h_i$ in $L$.
The vector $T_K x$ vanishes away from full rows. It has the
same value at $i,Ji$ and has sum zero on every $Z$ cycle, by
exactly the earlier calculation for $W$-invariant functions.
Thus its value agrees at $i,Ki$ for $i\in D$. On that row it is
$$
                       h_i+h_{Ki}+h_{K^2i},                   \tag{3}
$$
since $JZi=W^{-1}K^2 i$. Comparing consecutive values proves
$h_i=h_{K^3i}$. A full orbit supplies at most **one** bit of
rank, even if it passes through many components.

Mark by a bitmap the names of $D$ belonging to $K$ cycles of
length prime to three. For each such marked name the cycle of
(2) through it is its whole $K$ orbit. Invert three modulo the
cycle length to recover $K$ there (use the identity for a
singleton), hence $J$. Call the components met by those names
covered. Set $h=0$ on the covered components. The space of
remaining choices has dimension exactly the number of
uncovered components. The image under $T_K$ is now supported on
the other full pairs and is constant per remaining full orbit.
Since $T_K$ is injective, there are at most $b$ uncovered
components.

## Recovering the unknown pairs

For each uncovered component choose one name in $L$ there and
supply its $J$ partner in $V$. This takes two subsets and a
bijection. Marking the prime-to-three names and the chosen
sources costs at most $3^{|U|}$ choices because they are
disjoint. Marking the targets costs at most $2^{|C|}$. The
bijection costs at most $b!$. As $|C|=|U|\le n/2$, the count is
at most $6^{n/2}b!$.

No graph or ordering needs to be transmitted. Install all
common pairs, the known powers and the supplied pairs. Use
$g$ to fill each known $W$ cycle in $U$. Whenever two actual
arrows in $JZJi=AJZi$ are present, recover the third. One can
scan from $i$ when $Ji$ is known, or from $Zi$ along $J,A,J$
when recovering $Ji$. This process fills every component
along its edges, since the third occurrence at a two-occurrence
row is common. At completion every pair is determined.

One may replace $b$ by the maximum number of uncovered
components for the family. For instance if the remaining full
orbits all have lengths at least $s$, the count uses at most
$\lfloor |U|/s\rfloor$ supplied pairs. The bound concerns a
specified outside restriction. Charging all possible outside
restrictions as independent permutations would still give a
factorial in the unrestricted problem.

## When the full orbits cannot carry a difference

Partition the family in advance by the set of names on internal
$K$ cycles of length prime to three, using at most $2^{|U|}$
parts. Within a part all arrows there are already determined by
(2). Recompute $L,S,D$ and the auxiliary graph within that
part. Every full orbit now has length divisible by three.

Each orbit of $K^3$ on $D$ belongs to just one component of
the auxiliary graph. Indeed the equality $h_i=h_{K^3i}$ held
for **every** function constant on components. If there are
$a$ full $K$ orbits, exactly $3a$ orbits of $K^3$ must therefore
be distributed over at most $a$ components. When the part
contains a difference, $a>0$. In particular some component
meets at least three different orbits of the known cube.

There is a useful bound on how many the individual $W$ cycles
can meet. If $i,Wi\in D$, then $A i=J K^{-1}Wi\in C$. In
the $WJ$ cycle through $W A i=J W^{-1}K^2i$ the next two
names are $K^2i,W J K^2i$. If the latter differs from $W A i$,
the cycle has length three and $J W J K^2i=A i$. This is
impossible because $J A i\in U$ and $W J K^2i$ lies outside
$U$. Hence $J K^2i=A i$ and $K^3i=Wi$.
Thus a $W$ cycle of length $\ell$ meets at most
$\max(1,\lfloor\ell/2\rfloor)$ different cube orbits. Count
the consecutive runs of $D$ in it, using one for a full cycle.
In particular, with $u_\ell$ cycles in $U$ of length $\ell$,
one can take in the factorial cost, after the initial partition,
$$
             b'=\left\lfloor\frac13\sum_\ell
                    u_\ell\max(1,\lfloor\ell/2\rfloor)\right\rfloor .
$$
There is no need to mark prime-to-three cycles a second time.
The bound with the $6^{n/2}$ factor still holds, since the
initial marks and the resulting supplied sources are disjoint.

For example, when $U$ consists of $u$ three-cycles, the
conditional count is at most $6^{n/2}\lfloor u/3\rfloor!$.
If all the components in the partitioned families have at most
two three-cycles, the count is at most $2^{|U|}$. More generally
one may test directly whether any component meets three
different cube orbits. This last test uses the actual components
of variation. A uniform bound on their size has not been assumed.

[Binary rank, powers and recovery checks](verify_independent_return_cubes.py)
