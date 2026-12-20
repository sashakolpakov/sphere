# Two ancestor products for the sparse shuffles

Use the free mother $F(t,p,q)$ with first returns
$t,p,q,pt,qt,qp^{-1}$. The [permutation crossing test](free-products-at-the-crossings-of-a-permutation-and-its-inverse.md)
has a sparse form for the
[single-use pairs](one-use-pairs-in-sparse-portal-merges.md).
In a tree of height $d$, each word uses at most $2d+1$ letters
before optimization, even when its defining list has linear length.
The two sides can be reset **separately at every run**.
A run costs only differences between specified ancestor products,
with at most four samples per side in the formula below.

## Permutations

A leaf has two consecutive values in increasing order. At every
internal node put the smaller values in the left child $L$.
Choose $k$ unused pairs in each child, possibly zero. In the
child's current order cut between the members of each chosen
pair. Record these pairs as used. Interleave the runs as
$$
                    L_0 H_0 L_1 H_1 \cdots L_k H_k,
$$
where $H$ is the right child. Unused pairs are still consecutive
and every order starts at its minimum and ends at its maximum.
Projecting to each node recovers the cuts, so the choices multiply.

In particular with $2^d$ leaves let $m=2^{d+1}$. At a node with
$s$ leaves per child take $k=\lfloor s/(2d)\rfloor$. At least
$s/2$ pairs in each child are available, since each earlier level
spent at most $s/(2d)$ there. For $s\ge 4d$ each side has at least
$d^k$ choices and $k\ge s/(4d)$. Summing over the $d-O(\log d)$
such levels gives
$$
                          \log \# \ \ge\ \Omega(m\log d).
$$
There are at most $m/2$ cuts in total, counting both sides.

## Assigning the words

For each internal node take letters $P,W_0,\ldots,W_k,V_0,\ldots,V_k$,
local to that node. Initially put $W_0=V_0=1$.
The remaining letters, together with one $P$ for each ultimately
unused leaf, form a free basis of size $m-1$. In fact there is one
$P$ for every internal node and the $2k$ other letters replace
the $2k$ leaf letters used up there.

There are two kinds of edges. Time edges connect successive
entries in the order, and value edges connect consecutive integers.
Always orient from the smaller to the larger value. Write $x$
for time words and $y$ for value words. Each unused leaf starts
with the same $P$ on both its edges. Its words before it is used
may be computed with a temporary letter, then discarded.

At a merge put
$$
        p_j=V_j P W_j^{-1},\qquad r_j=V_j P W_{j+1}^{-1}.
$$

* The time edge from $L_j$ to $H_j$ gets $p_j$.
  The edge between $H_j$ and $L_{j+1}$ gets $r_j$ in the
  stated orientation, so it reads $r_j^{-1}$ in time order.
* The cut after $L_j$ gives its pair's value edge word $p_j$.
  The cut after $H_j$ gives its pair's value edge word $p_{j+1}$.
  Discard both former time edges and both former value words.
* The value edge from $\max L$ to $\min H$ gets $V_0 P W_k^{-1}$.
* On **every** surviving child edge of either kind, with current
  word $u$, use $uW_j^{-1}$ in $L$ if its smaller endpoint
  is in $L_j$. Use $V_j u$ in $H$ if its larger endpoint is
  in $H_j$.

Consequently each final word has the form
$$
                             D\,P\,C^{-1},                       \tag{1}
$$
with $D$ a product of $V$ letters and $C$ a product of $W$
letters, starting at the root and going towards the node that
assigned the word. A time edge and value edge of an unused leaf
have the same two endpoints and the same expression at the root.


## Why the assignment works

For the final order $t$ use
$z_i=x_i^{\operatorname{sign}(t_{i+1}-t_i)}$ as step letters.
They form a free basis. At a merge, the local time switches recover
all the local letters by
$$
 P=p_0,\quad W_{j+1}=r_j^{-1}p_j W_j,\quad
 V_{j+1}=p_{j+1} W_{j+1} P^{-1}.
$$
Undo the factors on the surviving time edges. The deleted time
edges were precisely the ones with a temporary leaf letter
occurring once and nowhere else in the time list. This proves
invertibility by induction.

For a threshold $a$, between $a$ and $a+1$, read an interval of
time steps in increasing time, multiplying each crossing $z_i$
on the **left**. Noncrossings multiply by one. Thus the value
word required in the crossing test is the product between the
times of $a$ and $a+1$, inverted if $a+1$ came first.

Take $a$ inside $L$ and outside the cuts of pairs at this merge.
For each time position of $L_j$ assign a multiplier $M=W_j$ if
its value is at most $a$, and $M=1$ otherwise. A step of $L$
from $i$ to $i'$ contributes its former crossing factor $u$
(possibly one) changed to
$$
                           M_{i'} u M_i^{-1}.                    \tag{2}
$$
This follows on uncut steps from the orientation convention.
On a cut step both ends lie on the same side. The intervening
$H_j$ contributes internally nothing. Below the threshold the
two switches give $r_j^{-1}p_j=W_{j+1}W_j^{-1}$, and above it
neither contributes. This proves (2). The intermediate factors
cancel, giving just the stated right multiplier on the value word.
In $H$ use $M=V_j$ on values above $a$, one otherwise. The
excursion through $L_{j+1}$ now gives $p_{j+1}r_j^{-1}=V_{j+1}V_j^{-1}$
when both ends are above. This gives the stated left multiplier.

At the threshold inside a newly cut pair the only crossing
between its two occurrences is the indicated $p_j$ or $p_{j+1}$.
At the central threshold all switches between $\min H$ and
$\max L$ contribute in reverse orientation after accounting for
their order. For $k>0$ the word is
$r_0 p_1^{-1} r_1\cdots p_{k-1}^{-1} r_{k-1}=V_0 P W_k^{-1}$,
where for $k=1$ the product means just $r_0$. At $k=0$ it is
$p_0$. This proves the assignment for every value edge.


## Paying for differences only

One may free $W_0,V_0$ at each node. Retain them as extra basis
elements. The inverse above starts instead with $P=V_0^{-1}p_0 W_0$.
Hence the time letters together with the extras form a basis.
Any metric in this larger group is allowed. In the right coset
graph of the subgroup generated by the time letters, erase a
spanning tree. Reading the time letters as loops now gives a
basis of a free group of rank $m-1$, and no loop length increases.
The value words are products of these loops by (2). Thus the
[Schreier reduction](free-products-at-the-crossings-of-a-permutation-and-its-inverse.md#only-the-crossing-generators-need-be-independent)
also applies to all these extra choices at once.

Process the nodes from the root down. In each occurrence of (1)
assigned at an internal node write $D=D'V_i$ and $C=C'W_j$.
Collect $D'$ by the local letter $V_i$ and $C'$ by the local
letter $W_j$. The samples are evaluated with all earlier changes
of basis. They use strict ancestors only. Each list has at most
four members, counting repeats. Indeed $p_j$ occurs on one time
edge and at most two value edges, and each of its letters occurs
in at most one $r$ word. At the two extremes the additional
central value edge is offset by a missing cut.

For each list independently choose a word $Z$ on strict ancestors.
Use the substitutions
$$
               V_i=Z^{-1}v_i,\qquad W_j=Z^{-1}w_j
$$
with the respective choices of $Z$ and distinct new letters.
Keep $P$ fresh. This gives the exact length
$$
                 3+|D' Z_{V_i}^{-1}|+|C' Z_{W_j}^{-1}|           \tag{3}
$$
for this occurrence. At an unused leaf, the two occurrences
in (1) agree and $P$ occurs nowhere else. Take $P=D^{-1}p C$
with $p$ fresh, so both words have length one. The substitutions
are invertible in ancestor order. In particular the alphabet
underlying all earlier choices is still free.

Write $E$ for the sum of $|U Z^{-1}|$ over samples $U$ of all
internal lists. The crossing price is at most
$$
                             6(m-1)+E.                            \tag{4}
$$
For each list, choosing any one of its members for $Z$ charges
only differences with that member. The least immediate charge
is achieved at a median in the free group tree with distance
$|U Z^{-1}|$. One can see this by taking the finite subtree on
the inverses of the samples and moving towards a component with
more than half the samples until none exists. Every further
step from that vertex is nonimproving. Changing $Z$ also changes
some later samples, so local minimization need not minimize $E$.

In particular with $F(m,e)$ distinct orders attainable at $E\le e$,
the six-return comparison gives, for some absolute $K$,
$$
                F(m,e)\le K^{m+e}\sum_{1\le j\le K(m+e)} S_{4j}.
$$
A sufficient estimate on the balanced family is $E=o(m\log d)$
on $\exp(\Omega(m\log d))$ distinct orders. Formula (3) removes
the cost of common right factors within each list. It still
charges the uncancelled parts, which can span multiple levels.

[Checks of the crossing products, basis inverse and choice of shifts](verify_ancestor_shuffle_products.py)


## Just two endpoints

In fact the samples have forced multiplicities. At a node let
$D'(x)$ be the product of the strict ancestor $V$ factors for
point $x$, and $C'(x)$ the corresponding $W$ product. Both are
constant on the two ends of every time switch created at this
node. Such an adjacency survives all later cuts, since the two
points lie in different leaves. Thus the ends always lie in the
same run of every strict ancestor.

For $V_j$ with $j<k$ the list consists of two copies each of
$D'$ at the first and last entries of $H_j$. The time edge
$p_j$ supplies the first entry and $r_j$ the last. The value
edge for the pair split after $L_j$ uses the first entry of
$L_{j+1}$, adjacent to the last of $H_j$. The remaining sample
is supplied by the split after $H_{j-1}$ for $j>0$, or the
central edge for $j=0$. Both give the first entry of $H_j$.
For $V_k$ only two copies of the first entry remain.
For $W_j$ with $j>0$ the same count gives two copies of
$C'$ at each end of $L_j$. Here the last entry of $H_{j-1}$
agrees with the first of $L_j$, and the central edge uses
the last of $L_k$. For $W_0$ only two copies of the last
entry remain. These rules also include $k=0$.

For the metric $d(U,Z)=|U Z^{-1}|$ a list with endpoints
$U_1,U_2$ contributes exactly
$$
                     2d(U_1,U_2)+4d(Z,[U_1,U_2])
$$
to $E$, by the three paths in a tree. A two-copy list costs
$2d(U_1,Z)$. In particular choose $Z$ at either endpoint
for a four-copy list, or at the sole point otherwise. Then
$$
 E=2\sum_{\rm nodes}\left(
      \sum_{j<k}\operatorname{diam}_{\rm ends}(D',H_j)
       +\sum_{j>0}\operatorname{diam}_{\rm ends}(C',L_j)\right), \tag{5}
$$
where each distance uses just the first and last entry of
that run, measured before the node's substitution.

This gives an entirely metric recursion. In the $D$ calculation
start with all points equal. Pass unchanged to $L$. To pass
to $H$, keep distances inside each $H_j$, and between different
runs $i,j$ use the new distance
$$
                   d(U,Z_i)+2+d(U',Z_j)
$$
for old values $U,U'$ in the respective runs. This follows by
reducing $(U Z_i^{-1} v_i)(U' Z_j^{-1} v_j)^{-1}$, since the
fresh letters are distinct. Do the $C$ calculation with the
children exchanged. In particular a choice at a cut can affect
future prices only via distances between different runs.
