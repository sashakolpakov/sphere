# Ordering the factor orbits in the flag mother

Let $\Gamma=A_4*_{C_3}S_3$ act transitively on $12N$ flags,
freely on each factor. Use the
[mother group coordinates](mother-group-permutation-coordinates.md)
and impose the normal generation test on $b^{-1}t$.
Let $Q$ have one node per $A_4$ orbit and one edge per $S_3$ orbit,
with incidences given by the $C_3$ orbits. It is four-regular.
Write $E$ for the number of orbits of $\langle ab,at\rangle$,
one per alternating circuit. Thus $E=N+v$ with $v$ the number
of vertex residues. Count conjugacy classes of point stabilizers.

Order the $N$ nodes arbitrarily. Write $b_T$ for the number of
incidences at $T$ leading to strictly earlier nodes, counted with
multiplicity. Let $n_i$ count nodes with $b_T=i$ and let $\ell$
count loops of $Q$. Define
$$
 d_{<}=5n_0+3n_1+n_2-E+1
      =n_3+3n_4+2\ell-v+1.                                      \tag{1}
$$
The equality uses $\sum b_T=2N-\ell$.

**Bound.** The number of action classes admitting some order
with $d_{<}\le d$ is at most $C^N d!$ for an absolute $C$.
In particular it is exponential if $n_0+n_1=O(N/\log(2N))$,
since $d_{<}=4n_0+2n_1-n_3-n_4-v+1$.
One may use different orders on every action. No order is
transmitted.

## Proof

Use the [two matching rules](two-closure-rules-for-a-flag-mother-matching.md).
In that notation the local positions at $T$ are the six
$P_1$ pairs and each of the four $P_0$ triples joins three positions
in a triangle. Any two of these triangles have exactly one position
in common. Each angle in one of them is one reading of a pair of
$B=P_2P_0$, so supplying the pair supplies the opposite reading too.

Process the packets in the chosen order. At $T$ use just the
$b_T$ triangles known from strictly earlier packets. Include all
six positions, including isolated ones. The numbers of components
for $b_T=0,1,2,3,4$ are respectively
$$
                            6,4,2,1,1.
$$
Connect the components by choosing angles of $T$, possible since
the union of all four triangles is connected. Put the corresponding
pairs of $B$ in $S$. Ignore any savings from coincident pairs.
The total number chosen is at most $5n_0+3n_1+n_2$.

Starting from the union $S$, induction in the same order now
recovers every packet by rule 2 alone. The six positions are
connected by known steps of $P_0$ and $P_1$, and every opposite
reading is available immediately. The argument uses distinct
local positions even if two of them represent the same alternating
circuit, and makes no assumption on loop matchings.

The graph $D(S)$ on the $E$ alternating circuits is connected.
Indeed each step of rule 2 projects to a path already present
in $D$, since $P_1$ and $P_2$ stay in one circuit. So the
completion leaves the components unchanged and the completed
graph is connected by transitivity. Consequently
$$
             0\le r_A(S)-r_D(S)\le |S|-(E-1)\le d_{<}.
$$
The matching bound gives the claim. In particular no factor $N!$
for optimizing over orders appears.

## Reading the cost on the return words

Suppose $Q$ has no loops. On each alternating circuit $e$, read
the cyclic list of packets visited. Let $m_e$ be the number of
strict local minima in that list, counting visits separately.
A minimum at $T$ uses two incidences leading to later packets.
Every pair of such incidences has a unique local position by
regularity of the $A_4$ action. Hence
$$
         \sum_e m_e=\sum_T\binom{4-b_T}{2}=6n_0+3n_1+n_2,
 \qquad d_{<}=\sum_e(m_e-1)-(n_0-1).                            \tag{2}
$$
The same sum of extrema occurs on reversing the order, with
$n_4$ in place of $n_0$ in the correction.

## Comparison with binary cycle bases

For the [hexagon strips](hexagon-strips-force-linearly-many-full-nodes.md),
every binary basis method subject to the load-three and local
exclusion conditions there has linear deficiency. Order the 96
initial packets first and then both strips by increasing level.
Every later packet has at least two incidences to earlier packets,
including those at the very first level. Thus (1) is at most
$384$ for every length. The argument works unchanged with any
bounded initial table followed by arbitrary packets with at least
two earlier incidences. This is a bound on all the actions admitting
such an order. Neither the existence of a suitable order for
arbitrary passing actions nor a converse to the matching bound
is assumed.

[Checks of the order formula and reconstruction](verify_packet_order_cost.py)
