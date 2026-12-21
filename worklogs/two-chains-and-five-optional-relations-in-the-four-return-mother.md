# Two chains and five optional relations in the four-return mother

Use the [two orders for the free mother](two-ternary-orders-for-the-four-returns-of-the-free-mother.md)
$F_2=\langle p,y\rangle$, with stabilizer returns of $p,y,py,p^{-1}y$.
Compose permutations rightmost first. Fix a full cycle $O$ on $t$
names. Use two shortest chains in transposition length
$$
                 E^{-1}\le L\le O,\qquad C^{-1}\le X\le O .
$$
Put $D=LX^{-1}$. Count solutions of the single permutation equation
$$
          F^2=C^{-1}F D F E.
$$
Set $p=F E F^{-1}$ (from here on a permutation on the $t$ names)
and $W=F^{-1} C F=Dp$. Use the $t$ letters $u_i$ with relations
$$
                  u_i u_{Fi}=u_{Ei}u_{WFi}.                       \tag{1}
$$
In other words only the $F$ arrows carry labels in the numerical
equation.

The following rules add relations without deleting any row of (1).
For a test $(Z,M)$ on a subset $I$, double each position $j$ in
each cycle of $Z$ to $j^-,j^+$ in this order. Require all chords
$i^+$ to $(Mi)^-$ for $i\in I$ to stay within individual cycles
and be noncrossing on each. The five rules are

| Rule | Additional relation at $i$ | $Z$ | $M$ |
| --- | --- | --- | --- |
| 1 | $u_i=1$ | $CX$ | $CF$ |
| 2 | $u_i=1$ | $EL$ | $EDF$ |
| 3 | $u_i=u_{Wi}$ | $LO^{-1}$ | $W$ |
| 4 | $u_i=u_{Wi}$ | $EL$ | $EW$ |
| 5 | $u_i=u_{Wi}$ | $CX$ | $Cp$ |

**Rules 1, 2 and 3 can be used simultaneously on arbitrary respective
subsets passing their own tests.** No mutual disjointness or
compatibility test is needed for these three. Either of rules 4
and 5 also works with rule 3. For general combinations use the
common partition criterion below.

Let $B_t$ count distinct $F$ for which some allowed added relations
give the trivial group. Then for absolute $K$,
$$
             B_t\le K^t\sum_{8t-2\le m\le48t-4}S_m .              \tag{2}
$$
The same bound allows all choices of the two chains. It is enough
to find unbounded $\log(1+B_t)/t$ in this test.

## Four slots per name

For each index use four slots labelled $A_i,B_i,G_i,H_i$. Give
them the following values in the group of (1).
$$
         A_i=B_i=u_i,\qquad G_i=u_{Wi}u_i^{-1},\qquad H_i=u_{Wi}.
$$
The four positive lists of the ternary test have these successors,
where $\Delta=XO^{-1}$.

| start | $\pi$ | $U\pi$ | $T\pi$ | $V\pi$ |
| --- | --- | --- | --- | --- |
| $A_i$ | $B_i$ | $A_{Ei}$ | $G_{Fi}$ | $B_i$ |
| $B_i$ | $G_{p^{-1}Xi}$ | $G_{p^{-1}\Delta i}$ | $H_i$ | $H_i$ |
| $G_i$ | $H_i$ | $H_i$ | $A_{F^{-1}\Delta i}$ | $A_{F^{-1}Xi}$ |
| $H_i$ | $A_{EWi}$ | $B_{Wi}$ | $B_{Wi}$ | $G_{CFi}$ |

**Common partition criterion.** Take any partition of the slots
such that each block lies within a cycle of $\pi$ and within a
cycle of $V\pi$, with the same induced cyclic order in both.
Require the blocks to be noncrossing on each cycle of either
permutation. Equate all values within each block. Independently
do the same for $U\pi,T\pi$, allowing the two partitions to use
any of the same slots. The bound (2) applies to this more general
rule as well.

## Realizing the table

Put $S=X O X^{-1}$ and $R=S^{-1}=X O^{-1}X^{-1}$. In $R$ order
take the four successive positions $a_i,b_i,c_i,d_i$ per name.
The first order has numerical successor $T$. Use
$$
     U=\prod_i(a_i\,b_i)\ \cdot\ R_c,\qquad
     V=\prod_i(a_i\,c_i\,d_i)
$$
where $R_c$ is $R$ on the $c$ positions. For the actual ternary
tree take $t$ pairs of parallel paths between two terminals, in
alternating directions. The positive path is a three-edge series
with the middle edge tripled in parallel, the negative a plain
three-edge series. Root at the first edge of the first positive
path. The rest is the series of its tripled middle edge, its last
edge and the parallel list of the $2t-1$ remaining paths. Use
bit zero for series and one for parallel, with repeated ternary
nodes for any longer odd list. The two readings give the displayed
permutations. In detail the positive and negative path slots
together are the consecutive eight ends starting at $+a_i$.
In the reversed reading the tripled interval reverses and the
path list reverses. This gives
$+a_i\mapsto-b_i,\ +b_i\mapsto-a_i,\ +c_i\mapsto-c_{R^{-1}i},
\ +d_i\mapsto-d_i$ and $-j\mapsto+Vj$.

Set
$$
 k=Xp^{-1},\qquad \phi=XF^{-1}p^{-1},\qquad q=pCFX^{-1}.
$$
Use the matching permutation
$$
       a_i\mapsto b_{pi},\quad b_i\mapsto c_{\phi i},\quad
       c_i\mapsto d_{ki},\quad d_i\mapsto a_{qi}.
$$
Reindex by $A_i=a_{Fi}, B_i=b_{pFi}, G_i=c_{pi}, H_i=d_{Xi}$.
Direct multiplication gives the table. Thus the four cycle
counts are
$$
       c(EL),\quad c(E)+c(LO^{-1}),\quad
       c(C)+c(XO^{-1}),\quad c(CX).
$$
The two sums for the pairs $(\pi,U\pi)$ and $(T\pi,V\pi)$ are
each $2t+1$ by the chains. Both native relative lengths
$|U|,|VT^{-1}|$ are $2t-1$.

Use the [network equations](series-and-parallel-substitutions-in-the-ternary-returns.md)
with the two terminals pinned. The even and odd values at each
position are $h_i g_i^{-1},h_i g_{Ti}^{-1}$ respectively. With
private letters $\alpha_i,\beta_i$ for the positive path and
$\gamma_i,\delta_i$ for the negative path, taking inverse letters
on the $g$ side, put $w_i=\alpha_i\beta_i$. The table is

| Position | $a_i$ | $b_i$ | $c_i$ | $d_i$ |
| --- | --- | --- | --- | --- |
| Even | $\alpha_i$ | $w_i$ | $\beta_i$ | $\gamma_i\delta_i$ |
| Odd | $w_i$ | $w_i$ | $\delta_i$ | $\gamma_i$ |

Equating each even value to the odd value at its mate gives
$$
       \alpha_i=w_{pi},\quad \delta_i=w_{\phi^{-1}i},\quad
       \gamma_i=w_{qi}\delta_i^{-1},\quad \beta_i=\gamma_{ki}.
$$
The definitions of the $w_i$ now say
$w_i w_{\phi^{-1}ki}=w_{pi}w_{qki}$. Put $u_i=w_{pFi}$ and
substitute $pFi$ for $i$. This is exactly (1). These are
reversible substitutions, giving the stated four even values.
At this stage connectivity is unnecessary.

## How to add a block of equalities

Suppose $x,y$ are distinct slots in the same cycle of both
$\pi,V\pi$. Use a nonroot $x$, exchanging $x,y$ if necessary.
Replace its positive leaf with a parallel triple $+o,-o,+x$
with fresh $o$. Extend old permutations to fix $o$.
Both slots at $o$ have the old even value at $x$. The new orders
are
$$
         T'=(x\,o)T,\qquad U'=(x\,o)U,\qquad V'=V.
$$
This follows directly by replacing $+x$ in the second reading by
$+x,-o,+o$. For the first pair of the partition criterion put
$\pi'=\pi(x\,y\,o)$. Comparing the matches at $x,y,o$ shows that
all old square equations are retained and just equality of the
two old even values at $x,y$ is added. On the original slots
the first returns in $\pi',V'\pi'$ are the old permutations
multiplied on the right by $(x\,y)$. Both counts increase by
one. In the other two lists conjugate by $(x\,o)$ and use
$(x\,y\,o)(x\,o)=(y\,o)$. This inserts one slot without changing
either count. The old positions in these lists are still available
in their original orders, with $x$ represented by $o$ carrying
exactly the same value.

For a pair in $U\pi,T\pi$ use the same triple but set
$\pi'=\pi(y\,o)$. The equations change in exactly the same way.
Now $\pi,V\pi$ merely acquire one new position. In the other two
lists conjugation by $(x\,o)$ gives the factor
$(y\,o)(x\,o)=(x\,y\,o)$, with first return $(x\,y)$ on the
old names. The position $x$ again has representative $o$ after
undoing the conjugation. In either operation the two native
relative lengths each go up by one. For $VT^{-1}$ the new
permutation multiplies on the right by $(x\,o)$, joining the
new fixed point.

To install a partition, take the inverse of the cyclic order
on each block. Right multiplication by the product of these
inverses maximizes both cycle counts simultaneously, increasing
each by the sum of the block sizes minus one per block. This is
the noncrossing prefix property within each cycle. One can
remove an interval block, splitting off all but one of its
positions, and repeat. In a shortest transposition factorization
every factor must therefore split both lists. The factors within
each block connect it, imposing exactly the desired equalities.
Use the representatives of old slots throughout. First returns
commute with right multiplication supported on retained positions,
as follows by skipping all other positions. Thus all the splits
work even if a position is used several times. Repeat with the
second partition on the embedded original slots.

## Reading the five rules

In each row join the two slots indicated. The third column gives
the order in which the two slots are consecutive. The other
order of that pair gives the chord test from the first table.

| Rule | Slots | Consecutive in |
| --- | --- | --- |
| 1 | $G_i,H_i$ | $\pi$ |
| 2 | $H_j,G_{CFj}$ with $i=EWj$ | $V\pi$ |
| 3 | $B_i,H_i$ | $T\pi$ |
| 4 | $B_i,H_i$ | $V\pi$ |
| 5 | $H_j,A_{EWj}$ with $i=CFj$ | $\pi$ |

For rule 2 put $z=Wj$. The slot equality is
$u_z=u_{WFz}u_{Fz}^{-1}$. By (1) this is exactly $u_{Ez}=1$.
For rule 5 the equality $u_z=u_{Ez}$ is equivalent by (1) to
$u_{Fz}=u_{WFz}$, and $Fz=CFj$. The other three are immediate.

For the chords, in $\pi$ the lists read
$$
         A_i,B_i,G_{p^{-1}Xi},H_{p^{-1}Xi},A_{ELi},\ldots
$$
so $H_j$ immediately precedes $A_{EWj}$, and $G_j$ immediately
precedes $H_j$. Thus the chord of rule 2 goes from the second slot
at $EWj$ to the first at $EWCFj=EDF(EWj)$, using $CF=FW$ and
$WF=DFE$. Rule 4 goes from $i$ to $EWi$. In $V\pi$ the $G_i$
occur in $CX$ order with $H_j$ just before $G_{CFj}$. This
gives rule 1. The $A_{EWj}$ of rule 5 occurs just after
$G_{X^{-1}FEWj}$. Equivalently it is the first $A$ before the
next $G$ at $CFEWj=Cp(CFj)$, giving rule 5. Finally in $U\pi$
the $B_i$ occur in $LO^{-1}$ order and $H_i$ immediately precedes
$B_{Wi}$, giving rule 3.

**Why the two pin sets may overlap.** Consider the selected directed
joins $G_i\to H_i$ and $H_j\to G_{CFj}$. They form directed paths
and cycles. In either of $\pi,V\pi$ each component lies in a
single cycle. The joins are noncrossing there, since one kind is
consecutive and the other passes its own test. Hence distinct
components cannot alternate around the cycle. Indeed paths linking
alternating endpoints would have crossing edges. Each component
has the same cyclic order in both lists. To see this, in either
list examine a nonconsecutive directed join. At its tail the
possible preceding join ends there from the immediately preceding
position. At its head the possible next join goes to the immediately
following position. Both are outside the open forward interval
of the join. No further point of that component can enter this
interval without crossing the join. Thus consecutive vertices of
the directed path or cycle are consecutive in the induced cyclic
order. The components meet the common partition criterion. Rule 3
is in the other pair and so works independently.

## Transfer and recovery

Each insertion raises both pair sums and both relative lengths
by one. If the final square group is trivial, each of the pairs
$(\pi,U\pi)$ and $(T\pi,V\pi)$ on the final names is transitive.
Indeed assign one side's variables the identity and the other
side constants on the corresponding orbits. The pins rule out
all but one orbit under triviality. Therefore both plane equalities
hold and [integration](series-and-parallel-substitutions-in-the-ternary-returns.md#integrating-both-pairs-of-lists)
proves the full positive group is trivial.

No insertion chronology is charged. Mark the inserted nodes with
their two types. For any such node its old $x$ and fresh $o$ are
the rightmost leaves of its third and first child subtrees, since
later expansions keep positive positions last. Multiply the final
matching on the right by $(x\,o)$ at nodes of the first type,
descendants before ancestors. Take the first return to the original
positive slots. In reverse chronological order this restores the
original matching, since $\pi'(x\,o)=\pi(y\,o)$ for the first type
and $\pi'=\pi(y\,o)$ for the second. First returns compose on nested
subsets and commute with pending switches on retained positions.
Incomparable nodes have disjoint leaf sets, so any such order works.

Read $p,\phi,k,q$ from the restored matching. They give
$$
 X=kp,\quad F=(\phi p)^{-1}X,\quad C=p^{-1}q\phi p,\quad
 E=F^{-1}pF,\quad L=F^{-1}CFp^{-1}X,\quad O=X^{-1}R^{-1}X .
$$
Returning to the given full $O$ costs at most $t$ choices of origin.
There are at most $2(4t-1)$ insertions, hence $4t\le r\le12t$
pair names. The ternary transfer uses sizes $2r-2$ to $4r-4$.
The tree shapes, bits and marks cost at most exponentially many
choices. This proves (2).

## Both pin tests can be needed

Use $O=L=(0\,1\,2\,3)$, $X=(1\,2\,3)$, $E=(2\,3)$,
$C=1$, $F=(0\,2)(1\,3)$. Then $p=D=(0\,1)$ and $W=1$.
Only $u_2=u_3$ remains in (1). The individual eligible positions
of rule 1 are $1,3$, those of rule 2 are $0,3$. Each set passes
its own noncrossing test. Each alone leaves a free generator,
and their union kills every letter.

[Core matching and recursive recovery checks](verify_recursive_parallel_insertions.py)
and [the five tests and joint partitions](verify_four_return_choices.py).
