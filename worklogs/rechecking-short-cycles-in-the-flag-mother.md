# Rechecking short cycles in the flag mother

With the [flag mother and return conventions](a-quarter-bound-in-the-flag-mother.md#the-return-matrix),
let $b_H$ be the binary first Betti number after killing the first
returns. For index $12N$ and free restrictions to the two factors,
$$
 \log\#\{[H]: b_H\le h\}
    \le \left(\frac{6}{35}N+\frac{212}{245}h\right)\log(N+1)+O(N).
                                                               \tag{1}
$$
In particular $\log S_N\le(6/35)N\log(N+1)+O(N)$.
The graph argument takes place before choosing the flag tree,
as in [selection by cliques](selecting-cliques-of-first-returns-in-the-flag-mother.md).
Here an unsuccessful cycle can become useful after other cycles
have been installed.

## Short independent cycles

Let $D$ be the connected four-regular graph obtained from the factor
orbits by suppressing the degree-two side. It has $N$ vertices and
$2N$ edges, with loops and parallel edges allowed. Its cycle rank
is $g=N+1$. Each edge occurs three times across the full list of
alternating return circuits. The binary edge circulations of the
circuits have rank $g-b_H$, since passing to cotree coordinates
is an isomorphism on the cycle space.

Decompose the odd edge support of each circuit into edge-disjoint
simple cycles, allowing loops and digons. This can be done by
following unused edges until a vertex repeats and removing that
cycle. The supports are even at each vertex. From the resulting
list choose $g-b_H$ independent simple cycles. They need not be
returns themselves. Their lengths sum to at most $6N$, and each
edge is still used at most three times.

## Recheck after every addition

Maintain a known subgraph $G$, initially empty, consisting of the
union of all accepted cycles. Call a component large if it has
more than $L$ vertices. In phase $j=1,\ldots,10$ accept any
previously unaccepted selected cycle of length at most $j$ if
its intersection with **each** large component is connected or
empty. Count isolated vertices in the intersection. In particular
a cycle already contained in $G$ is accepted automatically. Repeat
until no eligible cycle of length at most $j$ remains. The length
of a cycle accepted in phase $j$ can be smaller than $j$.

Let $k_j$ count acceptances in phase $j$, with $k=\sum k_j$,
and $k_0$ count the automatic acceptances over all phases.
Write $R$ for the final cycle rank of $G$. Independence implies
$D_0=R-k\ge0$.

Maintain a spanning forest of $G$ by extending it at each step.
Call an acceptance costly when its intersection with some small
component is disconnected. Each nonautomatic acceptance increases
the cycle rank by at least one. Each costly one increases it by
at least two. Indeed contract each old component met by the new
cycle. The new edges make a connected closed trail, with no
repeated edge by simplicity. A disconnected intersection gives
at least four incidences at one contracted vertex. Since every
vertex has degree at least two, the rank increment is at least
two. Consequently the number of costly acceptances is at most
$$
                            D_0+k_0 .                           \tag{2}
$$

## Counting exposed ports

At the end of phase $l$ let $M_l$ count all selected cycles of
length at most $l$. Every unaccepted one of these meets some
current large component in at least two distinct runs. At the
ends of each run, including a one-vertex run, it uses two ports
at that component whose edges lie outside $G$. Thus each
unaccepted cycle uses at least four such ports. Each port can
be used by at most three selected cycles.

Let $V,E,c$ count vertices, edges and components of the current
large part of $G$. Its cycle rank $R_L=E-V+c$ is at least the
number of acceptances there. There are $4V-2E=2E-4R_L+4c$
exposed ports. Also $c\le N/L$, and $E$ is at most the sum of
the phase numbers of the nonautomatic acceptances in this part.
It follows that
$$
        M_l\le\sum_{j\le l}w_j k_j-k_{0,\le l}+3N/L,\qquad
        w_j=\max(2,3j/2-2),                                   \tag{3}
$$
where $k_{0,\le l}$ counts automatic acceptances through phase
$l$. In detail, add the number accepted to $3/4$ times the
exposed port count. Each ordinary acceptance in a large
component contributes at most $1+3j/2-3$, each automatic one
there at most $1-3$. An acceptance in a small component contributes
one, also at most $w_j-1$ in the automatic case.

Put $a_j=1/w_j$ through ten and zero thereafter. Multiply (3) by
$a_l-a_{l+1}$ and sum. Every selected cycle of length $q$ contributes
$a_q$ on the left. On the right every acceptance contributes one,
with a saving of at least $a_{10}=1/13$ for an automatic one.
For integer $q\ge1$,
$$
               a_q\ge 16/49-3q/98 .
$$
For $3\le q\le10$ this is the tangent of $2/(3q-4)$ at six.
For $q=1,2$ use $1/2$, and from eleven onwards the right side
is negative. Hence
$$
 k\ge \frac{16}{49}(g-b_H)-\frac{3}{98}\cdot6N
                  +\frac{k_0}{13}-\frac{3N}{2L}
   \ge \frac N7-\frac{16b_H}{49}
                  +\frac{k_0}{13}-\frac{3N}{2L}.              \tag{4}
$$

## Reading the extra pairs

Extend the final forest to a spanning tree of $D$ and give the
usual rooted flag tree, with local port labels. Its cost is
$O(N)$ bits. There are $R$ additional edges of $G$ outside
the tree. Mark their ports and orient them for reading.

When a cycle is accepted the newly chosen forest edges connect
all its vertices after contracting the old components it meets.
Before contraction, connect the visits to each large component
along the old intersection path of length at most ten. Do this
also in small components with connected intersection. In any
other small component use the old spanning tree there, of
length less than $L$. The resulting connected graph uses only
old known edges and new forest edges. Thus every new cotree edge
has a path between its two sites of bounded length for an ordinary
acceptance and $O(L)$ length for a costly one. There are at most
ten new cotree edges at any acceptance. Loops allow the empty path.

Store these paths as words over the four ports at each source,
including a final port number identifying the mate at the destination
vertex and the bounded slot identification. A read waits at a
missing edge. Every completed read installs a true edge, since
all the steps it used are fixed. The acceptance order proves that
repeated scans finish. The words use
$O(N)+C L(D_0+k_0)$ nats for an absolute $C$ by (2). The
acceptance order, cycle list and forest history need no record.

Delete the $R$ installed cotree coordinates from the original
return matrix. The remaining rows have rank at least $g-b_H-R$
and still have at most three occurrences each. The
[binary one-fifth decoder](linear-decoder-for-cubic-parity-pruning.md#binary-one-fifth-bound-with-linear-remainder)
therefore needs at most $(g-R+4b_H)/5$ supplied pairs. The
already installed crossings may be followed for free. Equivalently
suppress them in the fixed strand system, dropping any circuit
without remaining crossings. Combining with (4) gives a log count
at most
$$
  \left(\frac{6N}{35}+\frac{212b_H}{245}
        -\frac{D_0}5-\frac{k_0}{65}+\frac{3N}{10L}\right)
                   \log(N+1)
         +C L(D_0+k_0)+O(N).
$$
Choose $L=\max(1,\lfloor\varepsilon\log(N+1)\rfloor)$ with
$C\varepsilon<1/65$. This absorbs all costly words and leaves
an $O(N)$ remainder. Summing over $b_H\le h$ proves (1).

The same selection works over the rationals. Decompose each
integral circulation by directed simple cycles after cancelling
opposed uses of an edge. Each edge still has total use at most
three. The [field-independent decoder](one-fifth-by-propagating-two-entry-returns.md)
then gives the same coefficient with $O(N\log\log(N+3))$
remainder.
