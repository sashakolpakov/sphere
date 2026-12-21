# Refining the kernel classes in the flag mother

Use the [folded flag record](counting-by-the-excess-rank-of-a-flag-subgroup.md)
for a one-vertex action of $\Gamma=A_4*_{C_3} S_3$ of degree $12N$ with
both finite factors acting freely and full binary return rank. Here $g=N+1$. After choosing a
packet tree $T$, the $2g$ unpaired sites have three slots apiece.
Write $P$ for rotation at the sites, $J$ for the known matching of the
slots along the packet turns spliced through $T$, and $\tau$ for the
missing matching, pairing entire sites and reversing rotation.
These are the [three-slot coordinates](a-quarter-bound-in-the-flag-mother.md#the-return-matrix).
An actual pair of sites is called $q$, and an alternating circuit of
$\tau,J$ is called $p$. There are $g$ of each.

Write $e(s)$ for the folded edge of slot $s$. These names are known
before $\tau$ at a cost of $O(N+L)$ bits, where
$L=\sum_p d_p\log(2+d_p)$ and $d_p$ counts all crossings of $p$
before tree suppression. The two slots of each $J$ link have the
same name, since a local turn and a tree crossing each preserve the
folded edge. There is a hidden projection $\pi$ sending each edge
unit to the unit of its $p$. We use only edge names occurring at slots.

## Recycling relations among edge names

Write the positions at a site as $j=0,1,2$. Designate one site of
each $q$ positive and choose its position zero. Increase $j$ along
$P$ at the positive site, and mark the negative site in the order
paired by $\tau$, so $P$ decreases $j$ there. Write each $p$ as
$$
 x_i\xrightarrow{\tau} y_i\xrightarrow{J} x_{i+1},
 \qquad i\bmod k_p .
$$
Mark both slots of each crossing with $k_p,i,\epsilon_i$, where
$\epsilon_i=+1$ if $x_i$ is at the positive site and $-1$ otherwise.
Optional colours from fixed alphabets may also be given to each
$q$ and each $p$. These marks cost $O(N+L)$ since $k_p\le d_p$.
They identify $x$ and $y$ slots but do not give the names $q,p$.

Over $\mathbb F_2$, let $W_j$ have one column per site, the unit
of its position-$j$ edge. Put $W=\sum_j W_j$. The projection
$\pi W$ repeats the columns of an invertible $g$ by $g$ matrix $M$,
one column per $q$. Thus
$$
 \ker(\pi W)=\{z:z\text{ is constant on each }q\}.                 \tag{1}
$$

Maintain a partition $\mathcal Q$ of sites into unions of true $q$,
a partition $\mathcal P$ of edge names into unions of true $p$,
and a subspace $Z\subseteq\ker\pi$ starting at zero.
Start $\mathcal P$ with length and optional colour, and $\mathcal Q$
with optional colour and the ordered triple of crossing marks.
The site sign itself is excluded from this triple. Apply the following
refinements, always retaining all earlier distinctions.

1. Split $\mathcal Q$ by equality of evaluations on
   $K_Z=\{z:Wz\in Z\}$, computed by transposing a kernel basis
   modulo $Z$. Also split by the ordered triple of $\mathcal P$ classes.
2. For each $C\in\mathcal Q$ add $W_j{\bf1}_C$ to $Z$ for each $j$.
   Close $Z$ under restriction to each $D\in\mathcal P$.
3. On the slots join equal edge names and all slots with the same
   $(C,j)$. Split $\mathcal P$ by the resulting components.

In step 1, (1) ensures that every evaluation agrees across a true
pair. In step 2 the two position-$j$ units in a pair have the same
projection, and restriction to a union of $p$ preserves zero
projection. In step 3 every $J$ and $\tau$ link lies in a component.
Thus no true class splits. Each strict change increases a dimension
or a class count, so saturation takes $O(g)$ changing rounds.
Adding only the unsplit $W{\bf1}_C$ in step 2 would do less.
The new preimage would be $K_Z+\langle{\bf1}_C:C\in\mathcal Q\rangle$,
which is still constant on each current class after step 1.

At any stage after step 1 write $|C|=2a_C$, $b=|\mathcal Q|$.
There are $a_C$ sites of each sign. The remaining direct pairing
cost is at most $\log\prod_C a_C!$ and
$$
      g-b\le g-\dim K_Z\le g-\dim\ker W\le r_T .
$$
The cutoff argument of the [excess-rank bound](counting-by-the-excess-rank-of-a-flag-subgroup.md#charging-the-large-classes)
therefore applies with $g-b$.

## Independent use of the seed bound

Here is another estimate on the same classes, including the original
evaluation classes alone. Use $K=\ker W$ over $\mathbb F_2$.
Take a set $I$ of $\dim K$ class coordinates on which restriction
of $K$ is an isomorphism and write $B=\mathcal Q\setminus I$.
With $E_C=a_C\log(1+a_C)$ and $\theta=16/83$, the log cost is at most
$$
  \theta\sum_C E_C+(1-\theta)\min_B\sum_{C\in B}E_C+O(N+L).       \tag{2}
$$
A deterministic minimizer can be selected from the record.
Indeed the matrix with columns $W{\bf1}_C$ has kernel $K$ written
in class coordinates, so $B$ ranges over column bases of that matrix.

Send the pairs in $B$ directly. For each $C\in I$ the systematic
basis vector of $K$ with sole nonzero $I$ coordinate $C$ is the
indicator of $C$ together with some classes in $B$. Within this
support pair the slots with equal folded edge arbitrarily in a
fixed order. This is possible by even parity in every row of $W$.
The new fixed links stay within true $p$ circuits. Suppress the
installed crossings on the supporting classes in $B$ and discard
closed circuits there. This leaves a known matching on the $6a_C$
slots of $C$.

Restoring the real crossings in $C$ now gives circuits each contained
in a single old $p$ in the sense of the slot labels. Summing their
binary columns by old $p$ gives precisely the original return matrix
restricted to the $a_C$ rows in $C$. Every original occurrence there
is used once. Thus the new matrix has full row rank, even when one
old $p$ gives several circuits. The [forward queue bound](forward-queues-in-the-flag-mother.md#the-seed-allowance-with-long-witnesses)
on a nonsingular minor, retaining the full three occurrences per row,
costs at most $\theta E_C+O(a_C)$ for this class. No data about the
new circuits on installed sites is transmitted. Reusing installed
classes in several computations therefore incurs no repeated charge.
Summing gives (2). Using $K_Z$ here in place of $K$ would require an
additional way to construct the fixed links.

A useful special case puts $\delta=b-\dim K$ and $d_p\le D_*$.
There are at most $2D_*\delta$ classes with $W{\bf1}_C\ne0$.
Indeed a row basis of the class matrix covers every nonzero column
and each row has support at most $2D_*$. For the initial evaluation
classes $\delta=r_T-d_T$ by the rank identity in the folded record.
Every zero column admits the separate queue estimate directly.
The union of the other classes does too, since $W{\bf1}=0$ by $J$.

## A coarse return matrix and its fibres

After the position marks and the $\mathcal P$ triples agree in every
$C$, each $(C,j)$ has a prescribed $(D,i,\epsilon)$.
Let $m_D$ count the true $p$ circuits in $D$. This is the slot count
in $D$ divided by $2k_D$, where $k_D$ is their common length after
tree suppression. Counting the $x_i$ slots gives
$$
             \sum_{(C,j)\mapsto(D,i)}a_C=m_D
                    \quad\text{for every }D,i .                 \tag{3}
$$
In particular $a_C\le m_D$ at every incident position.
Let $M_0[D,C]$ count the positions of $C$ going to $D$ modulo two.
It has full row rank. Indeed summing rows of $M$ over each $D$
preserves independence of the resulting rows, and the columns
within each $C$ are now identical. Hence $|\mathcal P|\le b$.
If equality holds, a nonzero determinant term matches the $C$ to
the $D$. The inequalities along that matching are equalities since
both totals are $g$. The two size multisets coincide.

Call the data balanced of width $a$ when **all** $a_C$ and $m_D$
equal $a$. Equivalently all $a_C=a$ and $|\mathcal P|=b$.
Then (3) assigns a unique $(C,j)$ to each $(D,i)$. Consequently the
slots project to $(C,\pm,j)$ with fibres of size $a$. Both known
permutations $P,J$ descend. The first rotates positions, and the
second joins the terminal slot $y_i$ of each directed crossing to
$x_{i+1}$ in its prescribed $D$, where the direction is read using
$\epsilon_i$. The missing $\tau$ descends as the exchange of the
two signs at each $(C,j)$. Write $P_0,J_0,\tau_0$ for these permutations.

The known $P,J$ graph is connected with $c(PJ)=g+2$.
In a single packet it is the four-site $K_4$ rotation with four
product cycles. Attaching a packet along a tree link replaces one
site by a triangle in the same external cyclic order, since the link
reverses rotation. The three old turns are prolonged through the
triangle and the other three internal turns give one new cycle.
The quotient is connected as well. The transitive permutation
cycle inequality gives $c(P_0J_0)\le b+2$ since $c(P_0)=2b$ and
$c(J_0)=3b$, and the difference is even by signs. Since
$ab+2=c(PJ)\le a c(P_0J_0)$, necessarily
$$
          c(P_0J_0)=b+2,\qquad a c(P_0J_0)-c(PJ)=2(a-1).          \tag{4}
$$

Index each signed site fibre by $[a]$, consistently on its three
positions. The missing transports from positive to negative are
one permutation $A_C$ per class. Write $J_{D,i}$ for the known
transport from $y_i$ to $x_{i+1}$. With rightmost maps applied
first, one needs for every $D$
$$
 (J_{D,k_D-1} A_{C(k_D-1)}^{\epsilon_{k_D-1}})\cdots
 (J_{D,0} A_{C(0)}^{\epsilon_0})=1,                              \tag{5}
$$
where $C(i)$ comes from (3). This is precisely the condition that
each coarse return lift to $a$ circuits of the marked length. It
does not certify the other folded records or full rank.

For unimodular returns, [rigidity and counting of the fibre permutations](commutator-orbits-of-differences-between-permutation-lifts.md#counting-through-a-chain)
give a linear log cost for (5) when the group on the fibre
is solvable, uniformly in the quotient size.

## An extra refinement in the balanced case

At binary saturation the known $P,J$ graph cannot factor over the
coarse graph through a connected two-sheeted cover. Indeed such a
factor would give a binary function $f$ on the sites nonconstant in
a fibre, whose difference along every $J$ link from $y_i$ to
$x_{i+1}$ is constant on the fibres of that link. For the two-sheet
factor index the sheets coherently at each of the three positions
by $P$, which is possible since $P^3=1$.

Write $v_{D,i}$ for those differences. Adding a constant on each
positive fibre $C$ changes the vector $(\sum_i v_{D,i})_D$ by
$M_0$ times the constants. Thus we can make all these sums zero.
Let $h_{D,i}$ be the sum of the edge units on all the $J$ links
from $y_i$ to $x_{i+1}$, once per link. Now
$$
 W f=\sum_{D,i} v_{D,i}h_{D,i},\qquad
 W_j{\bf1}_C=h_{D,i-1}+h_{D,i}
                 \quad\text{at }(C,j)\mapsto(D,i).
$$
Consecutive differences span the zero-sum coefficient vectors even
for a single position. Therefore $Wf\in Z$, contradicting saturation
since the evaluations of $f$ split a class. In particular a balanced
width-two record must refine further.

The same argument applies to a regular cyclic intermediate cover
of prime order $\ell$ if the signed return matrix is invertible
modulo $\ell$ and one runs the signed rule as well. Give an $x$ slot
coefficient $+1$ and a $y$ slot $-1$ in $W_j$. Opposite site columns
now project to negatives, and the positive ones project to the
signed return matrix with entries counted by $\epsilon$, so (1)
and the refinements hold over this field. Use the difference
$f(x_{i+1})-f(y_i)$ on $J$ links, constant by the translation
action of the cyclic factor. Adding positive site constants changes
the sums by the signed $M_0$, again of full rank. The second identity
above becomes $h_{D,i-1}-h_{D,i}$. The same contradiction follows.
For unimodular returns one may run all prime tests up to $g$ without
extra marks, using a separate subspace per field and common partitions.

The [verifier](verify_flag_kernel_refinement.py) checks the class supports
and refinements on packet trees. It separately tests (3)–(5) on synthetic
slot systems of widths two, three and five. These test cyclic lifts of
the known graph without assuming they come from packet trees.
