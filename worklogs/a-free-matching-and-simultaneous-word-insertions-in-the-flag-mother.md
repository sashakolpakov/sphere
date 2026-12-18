# A free matching and simultaneous word insertions in the flag mother

In the [Nielsen coordinates](a-single-permutation-and-a-nielsen-automorphism-in-the-flag-mother.md)
of $\Gamma=A_4*_{C_3}S_3$ we can put **every matching** into
the required cycle equality. The group left by the matching is
free on its pairs. We keep the entire matching while replacing
one redundant relation per generator by an arbitrary cyclic
word. The numerical test on all the new words together is just
a noncrossing matching on each of a list of explicit cycles.
The words can use the same old gap repeatedly.

This gives a lower-bound criterion on matchings. It also shows
exactly what is lost by a particular set of one-letter insertions.
They all kill the right free generators and each succeeds individually.
Together their chord diagram is precisely the original matching.

## Two rows for a matching

Take $2n$ names, a fixed full cycle $L$ on them, any fixed-point-free
involution $B$, and
$$
                      S=B L^{-1}.
$$
Use indices $x_i,y_i$ on the two rows $u,v$ of the Nielsen model.
There are $4n$ indices, and the cycles of $\rho$ are
$$
      (u_{x_{Si}},\ v_{x_{Bi}},\ v_{y_i},\ u_{y_{Si}}).
                                                               \tag{1}
$$
This is a particular imprimitive pattern of first returns.
The $u$ return $\tau$ exchanges $x_i,y_i$. The $v$ return
$\nu$ exchanges $x_{Bi},y_i$. In particular these are commuting
involutions on four-element joint orbits. The $x$ and $y$ types
are recognizable from the successors in (1). They give back
$B,S$, hence $L$, up to a common renaming. Connectivity follows
from transitivity of $L$.

Put $A(u_j)=v_j$, $A(v_j)=u_{\nu\tau j}$. In $A\rho^{-1}$
there are the transpositions $(u_{x_i},v_{y_i})$, the circuit
$u_{y_{Si}}\mapsto u_{y_{Bi}}$ and the circuit
$v_{x_{Bi}}\mapsto v_{x_{Si}}$. The last two are full since
$BS^{-1}$ and $SB$ are conjugate to $L$ and $L^{-1}$ respectively.
Thus $c(\rho)+c(A\rho^{-1})=4n+2$.

Write $z_i=v_{y_i}$. The equations $\rho(v_j)=v_j$ give
$$
                  v_{x_{Bi}}=z_i=u_{y_{Si}}.
$$
The remaining two equations per $i$, in the order $x_i,y_i$,
are
$$
            u_{x_i} z_{Bi}=u_{y_i},\qquad
            u_{y_i} z_i=u_{x_i}.                              \tag{2}
$$
In fact the right side of the first equation is initially a
$v$ letter, already identified with the stated $u$ letter.
Consequently $z_{Bi}=z_i^{-1}$ and every pair contributes
one independent generator.

Choose a transversal $I$ of the $B$ pairs. Delete just the second
equation in (2) for $i\in I$. The two equations at $Bi$ still give
$z_{Bi}=z_i^{-1}$, so the omitted equations all follow. The full
group thus remains $F_n$. Every old letter can be evaluated in it
by the displayed formulas.

## Moving to the positive commutator test

Use the [nine-site substitution](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md#every-flag-table-embeds-in-this-positive-problem-with-lengths-two-and-three)
on (1). For clarity the two permutations $t,v$ are given here.
Subscripts $j$ range over $x_i,y_i$, and $h$ over all $u_j,v_j$.
$$
\begin{array}{c|l}
t &(a_j\,b_j\,g_{u_j}),\quad(d_j\,g_{v_j}),\quad(X_h\,Z_h)\\
v &(b_j\,d_j\,X_{v_j}),\quad(a_j\,X_{u_j}),\quad(g_h\,Z_{\rho h}).
\end{array}
$$
The letter on a $v$ cycle is respectively $v_j,u_j,(\rho h)^{-1}$,
using the above evaluations in $F_n$. In particular
$u_{x_i}=z_{S^{-1}i}z_i$ and $u_{y_i}=z_{S^{-1}i}$.
The pair has $m=36n$ sites, $q=16n$ cycles per bank and
$c(K)=4n+2=m+2-2q$ for $K=t^{-1}vtv^{-1}$. These are just
cycle identities, valid before imposing triviality.

For each $i\in I$ insert a new private site $e_i$ immediately
after $a_{y_i}$ in $t$, fixing it under $v$. The new letter
used only there eliminates its row, precisely the desired deletion
in (2). Its value in $F_n$ is one by redundancy. Write $T,V$
for the resulting pair and $C=T^{-1}VTV^{-1}$.

In $K$ there is one cycle with successive blocks
$$
                  (a_{y_{Si}},d_{y_i},X_{u_{x_i}},g_{v_{x_i}})
                  \quad\text{in order }L.
$$
The $X_{u_{y_i}}$ lie on distinct other cycles. For instance,
starting there one visits $g_{v_{y_i}}$, then $g_{u_{y_{Si}}}$,
$g_{u_{x_{Si}}}$, $a_{x_{Bi}}$ before any further $a,b$ site.
These last marked $a$ sites are on distinct transposition circuits
of the nine-site first return. The private insertion at $i$ changes
$K$ to
$$
                 K(e_i,g_{v_{x_{Bi}}})(e_i,X_{u_{y_i}}),
$$
extending the old permutation by the identity. This follows by
substitution or the [single-gap formula](retaining-cyclic-conjugation-rows-while-anchoring-their-controls.md).
These changes have disjoint supports on the right, with each
joining a new cycle to the common cycle. Hence
$$
                              c(C)=4n+2-n.                       \tag{3}
$$

## Arbitrary words at the remaining gaps

The following calculation applies to any $T,V$. Choose $s$ new
sites, distributed in ordered lists at the gaps **after** old
sites $j$ of $V$. Give the new sites an arbitrary permutation
$\lambda$. Extend $T$ by $\lambda$ and insert the lists in $V$.
Each new site at gap $j$ carries the old letter at $j$. The
cycles of $\lambda$ read the extra positive words in these letters.

For each new site $h$ at gap $j$ mark two separate positions
$A_h,B_h$ on the cycles of $C$ as follows.

* Insert all $A_h$ for gap $j$ after $VT^{-1}j$, in list order.
* Insert all $B_h$ for gap $j$ after $Vj$, in reverse list order.
* At a common position put the $B$ list first.

Join $B_h$ to $A_{\lambda h}$ for every $h$. The new commutator
has at most $c(C)+s$ cycles, with equality **exactly** when each
join is within a cycle and the joins are noncrossing there.

To prove this, let $D$ be the product of cycles consisting of $j$
followed by its list. The extended permutations are $T\lambda,VD$,
with the old permutations extended trivially. Thus the new
commutator is
$$
             C \big(\lambda^{-1}VT^{-1}DTV^{-1}\lambda\big)
               \big(VD^{-1}V^{-1}\big).                          \tag{4}
$$
For a permutation description on separate copies of the new sites
let $D_A$ consist of each $VT^{-1}j$ followed by its $A$ list,
and $D_B$ of each $Vj$ followed by its $B$ list in **forward**
order. The expanded permutation is $CD_A D_B^{-1}$. Multiply
on the right by the transpositions of the joins.
Remove all $B$ sites by first return, retaining $A_{\lambda h}$
as site $h$. Indeed starting at $A_{\lambda h}$ the join takes
one to $B_h$, so one takes the $D_B^{-1}$ step at $B_h$. From
an old site one also takes the $D_B^{-1}$ step. If its result
is a $B_k$ site, the next join brings one to $A_{\lambda k}$
before taking the $D_A$ step. Otherwise one takes $D_A$ at the
old result. Finally one applies $C$. This is (4), and no cycle
is lost because a $B$ site always steps to a retained site.
The maximal increase by $s$ in the cycle count means that
every transposition splits a cycle. This is precisely the stated
noncrossing condition.

## Exact criterion and price

For the cut matching choose $\lambda$ with $n$ cycles. The final
numbers of sites and cycles in each bank are $36n+n+s$ and
$16n+n$. By (3) the required commutator count is exactly
$c(C)+s$. Thus the two tests are

1. the noncrossing test above, and
2. the $n$ words of $\lambda$, read in $F_n$, normally generate it.

These conditions are sufficient and necessary for this completed
pair to pass the positive commutator criterion. Connectivity
persists as every added site is joined to old ones. They produce
an unmarked sphere with $30(37n+s)$ tetrahedra.

Choose one completion per qualifying numerical matching $B$, with
$s\le s_n$. From the sphere there are at most 48 positive pair
readings up to simultaneous renaming. Colour the sites as original,
private or inserted. Taking first returns on the original sites
recovers $t,v$, hence (1) by the nine-site inverse. The full order
$L$ then leaves at most $2n$ numerical readings. Consequently the
number $M_n$ of qualifying matchings satisfies
$$
     M_n\le 96n\,3^{37n+s_n}\sum_{s=0}^{s_n} S_{30(37n+s)}.
$$
In particular $\log M_n/(n+s_n)$ unbounded suffices for the
superexponential bound.

For the shortest direct attempt take one new singleton after each
$b_{y_i}$, $i\in I$. The words are $z_i$, so the group test
always succeeds. Its two positions are after $d_{y_i}$ and $e_i$.
In the common cycle after the private insertions, $e_i$ immediately
follows $g_{v_{x_{Bi}}}$. Hence on erasing irrelevant positions the
chords give exactly the pairs $i,Bi$ in order $L$, irrespective of
the choice of transversal. In particular exactly $\mathrm{Cat}_n$
numerical matchings pass this choice. The general criterion allows
arbitrary words and repeated visits in both rotations.

[Permutation and free-group checks](verify_matching_word_insertions.py)
