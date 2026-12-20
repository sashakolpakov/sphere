# Four positive lists and their transpose in the mother

Use the [commuting positive mother](primitive-choices-and-integral-elimination-in-the-positive-mother.md)
with primitive choices. Compose permutations rightmost first and
read products in traversal order. On $m\ge1$ ordered names fix the
full cycle $\sigma$. Choose any permutation $\pi$ and any two
prefixes $R,T\le\sigma$, meaning $c(R)+c(\sigma R^{-1})=m+1$
and likewise for $T$. Form four lists of cycles, in this order:
$$
                T\pi,\quad \sigma\pi,\quad R\pi,\quad \pi .       \tag{1}
$$
Call these permutations $Q_0,\ldots,Q_3$ with subscripts modulo
four. Write the **complete** presentation with a letter $x_i$ at
each name and one positive word per cycle in its cyclic order,
taking all four lists. This is the existing
[four-family criterion](five-block-imprimitive-lifts-of-the-four-positive-cycle-systems.md),
up to simultaneous renaming. Indeed conjugating by $\pi$ changes
all right factors $\pi$ into left factors. The new point is the
exact choice of rows for a simultaneous transpose test and its
realization by commuting permutations with primitive choices.

## Direct transfer and the spanning tree criterion

The number of named triples with trivial complete group is at most
$96m S_{4m}$ by the cited criterion. There is also a direct
[signed word transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
at $16m$ tetrahedra. Use one vertex with a loop for each $x_i$.
At one end of each loop use list order and at the other end
reverse it. The turn graph consists of the four matchings $Q_r$
between two copies of the names. It is connected since
$Q_1Q_3^{-1}=\sigma$, and its rotation circuits number
$$
 \sum_r c(Q_{r+1}Q_r^{-1})
       =c(\sigma T^{-1})+c(R\sigma^{-1})+c(R)+c(T)=2m+2.
$$
With $2m$ vertices and $4m$ links this is the plane test.
Loop orientations and occurrence colours cost exponentially
many marks, and $\sigma$ needs only an origin.

Select any subcollection of cycles, distinguishing equal cycles
in different lists. Make two presentations.

* Keep the $x_i$ and impose just the selected cycle words.
* Use one letter per selected cycle. At each name read the
  selected cycles containing it in the order (1).

Call the second presentation the transpose. Form a graph $\Gamma$
whose vertices of type $r$ are the joint orbits of $Q_r,Q_{r+1}$.
Each $Q_r$ cycle is an edge, directed from the orbit of type
$r-1$ containing it to that of type $r$ containing it. The graph
is connected. Indeed each name joins four edges in a square, and
the squares are connected through shared edges by transitivity.

**The two presentations are both trivial exactly when the complete
presentation is trivial and the unselected edges form a spanning
tree of $\Gamma$.** In particular the exact number of successful
selections for each passing triple is its number of spanning trees.

To prove this, let $E,V$ be the edge and vertex counts of
$\Gamma$. At each vertex the incoming and outgoing cycle rows
sum to the same incidence vector. These dependencies have rank
$V-1$ by connectivity. The plane inequalities for the adjacent
pairs give
$$
             2E+2m+2\ \le\ 4m+2V.
$$
Thus the rank of the complete abelian system is at most
$E-V+1\le m$. If the complete group is trivial, equality holds
and every adjacent pair is plane on every joint orbit.

If both selected presentations are trivial, the first gives
triviality of the complete group and abelian ranks force exactly
$m$ selected edges. The $V-1$ remaining edges must be connected.
Otherwise assign values to vertices, constant on each component
of the unselected edges but not constant everywhere. The
differences on the selected edges solve every transpose row
by telescoping around the square, a contradiction.

Conversely suppose the complete group trivial and the unselected
edges a spanning tree. At each vertex any one incident word
follows from the others. Indeed take the three matchings
$1,Q_r,Q_{r+1}$ on that orbit, labelled respectively by $1,x_i,x_i$
at source $i$. With opposite orders on the two shores the pair
equality gives a plane rotation. The mixed words are identities
and the other two sets of words are the incident words up to
orientation. In any connected plane rotation, if the products on
all rotation circuits but one are trivial, the labels are vertex
differences and the last product is trivial too. To see this,
normalize one spanning tree to identity. The remaining edges
form a dual tree by the circuit count and dual connectivity
after tree contraction. Prune it towards the exceptional circuit.
Now prune the unselected tree in $\Gamma$, recovering all missing
words. This proves the first selected presentation trivial.

For the transpose, give its edge letters values in any group
and set the omitted letters to one. Let $d_{ri}$ be the value
on the $Q_r$ cycle through $i$. The square products are one,
so for each $i$ choose four corner values satisfying
$$
                    d_{ri}=\xi_{r-1,i}^{-1}\xi_{r,i}.
$$
Constancy along $Q_r$ makes the following two expressions equal:
$$
 y_{ri}=\xi_{r,i}\xi_{r,Q_r i}^{-1}
       =\xi_{r-1,i}\xi_{r-1,Q_r i}^{-1}.
$$
Use these as labels on the four matchings $Q_r$ from the direct
transfer. Every adjacent return has trivial product by the shared
corner values. Hence the plane calculation gives
$y_{ri}=s_i^{-1}t_{Q_r i}$ on the two shores. Also the products
of $y_{ri}$ around each $Q_r$ cycle telescope. It follows that
$x_i=t_i s_i^{-1}$ solves all complete words, so $t_i=s_i$.
Now $s_i\xi_{r,i}$ is constant on each vertex of type $r$.
The $d_{ri}$ are differences of these vertex values and the
unselected tree forces them all to one.

## Realization in the commuting positive mother

We give explicit primitive choices for which the group is
trivial exactly when both selected presentations are trivial.
Consequently this subclass already contains the complete
four-family criterion. The more general choices in (7) below
also give a quotient onto the complete group by setting every
$D_{ri}=1$, so they cannot turn a failing triple into a success.

## Adding an initial name

Use indices $0,\ldots,m-1$ in $\sigma$ order, let $j=m-1$,
and prepend a name $*$ before 0. Use $s$ for the enlarged order,
$n=m+1$, and $p$ for $\pi$ with $*$ inserted immediately before
$j$ in its cycle. Thus $p*=j$ and $sp$ fixes $*$ and restricts
to $\sigma\pi$ on the old names.

Write $E_A$ for $R^{-1}\sigma$ after replacing its name $j$ by
$*$ and fixing $j$. Write $E_B$ for $\sigma T^{-1}$ with $*$
fixed. Both are prefixes of $s$, since their nontrivial cycles
retain their cyclic order. The enlarged lists are
$$
         P_0=E_B^{-1}sp,\quad P_1=sp,\quad
         P_2=sE_A^{-1}p,\quad P_3=p .                            \tag{2}
$$
The first three each fix $*$ and restrict to the corresponding
lists of (1). The last inserts $*$ into one cycle. Keep the
selections on these old cycles.

## Coefficients

Use a set of $M=8n+2$ names
$$
          o_1,o_2,\qquad A_i^r,\ B_i^r,\qquad r=0,1,2,3 .
$$
Use lower-case $a,c$ for two permutations. The central cycle
of $c$ starts with $o_1,o_2$ and visits all $A_i^r$ in index order
starting at $*$, and within each index in increasing $r$.
Its remaining cycles decrement $r$ modulo four at each $B_i$.
Use the same rule for $a$ with $A,B$ exchanged and
starting with $o_2,o_1$. Then $ac$ has
just one nonsingleton cycle, through $o_2$, all $A_i^3$ and all
$B_i^0$ in that order. Let $e$ act on these two lists by
$E_A,E_B$ respectively, fixing everything else. Thus $e\le ac$.
Define $k$ by
$$
 \begin{array}{ll}
 B_i^r\mapsto A_{p i}^{r+1\bmod4}, & A_i^0\mapsto B_i^3,\\
 A_i^r\mapsto B_{s i}^{r-1}\quad(r>0,\ i\ne j),&
 (A_j^1,A_j^2,A_j^3)\mapsto(o_2,o_1,B_*^0),\\
 (o_1,o_2)\mapsto(B_*^1,B_*^2).&
 \end{array}
$$
It sends the central order of $c$ to that of $a$ by a shift
of three places, so $k c k^{-1}=a$. Put $F=e^{-1} k$.

In the positive mother use two copies $X,Y$ of these $M$ names.
Set $\beta$ to exchange them. Take the following coefficients,
where calligraphic letters distinguish them from site names:
$$
 \mathcal A=(a,1),\quad
 \mathcal B(X_i)=Y_{c^{-1}i},\quad \mathcal B(Y_i)=X_{ei},
 \qquad K=(k,1),\quad L=(k,F).
$$
Then $\alpha=\mathcal B^{-1}K\beta=(c,F)$ and
$K\alpha=\mathcal A L$, with $K,L$ commuting. The coefficient
action is transitive since $a,c$ are. The sum of the four
cycle counts is
$$
        2c(c)+2M+c(e)+c(e^{-1}ac)=4M+2.
$$
Indeed the counts on $\mathcal B\mathcal A^{-1}$ and
$\mathcal B\beta$ are $c(e^{-1}ac)$ and $c(e)+c(c)$,
and $2c(c)+c(ac)=M+2$.

## Primitive choices and transport

Write $h_i,g_i$ for the $K$ labels on $X_i,Y_i$, respectively.
The $L$ labels there are $g_i h_{ci}$ and $h_i g_{Fi}$. Put
$$
 z_i=g_i h_{ci}h_i^{-1},\quad d_i=h_{ci}h_i^{-1}=g_i^{-1}z_i .
$$
The commutation equations say exactly
$$
             h_i z_{ki}=z_i h_i,\qquad h_i g_{Fi}=g_i h_i.       \tag{3}
$$
On $B_i^r$ use $F,k,F,k$ respectively for $r=0,1,2,3$.
For all the selected or unselected old cycles in (2), including
the enlarged one in list 3, the indicated permutation makes a
two-step move via an $A$ site to the next $B$ in that cycle.
The other sites give two exceptional cycles on which $k,F$
agree:
$$
       (B_*^1,A_j^2,o_1),\qquad
       (B_*^0,A_j^1,o_2,B_*^2,A_j^3).
$$

For every selected old cycle of length $b$ in (2) choose the
following slope in $(K,L)$ coordinates, counting the extra
name if present in list 3.

* For lists 1 and 3 use $(b,b)$ on the corresponding $X$ orbit.
* For lists 0 and 2 use $(-3b,2b)$ on the corresponding $Y$ orbit.

On the exceptional three- and five-cycles choose $(2,1)$
and $(2,3)$ on $X$, respectively. At **every** remaining $X$
orbit use $(-1,1)$, killing $z$, and at every remaining $Y$
orbit use $(1,0)$, killing $g$. The $X$ stabilizer of an orbit
of length $l$ has basis $(l,0),(-1,1)$, the $Y$ stabilizer
has basis $(1,0),(0,l)$. This proves primitivity and bounds
total length by $4M$, since all $k$ cycles have length at
least two.

On each ordinary layer at least one of $z,g$ vanishes
identically. Indeed $k,F$ each preserve the whole layer of
ordinary $B$ sites and their intermediate $A$ sites, though
their cycles in it can differ. Thus $d$ is transported by $h$
as in (3) along the specified permutation of that layer. On
the exceptional cycles $d=z$ is transported along $k$. On each ordinary
selected return of $2b$ sites the imposed product is
$$
             d_i^b \prod_{\text{return starting at }i} h =1.     \tag{4}
$$
For $X$ each $L$ step contributes a transported $z=d$ in
addition to $h$. For $Y$ the $2b$ steps of $L$ give $g_i^{2b}$
times the product of $h$, by (3), while the $-3b$ steps of $K$
contribute $g_i^{-3b}$. On the exceptional $X$ cycles the
relations are the products of $h$ preceded by $d_i$ or $d_i^3$,
respectively, at the chosen start $i$.

## All four lists read the same letters

Write $b_i^r=h_{B_i^r}$ and $a_i^r=h_{A_i^r}$. For a step
$B_i^r\to A_t^v$ the transport of $d$ says
$$
       b_i^{r-1}a_t^v=b_i^r h_{c A_t^v}                         \tag{5}
$$
with superscripts on $b$ taken modulo four. Thus the three
values for layers 0, 1 and 3 agree:
$$
 x_i=b_i^3 a_{p i}^1=b_i^0 a_{p i}^2=b_i^1 a_{p i}^3
                          =b_i^2 a_{p i}^0.
$$
For layer 2 put $J=E_A^{-1}p$ and
$\widetilde x_i=b_i^1 a_{J i}^3$. By (5),
$\widetilde x_i=b_i^2 a_{s J i}^0$ except at $*$ where it equals
$b_*^2 h_{o_1}$. Define
$$
          W=J^{-1}p,\qquad W'=p^{-1}sJ.
$$
Then
$$
 \widetilde x_{Wi}x_i^{-1}=b_{Wi}^1(b_i^1)^{-1},\qquad
 x_{W'i}\widetilde x_i^{-1}=b_{W'i}^2(b_i^2)^{-1}\quad(i\ne *
                    \text{ in the second identity}).             \tag{6}
$$
The $W,W'$ cycle incidence graph with an edge per name is
a tree. Their product $W'W$ is full and the cycle counts sum
to $n+1$ by $E_A\le s$. Multiply each left side of (6) in
reverse cycle order. The results are one except that we omit
the $W'$ vertex containing $*$. At any other leaf the
equation gives $\widetilde x_i=x_i$ at its one remaining name.
Remove that name. In the opposite cyclic product the two
adjacent factors telescope, leaving exactly the product for
the shortened order. This works also at a leaf joined to the
omitted vertex. Removing leaves towards that vertex gives
$\widetilde x_i=x_i$ everywhere.

On every ordinary two-step transition through $B_i^r$ the
product of its two $h$ labels is now $d_{B_i^r}^{-1}x_i$.
Consequently $d$ at the next $B$ is the conjugate by $x_i$
of its value at the current $B$, with $x_i^{-1}$ on the
left. Formula (4) is precisely the ordered product of the $x$
letters.

## The two exceptional products

Write $A=h_{o_1}, B=h_{o_2}, x=x_*$ and $t=B A^{-1}$.
We have $h_{A_*^0}=A$. Indeed with $\widetilde x=x$ as lists,
the omitted equality of (6) follows by telescoping along its
$W'$ cycle. Thus $b_*^2 h_{A_*^0}=x=b_*^2 A$. Consequently
$d_{o_1}=t$ and $d_{o_2}=t^{-1}$.

Start the exceptional cycles at their $o$ sites. Each
two-step $B,A$ segment has product $d_{B_*^r}^{-1}x$ by (5).
Move each first factor back through the preceding $h$ labels
by (3). On the three-cycle this gives $t^{-1} A x$ and on
the five-cycle $t^2 B x^2$. The primitive choices therefore
give
$$
                 A x=1,\qquad t^{-1} B x^2=1 .
$$
Since $B=tA$ this forces $x=A=1$. The old selected words
hold, including list 3.

Conversely any solution of these positive words extends by
$x_*=1$, $b_i^r=x_i$ for every $r$, all $a_i^r=h_{o_1}=h_{o_2}=1$,
and $z=g=1$. This proves that the positive presentation is
a quotient.

## The kernel test after imposing all $x=1$

We identify the quotient by the additional relations $x_i=1$.
On every selected ordinary cycle $d$ at its $B$ sites is a
constant, and on unselected cycles it is one. At every old
name the identity
$$
             \prod_{r=0}^3 d_{B_i^r}
                   =\prod_{r=0}^3 b_i^{r-1}(b_i^r)^{-1}=1
$$
is the transpose word. Let $D_*$ be the value at $B_*^3$ coming
from list 3, including the possibility $D_*=1$. With $x=A=1$
the transport from $o_1,o_2$ and $B=t$ give the $d$ values at
$B_*^r$ in order
$$
                 t^{-1},\quad t,\quad t^{-1},\quad D_* .
$$
Their product shows $t=D_*$. Also $b_*^2=1$ by $b_*^2 A=x$.

There are no further conditions on the transpose letters.
To verify this, start with any solution of the transpose.
Assign the indicated $d$ at $B$ sites, with the central values
above. Solve
$$
                b_i^1 (b_i^2)^{-1}=d_{B_i^2}
$$
with $b^1$ constant on $W$ and $b^2$ constant on $W'$.
The tree gives unique values once $b_*^2=1$ is specified.
Use $d_{B_i^r}=b_i^{r-1}(b_i^r)^{-1}$ for the remaining
$b$ values, consistently by the transpose products. Define
$a_{p i}^1,a_{p i}^2,a_{p i}^3,a_{p i}^0$ to be the inverses
of $b_i^3,b_i^0,b_i^1,b_i^2$ respectively. Set $h_{o_1}=1$, $h_{o_2}=D_*$.

Then (5) holds also in layer 2 by the two constancies.
It gives transport to the intermediate site, and the
two-step $h$ product equals the inverse of the initial $d$,
so transport to the next $B$ agrees with its assigned value.
On the exceptional cycles the reconstruction gives
$(b_*^0,b_*^1,b_*^2,b_*^3)=(1,t^{-1},1,t^{-1})$ and
$(a_j^1,a_j^2,a_j^3)=(t,1,t)$. All $h$ labels there
commute with $t$, the $d$ values are constant on each cycle,
and the exceptional products hold as above.
Put $z=d,g=1$ on exceptional and selected $X$ orbits and $z=1,g=d^{-1}$
on selected $Y$ orbits, using $z=g=1$ elsewhere.
This satisfies (3) and all primitive products. In particular
the quotient is exactly the transpose presentation. The two
tests give the claimed equivalence since the first presentation
being trivial already forces $x=1$ in the full group.

## Arbitrary primitive choices on the four lists

Keep both exceptional choices. On **every** cycle $\gamma$ of
(1) specify a coprime integer pair $(u_\gamma,v_\gamma)$.
Write $D_{ri}$ for one letter at each position of each list
and $X_{\gamma,i}$ for the ordered product of $x$ along
$\gamma$ starting at $i$. The exact group now has relations
$$
 \begin{aligned}
 D_{r,P_r i}&=x_i^{-1}D_{ri}x_i,\qquad
                D_{0i}D_{1i}D_{2i}D_{3i}=1,\\
 D_{ri}^{u_\gamma}X_{\gamma,i}^{v_\gamma}&=1
                  &&(i\in\gamma\text{ in list }r).
 \end{aligned}                                                  \tag{7}
$$
In (7) use the **original** permutations from (1) as $P_r$.
The slope word is needed at just one start per cycle since
the other words are conjugate. The earlier choices correspond
to $(0,1)$ on selected cycles and $(1,0)$ on the others.

For a cycle of enlarged length $b$ and parameters $(u,v)$ take
$$
 \begin{array}{c|c}
       \text{lists }1,3\text{ on }X &(bv-u,bv+u)\\
       \text{lists }0,2\text{ on }Y &(-u-3bv,2bv).
 \end{array}
$$
All other nonexceptional orbits use the previous default slopes.
These pairs are primitive in the displayed stabilizer bases,
and their total cost including defaults and exceptions is
$O(m+\sum_\gamma(|u_\gamma|+b_\gamma |v_\gamma|))$.
Thus at linear total cost the same exponential-loss transfer
holds with a linear size bound, with the constant depending
on the cost bound.

In detail, (3), (5), (6) and the exceptional calculation are
unchanged. Set $D_{ri}=d_{B_i^r}$. Transport gives the first
equation of (7), including across the inserted site since
$x_*=1$. Write $C$ for the product of $h$ on this ordinary
return starting at $B_i^r$. Then $C=D_{ri}^{-b} X_{\gamma,i}$
by (5), and $C$ commutes with $D_{ri}$ by transport. The new
slopes impose $D_{ri}^{bv+u} C^v=1$ on either side, giving
exactly the second line of (7). The column product is unchanged.

For the inverse, insert $x_*=1$, $D_{3*}=D_{3j}$ and set
$t=D_{3*}$. Use $D_{0*}=D_{2*}=t^{-1}$ and $D_{1*}=t$.
Write $b_i^1=x_i U_i,\ b_i^2=x_i V_i$ with $U$ constant
on $W$ and $V$ constant on $W'$. The tree determines both from
$$
          V_*=1,\qquad U_i V_i^{-1}=x_i^{-1}D_{2i}x_i.
$$
Determine the other $b$ values by the column products as before.
Define $a_{p i}^1,a_{p i}^2,a_{p i}^3,a_{p i}^0$ by taking the
respective inverses of $b_i^3,b_i^0,b_i^1,b_i^2$ and multiplying
on the right by $x_i$. The two constancies now give (6) with
$\widetilde x=x$ and yield (5), using $h_{o_1}=1,h_{o_2}=t$.
The exceptional check is identical since $x_*=1$. On ordinary
lists 1 and 3 set $z=d,g=1$, and on 0 and 2 set $z=1,g=d^{-1}$.
The transport in (7) gives (3) by factoring each two-step move
using (5). These assignments are forced, proving the exact
presentation (7).

## Imposing both directions

For these coefficients the quotient imposing a basis of
**each** stabilizer lattice is exactly the complete positive
presentation. Indeed the default directions kill $z,g$, so
$h$ is constant on $c$ cycles. Write $H$ for its central
value. In particular $t=1$ and the two exceptional equations
force $x_*=H=1$. The remaining $h$ values are precisely the
$x_i$ on $B_i^r$. The full products on the ordinary $k,F$
cycles give all four lists, deleting $*$ from list 3.
Conversely each complete solution extends by the earlier formula
with $z=g=1$. On the unselected copies of ordinary layers the
extra returns introduce no further words. The $k$ transitions
on layers 0 and 2 both give $sp$ and the $F$ transitions on
layers 1 and 3 still give $sp,p$, respectively. This verifies
both directions on all the orbits.

Thus **if imposing both directions kills the group, there is
already one primitive direction on each orbit killing it, of
linear total length**. Take any spanning tree selection above.
This implication uses the special coefficients of this note.

## Reading and a check beyond singleton deletion

Mark the two copies, $o_1,o_2$, and the eight site roles by a
constant number of bits per name. The swap $\beta$ identifies
the copies. Read $c$ from $\alpha$, $a$ from $\mathcal A$,
and use their central orders starting after both marked sites to
recover the numerical labels. Then $k$ recovers $p$ and $e$
gives both prefixes. Supply the selection bits separately.
The [primitive transfer](primitive-choices-and-integral-elimination-in-the-positive-mother.md)
gives an exponential-loss reading at a cost of at most $36(2M)+4(4M)=88M$
tetrahedra, with $M=8m+10$.

For instance let $m=5$, $\pi=(0\,1\,3)(2\,4)$,
$R=(1\,3\,4)$ and $T=(1\,4)(2\,3)$. Select
$$
      (0\,4\,3),\ (1\,2)\ ;\quad (0\,2)\ ;\quad
                      (1\,4\,2)\ ;\quad (0\,1\,3)
$$
in list order. Neither presentation has a singleton, even
before dropping the unused cycles on the original side.
In the first, the middle two-letter words give $x_0=x_1=x_2^{-1}$.
The word $(1\,4\,2)$ kills $x_4$, and the remaining two
words then kill $x_0,x_3$. In the transpose, numbering rows
from one, the words in order are $135,245,234,15,14$.
The last two give $y_4=y_5=y_1^{-1}$ for the five transpose letters.
The first word kills letter 3. Then $234$ and $245$ kill
letters 2 and 4, hence all letters. The verifier also checks every
five-row selection in this example against the spanning tree test.

[Checks of the primitive choices, central calculation and both quotients](verify_four_positive_transpose.py)
