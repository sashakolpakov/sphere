# Nontrivial framed competitors with trivial stabilizer quotients

Use image lists and rightmost-first point maps, as in the [four packet
permutations](four-permutations-of-packet-names-for-a-relative-flag-matching.md).
The [orbit graph theorem](normal-generation-on-orbit-graphs-of-competing-flag-actions.md)
asserts normal generation. Here the projected walk subgroup can have
index three or infinite index, even for a pair of passing actions.
[Direct group and permutation checks](verify_integral_packet_comparison.py).
The first pair is already distinct as flag actions. The second is
distinct even allowing reversal. Both pairs have exactly the same
$\sigma,\kappa$, frame roles $r,rv$, directed-row signs, and matched
slots on one common spanning tree of letters.

## Six packets

Use names $(p,s)$ with $p=0,1$ and $s=0,1,2$. Put
$$
  \phi=0213,\quad P=(012,021,102,120),\quad
  D=(102,120,201,210),\quad E=(021,120,201,210).
$$
Each packet has twelve flags, one per even ordering $(i,j,k,l)$.
Locally $a$ rotates $i,j,k$ and $u$ swaps $i,j$ and $k,l$.
Direct all rows from bank zero to bank one. For the first matching
use
$$
 v(0,s,i,j,k,l)=(1,D_l s,\phi j,\phi i,\phi k,\phi l)
$$
and its inverse. The second uses $E$ in place of $D$, after which
all its permutations are pulled back along
$\Psi(p,s,i,j,k,l)=(p,P_i s,i,j,k,l)$.
Indeed $P_{\phi i}D_l=E_l P_i$ for every $i\ne l$.
Thus $\mu=v'v$ acts by $P_i^{-1}P_j$ on the sheets on either
bank, and both $uv$ and $av$ agree with their primed counterparts.
There are sixteen fixed flags of $\mu$, sixteen transpositions
and eight triples.

The four $\langle\sigma,\kappa\rangle$-orbits are joined by the
three fixed letters with representatives
$(p,s;i,j)=(0,0;0,1),(0,1;1,3),(0,0;2,3)$. Each has a unique
completion to an even role. Both packet graphs are connected.

## Full group test

In each action order the $\langle a,v\rangle$ rows by their
least flag in lexicographic order on the common names. Scan for
a spanning forest, numbering cotree rows from one in order of
rejection. Direct every row by its least flag for this calculation.
Read the signed cotree words following $\sigma$ from the least
flag of each alternating circuit. In traversal order the first
action gives
```
[-1] [3] [1,-3,-5,6] [-7,-4,-2] [2,-6,7,-1]
[-2] [-6] [4] [3,-7,5,-4] [5].
```
The six singleton words kill every generator except 7, killed
by the fourth word. The second action gives
```
[-1] [3] [1,-3,4,-7] [-2,-6,5] [-4,2,-1]
[3,-2] [5,-4] [6] [-6,7] [7,-5].
```
First kill $1,3,6$, then $2,7$, then $4,5$. This proves normal
generation with the full group and hence rank over every field.
The script also eliminates the signed triangles directly using
the common tree.

## Orbit graph and its monodromy

The packet comparison orbits are the two banks. For every omitted
index $l$, the three permutations $P_i^{-1}P_j$ on the other
indices generate a transitive subgroup on the three sheets.
Consequently $R$ has precisely two vertices and four parallel
rows, and $Q\to R$ is an honest cover of degree three. Contracting
the row $l=0$ gives monodromies $D_0^{-1}D_l$, $l=1,2,3$,
respectively $021,210,201$. They generate $S_3$. The corresponding
list for $E$ is $210,102,120$, also generating $S_3$. The image
of the closed walks upstairs is the inverse image of a point
stabilizer. It is proper of index three, yet its normal closure is
the whole free group because the transpositions conjugate to this
point stabilizer generate $S_3$.

There are ten letters, and here every $\mu$ change stays within
the same directed $\sigma$ cycle. Thus this example alone has only
phase changes on cyclic lists. The next one also changes whole
cycles.

## An asymmetric refinement

Maintain banks of three sheets with four permutations $P_{t,i}$
per bank and row types $(t,l)\to(t',m)$ with maps $\phi,D,E$.
The initial two banks use the same $P$ above. Replace bank $t$
by four banks $t_i$, $0\le i<4$. An old end $(t,l)$ becomes
$(t_l,l)$, with all old row maps unchanged. For $i>j$ add a row
$(t_i,j)\to(t_j,i)$ with $\phi=(ij)$ and $D=E=1$. In bank $t_i$
replace the old $P_{t,i}$ by $P_{t,0}$ and keep the other
three entries. The face comparison equations hold on every
new row as well, since the common new index has the same
permutation on both sides. Number $t_0=t$ and append the three
remaining banks to the current list in increasing order.

Apply this replacement to bank $0$, then bank $0$, then bank $2$.
There are now 33 packets. The script checks the marks on all
396 flags and finds a common spanning tree of twelve letters.
It independently kills all 34 generators in each cotree presentation
and also all 34 free letters of each signed triangle presentation.
At each step take a word $U x V$ with a single occurrence of
$x^{\pm1}$, rotating and inverting if needed. Substitute
$x=U^{-1}V^{-1}$ and freely reduce. Thus the script certifies the
noncommutative test also for this refinement.

In $R$ there are twelve packet vertices of widths
$3^{10},2^1,1^1$, where superscripts indicate multiplicities.
There are thirty undirected rows. Each gives a partial bijection
between two packet fibres, coming by restriction of the specified
sheet transport to the comparison orbit of the directed row.
The endpoint widths and cardinalities of the partial maps are
$$
 (3,3;3)^{15},\ (3,3;2)^3,\ (3,3;1)^3,\ (2,3;2)^3,
 \ (2,3;1)^2,\ (1,3;1)^4 .
$$
There are 46 letters in 35 comparison classes, or 70 classes
of directed cycles. The comparison now moves some cycles.
The projection is locally injective since outgoing roles of
different omitted indices stay different. Thus its closed-walk
subgroup has rank $34$ in the free group of rank $19$, and
has infinite index by the finite-index rank formula. Its normal
closure is full by the group test and orbit graph lemma.

Finally, the script tests isomorphism by taking the least
breadth-first permutation table over all possible rooted flags,
in generator order $a,u,v$. For transitive actions equality is
equivalent to simultaneous conjugacy. It also tests the reversal
$a\mapsto a^{-1}$ fixing $u,v$, corresponding to swapping the
first two entries of the role, changing frame parity. The
six-packet actions differ with the generators fixed but agree
after reversal. The 33-packet actions differ in both tests.
