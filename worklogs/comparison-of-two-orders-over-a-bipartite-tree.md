# Comparison of two orders over a bipartite tree

This gives a special case of the
[four positive cycle families in the cubic mother](the-cubic-mother-at-six-tetrahedra-per-sheet.md#one-full-square-and-two-independent-prefixes).
The input consists of one bipartite tree with cyclic orders and one
permutation of its edges. The test uses two word families on that tree.
All group products below retain their indicated order.

## Statement

Permutations compose rightmost first. Let $L$ be a fixed full cycle
on $n\ge1$ names, $X\le L$ a prefix, $F=X^{-1}L$ and $V$ any
permutation. Thus
$$
                  c(X)+c(F)=n+1.
$$
The incidence graph of the $X$ and $F$ cycles, with edge $i$ for
each name, is connected since $XF=L$. It is a tree.

Set
$$
 P=VX^{-1},\qquad A=LP,\qquad B=V^{-1},\qquad
 k=\#\operatorname{Orb}(A,B),\quad
 \ell=\#\operatorname{Orb}(F,V).
$$
Write $W(J;d)$ for one product of the $d_i$ around each $J$-cycle
in forward order. A word displayed as a relator is set equal to one.

For the three sites per name defined below, a pass requires all of
$$
 \begin{split}
 k&=\ell,\\
 c(F)+c(V)+c(FV)&=n+2\ell,\\
                 VXV^{-1}&\le L .
 \end{split}                                                       \tag{1}
$$
Failure of any of (1) already leaves a nonzero binary character.
Subject to (1), let $G$ be the group of the four positive families
and put
$$
 \mathcal D=\left\langle z_i\ \middle|\ W(X;z),\quad W(F;z_i^{-1}z_{V^{-1}i})\right\rangle .
$$
Here the second argument in the last expression is the list indexed
by $i$. The exact comparison is
$$
                      \mathcal D\cong G * F_{k-1},                 \tag{2}
$$
where $F_{k-1}$ is a free group. In particular, for $k=1$ the
remaining test is simply $\mathcal D=1$. For general $k$, the proof
gives $k-1$ explicit extra pins on $\mathcal D$ recovering $G$.

Summing the $F$ rows on each orbit of $F,V$ gives $\ell$ independent
dependencies among $n+1$ rows. Hence full additive rank on the $n$
letters of the tree presentation alone forces $\ell=1$.
The full additive equations in any abelian group are
$$
 \sum_{i\in C}z_i=0\quad(C\text{ an }X\text{-cycle}),\qquad
 \sum_{i\in D}(z_i-z_{V^{-1}i})=0\quad(D\text{ an }F\text{-cycle}).
$$

For a fixed $L$, the number of passing named pairs $(X,V)$ in this
construction is at most $432n S_{18n}$. In particular, unbounded
logarithmic count per edge would suffice for the sphere lower bound.

## The three sites and the two prefixes

Take names $o_i,x_i,y_i$. The full cycle $Z$ reads
$o_i,x_i,y_i,o_{Li},\ldots$ and the prefixes are
$$
 R=\prod_i(o_i\ x_i),\qquad T=\prod_i(x_i\ y_i).
$$
They are products of disjoint neighboring transpositions in the
$Z$ order. Define the variable comparison $q$ by
$$
 q(o_i)=y_{Pi},\qquad q(x_i)=x_{Bi},\qquad q(y_i)=o_{Li}.
$$
Use $W(q),W(Rq),W(Tq),W(RZ^{-1}Tq)$, writing $g_s$ for the
letter of site $s$. The named $q$ recovers $P,B$, hence $V$ and
$X$. Applying the cubic mother estimate on $3n$ sites gives the
claimed count with the loss $144(3n)$.

Write $K=X^{-1}=BP$ and $e_i=g_{o_i}g_{x_{Pi}}$.
The $Tq$ cycles visit $o_i,x_{Pi},y_{Ki},o_{LKi}$ in succession.
The permutation $RZ^{-1}$ fixes $x_i$, sends $y_i$ to $o_i$ and
$o_i$ to $y_{L^{-1}i}$. Hence $RZ^{-1}Tq$ fixes all $y_i$ and its
other cycles visit $o_i,x_{Pi},o_{Ki}$. These two word families
kill $g_{y_i}$ and impose $W(K;e),W(LK;e)$. The latter cycles
form a tree on the names as edges, since their ratio gives $L$
and $c(K)+c(LK)=n+1$. Peeling leaves kills every $e_i$ in the
full group.

Put $a_i=g_{o_i}$ and $b_i=g_{x_i}$. Suppressing the now trivial
$y$ letters, the first family has cycles $A$ on the $o$'s and
$B$ on the $x$'s. In the second, $o_i$ leads to $x_{Ai}$ and
then to $o_{BAi}$. The exact remaining presentation is
$$
 \left\langle a_i,b_i\ \middle| W(A;a),\ W(B;b),\ W(BA;a_i b_{Ai}),\quad b_{Pi}=a_i^{-1}
 \right\rangle .                                                   \tag{3}
$$

## Why both cycle tests are necessary

Eliminate $b$ in (3). Write $s=c(A)+c(B)+c(BA)$ for the number
of remaining rows. Over $\mathbb F_2$ there is one dependency
per $A,B$ orbit by summing its three families before the elimination.
Each $a$ and $b$ in that orbit occurs twice. There is a second
collection of dependencies, using only the first two families.
Take an orbit $J$ of $A,P^{-1}BP$, sum the $A$ rows on $J$ and
the $B$ rows on $PJ$, and use $b_{Pi}=a_i^{-1}$. This gives
$\ell$ dependencies since
$$
 X^{-1} A X=FV,\qquad X^{-1} P^{-1} B P X=V^{-1}.
$$
Within each collection the supports are disjoint. Only the first
collection uses the third family. Thus full rank requires
$s\ge n+k+\ell$.

The cycle inequality for $A,B$ gives $s\le n+2k$. On the other
hand
$$
 s=c(FV)+c(V)+c\big(L(VXV^{-1})^{-1}\big)
   \le (n+2\ell-c(F))+(n+1-c(X))=n+2\ell .
$$
The first bound in the sum is the cycle inequality for $F,V$.
The second is the transposition length inequality with full cycle
$L$. These inequalities force $k=\ell$ and equality throughout,
giving (1). Conversely (1) gives $s=n+2k$, so every component of
the $A,B$ pair attains its cycle equality.

## The nonabelian comparison

Assume (1). First omit $b_{Pi}=a_i^{-1}$ from (3). The remaining
words express precisely
$$
             a_i=s_i^{-1}s_{Ai},\qquad b_i=s_i^{-1}s_{Bi}          \tag{4}
$$
with one freely chosen origin $s=1$ per $A,B$ orbit. Here and below
the $s_i$ denote group elements.

To prove this, use arrows $i\to Ai$ and $i\to Bi$ carrying $a_i,b_i$.
In each orbit choose a spanning tree and determine $s_i$ from the
tree arrows, starting at its origin. Replace an arrow label $d$
from $i$ to $j$ by $s_i d s_j^{-1}$. This conjugates each closed
word and gives identity labels along the tree. Form the graph on
the three families of words, joining the two occurrences of each
arrow. This graph is connected within the orbit. Indeed the $BA$
words at $i$ and $Ai$ are joined via their $A$ word, and the $B$
word at $j$ meets the $BA$ word at $A^{-1}j$. Thus both $A$ and
$B$ preserve the resulting component assignment. Deleting edges
for the tree arrows leaves the word graph connected. A proper cut
supported there would give a nonempty even subgraph of the tree
by summing the chosen closed words modulo two. For an orbit of
size $d$, there are $d+2$ words and $2d-(d-1)=d+1$ edges left.
This is a tree, so leaf elimination kills all remaining changed
labels. This proves (4), and direct telescoping gives the converse.

Now $b_{Pi}=a_i^{-1}$ says
$$
                s_{LPi}s_{Pi}^{-1}=s_i s_{Ki}^{-1}.
$$
Reindexing by $i=Xj$ gives the comparison of two orders
$$
           s_{LVj}s_{Vj}^{-1}=s_{Xj}s_j^{-1}.                     \tag{5}
$$
Keep just one origin for the moment. This frees $k-1$ independent
letters. In each component write $s_i=h r_i$ with $r=1$ at its
chosen origin. The factor $h$ cancels from both labels in (4), so
also from their defining comparison. This substitution is reversible
by reading $h$ at the origin. Hence (5) with a single origin presents
$G*F_{k-1}$.

Use $z_i=s_i s_{Xi}^{-1}$. By (5), $s_i s_{Li}^{-1}=z_{V^{-1}i}$,
so $L=XF$ gives
$$
              s_i s_{Fi}^{-1}=z_{V^{-1}i}z_{Fi}^{-1}.             \tag{6}
$$
The products of the $X$ differences and $F$ differences around
their cycles are identity. Cyclically shifting the last factor
of the $F$ word to the front gives exactly
$W(F;z_i^{-1}z_{V^{-1}i})$. Conversely a solution of these tree
words recovers all $s_i$ uniquely from one prescribed origin.
Regard each $X$ or $F$ cycle as a list of sites on which successive
differences are prescribed by $z_i$ or (6). Starting at the origin,
read the two lists containing it. Continue to any unread list at
its first known site. The incidence tree ensures that each list
has only that site prescribed upon entry, and each full product
ensures consistency on returning to the starting site. Then (6)
implies (5). These substitutions prove (2) in arbitrary groups.

For the pinned version choose one site in each $A,B$ orbit, use
the first as origin, and set the other $k-1$ recovered $s$ words
to one. The resulting group is exactly $G$.

## Equalities with many choices and a residual free group

The following family illustrates what the nonabelian step must still
detect. Take even $r\ge2$ and $n=4r$. Use names $a_j,b_j$ for
$j\in\mathbb Z/(2r)$, with $L$ reading $a_j,b_j,a_{j+1},\ldots$.
The prefix $X$ pairs $a_{2i}$ with $a_{2i+1}$, fixing the $b$ names.
Choose any perfect matching $M$ of the $r$ indices and put
$$
 \sigma(2i+e)=2M(i)+e\quad(e=0,1),\qquad
 P(a_j)=b_{\sigma j},\quad P(b_j)=a_j,\qquad V=PX .
$$
There are $(r-1)!!$ choices. Every choice attains (1) with $k=1$.

Indeed $A$ fixes every $b_j$ and sends $a_j$ to $a_{1+\sigma j}$.
On the even indices the square of the latter rule advances by two,
so the $a$ names form one cycle. The permutation $B$ exchanges the
two lists and its square on the $a$ names applies $\sigma$ and
flips the parity bit, giving $r$ cycles of $B$. Thus the pair is
connected. Also $VXV^{-1}$ is the matching of the $b$ names in
consecutive index pairs. Both this matching and $X$ are prefixes
because the transpositions are disjoint and noncrossing. Consequently
$c(AB)=r+1$ and $c(A)+c(B)+c(AB)=n+2$. To check $\ell=1$ directly,
$F$ has one cycle on all odd-index names, and it pairs $a_{2i}$
with $b_{2i}$. The arrows $V(a_{2i})=b_{2M(i)+1}$ connect
these pairs to the odd-index cycle.

Use a single origin in (5) and write $w_i=s_{Li}s_i^{-1}$.
These letters have just the reverse-order product around $L$ before
imposing (5), by direct successive substitution. The comparison reads
$$
                 w_{P i}=s_i s_{Xi}^{-1},
$$
since $X^2=1$. For $i=b_j$ this kills all $w_{a_j}$. At the two
$a$ names of index pair $i$, it now says
$$
 w_{b_{2M(i)}}=w_{b_{2i}}^{-1},\qquad w_{b_{2M(i)+1}}=w_{b_{2i}} .
$$
In particular consecutive even and odd $b$ letters are inverse,
so the remaining product around $L$ is automatic. There is precisely
one free letter for each pair of $M$. Thus $G$ is free of rank $r/2$,
and these choices do not give passes.

[Direct checks of the four returns, ranks and noncommutative
substitutions](verify_comparison_of_two_orders.py)
