# Idempotent registrations on paired wires

The [paired-wire test](paired-wires-for-two-registrations-in-the-mother.md)
carries the unrestricted growth question with all signs positive,
$g f^{-1}$ idempotent, and a prescribed first element of every nonempty
fibre. There is a decoder in these coordinates. Even when arbitrarily
large fibres are present, no assignments between two-element packets
need to be stored.

Products of functions in this note act **rightmost first**. Put
$c(W)$ for the cycle count of a permutation. Fix $n$ indices and set
$T=g f^{-1}$. In the sector considered here the roots are the fixed
points of $T$, also its image. The ordered $g$-fibre at a root $r$
starts with $f^{-1}r$. Let $q$ be the number of roots and $m_k$ the
number of fibres of size $k>0$. Write $I(\mathbf m)$ for the number
of passing inputs of these sizes up to simultaneous renaming. Then
$$
 I(\mathbf m)\ \le\
 \min\left\{384(11n-3) S_{16(11n-3)},\
               C^n\prod_{k\ge3}m_k!\right\}.                    \tag{1}
$$
For the second bound it suffices to pass the binary rank test in
place of the group test. In particular the count is exponential
if the number of fibres of size at least three is $O(n/\log n)$,
regardless of their total size. A sharper bound below charges each
degree $3\le k\le7$ at $22(k-2)/113$ of one assignment and gives
$$
                 \log I(\mathbf m)
        \le \frac{110}{791}\,n\log n+O(n).                       \tag{1a}
$$
Here $n$ counts wire indices.

## Two permutations read from the lists

At a root $r$, apply $f$ to its ordered $g$-fibre and use the resulting
list as a cycle of $V$, starting at $r$. The $V$-classes are the
$T$-fibres. For the moment suppose each $f$ cycle meets a root.
This is necessary on a binary pass. Indeed, assign zero to all
letters except the indices of a cycle avoiding the roots, assigning
one to those indices. This solves all the binary equations.

Let $L$ be the first return of $f$ to the roots, extended by the
identity elsewhere, and put
$$
                U=L^{-1} f,\qquad t=c(f).
$$
Each $U$ cycle starts at a root and reads all sites up to but
excluding the next root of its $f$ cycle. Thus $c(U)=c(V)=q$ and
each root selects one incidence of its $U$ and $V$ cycles. All
these data are reversible. Given $U,V$ and a set of roots meeting
each cycle of each permutation exactly once, choose any permutation
$L$ of the roots. Extend it by the identity, put $f=L U$,
$g=T f$ with $T$ mapping each $V$ cycle to its root, and order the
$g$-fibres using $f^{-1}$ of the rooted $V$ lists.

The group of the wires has precisely the positive presentation with
one letter per $V$ cycle and its words read in $U$ order. Indeed the
equation at $f^{-1}j$ reads
$$
                   b_j=b_{f^{-1}j}\, b_{Tj}.
$$
Every root forces $b_{f^{-1}r}=1$. Along each run starting at a root
$r$, multiply the $V$ letters in order to recover the successive
$b$ values. The last value must be one, exactly the stated word.
The argument includes singleton runs. In particular this works
over every group.

## Rotation and the exact cycle count

Let $P$ be the successor on the $Y$ vertices obtained by starting
at $X_i$, traversing the list for $f(i)$, and arriving at $X_{f(i)}$,
repeating through empty lists. This is the first of the two tracks
of a list. It visits $Y_j$ at the internal occurrence $D_j,C_j$.
After applying $f$ to the labels, this order concatenates the
rooted $V$ lists in $L$ order. Thus
$$
                 P=f^{-1} L V f=U^{-1} V L U,\qquad c(P)=t .
$$

The other track for root $r$ starts at $Z_{f^{-1}r}$ and immediately
returns to the same vertex. It then visits the other
$Z_{f^{-1}j}$ in the rooted $V$ list and ends at $Y_r$. Each of
these other vertices has a branch to $Y_j$ from the empty list
at $j$. Consequently the slot graph is connected precisely when
$P,V$ act transitively together. Its face count is
$$
                    c(\pi\mu)=t+q+c(V^{-1}P).                   \tag{2}
$$
For the orders of the paired-wire test, first follow an edge and
then rotate. At $Y$ the order is $(3,2,4)$, at $Z$ it is $(5,7,6)$.
The transitions $3\to2$ give one circuit per primary cycle, through
any intervening $X$ vertices. Each initial loop on the other track
gives one circuit from $5\to7$. Starting instead at slot 4 of $Y_j$,
the walk returns to slot 3 of $Y_{Vj}$: at a nonroot it proceeds to
the next branch or to the final attachment, and at the root it runs
back to the initial loop and takes the first branch or attachment.
Then it follows the first track backwards to slot 4 of $Y_{P^{-1}Vj}$.
These circuits exhaust the slots, giving (2).

Put
$$
                       F=U V^{-1} U^{-1} V .
$$
By cyclic permutation of factors $c(V^{-1}P)=c(F L)$. Thus the
rotation test is transitivity of $P,V$ together with
$$
                         c(F L)=n+2-q-t.                        \tag{3}
$$

## Every connected extremal positive system occurs

Suppose $U,V$ generate a transitive group, the positive presentation
above is trivial and
$$
                          c(F)=n+2-2q .                         \tag{4}
$$
This is the [positive commutator condition](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md)
since $F$ is conjugate to $U^{-1} V U V^{-1}$. The exponent matrix
is invertible. A nonzero determinant term chooses one shared
incidence for each row and each letter. Choose one actual site
in each such incidence as root.

On every $F$ cycle meeting the roots, take the **reverse** of
its induced cyclic order on the roots. Let $L$ be the product of
these disjoint cycles, with unselected names fixed. Each of the
$q-t$ transpositions of a shortest expansion splits a cycle when
multiplying $F$ by $L$. Equivalently on a circle with $k$ roots
the new permutation closes each of the $k$ gaps independently.
This proves (3).

For connectivity, the pair $V,U^{-1} V U$ is transitive. A
$V$-constant function invariant under the second permutation
is still $V$-constant after transport by $U$. The sums on $U$
cycles have not changed, so injectivity of the exponent matrix
forces the original function to be $U$-invariant as well. Now
$V L$ only joins $V$ cycles, since each cycle contains just one
root. Therefore $V,U^{-1} V L U$ are also jointly transitive.
This proves passage, and reading the two lists recovers $U,V$
with no extra multiplicity.

Conversely for connected $U,V$ and full binary rank the same
transitivity argument and the permutation Euler inequality give
$c(F)\le n+2-2q$. Equality in (3) then forces (4) and a gain of
$q-t$ cycles on multiplying by $L$. In particular if $f$ is
required to be full, all selected roots must lie on one $F$
cycle in reverse order. The construction above removes that
requirement by allowing several cycles of $f$.

For completeness the construction works for $o$ joint orbits as
well, replacing (4) by $c(F)=n+2o-2q$. Within each orbit the two
cycle counts agree by the common roots. First take the reverse
orders above. Then compose $L$ on the right by one cycle through
one root per orbit. This decreases both $t$ and $c(F L)$ by $o-1$,
giving (3). The new $V L$ now connects the orbits, so the pair
$V,P$ is transitive. Conversely the componentwise Euler bounds give
$c(F)\le n+2o-2q$. In multiplying $F$ by any $L$ giving a connected
input, at least $o-1$ of its $q-t$ transpositions must merge
cycles, since $L$ has to connect the original joint orbits.
Thus (3) again forces equality.

The unrestricted comparison follows from the cited positive
reduction and the paired-wire count. In the direction from
unmarked spheres, the connected positive inputs there have only
doublets and triples, with $3j$ doublets and $j$ triples on $9j$
positions. The first inequality in (1) is the signed-wire bound
specialized to this sector.

## Recovering the assignments

Encode $P,V$ up to renaming. These cost at most $C_0^n$ choices
since by (2) they give a connected plane rotation with orders
$P^{-1},V$. For example, record a rooted ordered bipartite spanning
tree, mark the remaining slots in its traversal order, and use a
noncrossing matching after contracting the tree. Mark the roots
in the $V$ lists. Also mark the heads $f^{-1}r$ in $P$ order.
Each $P$ cycle has a head. Its consecutive packets, from one head
up to but excluding the next, are mapped by $f$ position by
position onto the rooted $V$ lists. Call these lists the targets.
Each target has one root and its other sites are called leaves.

Supply the assignments of packets of length at least three to
targets of the same length. This costs $\prod_{k\ge3}m_k!$ choices.
The following rules recover the rest. For any site $i$ define
$E(i)$ to be the first head reached on iterating $f$ forward
starting at $i$, allowing zero steps. This records the individual site. Initially record $E(i)=i$ at all heads.

1. If a source packet with head $h$ maps to the target rooted at $r$,
   then $E(r)$ is the next head after $h$ on its $P$ cycle, cyclically.
   Conversely, knowing $E(r)$ identifies the packet by taking the
   preceding head. This includes one packet on a cycle, and also
   includes a target root that is itself a head.
2. Whenever a packet assignment is known, all its nonhead positions
   $u$ satisfy $E(u)=E(f(u))$. Copy known values in either direction.

For the first rule, $f(h)=r$ and the next root of this $f$ cycle is
$Lr$. Its predecessor is the next head both on the $f$ cycle and
in the $P$ packet order. The second rule follows from the definition
of the first hit. Apply these rules to closure using only the supplied
assignments and the assignments so recovered.

Let $X$ be the sites whose $E$ is still unknown and let $a$ be
the number of unassigned targets. Their roots are exactly the $a$
roots in $X$. All sites of $X$ are nonheads. The sites of $X$
in assigned packets map injectively to the $|X|-a$ leaves in $X$.
The remaining $a$ source packets have length at most two, so contain
at most $a$ sites of $X$. Both inequalities must be equalities.
In particular every unassigned packet is a doublet with nonhead
in $X$, and every leaf in $X$ has its preimage in an assigned packet.

Now set $b_i=1$ on $X$ and zero elsewhere over the binary field.
The root equations hold because all heads are zero. For an assigned
target with leaf $j$ the equation $b_j=b_{f^{-1}j}+b_{Tj}$
holds because the first two values agree by rule 2 and the root
is outside $X$. For each unassigned doublet the left side is zero
and both terms on the right are one. Consequently this is a
solution of the binary system. Full rank gives $X=\varnothing$,
so every packet has been recovered. This proves (1). In fact
assignments to targets rooted on heads follow from rule 1 immediately,
even in large degrees. The same argument therefore uses the
factorials of counts with those targets excluded.

## Using higher degrees at a fractional cost

Choose any set $D$ of degrees at least three. Supply the assignments
in these degrees. Set
$$
            a=\sum_{k\ge3,\ k\notin D} (k-2)m_k .
$$
Then
$$
 I(\mathbf m)\ \le\ C^n
            \left\lfloor\frac{22a}{113}\right\rfloor!
                   \prod_{k\in D}m_k! .                         \tag{5}
$$
The same bound holds with binary rank in place of the trivial group.

For the proof, change one position in every source packet. Replace
the head $h$ by the *next* head in $P$ order. Leave every other
position unchanged. This gives a partition because the replacement
permutes the heads. The unknown assignments are now precisely
transitions of $U$. Indeed if $f(h)=r$ then the next head is
$f^{-1}Lr$, and $U(f^{-1}Lr)=r$. At every nonhead $f=U$.

Use one site per source packet and per target, with one port per
position. Link equal indices across the two copies. Match the sites
by the assignments, with the crossing at each matched pair sending
the $j$-th source position to the $j$-th target position. Alternating
circuits of crossings and links are the $U$ cycles. The binary
matrix with rows the matched pairs and columns the circuits is thus
the transpose of the positive exponent matrix. Suppress each supplied
assignment by composing its known crossings with the links. Keep
only the remaining rows. A circuit that disappears has zero entries
there, so full row rank is preserved.

For an unsupplied degree $k>3$, split the source site and its mate
in exactly the same way. Use a path of $k-2$ sites of degree three,
with the original $k$ positions in order as external ports and a
fixed link at each path edge. Each of the end sites has two external
ports, each other site one. Match corresponding path sites with
identical port numbers. All old circuits persist, and each path edge
gives one new circuit, crossing exactly the two consecutive pairs
at the ends of the edge. A row dependence must therefore give equal
coefficients along each path. Projecting onto the original circuits
then rules out every nonzero dependence. The split uses fixed
links only. Knowing the final matching recovers every original
assignment by reading its first site.

We now have the [cubic parity decoder](linear-decoder-for-cubic-parity-pruning.md)
with $O(n)$ pairs and at most three ports per site. Discard columns
to obtain an invertible square matrix. Clear every row of degree one
or two by free reverse steps. Each such step preserves invertibility,
being elimination at a nonzero entry by column operations, and never
increases any remaining row degree. Thus the residual size is at
most $a$. The [binary pruning estimate](choosing-the-row-before-the-distant-deletion.md)
gives at most $\lfloor22a/113\rfloor$ seeds for this matrix.
The decoder counts all these matchings, including their initial
free reverse steps, with only an exponential factor beyond the seed
factorial. This proves (5). Taking $D=\{k\ge8\}$ gives (1a) since
$22(k-2)/(113k)\le110/791$ for $3\le k\le7$ and
$1/8<110/791$. The number of degree profiles is also at most
exponential in $n$.

[Checks for the two rotations, words and packet decoder](verify_idempotent_registration_wires.py)
