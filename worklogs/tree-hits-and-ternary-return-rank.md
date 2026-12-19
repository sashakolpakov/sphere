# Tree hits and ternary return rank

Use the [flag mother and its return matrix](disagreement-cycles-of-extensions-in-the-flag-mother.md)
and the [incidence identity](incidence-rank-after-flag-disagreements.md).
The mother acts transitively on $12N$ names with free restrictions
to both factors. Products act rightmost first. Thus
$$
 \Gamma=\langle a,b,t\mid a^3=b^3=(ab)^2=t^2=(at)^2=1\rangle,
 \qquad u=ab,\qquad v=at .
$$
There are $N$ vertices of $Q$, the $A_4$ packets. An edge of $Q$
(a row) has two $a$-orbits as ends, matched by $v$ in three slots.
Each slot has as label the alternating $u,v$ circuit through it,
an edge of $P$.

Orient every row and every alternating circuit independently.
The integral return matrix has one column per circuit. Every
traversal of a $v$-pair contributes $+1$ or $-1$ in its row
according as it follows or opposes the row orientation. This
convention uses the two distinct ends even at a loop. Let $M_p$
be its reduction modulo the prime $p$.

**Theorem.** Suppose $M_p$ maps onto the cycle space of $Q$ for
both $p=2$ and $p=3$. In particular this holds if the first
returns normally generate the flag stabilizer, since their
integral circulations then generate its abelianization.

Take a connected spanning set $I_*$ of edges of $P$, with
$k_*=\beta(I_*)$. Close it under the rule that two supplied
slots of a row supply its third, with multiplicity. Write $I$
for the result. Call a packet missed if all six $u$-pairs there
have labels outside $I$. Let $A$ be the number missed, $q_A$
the number of components of the active graph meeting a missed
packet, and $d$ the number of remaining classes linked by binary
rows. With $J$ as in the incidence identity,
$$
            d+c(J)\ \le\ A+2q_A+2k_*
                   \ \le\ 3A+2k_* .                              \tag{1}
$$
Here $c$ counts connected components, including isolated vertices,
and $c(\varnothing)=0$.

In particular if a **spanning tree hits every packet** at even
one of its six $u$-pairs, all labels follow by the two-slot rule
alone. Indeed $k_*=A=0$ implies $d=0$, and every remaining edge
would belong to a class. The same conclusion holds if the tree
first needs some two-slot deductions before hitting every packet.
If the initial set misses at most $m$ packets, then $A\le m$,
so (1) is linear in $m+k_*$.

## The unused rank of the binary joins

Call a row active, binary or supplied when respectively zero,
one or three slots have labels in $I$. Write $Q_0$ for the active
graph without isolated vertices. Its vertices have degrees four
and two, called $A$ and $B$ packets. A pure $B$ component is
a circuit, allowing a loop or a digon. Put $n_B$ for the number
of such components. The other components have total cycle rank
$A+q_A$.

Recall that $L$ has the labels outside $I$ as vertices and joins
the two remaining slots at each binary row by an edge. Its $d$
components are the classes. On unsupplied names keep $u$ and
replace $v$ by $w$, retaining the active $v$-pairs and joining
the two remaining names locally at each end of a binary row.
Let $s$ be the number of alternating $u,w$ circuits. Put
$$
                          \epsilon=d+\beta(L)-s.
$$
The projected $u,w$ circuits, counting local joins modulo two,
span a space of codimension $\epsilon$ in the binary cycle
space of $L$. This is the projection proof of (3) in the
incidence identity. Each circuit stays in a single class, so
the codimensions add over the components of $L$.

The graph $J$ has one vertex per class and one per component
of $Q_0$. Each $u,w$ circuit visiting an active row is one
incidence between its class and its active component. If $r$
is the restricted binary pairing rank $r_I$, the identities
of that proof give
$$
 \begin{aligned}
 d &= A+q_A+n_B-r,\\
 \beta(J)+\epsilon+r &\le k_* .                                \tag{2}
 \end{aligned}
$$
For the second inequality, the exact identity at the closed set
$I$ has an additional $\beta(K)$ on the left and $\beta(I)$
on the right. Each newly supplied edge gives a triangular pivot
on fully supplied rows, so $\beta(K)\ge |I|-|I_*|$. This absorbs
the increase in $\beta(I)$.

## Signs at binary rows

At each binary row mark its edge in $L$ by one if the two
unsupplied $v$-pairs run in the **same** direction across the row
in the chosen circuit orientations. Mark it by zero otherwise.
Reversing the orientation of an original label toggles the marks
on its cut in $L$, leaving loops unchanged.

The marks sum to zero on the projection of each $u,w$ circuit.
To see this, traverse that circuit and compare the direction on
each $u$ step with its direction in the original $u,v$ circuit.
Across an active $v$ step agreement is unchanged. At a local
join the two original $v$-pairs use the same row end there.
If their directions across the row agree, both point out of
this end or both point in. Consequently the two original $u$
steps at the join both point in or both point out. Traversal of
the join uses one arriving and one departing $u$ step, so agreement
flips. If the two $v$ directions differ, agreement is unchanged.
The total number of flips on a closed traversal is even.

Hence on every class with zero projection codimension the marks
are orthogonal to its entire cycle space. They form a cut, and
we may reverse original orientations to make all marks in the
class zero. Call a class coherent if this is possible. The number
$b_0$ of incoherent classes satisfies
$$
                             b_0\le\epsilon .                    \tag{3}
$$
After these reversals the coherent classes carry consistent
directions on every $u,w$ circuit, inherited from the original
$u$ steps.

Over $\mathbb F_3$ set all coordinates on $I$ to zero and impose
the equations of the binary rows. In each coherent class these
equations identify all its coordinates. In each incoherent class
they force zero. Indeed the transport across an edge of $L$
negates a coordinate for mark one and preserves it for mark zero.
If the marking is not a cut, some closed walk has odd sum and
forces a coordinate equal to its own negative. Thus the domain
has dimension $d-b_0$.

On this domain $M_3$ is injective. The kernel of $M_3$ consists
of cuts of $P$ with signs in the orientation convention for
the columns. To detail the convention, the two $p_0=uv$ cycles
of a label are its ends in $P$. Orient the edge from the end
at which a positively traversed $v$ step starts to the end at
which it finishes. This is consistent since successive starts
differ by $uv$. In a row oriented from one $a$-orbit to the
other, take the three names at the source. For each such name
$i$, the signed endpoint difference for that slot goes from
the $P$ vertex of $i$ to the $P$ vertex of $vi$. The latter
is also the vertex of $a^{-1}i$, since $v=at=ta^{-1}$ and
$t$ stays in a $P$ vertex. The three differences telescope.
Thus the cuts lie in the kernel. Binary surjectivity gives
$|E(P)|=N+|V(P)|$, and ternary surjectivity gives rank $N+1$,
so the cuts exhaust the kernel. No nonzero cut vanishes on
the connected spanning $I$.

## The three routes through a degree-two packet

At a $B$ packet the two active $a$-orbits have a common
$u$-pair $i,ui$. The local routes of $u,w$ through this packet
send
$$
           i\mapsto ui,\qquad ai\mapsto a^{-1}ui,\qquad
                             a^{-1}i\mapsto aui .
$$
Indeed $b=a^{-1}u$ and $b^3=1$ give
$ua^{-1}u=aua$. Thus $uai$ and $ua^{-1}ui$ lie on the same
binary $a$-orbit, where $w$ joins the two unsupplied names.
Interchanging $i,ui$ gives the other route. This reverses the
cyclic order of the three slots. Crossing the next active row
by $v$ reverses it again since $vav=a^{-1}$. Around a pure $B$
component the resulting permutation of three slots is therefore
the identity or a three-cycle.

Let $t_3$ count components with a three-cycle. Each has a single
incident $J$ edge. Its one $u,w$ circuit runs three times around
the component in the same direction, since every packet passes
it from one active end to the other. If its class is coherent,
the three occurrences in each row contribute the same signed
coordinate, so their sum vanishes modulo three. An incoherent
class already has zero coordinate. The ternary image therefore
vanishes on all $t_3$ components. Injectivity and (2) yield
$$
         d-b_0\le A+q_A+n_B-t_3,\qquad t_3\le r+b_0 .           \tag{4}
$$

## Counting the remaining classes

Let $h_A$ count the edges of $J$ on the components meeting an
$A$ packet. Binary class assignments give an image of dimension
$d$ on the active rows, since a binary cut zero on $I$ vanishes.
Projecting away the pure $B$ components loses at most $n_B$
dimensions. Each class contributing to this projection has an
incident edge among the $h_A$ edges. Thus
$$
                        h_A\ge d-n_B=A+q_A-r .
$$
Each pure $B$ component contributes three edges except for the
$t_3$ components contributing one. Counting edges and vertices
gives
$$
 \begin{aligned}
 \beta(J)
   &= h_A+3n_B-2t_3-d-q_A-n_B+c(J)\\
   &\ge n_B-2t_3-q_A+c(J).
 \end{aligned}
$$
Now (2)–(4) imply
$$
 \begin{aligned}
 d+c(J)
   &\le A+2q_A+\beta(J)+2t_3-r\\
   &\le A+2q_A+\beta(J)+r+2\epsilon\\
   &\le A+2q_A+2k_* .
 \end{aligned}
$$
This proves (1).

## Omitting return relations

For $U\subset E(P)$ let $G(U)$ be the point stabilizer modulo
the normal closure of the first returns outside $U$. Then
$$
        \operatorname{rank}_{\rm gen} G(U)
          \le |U|+k_*+d\le |U|+3k_*+3A ,                        \tag{5}
$$
where the rank is the minimum number of group generators. In
particular a spanning tree hitting all packets gives the bound
$|U|$ simultaneously for every $U$.

Indeed, add one representative label per remaining class to
$I_*$. The two-slot rule now recovers every label, since after
the original forced steps it propagates through each connected
component of $L$. Order the recovered labels $e_1,\ldots,e_m$
by forcing time and choose their respective forcing rows
$f_1,\ldots,f_m$. Each such row contains $e_i$ exactly once
and contains no later label. Hence the restricted return matrix
on these rows and columns is triangular with unit diagonal
modulo two. The complement of the $f_i$ in $Q$ is connected.
Otherwise a nonzero cut of $Q$ supported on these rows would
annihilate all return columns, contradicting the triangular minor.

Choose a spanning tree in the complement. By the
[free basis and return words](a-quarter-bound-in-the-flag-mother.md#the-return-matrix),
the stabilizer has $N+1$ generators, one per cotree edge.
The word of $e_i$ uses the generator of $f_i$ exactly once,
and among the other $f_j$ uses only those with $j>i$. Eliminate
these generators in decreasing order of $i$, skipping $e_i\in U$.
Earlier eliminations in this order introduce no occurrences of
the next generator, so each retained word indeed solves for it.
There are $N+1-m=k_*+d$ generators outside the list, since
$|E(P)|=N+|V(P)|$ and the enlarged initial set has size
$|V(P)|-1+k_*+d$. This proves (5).

Thus even a single omission with large generator rank obstructs
small simultaneous values of $A$ and $k_*$. The estimate gives
a necessary condition for a tree-hitting construction. It does
not produce such a tree in an arbitrary action.

[Signed ranks, incidence counts and triangular complement checks](verify_flag_disagreement_incidence.py)
