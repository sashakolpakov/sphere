# Four free transports in the modular mother

Use traversal order throughout. Write $U_r$ for the index $6r$
[modular passes](one-return-in-the-modular-mother.md), and $S_N^{(1)}$
for the one-vertex count. Then
$$
                 S_N^{(1)}\le\sum_{h=0}^{N+1} U_{8(3N+3+2h)}.     \tag{1}
$$
The reduction also gives a test on two independently chosen full cycles
and two common noncrossing permutations.

## Five eliminations

Over the [48 regular blocks](forty-eight-regular-blocks-in-the-modular-mother.md)
take the following red-to-blue transport table on $d$ names.
$$
\begin{array}{c|cccc}
  &0&1&2&3\\\hline
 A&1&1&1&1\\
 B&1&1&T&T\\
 C&1&YT^{-1}&1&Y\\
 D&1&Z&T&X
\end{array}
$$
The four free generators $X,Y,Z,T$ have nine return classes
$$
 X,\ Y,\ Z,\ X^{-1}Y,\ X^{-1}Z,\ X^{-1}T,\
 T^{-1}Y,\ T^{-1}Z,\ T^{-1}Z^{-1}TY.                           \tag{2}
$$
Indeed row $A$ and column zero are a tree. In order, the rectangles
$AB01,AB23,AC02,BD02,BC13$ set $B1=1$, $B2=B3$, $C2=1$,
$D2=B2$ and $C1=C3(B3)^{-1}$. Their singleton returns on every
name kill the full kernel of these free substitutions. For a rectangle
$ijab$ read $T_{ia}T_{ja}^{-1}T_{jb}T_{ib}^{-1}$. Among the remaining
19 rows the nine classes (2) occur, up to rotation and inversion, with
multiplicities $1,4,3,1,1,3,4,1,1$ respectively. A transitive action
passes precisely when their first returns normally generate its point
stabilizer. The lifted class contributes to $U_{8d}$, with at most
48 readings of the projection. A named projection recovers all four
transports up to simultaneous conjugacy by the tree normalization.

## A single list of differences

Set $X=P$ full and take $Y,Z$ noncrossing in $P$. For a full $P$
this means $|Y|+|Y^{-1}P|=d-1$, and likewise for $Z$, with
$|a|=d-c(a)$. Put
$$
 K=TP^{-1},\qquad D=TYT^{-1}Z^{-1}.
$$
On the $T$ steps put labels $t_i$ at their sources. The exact group is
given by positive products of $t_i$ on the cycles of
$$
                      K,\quad TY^{-1},\quad TZ^{-1},              \tag{3}
$$
and the products on each $D$ cycle, in forward order, of
$$
                            t_i t_{iDZ}^{-1}.                    \tag{4}
$$
In fact normalize a spanning path of $P$ to one. Its relation kills
the last $P$ arrow. The $Y$ and $YP^{-1}$ products kill all $Y$
arrows, since the bipartite incidence graph of their cycles is a tree
by fullness and the length identity. Strip leaves to see this directly.
The same applies to $Z$. Only the $T$ labels remain, giving (3)
and (4) by cyclically shifting and inverting words in (2).

For a version with two full cycles take $P,Q$ full and $U,V$
noncrossing in **both**. Set
$$
   Y=U^{-1}P,\qquad Z=V^{-1}P,\qquad T=Q^{-1}P.
$$
Now $K=Q^{-1}$ and $D=K P U^{-1} K^{-1} P^{-1} V$. Use one letter
$f_i$ per joint $U,V$ orbit and set one of them to one. There is
exactly one remaining relator per $D$ cycle $O$, allowing empty words,
$$
            \prod_{i\in O} f_{iV^{-1}P} f_i^{-1} f_{iK} f_{iKP}^{-1}.
                                                                     \tag{5}
$$
To see this, the full $K$ product integrates $t_i=f_i^{-1}f_{iK}$
with one potential based at one. In the $KU=TY^{-1}$ products,
cyclic rotation gives the labels $f_{jU^{-1}} f_j^{-1}$ for $j$
around $KU$. They also telescope around each $U$ cycle. Since
$c(U)+c(KU)=d+1$, these cycles have a tree incidence graph and
force $f_{jU}=f_j$ by leaf removal. Conversely this equality implies
all those products. The same argument for $V$ gives precisely the
joint-orbit labels. In (4), $iDZK=iKPU^{-1}$, so the inverse factor
is $f_{iKP}^{-1}f_{iDZ}$. Cycling the product proves (5).

## One conjugator and two positive lists

For a different specialization take any $Y,L$ with
$Y,Z=LYL^{-1}$ noncrossing in the same full $P$. Set $T=LY$.
Then $D=1$, and the entire test becomes
$$
      t_i=t_{iZ},\qquad
      \prod_{i\in O}t_i=1
       \quad\text{on cycles of }L\text{ and }LYP^{-1}.             \tag{6}
$$
Indeed (4) gives the identifications. The remaining family of (3)
uses $TZ^{-1}=ZLZ^{-1}$, duplicating the $L$ products because
$t$ is constant on $Z$ cycles. There is no cycle-count restriction
on $L$ in (6).

For (1) start with the [positive word reduction](positive-presentations-and-binary-planar-rotations.md).
There are $g=N+1$ trivalent letters and $h\le g$ bivalent
letters on $d=3g+2h$ occurrences. Use $Y$ for the positive-end rotation
and $L$ for the inverse of the word successor. Then $Y,Z=LYL^{-1}$
are connected plane rotations with one inverted, so admit a common
full $P$ by the [spanning-tree construction](two-stars-and-transposition-in-the-four-block-mother.md#choosing-the-common-full-cycle).
The first list of (6) alone suffices. Relabelling sites by $L$ turns
$Z$ into $Y$ and leaves $L$ unchanged. Reading the input words
backwards still presents the trivial group, by inverting all letters.
From $Y,L$ the original positive word class is recoverable.

## No projection factor for (1)

Mark a coarse site if the whole-fibre permutation of the rotated $w^2$
is the identity, using $w=z^{-1}bzbzb$. For these inputs precisely
the five pivot rectangles and $CD12$ are marked. Indeed $CD12$ gives
the last class in (2). Neither $Y$ nor $Z$ is trivial or full,
$P$ is full and $L$ has $m=g+h<d$ cycles. Finally $P\ne T$
since $|P Y^{-1}|=m-1$ but $|L|=d-m>m-1$.

In the [regular coordinates](forty-eight-regular-blocks-in-the-modular-mother.md#transporting-the-four-colours),
number $(\pm,k,r^i u^j)$ by $24[\text{sign}=-]+8k+2i+j$.
Reading the six named rectangles gives marked sites
$$
        16,17,18,20,21,23,32,33,35,36,37,38.
$$
Of these, $16,17,38$ have $bz$ successor unmarked. Requiring a marked
$zbz^{-1}$ successor leaves $16,17$. Requiring a marked
$bzbz$ successor leaves $16$ alone. The mark pattern
therefore has trivial stabilizer in the regular deck group. Any
two projections differ by a deck transformation, and an isomorphism
of two lifted inputs respects the marks. Thus tree normalization
recovers the original word class without a mark, proving (1).

[Table, first-return, potential and deck checks](verify_four_modular_transports.py)
