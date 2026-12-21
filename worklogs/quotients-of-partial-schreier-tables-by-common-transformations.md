# Quotients of partial Schreier tables by common transformations

Use the [flag mother](mother-group-permutation-coordinates.md)
$\Gamma=A_4*_{C_3}S_3$ with generators $a,u=ab,v=at$. The
sphere test on a transitive action imposes normal generation of
the point stabilizer by first returns of $uv$. This upper bound
on subgroup conjugacy classes works before imposing the test.
It permits arbitrary block systems and primitive images.

## The data

On $m$ sites $X$ supply some arrows labelled by generator names.
Consider surjections $\pi:X\to Y$ onto actions satisfying

* $i\xrightarrow{g}j$ implies $g\pi(i)=\pi(j)$,
* every generator arrow on $Y$ is represented at least once.

Only the kernel partition of $\pi$ is needed to read the target
up to simultaneous conjugation.

Additionally supply a family $D$ of **total maps** on $X$. Require
that each $s\in D$ induces a permutation on $Y$, equivalently
$$
              \pi(i)=\pi(j)\quad\Longleftrightarrow\quad
              \pi(si)=\pi(sj).
$$
Following a common word of the mother suffices. One may even use
different paths on different sites if they have this property.
The induced permutations need not be specified. The maps on
$X$ may fail to be injective.

Write $c$ for the number of weak components on $X$ using just
$D$, and $o$ for the number of orbits of the induced permutations
on $Y$.

**Theorem.** For fixed data the number of kernel partitions with
$c-o\le d$ is at most
$$
                             C^m d! .                             \tag{1}
$$
This also bounds the number of target action classes. In the
one-component case $2^m$ suffices. For data ranging over
$\exp(O(N))$ possibilities with $m=O(N)$, a difference
$d=O(N/\log(2N))$ suffices for an exponential count.

## One marked fibre

Each weak component $U$ maps onto one orbit. From any one point
in $U$ all positive words in the total maps are available. Their
images exhaust the orbit since the target permutations have finite
order. A reversed step on $X$ also stays over this orbit.

Pick one point of that orbit and mark its entire inverse image
$P_U$ in $U$. Within $U$ the kernel is exactly
$$
    i\sim j\quad\Longleftrightarrow\quad
      [w i\in P_U]=[w j\in P_U]\quad\text{for every word in }D.    \tag{2}
$$
Equal images give equal answers. If the images differ, a positive
word taking the first to the chosen point cannot take the second
there, by injectivity downstairs. The empty word is allowed.
Equation (2) can be read using reachability on ordered pairs of
sites. Altogether the marks cost at most $2^m$ possibilities.

Now we know the separate transitive actions of $D$ on the local
quotients. Two of them either map to disjoint orbits or to the
same orbit. Choose the first component of each common orbit in
a fixed order. Each of the $c-o$ other components names one
of those representatives. An equivariant identification with
the representative is determined by the image of one point.
There are at most $|U|$ choices for that image since the two
quotient sizes agree. The product of these factors is at most
$2^m$. The choice of representatives takes at most $2^c$ and
$c^{c-o}\le e^c(c-o)!$. This proves (1).

For each isomorphism type $\tau$ of transitive local quotient,
preserving the names in $D$, write $b_\tau$ for its multiplicity
and $a_\tau$ for its automorphism order. The number of ways to
obtain $j_\tau$ image orbits of each type from these fixed local
kernels is exactly
$$
    \prod_\tau
      \left\{\begin{matrix} b_\tau\\j_\tau\end{matrix}\right\}
        a_\tau^{\,b_\tau-j_\tau},                                \tag{3}
$$
with Stirling numbers of the second kind. Partition the components
of each type and choose one equivariant identification for every
nonrepresentative. Different choices change the kernel. Only
afterwards check the other arrows and the mother relations.
If a local quotient generates the natural symmetric group of
degree at least three, its automorphism factor is one, but the
partitions in (3) can still matter.

## Missing transitions and blocks

If a generator is wanted in $D$ but has no supplied arrow at
some site, select any lift of its correct target there. The
completed map induces that generator. With $h$ missing entries,
the bound becomes
$$
                           C_1^m (d+h)! ,                         \tag{4}
$$
since $m^h\le e^m h!$. Using all the generator names gives
$o=1$ for a transitive target. If the supplied table is weakly
connected, we can take $c=1$ too by retaining all its edges
in the undirected connectivity test when the supplied table
is deterministic. Arrow coverage is unnecessary if the completed
maps themselves supply all the generators. Alternatively use
a subgroup with few repeated orbits and allow arbitrarily many
missing transitions of the other generators provided every
target arrow is represented somewhere.

For a complete transitive action on $X$ the kernel partitions
for the whole group are systems of blocks. The marked set in
(2) is a block. For a fixed point stabilizer $K$ upstairs this
reads intermediate groups $K\le H\le\Gamma$. With partial tables
there need be no finite-index subgroup upstairs at all.
In particular (2) does not require that the available closed
words generate the target stabilizer as an ordinary subgroup.

## Free identifications across orbits

Given the local kernels from (2), suppose components $I,J$
are already aligned, meaning that an equivariant identification
of their local quotient sets is known. Two arrows with the same
generator name start at identified local points in $I,J$ and
end in $U,V$. Their endpoints have equal image. This aligns
$U,V$ for free, since one point determines an equivariant
identification. It also works backwards by injectivity of the
generator downstairs. One can start with $I=J$.

Continue by composing identifications and exhausting these rules.
If $s$ extra point identifications suffice in any interleaving
to align all components mapping to the same orbit, the bound is
$C_2^m s!$. Mark and pair the two lists of $s$ local points, giving
multiplicities in unary. We may assume $s\le c-o$ by omitting
redundant identifications. Supply these pairs at the start.
The free rules are monotone and never align unequal images, so
there is no charge for the order.

[Checks of kernels, multiplicities and propagation](verify_partial_schreier_quotients.py)
