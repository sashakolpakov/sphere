# Rank splitting for signed involutions on the Schreier path

Take the [signed path test](signed-permutations-of-three-consecutive-letters-in-the-mother.md)
on $2m+1$ sites. Use a signed involution on the odd edges and
another on the even edges. A transposition can have either sign,
the same on both entries. A fixed point can independently have
either sign. Write $P,Q$ for the two lists of transpositions,
called chords, in odd and even order respectively. Use the
original interleaved order for crossings. Set $d=|P|+|Q|$.

Representatives of the two signs are 0 for positive and 1 for
negative. All the matrices below are binary. Let $X,Y$ be the
within-list crossing matrices with diagonal zero, $M$ the matrix
of crossings between lists, and $E,F$ the diagonal matrices of
the chord signs. Put
$$
 J=\begin{pmatrix}X+E&M\\M^t&Y+F\end{pmatrix},
 \qquad \Delta=\begin{pmatrix}I+X+E&0\\0&I+Y+F\end{pmatrix}.
$$
Only the signs on transpositions enter these two matrices.

**Claim.** On any pass,
$$
 D=J+\Delta=\begin{pmatrix}I&M\\M^t&I\end{pmatrix}
 \quad\text{is invertible},\qquad
 \mathbb F_2^d=\operatorname{im} J\oplus\operatorname{im}\Delta.
                                                               \tag{1}
$$
The same holds under just full binary rank of the group test and
the lower inequality $s\ge 2m+3$ on the three permutation counts.
In particular, when choosing arbitrary matchings of separated
intervals of positions, the interval pairs with the buffer
condition below must be noncrossing.

## Binary elimination

Write $x_0=x_{2m+1}=0$ additively. Let $u_e$ be the sum of the
two $x$ values at the ends of chord $e$. At every position $i$
the binary row is $x_{i-1}+x_{i+1}=u_e$ for the chord at $i$,
with zero right side at singletons. This determines all even
$x$'s by prefix sums on odd positions and all odd $x$'s by suffix
sums on even positions. The sum at the ends of a chord in $P$
therefore counts exactly the $u$'s from $Q$ crossing it. The same
calculation in the other direction gives the transpose. Hence
the space of binary solutions is precisely $\ker D$.

## The two gap graphs

For either list, temporarily number its positions from 1 to $m$.
Use gap vertices $0,\ldots,m$. For a pair $i<j$ with sign $t$ join
$$
                 i-1\ \text{to}\ j-1+t,\qquad
                 i\ \text{to}\ j-t.
$$
Include loops and parallel edges. At a negative singleton $i$
join $i-1$ to $i$. Let $k_P,k_Q$ be the numbers of cycle components
in the respective graphs, $f_P,f_Q$ the numbers of negative
singletons and $k=k_P+k_Q$.

Let $a,b$ swap respectively the odd and the even edges and let
$A,B$ be the two signed actions on their ends. Then
$$
\begin{aligned}
 c(bA)&=m+1-2|P|-f_P+2k_P,\\
 c(Ba)&=m+1-2|Q|-f_Q+2k_Q.                                    \tag{2}
\end{aligned}
$$
For the first formula use the union of the two partial matchings
$b,A$, treating fixed sites as unmatched. It consists of paths
(including isolates) and alternating cycles. Each path gives one
product cycle and each alternating cycle gives two, as is seen by
following every second edge and turning at a free end. Contract
the $m$ pairs of $b$ to obtain exactly the gap graph of $P$. The
path count is its vertices minus its edges. Contracting $a$ gives
the other formula.

Now complete each gap graph by joining $i-1$ to $i$ at every
positive singleton too. The result has one path from 0 to $m$
and some cycles. The total number of cycles in the two completed
graphs is
$$
                         \dim\ker\Delta\ \ge\ k.                 \tag{3}
$$
Indeed, in the first completed graph give each component a bit,
zero on the path. Consecutive gap differences are zero at fixed
positions and have a common value $u_e$ at both ends of each
chord. The equality of the bits at $i-1,j-1+t$ reads
$(1+t)u_e+\sum_{e'\text{ crossing }e}u_{e'}=0$ within that list.
The second edge equation follows from this one and the common
differences. Conversely prefix sums from gap zero recover exactly
these component bits. This gives $\ker(I+X+E)$ and likewise the
other summand. Adding the missing edges cannot destroy cycles.
Equality in (3) implies that every added edge is on the path,
since any cycle containing a new edge would be an additional
cycle.

## The doubled list

Use the circular order
$$
                  1,2,\ldots,2m,2m,\ldots,2,1.
$$
For each chord join the corresponding two entries on the first
half and their two copies on the second half if positive. For a
negative chord join each end to the copy of its mate on the
other half. At a negative singleton join its two copies. Let
$Z$ be the zero-diagonal crossing matrix of these
$2d+f_P+f_Q$ chords. Then
$$
              c(bBaA)=1+2d+f_P+f_Q-\operatorname{rank} Z.        \tag{4}
$$

To see the order, factor the product as $(ba)(aBa)A$. The full
cycle $ba$ visits the even sites increasingly, then the odd
sites decreasingly. Split each site into the slot for $A$ followed
by the slot for $aBa$. An $A$ slot takes the name of the odd edge
at its site, and an $aBa$ slot that of the even edge at the
$a$-mate of its site. Erasing slots with no such edge gives the
displayed list. The swaps are exactly the indicated chords.
A return from an $A$ slot applies its swap before moving to the
second slot, applies that swap and then takes the old successor.
This verifies the product order, including any coincident
original endpoints. Empty slots do not change the cycle count.

For a circular list with disjoint swaps, the number of cycles of
the successor times the swaps is one plus the nullity of their
crossing matrix. In fact, give each cycle a bit. On the list the
difference from a slot to its successor is zero at unused slots
and equal at the two ends of each swap. Agreement of the bit
at one end with the bit just after the other is exactly zero
sum of the differences on crossing swaps. Conversely any such
assignment integrates, with one free initial bit. This proves (4).

Choose one chord from each mirrored pair and in the matrix of the
bilinear form retain it and replace its mate by their sum. The sums
are mutually orthogonal and orthogonal to the singleton chords
by reflection. The pairing of the retained chords with the sums
is precisely $J$. For distinct original chords this counts the
parity of the four endpoints of one mirrored pair between the
ends of a representative of the other. With opposite-half ends
this counts two suffixes, with same-half ends one interval.
In both cases the parity is exactly the original crossing.
The two copies of a single chord cross precisely for sign 1.
Choosing an invertible minor of $J$ and the corresponding
two sets of vectors now gives
$$
                   \operatorname{rank} Z\ge 2\operatorname{rank}J.
$$
Indeed on those vectors the form has invertible off-diagonal
blocks and a zero lower diagonal block.

Summing (2) and (4) gives the exact defect
$$
                   2m+3-s=\operatorname{rank}Z-2k.
$$
When $D$ is invertible,
$$
 \operatorname{rank}Z/2\ge\operatorname{rank}J
       \ge d-\operatorname{rank}\Delta=\dim\ker\Delta\ge k.
$$
The lower inequality on $s$ forces equality throughout. Since the
two images in (1) span the space and their dimensions add to $d$,
they are complementary.

## Separated intervals cannot carry arbitrary pairings

Call a cut of the interleaved list admissible if the corresponding
gap of each colour is on the path of its completed gap graph.
The relevant gap index is the number of positions of that colour
preceding the cut. This is a local sufficient condition on a pass
when, for each colour separately, the gap borders a positive
singleton or is the first or last gap. Indeed (3) holds with
equality. More generally all path gaps can be used whether or
not they border a singleton.

Cut the list into intervals at any such cuts. Make a graph on
the intervals, with one edge for each chord between the intervals
of its endpoints. Call a component a packet. The conclusion is
that **no two chords from different packets cross**.

For the proof, the vector $v_I$ counting the endpoints of each
chord in a single interval $I$ modulo two belongs to
$\operatorname{im}\Delta$. Its dot product with any vector of
$\ker\Delta$ is the total gap difference over the interval in
the two bit assignments of (3). All four boundary bits vanish.
Now order coordinates by packet. The matrix $\Delta$ need not
initially be block diagonal, since its off-diagonal entries
include crossings of chords of the same colour. However, the
single-colour versions of $v_I$ also lie in $\operatorname{im}\Delta$
by the same argument. We can directly show that the relevant
off-diagonal subspaces split.

For each packet $p$, let $V_p$ be its coordinate space, and set
$L_p=V_p\cap\operatorname{im}\Delta$. In any column of $J$ from
a different packet, the part supported on $p$ is a sum of $v_I$
for whole intervals of $p$ strictly between the two ends of
the indexing chord. Thus it belongs to $L_p$. The same holds for
columns of $\Delta$ by using the single-colour vectors. Because
the off-diagonal parts of every column of $\Delta$ individually
belong to its image, its diagonal parts do as well. Hence
$\operatorname{im}\Delta=\bigoplus_p L_p$.

Project now to $\bigoplus_p V_p/L_p$. All off-diagonal blocks of
$J$ disappear in this projection. If $J_{pp}z\in L_p$, extend
$z$ by zero. Then $Jz\in\operatorname{im}\Delta$, hence $Jz=0$
by (1). In particular $\operatorname{im}J_{pp}\cap L_p=0$.
For $q\ne p$, every row of $J_{qp}$ vanishes on
$\ker J_{pp}$, so its transpose lies in $\operatorname{im}J_{pp}$
by symmetry. But it is a column of $J_{pq}$ and therefore in
$L_p$. It must vanish. This proves the assertion.

In particular, if each packet uses exactly two intervals linked
by at least one chord, their pairing in the list is noncrossing.
On $2t$ such intervals the number of choices of partners is at
most $\binom{2t}{t}/(t+1)$ by the usual balanced-parenthesis
encoding. The assertion allows arbitrary internal chords, cell
sizes and signs. It bounds the registration of partners only.

[Direct checks of the three permutation counts, ranks and signs](verify_signed_path_involution_rank.py)
