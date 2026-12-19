# Disagreement cycles of extensions in the flag mother

Use the [mother group](mother-group-permutation-coordinates.md)
$$
 \Gamma=\langle a,b,t\mid a^3=b^3=(ab)^2=t^2=(at)^2=1\rangle
         = A_4*_{C_3} S_3
$$
acting transitively on $12N$ flags with free restrictions to the
two finite factors. Products act rightmost first. Put
$$
           u=ab,\qquad v=at,\qquad p=b^{-1}t=uv .
$$
Fix the restriction to $\langle b,t\rangle$ on numbered names.
The unknown $u$ pairs the cycles of $p$ in reverse cyclic order
and satisfies
$$
                     (u b^{-1})^3=1 .
$$
In fact $u,v$ are involutions, and a pair of coincident orbits
of $u$ and $v$ causes no problem. Each component of their
alternating graph has two $p$-cycles exchanged by $u$.
Conversely $a=u b^{-1}$ determines the extension. Always require
the finite-factor and transitivity tests on actual extensions.

The criterion we use on a reference extension is that the first
returns of $p$ span the binary abelianization of a point stabilizer.
Normal generation implies this criterion. No such condition on a
competitor is needed for the disagreement test.

## Two incidence graphs

Write $Q$ for the graph on $A_4$ packets with one edge per $S_3$
packet, its two ends the two $a$-cycles therein. It has $N$
vertices and $2N$ edges. Write $P$ for the graph on
$\langle b,t\rangle$-orbits with one edge per $\langle u,v\rangle$
orbit, its two ends the two $p$-cycles therein. A loop still
has two ends. Both graphs are connected by transitivity.
Write $V=|V(P)|$ and $E=|E(P)|$.

Define the binary matrix $M$ with rows $f\in E(Q)$ and columns
$e\in E(P)$. Take either of the two $a$-cycles in $f$ and count
its three positions by their $e$ labels, reducing multiplicities
modulo two. This is well defined, since $v$ pairs the two
$a$-cycles and preserves $e$. This same matrix reads the
[return circulations](a-quarter-bound-in-the-flag-mother.md#the-return-matrix).
In an alternating $u,v$ circuit, each $v$ step uses the edge of
$Q$ given by its $S_3$ packet and each $u$ step stays within
one $A_4$ packet. Each $v$ step of that packet is counted once
by the chosen $a$-cycle. Thus the criterion says exactly
$$
                    \operatorname{im} M=Z_1(Q;\mathbb F_2),
              \qquad \operatorname{rank} M=N+1.                  \tag{1}
$$
Moreover the binary cuts of $P$ lie in $\ker M$. A step of
$a=u b^{-1}$ crosses the edge of $P$ at its arrival, since
$b^{-1}$ stays in a vertex of $P$ and $u$ exchanges ends.
The three edges of a row therefore form a closed walk in $P$.

For clarity the cut space is the **entire** kernel. On each
$\langle b,t\rangle$-orbit the permutation cycle inequality for
$b^{-1},t$ gives, on summing,
$$
            4N+6N+2E\le 12N+2V .
$$
On the other hand (1) and the $V-1$ cuts force $E\ge N+V$.
Hence $E=N+V$, all the cycle inequalities are equalities and
$\ker M$ consists of the cuts. In particular prescribing an
edge function to vanish on a spanning tree of $P$ makes $M$
an isomorphism onto the cycle space of $Q$.

## Where can two extensions differ?

Fix a set $I$ of edges of $P$ and give their actual $u$
pairings, including offsets. Let $Q_0$ be the spanning subgraph
of $Q$ on rows whose three positions all avoid $I$. A row
meeting $I$ even twice is excluded, regardless of its binary
entry in that column. Put
$$
 \begin{aligned}
 L_I &=\{z\in \mathbb F_2^{E(P)}:
      z|_I=0,\ (Mz)|_{E(Q)\setminus E(Q_0)}=0\},\\
 d_I &=\dim L_I .
 \end{aligned}
$$
Then, with $\beta$ the cycle rank and $c_P(I)$ counting
components on the full vertex set of $P$,
$$
             d_I\le c_P(I)-1+\beta(Q_0).                         \tag{2}
$$
Indeed $M$ maps this space to cycles supported on $Q_0$.
Its kernel there consists of cuts constant on the components
of $I$. When $I$ is a forest there is equality, since any
preimage of a cycle on $Q_0$ can be corrected on a forest by
a cut. For general $I$ the dimension can be computed without
elimination. Set the $I$ positions to zero and impose even
parity at every row meeting $I$. This only forces zeros or
equates two coordinates. Count the remaining equivalence
classes, omitting those forced to zero.

There is an exact correction to (2). For cycles $x$ of $P$
and $y$ of $Q$ define
$$
       \lambda(x,y)=x^{\mathsf T}z,\qquad Mz=y .
$$
This is a well-defined perfect pairing. The preimage is unique
modulo cuts, whose annihilator is exactly the cycle space of
$P$, and both cycle spaces have dimension $N+1$. Write $r_I$
for the rank of this pairing restricted to cycles on $I$
against cycles on $Q_0$. Then
$$
                   d_I=c_P(I)-1+\beta(Q_0)-r_I .                \tag{2a}
$$
Indeed a cycle $y$ supported on $Q_0$ has a preimage vanishing
on $I$ precisely when the restriction of a preimage to $I$ is a
cut there. This is precisely orthogonality to every cycle on
$I$, since vertex potentials on that subgraph extend to $P$.
The kernel dimension is unchanged. In particular, if $I$
connects $P$, full column rank of the restricted pairing
suffices even when $Q_0$ contains cycles.

**Disagreement theorem.** If $\tilde u$ is a competing extension
agreeing on $I$, mark an edge $e$ of the reference $P$ by
$z_e=1$ if $u$ and $\tilde u$ differ at one of its names.
Then $z\in L_I$, and $Mz$ is precisely the indicator of the
rows with **all three** occurrences marked. In particular those
rows have even degree at each $A_4$ packet. If $I$ connects
$P$, any distinct competitor requires a nonempty cycle of
such rows. A forest of untouched rows gives uniqueness.

To prove this, agreement at a single name propagates to both
whole $p$-cycles, by involutivity and reversal of $p$.
In each $a$-cycle the three applications of $u$ have as outputs
the three positions of the cycle. Agreement at an output and
agreement at its input are equivalent by involutivity.
Two agreed applications force the third by
$(\tilde u b^{-1})^3=1$, starting just after the potentially
changed application. This rules out exactly one changed
occurrence, including repeated edge labels. Thus odd parity
means three changes. Now use (1) and the cut kernel.

## Counting

For fixed numbered $b,t$ and supplied pairings on $I$, the number
of extensions with $d_I\le d$ satisfying (1) is at most
$$
                             2^{O(N)} d! .                       \tag{3}
$$
In each extension choose one edge of $P$ per unforced class
above. Give its pairing of $p$-cycles, with offset. Any second
extension with the same record has $z=0$ on these coordinates,
so $z=0$ on all coordinates by the theorem. It is unnecessary
to specify the classes, the labelling of $P$ edges or $Q_0$.
Mark the at most $2d$ selected cycles on the known permutation
$p$. If $s$ pairs were selected there are $(2s-1)!!\le2^s s!$
possibilities on them, and all offsets together cost at most
$2^{12N}$ choices by multiplying the lengths of the cycles.

For a bound on conjugacy classes, first install any spanning
tree $I_0$ of $P$ at cost $2^{O(N)}$ including the $b,t$ data.
To detail this count, a component of $b,t$ is a permutation
map with rotations $b^{-1}$, matching $t$ and equality in the
cycle inequality. Its rooted record has exponential count by
an ordered spanning tree, interspersed slots and the noncrossing
pairing of the slots outside the tree. Root $I_0$ at one component.
At every component mark its parent cycle if present and its
child cycles among its $p$-cycles. Visit the children in
the order of the marked cycles in the component record.
This lists the components with no permutation of repeated
types to pay for. Give each tree pairing its offset.
The total size, including component separators, is linear.

Now select $s$ further pairs and write $I$ for the result.
The same bitmap and pairing count as in (3) applies to the
additional selections. In particular one obtains
$$
 S_N\le C^N \max_{\rm passing\ actions}\quad
        \min_{I\ {\rm connected\ spanning}}
                  \big((|I|-V+1)!\ d_I!\big).                   \tag{4}
$$
The maximum is on index $12N$ coset actions. In this statement
$I$ may be chosen separately after the full extension is known.
Indeed the complete record specifies the numbered restriction and
the two lists of pairs. The uniqueness argument with either
candidate as reference then forces the whole extension. The
[flag dictionary](mother-group-permutation-coordinates.md)
passes to unmarked objects.

For example the right side is exponential on any family admitting
connected $I$ with
$$
           |I|-V+1+\beta(Q_0)=O(N/\log(2+N)).
$$
It suffices that the rows missed by $I$ have small **cycle rank**,
even when they are numerous. The [earlier deletion condition](deleting-face-hitting-meridians-in-the-flag-mother.md)
asks that $I$ meet every row. At the other extreme, for one
$\langle b,t\rangle$ orbit and $I$ empty, (2) gives $d_I=N+1$.
Thus (4) still needs a bound on the minimum for arbitrary actions.

[Checks on the two matrices, comparison of extensions and residual ranks](verify_disagreement_cycles.py)
