# A universal four-block quotient with one full return

Use the [two-involution mother](two-free-involutions-and-one-shift-in-the-mother.md)
$\Pi=\langle x,t,y\mid x^2=y^2=1\rangle$, with first returns of
$t,xt,ty,xty$. A pass requires these returns with all basings to normally
generate the point stabilizer. We keep the transitive plane charts
$(x,t),(x,ty)$ and fixed-point-free involutions.

**All products in this note run left to right**, including permutation
products. The image of $i$ under $p$ is $ip$. Let $c(p)$ count all
cycles, including singletons. For a product $L M$ the plane equality
is $c(L)+c(M)+c(LM)=d+2$ on $d$ points, with transitivity required.

On four blocks fix
$$
             x=(0\,2)(1\,3),\qquad t=(0\,1),\qquad
             y=(0\,3)(1\,2).
$$
The following restricted set of lifts has the unrestricted growth
question. In particular, the large excess beyond
[minimum transport length](minimal-transports-in-the-two-involution-mother.md)
can already occur when only one involution edge and two shift arrows
are allowed to have nonidentity transports.

## A count just on the fibre

On $d=4r$ letters take a permutation $X$ with all cycles of length
four and a perfect matching $P$. Require $(P,X)$ transitive plane.
Take a partial matching $Q$ of $r-1$ pairs, fixing all other letters,
and put $Q'=P Q P$. Require

* $Q$ joins the $r$ cycles of $X$ as a spanning tree,
* the supports of $Q$ and $Q'$ are disjoint,
* $c(Q'QX)=r$.

The last equality says equivalently that $Q'$ is a noncrossing partial
matching on the full cycle $QX$. Indeed the tree gives a full cycle
by joining distinct cycles at each step, and $c(Q')=d-r+1$.

Give one value $g_i$ to each $X$ cycle, so $g_{iX}=g_i$. Require in
every group that
$$
        h_i=g_i g_{iP}^{-1},\qquad h_i=h_{iQ}
                      \quad\Longrightarrow\quad g_i\text{ constant}. \tag{1}
$$
Let $L_r$ be the number of these triples up to simultaneous renaming.
They produce lifts with $16r$ names and a full fibre return over one
of the $xty$ block cycles. For $M_r$ as in the two-involution count,
$$
                   M_r\ \le\ 4r L_r,\qquad
                   L_r\ \le\ 4\cdot48\, S_{32r}.                 \tag{2}
$$
The two bounds use no auxiliary exponential factor. Below we first
prove the map to the lift, including necessity of (1) in this sector,
then encode every normalized input.

## The lift and its returns

The following calculation also works for arbitrary $d,X,P,Q$ if
$(P,X)$ is transitive plane, $S=QX$ is full, $c(Q)+c(X)=d+1$ and
$c(Q'^{-1}QX)=c(X)$, with $Q'=PQP^{-1}$ and $h_i=g_i g_{iP^{-1}}^{-1}$
in (1). Define
$$
     R=P X,\qquad B=R^{-1}X,\qquad A=X^{-1} S R.
$$
Give both $x$ edges and $y:0\to3$ identity transport. Put transport
$A$ on $y:1\to2$ and $A^{-1}$ on its reverse. On the $t$ arrows
from $0,1,2,3$ use respectively $B,1,R,1$. These instructions are
for this sector only. In particular the two identity transports on
$t$ are part of the construction. At $d=4r$ with $P$ a perfect
matching and $X$ of type $4^r$, the plane equality gives
$c(R)=r+2$ and $c(B)=2r$. Thus the two shift transports alone
have total transposition length $5r-2$, exceeding $d-1$ by $r-1$
in this tree numbering.

For the return presentation, contract the three identity tree edges
of $x,y$ over each letter. The two identity transports on $t$ still
carry group labels at first. The $t$ return on block 3 kills its
loop labels, and the $xty$ return on block 3 kills the labels of
$t:1\to0$. Reading the other block cycles gives the following words
in the three remaining arrow families.
$$
\begin{array}{c|l}
 t     & B,\ R\\
 xt    & R B\\
 ty    & B A R A^{-1}\\
 xty   & R A^{-1},\ B A .
\end{array}                                                       \tag{3}
$$
Each word means all its first returns on the fibre. For example the
$ty$ block walk starting at 0 visits $0,2,1,3,0$.
Now change free generators to $R,X=RB,S=R B A R^{-1}$. These changes
are invertible on the full labelled arrows, by the formulas for $B,A$
above. Up to conjugacy of words the list is
$$
 R,\ R^{-1}X,\ X,\ S,\ S^{-1}X,\quad Y=R^{-1} S R S^{-1}X.        \tag{4}
$$
Here $BA=R^{-1}SR$ and $RA^{-1}=S^{-1}X$. In particular the
$xty$ cycle through block 2 has full fibre return. Substituting
$R=PX,S=QX$ into $Y$ and rotating the word gives
$$
 Y=X^{-1}P^{-1}QX P Q^{-1}X\ \sim\ P Q^{-1} P^{-1}QX=Q'^{-1}S.    \tag{5}
$$

### Eliminating the two plane charts

In a transitive plane product triple, imposing all returns of
$L,M,LM$ on the arrow labels makes them differences of a single
potential. This is [plane elimination](nonuniform-digons-and-six-matchings-in-three-pairs.md#necessity-of-eight-local-equalities)
in the convention that a step $i\to j$ has label $f_i^{-1}f_j$.
Equivalently, after pinning a spanning tree, the remaining arrows
are removed along the dual tree. This works in every group.

First $(R,R^{-1}X)$ generates $\langle P,X\rangle$ with plane
equality since $R^{-1}X$ is conjugate to $P^{-1}$. Normalize the
$R,X$ labels to one. Similarly $(S,S^{-1}X)$ is transitive plane by
fullness of $S$ and the hypothesis on $c(Q)$. Its labels come from
a potential $g$ constant along $X$. Hence $P$ has trivial labels
and $Q$ has labels $g_i^{-1}g_{iQ}$. Conversely every such $g$
satisfies the first five families of (4).

The triple $Q'^{-1},S,Q'^{-1}S$ is transitive plane by (5) and the
last cycle equality. All returns of $Q'$ are already trivial, by
conjugacy to $Q$ on labelled arrows. Since $S$ is full, its labels
determine $g$ up to common left multiplication. Plane elimination
therefore says that the last returns of (4) hold precisely when
the labels on $Q'$ agree with the same potential,
$$
                  g_{iP}^{-1} g_{iP Q}=g_i^{-1}g_{iQ'} .
$$
Rearranging this at $j=iP$ gives $h_j=h_{jQ}$. In the normalized
presentation a trivial assignment on all closed walks forces $g$
constant since $R,X$ are transitive and $S$ is full. This proves
the group equivalence, including the reverse implication, with one
$g$ pinned if desired.

### Connectivity of the native pairs

For $(x,t)$ contract the $x$ edges and the identity $t:1\to0$.
The remaining transports generate $\langle R,B\rangle=\langle P,X\rangle$.
For $(y,xt)$ contract the $y$ edges and use the $xt$ edge $0\to2$
of transport $R$ as bridge. The two remaining loop transports
based at 0 are $R B A R^{-1}=S$ and $R A^{-1}=S^{-1}X$, so this
pair is transitive as well. The latter calculation uses the
$y:1\to2$ identification in reading the $xt$ loop from 2.

For $(x,ty)$ contract $x$ and use $ty:3\to0$ as bridge. The two
remaining transports of interest are
$$
                 Z=BA=R^{-1}S R,\qquad H=R A^{-1}=S^{-1}X,
                 \qquad ZH=Y .
$$
They generate a transitive group since $Z$ is full. In every case
the cycle equality follows from the return counts. With $m=c(X)$
one has
$$
        c(t)=c(xty)=2d+2-m,\qquad c(xt)=c(ty)=m .
$$
Indeed $c(t)=d+c(B)+c(R)$ and $c(xty)=d+c(S)+c(Q)$.
Both involutions have $2d$ cycles. These verifications apply before
the group test. On a pass the remaining pair $(y,t)$ follows also
from the [binary cofactor argument](one-common-fixed-site-in-the-double-star-test.md#finding-the-sites-by-a-binary-cofactor).

### Recovering the fibre

Given the named projection to the four blocks, identify the four
fibres by the indicated $x,y$ tree. Reading $A,B,R$ gives back
$X=RB$, $P=RX^{-1}$ and $Q=X A R^{-1}X^{-1}$, up to simultaneous
renaming. The fine action is transitive, so there are at most four
equivariant projections to the fixed block action, by the image of
one site. The [unmarked reading bound](fixed-closed-manifold-groups-in-the-six-return-count.md#uniform-recovery-cost)
gives at most 48 fine classes per output at $2\cdot 4d=32r$
tetrahedra. This proves the second inequality of (2).

## Encoding every normalized input

Start with a passing two-involution action on $2r$ names, writing
$a,u,b$ for $x,t,y$ and $v=u b$. Both $a,b$ are perfect matchings.
By the [inverse equations](two-free-involutions-and-one-shift-in-the-mother.md#a-single-numerical-equality-and-an-inverse-pairing)
the values $z_i=z_{ia}$ must be constant in every group under
$$
      w_i=z_{iu^{-1}}^{-1} z_i,\qquad w_i w_{ib}=1.              \tag{6}
$$
The pairs $(a,u),(a,v),(b,u)$ are transitive plane. For the third
pair use the binary cofactor argument cited above.

**Any one pair equation of (6) can be omitted.** Use the connected
plane rotation system with vertex cycles $u$ and edges $b$. At each
vertex the cyclic product of its $w_i$ in forward order telescopes
to one. At each ordinary edge the two labels are mutual inverses.
Contract a spanning forest after deleting the exceptional
edge, retaining its two marked ends. A contraction of an ordinary
edge splices the two cyclic products, cancelling its two inverse
labels. At each remaining vertex the ordinary loops are noncrossing.
If the exception was a bridge there is one marked end at each of
two vertices, and cancelling innermost ordinary pairs leaves each
marked value equal to one. Otherwise there is one vertex and the
two marked ends are paired by the exceptional loop, so ordinary
pairs stay within the two complementary intervals. Their cancellation
leaves the two marked values inverse. This proves the assertion
without commuting any factors.

Use $4r$ letters $+i,-i$. Define $X$ by the cycles
$$
                   (+i,-i,+(ia),-(ia))
$$
once per $a$ pair, and define perfect matchings $P,J$ by
$$
       +i\ \stackrel P\longleftrightarrow\ -(iu^{-1}),\qquad
       +i\ \stackrel J\longleftrightarrow\ -(iv^{-1})
                                             =-((ib)u^{-1}).
$$
Thus $P$ exchanges the two $J$ edges associated to each $b$ pair.
The pair $P,X$ is connected since $X$ joins both signs and the $a$
partners, and $P$ implements the $u^{-1}$ steps after forgetting
sign. Its product $PX$ acts on positives by $u^{-1}a$ and on
negatives by $u$, giving $r+2$ cycles by the first input chart.
Similarly $J,X$ is connected and $c(JX)=r+2$ by the second.
Both are plane.

Omit any one $b$ pair. From each remaining pair choose one of the
two associated $J$ edges so that the chosen edges form a tree on
the $X$ cycles. To see existence, in the binary matrix of (6) each
row is the sum of the two incidence vectors of these $J$ edges
on the $a$ pairs. The matrix has rank $r-1$ since a binary solution
must be constant. Its row and column sums vanish, so deleting the
omitted row and one column gives determinant one over the binary
field. Multilinearity expands the determinant into the choices
of one incidence vector per retained row. At least one choice
is nonsingular, exactly the spanning tree condition. This includes
$r=1$ with the empty tree.

Let $Q$ exchange the ends of the chosen edges only. Its $P$-conjugate
$Q'$ exchanges the complementary retained edges. Thus $Q'Q$ is $J$
with the two omitted edges changed into fixed points. The chart
remains connected because the chosen tree survives. Removing these
two edges while retaining the cyclic positions as fixed darts lowers
$c(JX)$ by two. Indeed each removed pair multiplies the product by
one transposition, and the connected plane inequality forces the
change to be $-1$ since the matching gains a cycle. This gives
$c(Q'QX)=r$.

Finally put $g_{+i}=g_{-i}=z_i^{-1}$. Then $h_{+i}=w_i^{-1}$ and
$h_{-((ib)u^{-1})}=w_{ib}$. Hence (1) reads exactly the retained
equations of (6), regardless of which of the two edges was chosen.
The omitted equation follows by the preceding argument. This
constructs a triple counted by $L_r$.

The signs are recovered up to global reversal. Each $X$ step and
each $P$ edge changes sign, and together they act transitively.
For either choice of signs identify $-i$ as the $X$ successor of
$+i$, read $a$ on the positives by $X^2$, and read $u$ from $P$.
Every retained $b$ partner is read on positives by $Q'Q P$.
The two positives outside the support of $Q'Q$ form the omitted
pair. Thus each triple comes from at most two anonymous inputs.
For a fixed named $a,u$ each such input gives at most $2r$ choices
of $b$, since the centralizer of that transitive pair acts freely.
This proves the first inequality of (2).

[Checks of the labelled substitutions, tree choices, plane charts,
binary ranks and inverse readings](verify_four_block_full_return.py)
