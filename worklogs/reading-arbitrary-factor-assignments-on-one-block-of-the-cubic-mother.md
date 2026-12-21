# Reading arbitrary factor assignments on one block of the cubic mother

Use the [imprimitive lift test](shortening-complete-folds-and-counting-their-imprimitive-lifts.md)
for the return construction in $\Gamma=A_4*_{C_3}S_3$. Permutations act
rightmost first. Words in a cycle are read in traversal order.

Let $h\ge4$ be even and let $d\ge h$. On $2d$ copies named
$b_j,l_j$ for $j\in\mathbb Z/d$, take the full $b$-cycle $A$
fixing all $l_j$. Assign the disjoint swaps $(b_j\,l_j)$ to any
of $h$ factors independently. Thus for every map
$f:\mathbb Z/d\to\{1,\ldots,h\}$ use
$$
                   B_i=\prod_{f(j)=i}(b_j\,l_j).
$$
The $B_i$ commute and their product is fixed. We construct a
passing lift of a common base on $6h+4$ sites with these factor
permutations. On **one specified generator step** the permutation
of copies is
$$
               X=B_h A B_{h-1} A\cdots B_1 A.                     \tag{1}
$$
This one block of $2d$ arrows records all $h^d$ choices, with
the same coefficients for the entire family.

In fact
$$
                   A^{-h}X=(A^{-h}B_h A^h)\cdots(A^{-1}B_1 A).
$$
The swap containing $l_j$ now pairs it with $b_{j-f(j)}$.
The graph of these swaps is a disjoint union of stars, including
isolated centres. In a product of the swaps in any order each
star is a single cycle, by successive joins. Read off the unique
$b$ in the cycle of $l_j$ to recover $f(j)$, including for $d=h$.
This readout allows arbitrarily many leaves at one centre.
The number of moved copies summed over $A,B_i,X$ is at most $5d$.

## The base action

Let $o$ list the odd numbers $h-1,h-3,\ldots,1$ followed by
$2,4,\ldots,h$. Put $\sigma=(0,o_1,\ldots,o_h)$ and
$\tau=\sigma^{-1}$. Name sites with the following symbols.
The $K$ cycles consist of singleton $p_0$, singleton $u_i$
for $1\le i\le h$, and the two displayed cycles
$$
 \begin{split}
 &(v_h,m_h,\ldots,v_1,m_1,x),\\
 &(y,p_1,r_1,\ldots,p_h,r_h,s_{o_h},s_{o_{h-1}},\ldots,s_{o_1},m_0).
 \end{split}
$$
Use the following $T$ cycles, with signs alternating from positive
at the indicated start.
$$
 \begin{split}
 &(p_0,m_0,p_{o_1},m_{o_1},\ldots,p_{o_h},m_{o_h}),\\
 &(u_i,s_i,v_i,r_i)\quad(1\le i\le h),\qquad (x,y).
 \end{split}
$$
Call the corresponding generators $a,b_i',z$. The prime
distinguishes a generator from the copy name $b_j$. Write
$Q=a(b_1')^{-1}\cdots a(b_h')^{-1}$. The cyclic words are
$$
 a,\quad b_i',\quad Q^{-1}z,\quad
 z^{-1}Q(b_{o_h}')^{-1}\cdots(b_{o_1}')^{-1}a^{-1}.
$$

Put $S=KT^{-1}$ and $D=T^2$. Here is a cycle verification
which also specifies the vertices for the fold. The cycles of
$S$ are
$$
 \begin{array}{ll}
 V_0=(p_0,v_{h-1},m_0),& V_h=(u_h,s_h),\\
 V_i=(u_i,p_{i+1},\ldots,v_{\sigma i},s_i)&(1\le i<h),\\
 E_i=(m_i,r_i)&(1\le i\le h).
 \end{array}
$$
The dots indicate the two entries $x,p_1$ for $i=1$, the one
entry $y$ for $i=h-2$, and no entries otherwise. To check the
only jump depending on the parity order, use
$\tau(i+1)-1=\sigma i$ for $1\le i<h$ except $1,h-2$.
In those exceptions $S p_2=x$ and $S p_{h-1}=y$.
The cycles of $SD=KT$ are
$$
 \begin{array}{ll}
 W_0=(p_0,y,v_h,s_h,m_h),& W_{h-1}=(u_{h-1},m_0,r_{h-1}),\\
 W_i=(u_i,s_{\tau i},m_{\tau i},r_i)&(1\le i\le h,\ i\ne h-1),\\
 Z_1=(p_1,x),\qquad Z_i=(p_i,v_{i-1})&(2\le i\le h).
 \end{array}
$$
Each list has $2h+1$ cycles, and $c(D)=2h+4$. The sum is
$6h+6$. Transitivity follows since each $S$ cycle meets one
of the two $D$ cycles on the $p$ or $m$ sites, except $V_h$,
which is linked by $D u_h=v_h$ to $V_{h-2}$. Also $V_0$ meets both.

## Folding and the returns

Read the arrow at $j$ from its $SD$ cycle to the $S$ cycle
of $Tj$, labelled by the signed symbol at $j$. We may fold
arrows with a common target as well as those with a common
source. The negative $a$ arrows are
$$
 W_0\to V_0,\qquad W_1\to V_1,\qquad
 W_i\to V_{i-1}\quad(2\le i\le h).
$$
Thus $W_1=W_2$. The negative $b_i'$ arrows are
$$
                 W_i\to V_i,\qquad W_{\sigma i}\to V_{\tau i}.
$$
For $i=1$ they give $V_1=V_3$, hence $W_1=W_4$.
For $i=2$ they give $V_2=V_1$, hence $W_3=W_1$.
Continue in odd-even pairs $i,i+1$ for $3\le i\le h-3$.
At this stage $W_1,\ldots,W_{i+1}$ and
$V_1,\ldots,V_i$ have merged within their respective sides.
Since $\sigma i=i-2$ and $\tau i=i+2$, the odd step merges
$V_{i+2}$ and hence $W_{i+3}$. Now $\sigma(i+1)=i+3$
and $\tau(i+1)=i-1$, so the even step merges $V_{i+1}$
and hence $W_{i+2}$. The step $h-1$ reaches $V_0$ and
therefore $W_0$, and step $h$ reaches $V_h$.

The positive $b_i'$ arrows are $W_i\to V_i$ and
$Z_{i+1}\to E_i$ with $Z_{h+1}=W_0$ by convention.
The positive $a$ arrows are $W_0\to V_0$ and $Z_i\to E_i$.
Starting at $i=h$ merge $E_i$ and then $Z_i$, continuing
downwards. This proves complete folding.

Lift the signed steps by $A,B_i,X$ respectively. The last $K$
word acts before the shift by $A^{-1}\prod_i B_i$, a fixed
full cycle, since each $l_j$ is inserted into the $b$-cycle.
Place the inverse of this permutation on the single $S$ step
leaving $T m_0$. Thus both long words have identity return and
all other returns have total transposition length
$(d-1)+d=2d-1$. There are $h+3$ words on $h+2$ generators
in the base. The one-shift theorem gives a pass for every $f$.

The named lift has $M=2d(6h+4)$ sites and $k=2d(h+2)$ generator
cycles. The common lifted coefficients are transitive, so at most
$M$ of the named actions are simultaneously conjugate. This is
a statement about the auxiliary permutations. The pair transfer
still charges $O(M)$ tetrahedra and $O(M)$ bits for recovery.

## Linear length in the free stabilizer presentation

The alternating quotient upstairs has a shorter presentation
retaining (1). Here are exact free group substitutions. Use one
arrow letter at every copy on each positive generator, and its
inverse on the reverse arrow. Thus the words upstairs are the
first-return words in these letters. The shift changes the copy
index after the last step of the last word, with no letter there.

The returns of $a$ and the $b_i'$ alone give a free group on
potentials $g_s$, one per copy, with a single chosen potential
equal to one. More precisely, the arrow from $s$ to $t$ for
any of those generators now has value $g_s^{-1}g_t$. The
fixed arrows are killed, the two arrows of a transposition
are inverse, and the $d$ cycle arrows around the $b$'s have
product one. Delete one of the latter, directed as in $A$.
The remaining edges form a tree, so the potentials are a free
basis by integration from the chosen root.

Write $Z_s$ for the letter on the $z$ step at $s$ and
$L=A^{-1}\prod_i B_i$ for the full cycle before the shift.
In the new generators the remaining rows are exactly
$$
           Z_s^{-1}g_s^{-1}g_{Xs},\qquad
           Z_s^{-1}g_s^{-1}g_{LX s}
                  \qquad(s\text{ any copy}),                       \tag{2}
$$
up to inversion and cyclic starts. Indeed the first word equates
$Z_s$ with the transport along $Q$ starting at $s$. In the
second start just before $z^{-1}$ on copy $Xs$. The initial
inverse step leads to $s$, then $Q$ leads to $Xs$, and the tail
leads to $LX s$ just before the final shift. This proves (2).
Eliminate $Z_s$ using the first row. The second rows identify
the potentials around $L$, proving triviality once more.
One of those rows may be omitted.

Retain the root potential as a letter with one singleton row
if desired. The ordered types of the two triples recover $X$
and $L$ on the potentials, using the common $Z_s$ in the two
rows. The permutation $L$ alternates the two copy types in
their cyclic order, so a root at $b_0$ fixes every name. Hence
these linear length records preserve all the assignments. The
change of free basis does not supply the cyclic orders required
by the [signed rotation criterion](deleting-pins-in-the-cubic-mother.md).
In particular a count at cost $O(d)$ in the mother would require
an additional realization argument.

[Checks of base actions, lifts, permutation recovery and telescoping](verify_factor_assignment_block.py)

## What a shorter realization has to change

There is a precise restriction on using (2) literally. Among
assignments with fixed $L$ and a plane signed rotation of these
triples, there are at most $C^d$ choices. This still holds if a
bounded number of letters or rows are removed, with a changed
constant. Indeed at the positive $g$ vertices the middle turns of
(2) contain the graph with directed edges
$$
                    s\to Xs,\qquad s\to LX s .
$$
It is connected because the two permutations generate a group
containing $L$. A plane rotation on this graph with its two
edge colours and directions takes $O(d)$ bits by the spanning
tree and noncrossing pairing code. These data determine both
permutations up to relabelling. Since $L$ is fixed and full,
only its $2d$ rotations can be lost. For bounded deletions the
graph loses only boundedly many edges, since all degrees in
(2) are bounded. Encode the boundedly many components separately
and give the missing edge endpoints using $O(\log(2d))$ bits.

This bound applies also if the cyclic starts are changed or whole
rows inverted, since either operation preserves the undirected
turn edges. The directed colours used for counting can always
be marked separately. Shortening the products in this particular
basis therefore needs a further change to the incidence data.
