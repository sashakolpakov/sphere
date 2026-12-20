# Character defects in three-block actions of the commuting mother

Take permutations $p,E,F,J,R$ of $d$ names, subject to
$$
 [p^2,E]=1,\qquad H=pF,\qquad [R,H]=1 .
$$
Use rightmost-first composition. Put
$$
 S=pE,\quad D=pE^{-1},\quad T=EF,\quad
 K=p^{-2},\quad q=Jp^{-1},\quad X=qH=JF .
$$
Thus $H=DT$. In the [commuting mother](independent-lattice-words-on-the-two-commuting-pairs.md)
use three blocks numbered $0,1,2$. A swap by a permutation uses
that same permutation in **both** directions.

| Generator | Swapped blocks | Transport | On remaining block |
| --- | --- | --- | --- |
| $a$ | $0,1$ | $1$ | $H$ |
| $A$ | $0,1$ | $p$ | $R$ |
| $b$ | $1,2$ | $1$ | $K$ |
| $B$ | $1,2$ | $q$ | $S$ |

Both commutations hold. Assume the whole action is transitive.
Use all mixed returns and any one lattice word per orbit of
each commuting pair. Count the permutation actions, allowing the
word choices to depend on the action.

Write $c(Z)$ for cycle count and $|Z|=d-c(Z)$. Let $b_1$ be the
rational character dimension of the resulting stabilizer quotient.
The count up to simultaneous renaming with
$$
           c(X)-1+3|J|+2|R|+2b_1\le m
$$
is at most
$$
                         C^d d^{O(m)}.                           \tag{1}
$$
In particular the sector $J=R=1$ with $F$ full and finite
stabilizer quotient has at most exponentially many actions. The
same bound holds up to $m=O(d/\log(2d))$. This allows arbitrary
orders of $p,E,H$ and arbitrary joint orbits of $a,b$.

## What has to be small

Let $o,c,l$ be the orbit counts of $(D,E),(D,T),(D,E,T)$.
Use the bipartite graph between the first two sets of orbits
with one edge for each $D$ cycle. It has $l$ components, so
$\beta=c(D)+l-o-c$ is its cycle rank. A bar denotes the induced
action on the $n=c(p^2)$ cycles of $p^2$. In particular $\bar p$
is an involution. Define the nonnegative defects
$$
\begin{aligned}
  2g_1&=d+2c-c(D)-c(T)-c(H),\\
  2g_2&=n+2o-c(\bar p)-c(\bar E)-c(\bar S).
\end{aligned}
$$
Nonnegativity is the permutation pair inequality. The pair
$\bar p,\bar E$ has $o$ orbits since $p^2$ is in $\langle D,E\rangle$.
We will prove
$$
       \beta+2g_1+2g_2
          \le c(X)-1+2|J|+|R|+(l-1)+2b_1 .                      \tag{2}
$$
Here $l-1\le |J|+|R|$, since adjoining $J,R$ makes the name
action transitive and a transposition joins at most two orbits.

Use the two mixed permutations
$P=b(Ba)b^{-1}$ and $Q=bA$. Let $r$ count their joint orbits.
Direct multiplication gives
$$
 s=c(P)+c(Q)+c(PQ)
   =c(JEX)+c(R)+c(E)+c(J)+c(XR).
$$
Indeed the three-step returns of $Ba,bA$ are conjugate to
$qS qH=JEX$ and $R$. The three restrictions of $bBaA$ are
$KSp,J,XR$ with $KSp$ conjugate to $E$.

The character count gives $s\ge 3d+1+r-b_1$.
For this, start with four arrow labels at each of $3d$ names.
For each commuting pair the squares have a dependence on each
orbit by summing, offsetting the extra lattice words. After the
two pairs and subtraction of $3d-1$ site changes there remain
at least $3d+1$ dimensions. The mixed equations have one dependence
per joint orbit, by summing $P,Q$ and subtracting $PQ$ there.
Conjugating a return does not change a character sum. Using
$c(JEX)\le c(T)+2|J|$ and $c(XR)\le c(X)+|R|$ gives
$$
              c(E)+c(T)\ge d+1+r-c(X)-|J|-b_1.                  \tag{3}
$$

## Two spaces of characters

Use the [arrow formulas with $P,Q$ trivial](signed-permutations-of-three-consecutive-letters-in-the-mother.md#the-change-of-presentation-on-arbitrary-sites)
over $\mathbb Q$. Take a vector $u$ on the $d$ names and use the
following values by block, with $y_i=u_i+u_{pi}$,
$$
                   g=(u,-u,-u),\qquad h=(y,0,0).                 \tag{4}
$$
We make all closed paths of both commuting pairs vanish. Since
the $P,Q$ arrows have zero labels, the dimension of any resulting
space of vectors $u$ is at most $b_1+r-1$. Indeed (4) is read
injectively from the original arrows, and site changes preserving
the zero labels are constant on each joint orbit.

Initially leave aside the block 2 test of $a,A$ and take
$J=1$ for the block $1,2$ test of $b,B$. Consider two spaces.

* Take $f$ constant on $E$ cycles and $u_i=f_i-f_{p^{-1}i}$.
  This gives dimension $c(E)-o$. For the three tests below, the
  arrow values are terminal minus initial values of the displayed
  potentials. This follows by substitution using $p^2 E=E p^2$.
* Take $u_{pi}=-u_i$. This makes $u$ constant on $p^2$ cycles.
  Require its induced values to sum to zero on each $\bar S$ cycle.
  There are $t=n-c(\bar p)$ free parameters before those sums, and
  at most $c(\bar S)-o$ independent sums, as the sum on each
  $\bar p,\bar E$ orbit vanishes. On the $p^2$ cycles choose $w$
  with $w_{\bar S j}-w_j=u_j$ and lift it to the names.

| Pair and blocks | First space | Second space |
| --- | --- | --- |
| $a,A$ on $0,1$ | $f_{pi}, f_i$ | $-u_i/2,u_i/2$ |
| $b,B$ on $1,2$ at $J=1$ | $f_i,f_i$ | $u_i/2,u_i/2$ |
| $b,B$ on $0$ | $f_{pi}$ | $w_i$ |

For example on block 0 the $B$ arrow has label $u_{p^2 i}$.
For the first space this is $f_{p S i}-f_{pi}$, and for the second
it is $u_i$. On blocks $1,2$ the $B$ label is $-u_i$ on both.

If a vector of the first space also belongs to the second,
$f_{pi}=f_{p^{-1}i}$. Thus the intersection has dimension at
most $c(\bar E)-o$. Adding the two dimensions and subtracting
that upper bound shows that their sum space has dimension at least
$$
        c(E)-o+t-c(\bar S)-c(\bar E)+2o=c(E)-o+2g_2.
$$
Every vector in this space sums to zero on each $D$ cycle. In
the first space $f_{p^{-1}i}=f_{D^{-1}i}$. In the second,
$\bar D=\bar p\bar S^{-1}\bar p$ and the values change sign
under $\bar p$. A $D$ cycle projects to a whole number of turns
on a $\bar D$ cycle.

Now choose the potentials linearly on the sum space, by choosing a
linear decomposition into the two spaces and fixing the constants
of $w$. For general $J$, require the common potential in the
middle row to be $J$ invariant, costing at most $|J|$ dimensions.
This preserves both $B$ differences when $p^{-1}$ is replaced
by $q=Jp^{-1}$.

Finally require zero sums of $u$ on the $H$ cycles, at cost at
most $c(H)-c$ because the total on each $D,T$ orbit already
vanishes. Choose a potential $z$ linearly with
$z_{Hi}-z_i=u_{Hi}$. Impose $z_{Ri}=z_i$, costing at most
$|R|$. On block 2 the $A$ label is zero and the $a$ label is
$u_{HRi}=z_{HRi}-z_{Ri}=z_{Hi}-z_i$, as needed. Thus
$$
 b_1+r-1\ \ge\ c(E)-o+2g_2-|J|-|R|-c(H)+c .
$$
Substituting $2g_1$, $\beta$ and (3) proves (2).
In the transitive plane case for $E,F$ with $J=R=1$, the last
display before applying (3) already gives $b_1\ge\beta+2g_1+2g_2-(c(F)-1)$.
Here $r=1$ since $Q$ identifies the blocks and $PQ$ on blocks
0 and 2 transports to $E,F$ on block 2.

## Counting when the defects are small

A rooted transitive pair on $j$ names of defect $2g$ has at most
$C_0^j j^{O(g)}$ possibilities up to renaming. Here is the
encoding. Use the two rotations on the ends of the bipartite
edges and choose a spanning tree. The other edges still connect
all face circuits in the dual graph, since a cut supported on
the tree would be a nonempty even subgraph of it. Delete a dual
tree among them to get one circuit. The remaining graph consists
of the first tree and $2g$ extra edges by the cycle count. A
rooted ordered tree has exponential count, and each extra edge
takes two insertion positions, including the order among any
earlier insertions. To restore the deleted edges, list the numbers
of endpoints in the gaps of the single circuit, then a noncrossing
matching. Indeed each restoration must split a circuit to reach
the original count, so no two pairs can alternate. The lists of
gap sizes and the matching both cost only exponentially many
choices. Marks for the root and the two classes are also absorbed.

Apply this to each $D,T$ orbit and to the induced pair
$\bar p,\bar E$ in each $D,E$ orbit. To recover the latter orbit
before taking bars, $p^2$ has a common cycle length $a$ there by
centrality. Give each cycle coordinates advancing by one.
A lift of either barred permutation uses one translation per
cycle. There are at most $a^{2j}$ choices on $j$ cycles, exponential
in $aj$. The resulting $p,E$ determine $D$. A dart specified
in the lifted orbit can be retained at exponential cost as well.

To assemble the orbits, take an ordered rooted spanning forest of
the graph defining $\beta$. Supply a rooted pair at each vertex.
From a root, give the list of $D$ cycles in any deterministic order
from the rooted pair, marking which lead to children. At a child
use the first dart of the parent cycle as the root of the new
pair. This fixes the entire identification of that cycle by its
$D$ order. The parent edge is recognized at the child by its root.
Pairing the remaining $\beta$ cycles on each side, including
their shifts, takes $d^{O(\beta)}$ choices. Rooted forest shapes,
subset marks and size lists contribute exponential factors because
the total size of the lifted pairs is $2d$. Hence $D,E,T$ and
therefore $p,E,F$ are recovered at cost $C_1^d d^{O(\beta+g_1+g_2)}$.
Finally $J,R$ can be given as products of $|J|+|R|$ transpositions.
This proves (1).

[Verification of the character bound](verify_three_layer_character_defects.py)
