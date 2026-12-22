# A perfect involution on the second bank of the full cycle

Use the [full numerical cycle test](a-full-numerical-cycle-for-two-positive-lists.md)
with rightmost-first composition, fixed full $D$, perfect $h,p$ and
their two pages $h_j,p_j$ for $j=0,1$. Thus
$$
 |p_j h_j D|=d-1-|p_j|-|h_j|,\qquad A p_j A^{-1}=h_j .
$$
Use the positive words of $A$ and $B=A D^{-1}$, one generator per
$h$ pair. All lengths in permutation products count transpositions.

For $k\ge1$, put $m=3k+1$, $d=4m$. Maximize the number of passing
$A$ at fixed data subject to the following restrictions, and call
the result $I_k$.

* $B$ is a perfect matching and $A$ has type
  $1^2\,2^{k+1}\,3^{2k}\,4^k$.
* The alternating polygons of $h,B$ have sizes $12^k4^1$.
* Each $J_j=h_j D p_j D^{-1}$ is a perfect matching on the
  numerical sites. The two factors have disjoint supports.
  The alternating polygons of $J_0,J_1$ have sizes $6^{2k}2^2$.

In particular no term of either word list has length above four.
For the simultaneous class count $J_k^{\rm cub}$ in the
[two cubic generators test](two-cubic-generators-with-one-fixed-site-each.md)
we have
$$
  J_k^{\rm cub}\le 2\cdot 4^{2d} I_k,
                   \qquad I_k\le1152 d S_{48d}.                  \tag{1}
$$
The second inequality is immediate from the full cycle test.
The two comparisons give equivalence of the exponential bound and
also of unbounded logarithmic rate with the unrestricted count.

## One transposition from each triple

Start with $U,V$ of type $3^k1$ on $m$ sites from the cubic test.
Put $W=V^{-1}UV$. The pair $U,W$ is transitive and
$c(UW^{-1})=k+1$. Consider the incidence graph on $U,W$ cycles
with one edge per site.

Select one transposition from each $W$ triple so that their
projections to $U$ cycles form a tree. To verify existence,
take any $t>0$ of the triples, and retain those vertices, all
their neighbouring $U$ vertices and all their incidences. In
each connected component with $l$ triples there are $3l$ incidences
and at least $l+1$ neighbours. Indeed $l$ neighbours would all
be saturated at degree three, giving an entire original component
without the $W$ singleton. Fewer are impossible by degree. Hence
the projected transposition vectors available within the $t$ triples
span dimension at least $t$, since their differences connect all
the neighbours in each component.

Thus one can choose independent representatives. For completeness,
induct on the number of sets. A nonempty proper subfamily spanning
exactly its cardinality can be solved first, then quotient out its
span and solve the remaining sets. In the absence of such a tight
subfamily choose one nonzero vector from one set and quotient by
it, preserving all the remaining inequalities. The resulting $k$
independent incidence columns form a tree on $k+1$ vertices.

Let $J$ be the product of the chosen transpositions. Then $UJ$ is
full by successive joins, and $c(J)=c(JW)=2k+1$.

## The four types of sites

Use $a_i,b_i,c_i,d_i$ for each original site $i$. The numerical
order $D$ is given by
$$
 D a_i=c_i,\qquad D c_i=b_{Ji},\qquad
 D b_i=d_i,\qquad D d_i=a_{Ui}.
$$
It is full since $D^4 a_i=a_{UJi}$. Put
$$
 \begin{aligned}
 B&=\prod_i (c_i\ a_{Vi})(b_i\ d_{Vi}),\qquad A=B D,\\
 J_0&=\prod_i (d_i\ a_{Ui})(c_i\ b_{W^{-1}i}),\\
 J_1&=\prod_i (d_i\ a_i)(c_i\ b_i).
 \end{aligned}
$$
The matching $B$ centralizes both $J_j$, using $VW^{-1}=U^{-1}V$.
The $J_0,J_1$ polygons are the doubled $U$ cycles on $a,d$ and the
doubled $W$ cycles on $b,c$. In each pair of corresponding polygons
$B$ exchanges the two.

Both $J_j$ are noncrossing in $D$. On the three invariant sets
$a$, $b$ and $c\cup d$ the cycle counts of $D J_0$ are respectively
$m,c(JW),c(UW^{-1})$. Those of $D J_1$ are $c(U),c(J),m$.
Each sum is $2m+1$. The full-cycle matching criterion follows
by processing any interlacing pair first, which would prevent
two successive splits.

Use for $h_0$ the $a,d$ part of $J_0$ and for $h_1$ the $b,c$
part of $J_1$. Take
$$
               p_j=A^{-1}h_j A=D^{-1}(B h_j B)D.
$$
Here $B h_j B$ is precisely the remaining part of $J_j$. In
particular $D p_j D^{-1}$ and $h_j$ have disjoint supports.
For the length equation, $p_j h_j D$ is conjugate by $D$ to
$(D p_j D^{-1})D h_j$, which in turn is conjugate to $J_j D$
by cycling the last factor to the front. This proves the two
prefix requirements. Equivalently on the doubled order the
$P_{D^{-1}i}$ slot lies just before $H_i$ and each page uses only
one of these slots at every $i$.

## The full words and the inverse

Multiplication gives
$$
 A a_i=a_{Vi},\qquad A b_i=b_{V^{-1}i},\qquad
 A c_i=d_{VJi},\qquad A d_i=c_{V^{-1}Ui}.
$$
The square on the $d_i$ sites uses $VJV^{-1}U$, a transposition
and a fixed site on every $U$ triple and the identity at the
singleton. This gives the stated type of $A$.

Write $x$ for the original $h$-constant list. The $B$ words
require $x_{Bi}=x_i^{-1}$, so the list is constant under $BhB$
as well. The pair $h,BhB$ generates the same orbits as $J_0,J_1$.
Thus $h,B$ have the stated polygon sizes. More precisely all $B$
solutions in any group are given freely by a list $z$ constant
on $U$ cycles as
$$
           x_{a_i}=x_{d_i}=z_i,\qquad
           x_{b_i}=x_{c_i}=z_{Vi}^{-1}.
$$
Each $A$ step from $d_i$ reads $z_i$ followed at $c_{V^{-1}Ui}$
by $z_{Ui}^{-1}$. So all $c,d$ words cancel. The $a$ words are
exactly the positive $V$ words on $U$ names, and the $b$ words
are their inverses up to rotation. This proves preservation of
the entire presentation after the eliminations.

Finally name $D$ in the prescribed order. The odd $A$ cycles
are precisely the $a,b$ sites. These are two $D^4$ cycles, so
one bit selects the $a$ sites. Read the original names there.
For a name $a_i$ recover $c_i=D a_i$, then $b_i=h c_i$ and
$d_i=D b_i$. Now $h d_i=a_{Ui}$ and $A a_i=a_{Vi}$ give the
two original permutations. No tree-selection marks are needed.
Each $J_j$ is noncrossing in the numerical order and has at most
$2^d$ choices. The two submatchings $h_j$ each have at most
$2^{d/2}$ choices given their matching, and determine $p_j$.
The coarser bound $4^{2d}$ and the one bit prove (1).

[Selection, full cycle, disjoint pages and nonabelian checks](verify_positive_full_involution.py)

## The two trees forced by the combined matchings

The rest of the argument concerns **any** solution with $B$ perfect
and $E=J_0,F=J_1$ perfect of the specified disjoint form, without
any cycle-size assumptions. The full cycle is $D$ on $2n$ names.
Write
$$
                   T=FE,\quad X=ED,\quad M=BE .
$$
Both $E,F$ are noncrossing by the same cycling of factors. The
matching $h$ uses either page $0$ throughout or page $1$
throughout on each alternating polygon of $E,F$. We denote
these cases by $h=E$ and $h=F$, even at a common pair. Indeed on a site in the support of $h_0$ the other
factor used by the pages is $B h_1 B$, and its mate is again in
the support of $h_0$. The same reasoning works on the opposite
support. Conjugation by $B$ preserves both $E,F$ and exchanges
the two types of polygons. Write $2s$ for their number. The
$B$ words therefore leave exactly $s$ free labels, one for each
pair of polygons, positive on the polygon with $h=E$ and inverse
on that with $h=F$.

Each polygon consists of two $T$ cycles exchanged by $E$. Make an
edge for it between the corresponding $X,T$ orbits. This graph
is connected since $EX=D$ is full. It is a tree $\mathcal T$,
already without the group test. In fact
$$
       c(X)+c(T)+c(TX)=2(n+1)+4s
                     \le 2n+2o(X,T),
$$
so $o(X,T)\ge 2s+1$, with the reverse inequality by connectivity.

Here is a second tree forced by full binary rank. Since
$MTM=T^{-1}$ and $M$ exchanges the polygons in each pair, it
matches their two $T$ cycles end for end. In place of the paired
edges of $\mathcal T$, draw two links, one for each matched pair
of ends. Direct each link from the $h=F$ end to the $h=E$
end, allowing loops. Call the resulting graph on the same
$2s+1$ vertices $G$. Both links of each pair use its one label.
The $A=MX$ words are precisely the projected closed walks,
read with signs. At site $i$ one stays at its vertex by $X$,
then traverses the link at $Xi$ by $M$. The signed letter on
this traversal is precisely that of its target $Ai$, so replacing
the original letters by traversals makes a cyclic shift.

Let $l$ be the number of components of $G$. Its binary cycle
space has dimension $2s-(2s+1)+l=l-1$. Full binary rank of the
projected words implies $s\le l-1$. Project $\mathcal T$ to
these components. The two polygon edges of a pair project to
the same unoriented edge, so keeping just one gives a connected
graph on $l$ vertices with $s$ edges. Consequently $l=s+1$
and the projection is again a tree $\mathcal Q$.

There is also a precise one-link selection. A spanning forest of
$G$ can be chosen to use exactly one link from each pair of
polygons. Indeed, take a basis of the binary cycle space of $G$.
Its $s$ rows have rank $s$ after adding the two columns in every
link pair, by the word rank and the dimension just computed.
Expand the determinant multilinearly to find a nonsingular
selection of one column per pair. The complementary links form
a forest, since no nonzero cycle vanishes on the selected columns.
Their count makes this forest spanning in each component.
In particular one chooses a link per **pair of polygons**,
not one per individual polygon. The choice is unique. Orient
each edge of $\mathcal Q$ toward the component containing its
forest link. Each vertex of $\mathcal Q$ must receive precisely
its component's vertex count minus one. Such prescribed indegrees
on a tree determine all directions by stripping leaves. Its
two ends are distinct, so they distinguish the two links.

This selection splits the presentation as a free product of
local presentations. Take the variables on each component's
nonforest links, and read its walks setting forest links to one.
For the proof process $\mathcal Q$ in directed order, sources
first. At each component the incoming variables are its tree
links. Choose vertex values $g_v$ along that tree so its label
on a link $v\to w$ is $g_v^{-1}g_w$, with one root value set to
one. For each nonforest link put $y=g_v x g_w^{-1}$ for its
label $x$. Each paired label occurs as a nonforest link exactly
once, before its forest occurrence. Thus this is an invertible
triangular substitution. Each walk becomes the corresponding
local word up to conjugation by cancellation of consecutive
vertex values. This proves the free product assertion over
arbitrary groups.

In the construction above $\mathcal T$ is a star. In fact on $a,b$
the permutation $X$ sends $a_i$ to $b_{W^{-1}i}$ and $b_i$ to
$a_{Ui}$. Together with $T$, acting by $U^{-1},W$ there, this is
transitive by $\langle U,W\rangle$. On $c$ it sends $c_i$ to
$c_{WJi}$, and on $d$ fixes all sites. The individual $W,U$
cycles there are separate leaves. For **any** such star passing
the binary test, the links can only pair centre to centre and
leaf to leaf. Pairing centre to leaf would also pair the other
leaf to the centre, giving a loop in $\mathcal Q$. Thus the
forest consists of the leaf links and the entire group lies
at the centre. In particular the extra restriction to a star
can be included in (1) without changing its proof or its cost.
