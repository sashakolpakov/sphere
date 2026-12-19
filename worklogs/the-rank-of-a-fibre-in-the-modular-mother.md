# Compressing coset actions by the free rank left after nine returns

Use the modular mother $M=C_2*C_3$ with $w=(bz)^3z$. Set
$J=\langle\!\langle w^2\rangle\!\rangle_M$. Its quotient is the regular
[48-block action](forty-eight-regular-blocks-in-the-modular-mother.md).
Write $A_d$ for the number of $J$-conjugacy classes of index $d$
subgroups of $J$ passing the first-return test for $w$ in $M$.

Take the core below of a transitive action of $J$ on **any** number
of names. Let $C_k$ count isomorphism classes of passing cores of
rank $k\ge2$. Then
$$
\begin{aligned}
 C_k &\le \sum_{d=1}^{11(k-1)} A_d,\\
 S_N &\le A_{12N},\qquad
 A_d \le 96\cdot 24(96d)\, S_{96d},\\
 A_d &\le C^d\left(1+\sum_{k=2}^{8d+1}C_k\right)
\end{aligned}
$$
for an absolute $C$. In particular unbounded $\log(1+C_k)/k$ is
equivalent to unbounded $\log S_N/N$. A construction can use arbitrarily
many names per unit of rank provided its outputs remain distinguishable
after taking cores. Compression preserves the full group presented
by the returns.

## Free basis and remaining words

Use the $K_{4,4}$ graph of $J$ with the 24 rectangle returns.
The graph has free rank nine. In traversal order use the basis
$$
 AB01,\ AC01,\ AC02,\ AC03,\ AD01,\ AD03,\ AD12,\ BC03,\ AB23 .
$$
Collapse row $A$ and column 0. Use each rectangle $ijuv$ based
in the order $T_{iu}T_{ju}^{-1}T_{jv}T_{iv}^{-1}$.
Successively these introduce one new letter each, occurring once,
so give a free basis with inverse table below. Numbers denote basis
letters and negative numbers denote their inverses. Dots are empty.
$$
\begin{array}{c|cccc}
 &0&1&2&3\\\hline
 A&.&.&.&.\\
 B&.&1&(-8,4,-9)&(-8,4)\\
 C&.&2&3&4\\
 D&.&5&(5,7)&6
\end{array}
$$
The other 15 cyclic words after reduction are
$$
\begin{array}{c|r@{\quad}c|r@{\quad}c|r}
 AC12&-2,3 &AC23&-3,4 &AD13&-5,6\\
 AD23&-7,-5,6 &BC01&2,-1 &BC12&1,-2,3,9,-4,8\\
 BC13&1,-2,8 &BC23&4,-9,-3 &BD01&5,-1\\
 BD02&5,7,9,-4,8 &BD03&6,-4,8 &BD12&1,7,9,-4,8\\
 BD23&-9,-7,-5,6 &CD03&6,-4 &CD12&2,7,-3
\end{array}
$$
The absolute letters in each word are distinct.
[Free-basis check and substitution](verify_modular_free_bases.py)

A $J$-action is now nine arbitrary permutations $X_i$ generating a
transitive group, up to simultaneous conjugacy. The two comparisons
with $S$ use earlier transfers. The [48-block table](forty-eight-regular-blocks-in-the-modular-mother.md)
gives the injection. In the other direction induce from $J$ to the
free group on the two quaternion steps, losing at most eight classes
and multiplying degree by eight. Apply the [three-word construction](three-quaternion-returns-in-the-six-block-mother.md)
and [unrestricted native inverse](a-universal-two-word-return-test-in-the-one-tetrahedron-sphere.md).
These cost at most twelve and $24(96d)$ classes respectively.
These transfers use all 24 rectangles, with no imposed identities.

## The restricted walks

Form a connected bipartite graph $G$. At one shore are the $d$ sites.
At the other are the cycles of each $X_i$, including fixed points,
with colour $i$ and their cyclic orders. Join every site to its cycle
of each colour. Its rank is
$$
       k = 1+8d-\sum_i c(X_i)=1-d+\sum_i(d-c(X_i)).
$$
This is the free rank after the nine pure return families. Indeed, for
each cycle the relation on its directed Schreier arrows expresses
the last arrow in terms of the others. Equivalently one can use a new
vertex with one spoke per site of that cycle, replacing the arrow
$v\to X_iv$ by the spoke from $v$ and the inverse spoke to $X_iv$.
Contracting one spoke gives the inverse change of generators by
successive path products.

For each remaining word $r$ retain the incidences of the colours it uses.
Give sites the cyclic order of the letters of $r$. Give cycle vertices
their specified order for a positive letter and the reverse order for a
negative letter. On the directed edges travel across and take the next
edge in the order at arrival. Use all circuits as relations in the
free group of $G$ after contracting one spanning tree of $G$.
They are exactly the first returns of $r$ in spoke coordinates.
Starting at a site with the first letter, successive pairs of steps
apply its letters in order. Every circuit has such a start, and
distinctness of absolute letters makes the phase unique.

## The core

Prune leaves to exhaustion. If $k=0$ the action passes. If $k=1$
what remains is a cycle. It passes exactly if at least one word uses
all colours of that cycle, since then one circuit goes around once
and otherwise all restricted graphs are forests.

For $k\ge2$ suppress each maximal chain with internal degree two,
allowing loops and multiple edges. Keep the site or cycle type, and
at cycle vertices keep the colour and induced cyclic order. At sites
keep the distinct incidence colours. For a chain list the colours of
its cycle vertices, including any such endpoints, in traversal order
$a_1,\ldots,a_l$. Adjacent entries differ because the intervening
site has different colours on its incidences. Put
$$
 P_i=\{r\mid i\text{ or }-i\text{ occurs in }r\}.
$$
Keep only the ordered record
$(a_1,a_l,\bigcap_j P_{a_j})$, swapping ends on reversal.

For word $r$ take precisely those core edges whose third entry contains
$r$ and read the same circuit rule in the induced orders. Indeed, pruning
a leaf deletes an immediate backtrack or a trivial circuit in each
restriction. A chain missing any incidence leaves at most two attached
paths and detached paths, which also prune away. A complete chain has
a forced continuation at every internal vertex. Thus after identifying
free groups by pruning and suppression the same cyclically reduced
relations occur up to trivial words. This argument works with a common
free group for all 15 restrictions, including disconnected restrictions.

## Realization and counting

Here is the entire finite calculation for shortening edges. Start with
the nine triples $(a,a,P_a)$, then apply
$$
       (a,b,H)\longmapsto(a,c,H\cap P_c)\qquad(c\ne b).
$$
At lengths $1,2,3,4,5$ the numbers of **new** states are
$9,72,219,31,0$. There are 34 different third entries.
The [verifier](verify_modular_core.py) runs this recurrence and compares
actual signed first returns with the restrictions before and after
shortening. The transition depends only on the displayed state, so
the list covers arbitrarily long chains.

Replace each chain by a shortest representative, adding one new site
between each consecutive pair of colours. Use the existing cycle
endpoints when present. Each internal colour position becomes a new
cycle vertex. A singleton list has state $(a,a,P_a)$, which cannot
arise from a longer list since the nine $P_i$ are pairwise incomparable.
Hence shortening never identifies different endpoints or turns a
loop based at a cycle vertex into one vertex. At a site a repeated
incidence would require equal colours. At internal sites these are
excluded by the transition, and at the remaining sites by the distinct
terminal colours. Add all missing singleton cycles at the sites.
The rotation lists now define nine permutations. Connectedness gives
transitivity, and taking the core recovers exactly the prescribed
record up to isomorphism.

Each core has at most $2(k-1)$ vertices and $3(k-1)$ edges by minimum
degree three. Each edge needs at most three internal sites. Thus there
are at most $11(k-1)$ sites, proving the first bound by choosing one
realization per core. This also gives a direct construction rule on
abstract connected multigraphs of minimum degree three. Require the
listed vertex data, compatible endpoint colours and reachable states.
A singleton list requires at least one site endpoint. Check the 15
circuit families in the free group of the graph. All these tests can
be made before introducing any permutations.

Conversely fix one representative of a core and order and orient
its edges once. Restoring chains uses at most $9d$ incidences, so a
composition of their total length and a bounded alphabet per incidence
suffice. At sites use increasing colour order as an auxiliary order.
At each cycle vertex the surviving cyclic order is already given.
Encode all deleted trees as ordered forests inserted into the gaps in
these orders. There are $O(d)$ gaps. A delimiter per gap and the
depth-first traversal of the trees use $O(d)$ symbols, including the
colours. This describes every possible original action up to simultaneous
conjugacy. For rank one start from a cycle with a chosen start and
direction, and for rank zero from a rooted ordered tree. The same
exponential estimate holds. This proves the last bound.

For instance, counting **all** cores of rank $k$ costs at most
$C_1^k k^k$. Give each site its auxiliary rotation as above. Take a
spanning tree with a root corner, encode the ordered tree and the
positions of the $2k$ unmatched darts in its orders in $O(k)$ symbols,
then choose a pairing of these darts and add bounded labels. There are
$(2k-1)!!$ pairings. Consequently rank $O(d/\log(d+2))$ contributes
at most exponentially many degree-$d$ classes, even without testing
the 15 remaining families.
