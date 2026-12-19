# Odd gaps in an imprimitive four-return action

Use the [two Hamilton cycles in the mother](two-hamilton-cycles-in-the-four-return-mother.md)
$G=\mathbb Z*C_2*C_2=\langle a,x,y\mid x^2=y^2=1\rangle$.
For each odd $d=2k+1$ the following construction gives at least
$$
         \frac{4}{d(5k+4)}\binom{5k+4}{k}                        \tag{1}
$$
distinct conjugacy classes of index $16d$ passing subgroups.
The actions preserve a system of sixteen blocks of size $d$.
They have two extra properties.

* Every square row has four distinct indices.
* In the [switch bound](two-spanning-trees-after-switching-the-four-return-action.md),
  **every** choice of partial matchings has deficit at least
  $1+\lceil d/3\rceil$.

Thus the cancellation and small-deficit conditions can be avoided
simultaneously. Formula (1) gives an exponential family within this
restricted count. Its rate per sheet tends to $25\sqrt5/16$.
The unmarked sphere transfer divides (1) by at most 48 and uses
$32d$ tetrahedra. The rate in (1) concerns this particular family.

## The base and the fibre permutations

Use numerical sites $0,\ldots,15$. Pair $2i$ to $2i+1$ by $X$
and $2i+1$ to $2i+2$ by $Y$, reducing modulo 16. The images of $A$
are
$$
           (11,6,13,10,0,12,15,1,14,7,3,2,5,4,8,9).
$$
Write $D=AY$ as usual. Direct substitution gives five cycles in
each of $A,AX,D,DX$. Both alternating polygons are connected, and
each of $(A,D),(AX,DX),(A,X),(D,X)$ is transitive.
The ordered edges $(p_i,q_i)$ of the second Hamilton cycle are
$$
       (3,6),(5,0),(6,7),(0,7),(3,1),(1,2),(2,4),(4,5).
$$

Fix $S=(0\,1\,\ldots\,d-1)$ on the sheets. Take a permutation $P$
on a shortest transposition path from 1 to $S$ and put $Q=P^{-1}S$.
Thus $P$ is a noncrossing partition with forward orders and
$c(P)+c(Q)=d+1$. Use ordinary permutation composition, rightmost first.
The additional condition is
$$
                         P^{-2}S^2\text{ full}.                 \tag{2}
$$
Send a site to its indicated base successor and act on its sheet
by the following permutations. All unlisted transports are identity.

| Base arrow | Sheet permutation |
|---|---|
| $Y$ from 15 to 0, and its reverse | $S$, respectively $S^{-1}$ |
| $A$ from 0 | $S^{-1}$ |
| $A$ from 2 | $Q$ |
| $A$ from 4 | $P$ |
| $A$ from 15 | $S$ |

The first alternating polygon has return $S$ up to inversion.
For the second, starting at 0 and following $A^{-1},Y,A,X$
repeatedly, the sheet return is $Q P Q P^{-1}$.
This is $P^{-1} S^2 P^{-1}$, conjugate to the permutation in (2).
Thus both polygons lift to single polygons.

## Relative stabilizer computation

In the base point stabilizer $K$ take the Schreier tree of the
first polygon with the last $Y$ edge omitted. Write $t_{i+1}$ for
the $A$ arrow at $i$, and $t_{17}$ for the omitted edge from
15 to 0. These freely generate $K$. Write **paths in traversal
order** with subscripts standing for letters. Stars select the
five returns kept for the second stage.

    A     1 12 3 14 5      *2 7 16 10 8     4 11       6 13          9 15
    AX    2 8 1 11 3 13 5   4 12            6 14       7 15 10      *9 16
    D    *−17 16 11 5      *3 15 8          2 6 12     4 10 9 14     7 17 1 13
    DX   *3 12 5           −17 16 8         2 9 17 1 10 6 15 11      7 14    4 13

Kill the fifteen unstarred words normally in $K$. Their two-letter
relations give
$$
 t_4=t_6=t_7=h,\quad t_{11}=t_{12}=t_{13}=t_{14}=h^{-1},
 \qquad t_{15}=t_9^{-1}.
$$
The three unstarred $D$ words give $t_2=t_{10}t_9=t_{17}t_1=1$.
The long $DX$ word now says $h t_{15}h^{-1}=1$.
Thus $t_{15}=t_9=t_{10}=1$, and $7\,15\,10$ gives $h=1$.
The first words of $A,AX$ imply $t_1t_3t_5=1$ and $t_8=1$.
The second $DX$ word gives $t_{16}=t_{17}$. This leaves exactly
the free group on $q=t_3,p=t_5$, with $t_{17}=q p$.
The starred words in order become
$$
                       qp,\quad qp,\quad p,\quad q,\quad qp .
$$
In particular their sheet permutations are $S,S,P,Q,S$.

Let $H$ be a point stabilizer upstairs. The kernel of this free
quotient of $K$ acts trivially on sheets, hence lies in $H$.
Every conjugate in $K$ of an unstarred word is a first return
upstairs with an access path, since its projection already makes
one complete base cycle. Thus these returns generate the kernel
inside $H$. After quotienting, the image of $H$ is the sheet
stabilizer in the free group. The first returns of $p,q$ alone
generate it with all access paths. Indeed, their cycles form the two
shores of a connected incidence graph with one edge per sheet.
It has $d+1$ vertices and $d$ edges, hence is a tree. Removing
one arrow from each cycle leaves a connected Schreier tree, and
the removed arrows give precisely a basis of cycle returns.

Each comparison pair has a full sheet return from one of its
entries, so transitivity lifts. The total cycle count is
$15d+3+c(P)+c(Q)=16d+4$. Conversely with these transports and
$P$ arbitrary, the total forces $c(P)+c(P^{-1}S)=d+1$ for a
passing action. Thus the two conditions on $P$ are necessary
as well as sufficient.

## The exact cost of forgetting the blocks

Order the first polygon by traversing $X,Y$ alternately from
$(0,0)$. Its base coordinates repeat $0,\ldots,15$. Every
intertwiner of the named matchings is a translation or reversal
of this polygon and hence descends modulo 16. Of the sixteen
possible base maps $i\mapsto b+(-1)^b i\bmod 16$, only the
identity commutes with the displayed $A$. An isomorphism therefore
acts by one common sheet renaming along the Schreier tree. It
commutes with $S$, so it is a rotation. Conversely every such
rotation conjugates the assignment to the one indexed by the
rotated $P$, read directly at site 4. This gives exactly the
rotation orbits on admissible $P$.

Disjointness of the two index pairs in every row follows already
on the base. For arbitrary partial switches $B=X_0 A Y_0$ upstairs,
even with independent decisions in different sheets, the possible
images above $i$ project into
$$
                  T_i=\{Ai,XAi,AYi,XAYi\}.
$$
The base table gives $i\notin T_i$ for every $i$. For $i=6,9$
also $i\notin\bigcup_{j\in T_i}T_j$. Hence at least $2d$ sites
belong to cycles of length at least three, and no cycle has
length one. Thus $c(B)\le8d-d/3$, giving the claimed deficit.

## Counting the sheets

For odd $d$, condition (2) is equivalent to the following rule.

> In each block listed in increasing order, at most one difference
> between successive entries is odd.

Equivalently each circular block has exactly one odd gap, including
the return to its first entry. To prove the rule, use the two
directed lists of even and odd positions. At an input $i$ take
the output $P^{-2}i$, then advance by two to the next input.
Closing the lists crosswise realizes $S^2 P^{-2}$ for odd $d$,
which has the cycle count in (2). The singleton case is immediate.

Consider an interval made of complete blocks before closing the
lists. Its two through paths preserve parity whenever there is
no internal circuit. To see this, close each parity to itself.
With both parities present, the permutation has the same sign as
the unmodified two cycles, since the local change is a square.
Exchanging the two paths would create just one cycle, of opposite
sign. An absent parity simply passes through. Consequently the
crosswise closure of the whole interval is a single cycle exactly
when there is no internal circuit.

Take the block containing the first entry of the interval.
Noncrossing puts complete subintervals between its entries and
after its last entry. Any internal circuit there persists.
Otherwise shortcut these intervals by their two straight paths.
Write the block as $b_1<\cdots<b_\ell$. Starting at output $b_i$,
the next input is the next $b_j$ of the same parity, or the path
exits. At $b_j$ the output is $b_{j-2}$ with subscripts cyclic.
If there are three or more parity runs, take $i$ last in the
first run and $j$ first in the third. The path goes to $j-2$,
then descends one index at a time to $i$, closing a circuit.
For one or two runs, all non-exiting steps go from $i$ to $i-1$
cyclically, and at least one step exits. This proves the rule
by recursion.

Let $F=E+O$ count admissible linear partitions by length $z$,
split into even and odd parts. For a first block of size $\ell$,
its $\ell-1$ interior intervals have odd lengths with at most
one even exception. The tail is arbitrary. Therefore
$$
             F=1+\frac{zF}{1-zO}+\frac{z^2 E F}{(1-zO)^2}.
$$
Writing $C=(1-zO)^{-1}$, the odd and even parts give
$O=zEC^2$ and $E=C+zEO$, so
$$
                 E=C^2,\qquad O=zC^4,\qquad C=1+z^2 C^5.
$$
Lagrange inversion gives $[z^{2k+1}]O=4\binom{5k+4}{k}/(5k+4)$.
Division by at most $d$ gives (1). Stirling's formula gives the
rate stated above, including the same limit after taking rotation
orbits.

[Return words, lifted actions and parity checks](verify_hamilton_odd_gaps.py)
