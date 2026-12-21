# Four permutations and a commutator equation in the flag mother

Here is a way of varying all four roles of the
[two-order construction](connected-disagreements-in-the-flag-mother.md).
It allows both sets of singleton cycles to disappear. The test
has one letter and one relation per index, with one letter pinned.

Use rightmost-first composition. Take any permutation representation
on $k$ names of the group
$$
  \langle s,\pi,X,Y\mid s X^{-1}s^{-1} X=Y^{-1}\pi^{-1}Y\pi\rangle .
                                                                    \tag{1}
$$
Put
$$
       O=s X s^{-1},\qquad V=XY,\qquad H=\pi^{-1}Y\pi .
$$
Thus $H=Y O^{-1}X$ and $XHX^{-1}=VO^{-1}$.
Require each of
$$
                     (s,\pi),\quad(X,Y^{-1}),\quad(O,V)             \tag{2}
$$
to be a transitive plane pair. This means $c(a)+c(b)+c(a^{-1}b)=k+2$
and $\langle a,b\rangle$ transitive. The last numerical equality
follows from the second since $c(O)=c(X)$ and $c(O^{-1}V)=c(Y)$.

Take letters $u_i$, pin $u_1=1$, and put
$$
        L_i=u_{s i}^{-1}u_i,\qquad T_i=u_{\pi i}^{-1}u_i .
$$
Require that the following equations force all letters to be
trivial in any group.
$$
 L_{s^{-1}X i} L_{s^{-1}O^{-1}X i}^{-1}
                     =T_i^{-1}T_{H i} \qquad(1\le i\le k).           \tag{3}
$$
If $D_k$ counts the surviving simultaneous conjugacy classes,
then
$$
                         D_k\le192\, S_{8k}.                        \tag{4}
$$
In particular the input to the lower bound is a count of
transitive actions modulo relabelling. No enumeration of choices
of a generating tuple in the image group is intended.

## The four roles

Use $a_i,b_i,c_i,d_i$ as the names of the
[flag-mother matching test](one-free-involution-in-the-flag-mother.md).
Take
$$
 \begin{aligned}
 A&=\prod_i (a_i\,b_i\,c_i\,d_i),\\
 C&=\prod_i (b_i\,a_{s i})(c_i\,d_{\pi i}),\\
 D&=\prod_i (b_i\,a_{X i})(d_i\,c_{Y i}),\qquad B=AD .
 \end{aligned}
$$
The pair $A,C$ is transitive by the first pair of (2), and $A,B$
by the second. We have
$$
 \begin{aligned}
 c(AC)&=c(s)+c(\pi)+c(\pi s^{-1})=k+2,\\
 c(B)&=c(X)+c(Y)+c(XY)=k+2 .
 \end{aligned}
$$
Indeed $AC$ acts by $s$ on the $b$ names, by $\pi^{-1}$ on
the $d$ names, and its square acts by $\pi s^{-1}$ on the $a$
names. Likewise $B$ acts by $X$ on the $b$ names, by $Y$ on
the $d$ names and has steps
$$
                 a_i\mapsto c_{X^{-1}i},\qquad
                 c_i\mapsto a_{Y^{-1}i}.
$$
This gives plane equality for both pairs, since $C,D$ are matchings
and $c(A)=k$. On $a$ names the fourth power of $BC$ reads
$$
          Y^{-1}\pi^{-1}Y\pi X^{-1}s X s^{-1}=1
$$
by (1). The four roles are visited in succession, so $c(BC)=k$.
This is plane equality for $B,C$ provided they are transitive.

Name the $B$ cycles at $a_i$ by $v_i=v_{V i}$, at $b_i$ by
$z_i=z_{X i}$ and at $d_i$ by $w_i=w_{Y i}$. The $B$ cycle at
$c_i$ is $v_{X i}$. The $C$ edges through the $b$ roles link the
$v$ names at $s i,s X i$ through a common $z$. The other $C$ edges
link those at $X i,X H i$ through a common $w$. Thus connectivity
is precisely transitivity of $V,O$, since $XHX^{-1}=VO^{-1}$.

## Eliminating the three lists of auxiliary letters

The two-letter test at $a_1$ pins $u_1=v_1=1$. Its equations are
$$
    u_i z_i=u_{s i}v_{s i},\qquad
    u_i v_{X i}=u_{\pi i} w_{\pi i}.
$$
Thus $v_{s i}=L_i z_i$ and $w_{\pi i}=T_i v_{X i}$.
Eliminating $z,w$ gives
$$
 v_{O j}v_j^{-1}=L_{s^{-1}O j}L_{s^{-1} j}^{-1}=:Z_j,\qquad
 v_{X i}v_{O^{-1}X i}^{-1}=T_i^{-1}T_{H i}.
$$
The second uses $v_{X H i}=v_{V O^{-1}X i}$. Equating the two
prescriptions at $j=O^{-1}X i$ gives exactly (3).

Conversely read $Z_j$ as the left multiplier along $j\to O j$
between cycles of $V$. The product of the successive multipliers
(last on the left) along any $O$ cycle telescopes by the $L$
formula. The reverse steps, from $X i$ to $O^{-1}X i$, read
$T_{H i}^{-1}T_i$ by (3). Following each reverse step by a $V$
step takes $X i$ to $X H i$, so the multipliers along all
$VO^{-1}$ cycles telescope as well.

For clarity, these are enough equations for integration in
a noncommutative group. Take the bipartite graph with rotations
$O$ and $O^{-1}V$ on its two lists of cycles and one edge per
index. Its circuits are the $V$ cycles. Equivalently, use the
dual graph on $V$ cycles with edges $j$ joining the cycle of $j$
to that of $O j$. The two classes of boundary walks are the
forward $O$ steps and the reverse steps just described. In fact
the positive step at $j$ ends at $O j$ and the negative step
back to $j$ can continue backwards at $V j$, giving the indicated
rotation on reverse starts. The two types of walks use each edge
once each, in opposite directions. They give the prescribed cyclic
order at each vertex since the successive corners there follow $V$.

Integrate from the pinned vertex along a spanning tree of the
dual graph. The other edges form a tree on the two lists of walks.
They connect the lists because a cut between walks supported on
the first tree would give a nonempty even subgraph of a tree.
The count is $k-c(V)+1=c(O)+c(VO^{-1})-1$ by (2). Strip leaves
of the second tree. On each leaf walk all but one multiplier
are already correct, so its product forces the remaining one.
This gives every $v_i$ uniquely. The formulas for $z_i,w_i$ now
supply well-defined values. This proves the full equivalence.

Finally the [direct flag transfer](native-sphere-tables-from-three-set-partitions.md)
costs $8k$ tetrahedra with at most 48 readings up to simultaneous
renaming. On any such triple the four roles are recoverable from
the role of one name. The action of $A$ cycles the roles, and $C$
swaps the first two and the last two, with $A,C$ transitive.
The $A$ cycles are the indices, and $C,A^{-1}B$ give all four
input permutations. There are at most four choices of the first
role, proving (4).

## A single integral matrix

Use columns $P e_i=e_{P i}$ for permutations, so that labels
are rows. Abelianizing (3) gives $u M=0$ with
$$
 \begin{aligned}
 M &=(s^{-1}-I)(I-O^{-1})X+(\pi-I)(H-I)\\
   &=(I-s)(I-X^{-1})s^{-1}X+(I-\pi^{-1})(Y-I)\pi .
 \end{aligned}
$$
Every row and column sums to zero. Thus trivial abelianization
is equivalent to any one principal cofactor having absolute value
one. Indeed pinning removes one row of $M$, and the sum of the
columns makes one equation redundant.

The commuting case $sX=Xs,\ \pi Y=Y\pi$ makes (1) automatic,
sets $O=X,H=Y$ and simplifies the test to
$$
                 M=(s^{-1}-I)(X-I)+(\pi-I)(Y-I).
$$
Over the rationals the kernel of the first product on rows is
$E_s+E_X$ where $E_a$ denotes the functions fixed by $a$.
For example, the averaging projection onto $E_X$ commutes with
$s$, and $X-I$ is invertible on its complementary summand.
Similarly the second kernel is $E_\pi+E_Y$. Hence
$$
             (E_s+E_X)\cap(E_\pi+E_Y)=\langle\mathbf1\rangle
$$
is necessary. In particular $s,Y$ and $X,\pi$ must also be
transitive pairs. Writing $o(a,b)$ for the joint orbit count,
taking dimensions gives the further necessary inequality
$$
 c(s)+c(X)+c(\pi)+c(Y)
           \le k+1+o(s,X)+o(\pi,Y).
$$
The exact matrix test still applies when the two commutators
in (1) agree at a nonidentity permutation.

[Checks](verify_four_commutator.py) compare (2), the word
elimination, the cofactor condition and the pinned presentations.

## How many commutator cycles can be independently matched?

Here there is a bound for arbitrary (1), even if the permutations
do not commute. Put
$$
 F=sX^{-1}s^{-1}X=Y^{-1}\pi^{-1}Y\pi,\qquad
 r=c(s^{-1}\pi)-1,\quad h=c(XY)-1 .
$$
Make a bipartite graph with one vertex for each joint orbit of
$s,X$ on the left and of $\pi,Y$ on the right. Every cycle of $F$
is contained in an orbit of each kind, so use these cycles as edges.
The graph is connected by transitivity of $s,\pi$. Write $o_1,o_2$
for the two numbers of vertices and $\beta=c(F)+1-o_1-o_2$ for
the cycle rank. Write $m_i$ for the rational rank of the matrix of
cycle intersection sizes for the corresponding pair of permutations.
At any pass we have
$$
 \boxed{\displaystyle
    \beta+\delta_1+\delta_2\le r+h,\qquad
    \delta_i=\tfrac12(k-c(F))-(m_i-o_i)\ge0.}                       \tag{5}
$$

Indeed the [positive commutator rank inequality](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md)
gives nonnegativity of each $\delta_i$, since inverting letters
does not change their partitions. The rank of
$(I-s)(I-X^{-1})$ equals $k-c(s)-c(X)+m_1$.
The image of $I-X^{-1}$ on columns is the orthogonal complement
of the $X$ cycle indicators. Its intersection with the kernel
of $I-s$ has dimension $c(s)-m_1$. The second summand of $M$
admits the identical calculation with $\pi,Y$. Now (2) gives
$$
 c(s)+c(\pi)=k+1-r,\qquad c(X)+c(Y)=k+1-h .
$$
The rank $k-1$ of $M$ is at most the sum of the two ranks,
giving $m_1+m_2\ge k+1-r-h$. This is (5).

To count the matching choices, supply the two kinds of transitive
actions, one per vertex, in order of first visit in a rooted tree
traversal. For these ordered lists, assembling them costs at most
$$
                        K^k\,\beta!                                \tag{6}
$$
choices, for an absolute $K$. Mark at both ends the cycles outside
a spanning tree, then match those marked cycles by one bijection.
At every nonroot vertex mark its parent cycle. Process all other
tree cycles of a vertex in deterministic order in its own canonical
representative, taking the next vertex from the traversal list
each time. For each matched pair choose a cyclic offset. The
markings and the offsets cost $O(k)$ bits by the sum of the
cycle lengths. This proves (6) up to simultaneous renaming.
The order of the vertex lists is part of the data. It cannot
simply be dropped for collections of different actions.

## The case of two trees

Suppose $r=h=0$. Both pairs $s,\pi$ and $X,Y$ have tree incidence
graphs. Here $V$ is full and $v_i=1$ throughout the pinned test.
Consequently
$$
          u_{s i}=u_i z_i,\qquad u_{\pi i}=u_i w_{\pi i}^{-1}.
$$
The two positive tests have relator and letter permutations
$(s,X)$ and $(\pi,Y)$ respectively, with inverse letters on
the second side. They must each give the trivial group and
together they suffice. Indeed a choice of the two sets of letters
satisfying their cycle words determines $u$ uniquely. Start at
the pinned index and propagate round the two types of cycles
using the tree incidence. Each new cycle has just its parent
index prescribed. The positive words ensure consistency.

Both positive systems are square, since $c(X)\le c(s)$ and
$c(Y)\le c(\pi)$ by abelianization and both sums equal $k+1$.
The same applies within each joint orbit by full rank. Equation
(5) forces $\beta=\delta_1=\delta_2=0$. Each individual orbit
therefore attains equality in the positive commutator inequality
since its local defect is nonnegative and these defects add.

In particular, if $p_m$ counts connected passing pairs in the
[positive Nielsen test](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md),
the number of two-tree passes is at most
$$
                   K_1^k\left(\max_{m\le k}(1+p_m)^{1/m}\right)^{2k}.
$$
Use (6), summing over ordered vertex sizes of total $2k$ and
the two choices of side for each. Thus in this case all possible
unbounded growth already occurs within individual positive systems.
