# Unique continuation on reachable lists in the mother

Take the mother $F(t,p,q)$ with returns $t,p,q,pt,qt,qp^{-1}$.
Use rightmost-first permutation products and read letters in traversal
order. Fix a transitive pair $a,b$ on $n$ names, with
$$
       h=b a^{-1},\qquad c(a)+c(b)+c(h)=n+2,\qquad r=c(h)-1 .
$$
Here $c$ counts cycles. Call such a pair connected plane. Vary $U$
subject to $(aU,bU)$ also being connected plane. Write $W(P;v)=1$
for product one on each forward $P$ cycle, with letter $v_i$ at $i$.

There is one variable $s$ per $h$ cycle, based at $s_0=1$. Thus
$s_{hi}=s_i$. Count $U$ if the following implication holds over
every group.
$$
              W(U;s_{ai}s_i^{-1})=1
                        \quad\Longrightarrow\quad s=1.            \tag{1}
$$
Equivalently the words normally generate the free group of rank $r$.
Let $b_n$ be the maximum count over the fixed pairs. Then
$$
               b_n\le48 n S_{2n},\qquad
               S_N\le C^N \max_{1\le n\le12N} b_n .               \tag{2}
$$

Each choice in (1) gives an equal-defect jump on $n+r$ names with
a common starting state and common initial step. **Uniqueness on just
the reachable lists** is equivalent to (1). One can concatenate the
resulting excursions in any order. Requiring uniqueness everywhere
would give the [exponential count](unique-continuation-for-equal-defect-jumps-in-the-mother.md).
The difference between the two tests can already be arbitrarily large
in a fixed action, as measured by the number of extensions of one list
over finite groups.

## The point stabilizer

Send $(t,p,q)$ to $(U,a,b)$. The four matchings from the first
shore to the second are $1,U^{-1},a,b$. The six alternating returns
give the six words above after identifying the identity matching.
Use [based arrow labels](dual-equations-for-the-commuting-registers.md#based-arrow-labels)
in any group to compute homomorphisms from the point stabilizer modulo
the normal closure of its first returns.

Normalize the $1,a,b$ arrows to units. This is possible and unique
after basing by [plane integration](double-cosets-along-permutation-paths-in-the-mother.md#the-group-and-the-action)
for $a,b$. Put $y_i$ on the reversed $U^{-1}$ matching out of
second-shore name $i$. Following that arrow and coming back along
one of the three normalized matchings gives exactly
$$
               W(U;y)=W(aU;y)=W(bU;y)=1.                          \tag{3}
$$
For any connected plane pair $d,e=hd$, the two state equations
$W(d;y)=W(e;y)=1$ are equivalent to
$$
        y_i=s_i^{-1}s_{di},\qquad s_{hi}=s_i,\qquad s_0=1.         \tag{4}
$$
Indeed the mixed equation for the two identical lists is automatic.
The common potential from plane integration satisfies $s_{di}=s_{ei}$,
and is unique by transitivity after basing. The converse telescopes.
Applying (4) to $d=aU$, rotate each word on a $U$ cycle to pair
$s_{aUi}$ with $s_{Ui}^{-1}$. This gives (1) with the order as stated.
One can test triviality in the presented group itself.

By the [six-return count](a-single-walk-group-in-the-three-layer-action.md#the-mother-and-the-three-blocks)
each unmarked output loses at most 48 action classes. Fixing $a,b$
leaves at most $n$ renamings, since their centralizer acts freely.
This proves the first inequality in (2).

In the other direction use the [positive dipole bound](../positive-dipole-descendants.md).
It suffices up to an exponential factor to count reduced four-matching
tables on $2n$ sites with $n\le12N$. Every three matchings are
connected there, since an omitted matching joining two components
would give a proper one-edge dipole. Every triple satisfies the plane
equality by the three-colour return test. Normalize the first matching
to one and call the others $U^{-1},a,b$. In particular both pairs
required above are connected plane. Up to simultaneous naming there
are at most exponentially many choices of $a,b$. Indeed in the incidence
graph of their cycles take rotations $a,b^{-1}$. Record a rooted plane
spanning tree with vertex classes and the counts of unused ends in its
corners, then a noncrossing matching of those ends in contour order.
These data have $O(n)$ bits by the plane equality. For each fixed
representative (3) now applies. Summing over $n$ proves (2).

## One common initial step and one common final step

Use the [path mother](double-cosets-along-permutation-paths-in-the-mother.md).
Choose a spanning tree of the bipartite incidence graph of $a,b$.
Let $J$ be the $r$ names outside the tree. On the $h$ cycles the
edges $i\longleftrightarrow ai$ for $i\in J$ form a tree. Indeed
all $n$ such edges connect by transitivity. For any nontrivial cut
of the $h$ cycles, its crossing edges have even degrees at the $a$
and $b$ vertices, since $ai,bi$ have the same $h$ cycle. A nonempty
even subgraph cannot be contained in the original spanning tree.
This proves connectivity using just $J$, hence the assertion.

Add one name $z_i$ for $i\in J$, extending every old permutation by
fixed points. Set
$$
  P=\prod_{i\in J}(i\,z_i),\quad A=aP,\quad D=Pb,\quad
  H=DA^{-1}=P h(aPa^{-1}).
$$
The right factor inserts $z_i$ after $ai$ in $h$ and the left factor
joins the components of $z_i$ and $i$ along the tree just proved.
Thus $H$ is full. Relabel once along $H$ independently of $U$.
Let
$$
     L=A a^{-1},\qquad B=AU,\qquad R=AP=a
$$
and use the path $L,A,B,A,R$. Write $m=n+r$ and
$2g(X)=m+1-c(X)-c(HX)$. The cycle counts are
$$
\begin{array}{c|cccc}
 X&L&A&B&R\\\hline
 c(X)&n&c(a)&c(aU)&c(a)+r\\
 c(HX)&r+1&c(b)&c(bU)&c(b)+r .
\end{array}
$$
In fact $HL=Ph$ and $HR=PbP$. At $A,B$ all cycles hit old names,
and deleting the new names from the cycles gives exactly the two old
pairs. Thus the defects are $0,r,r,0$ in the four columns.

The list at $L$ is unit. The mixed equation into $A$ uses
$A^{-1}L=a^{-1}$, so it forces exactly $x_z=1$ on the added names
besides the state conditions. Indeed its remaining products are
inverses of the $a$ words. By (4) the reachable lists are
$$
                 x_i=s_i^{-1}s_{ai}\quad(i\text{ old}).
$$
At the right end, $R^{-1}A=P$ and the list at $R$ is unit.
Together with $x_z=1$ this forces the list at $A$ to be unit on
all old names outside $J$. The remaining edges form a tree on the
$h$ cycles, forcing $s=1$.

## The exact transition

Throughout the middle jumps the new names are fixed by the relative
permutations and retain unit labels. Every possible list at $B$ is
therefore of the form $y_i=t_i^{-1}t_{aUi}$ on old names with
$t$ based and constant on the $h$ cycles. Put $v_i=t_i s_i^{-1}$.
The mixed words for $A\to B$ are
$$
        W(U^{-1};y_i^{-1}x_i)=1
              \quad\Longleftrightarrow\quad
        W(U;v_{ai}v_i^{-1})=1.                                   \tag{5}
$$
To see this, invert the first words. In forward order each factor is
$s_{ai}^{-1}v_i^{-1} t_{aUi}$. Adjacent terms give
$t_{aUi}s_{aUi}^{-1}=v_{aUi}$, proving the formula.

In particular the fibre over **every** reachable input is parametrized
by exactly the solutions of (1) before the implication, by $t_i=v_i s_i$.
The identity choice always works. When (1) holds, $s$ passes through
unchanged and is recovered on the return, since reversing a jump
inverts its mixed words. When (1) fails, take $s=1$, any nonunit
solution $v$ and the reverse jump with the same lists. This gives a
nonunit solution of the entire path including both ends.

More generally a succession of connected plane pairs with this fixed
$h$, moving by right multiplication on old names only, admits independent
choices of $v$ at every step by (5) when the initial list is fixed
and the last list is free. In particular a later step of this same
kind can never eliminate an earlier ambiguity merely by lack of a
continuation.

## A jump with unbounded multiplicity away from the reachable lists

Use the [six-name example](proper-normally-generating-folds-and-the-small-barbell.md)
$$
     a=(0\,1\,2)(3\,4\,5),\quad b=(0\,1)(2\,3)(4\,5),\quad
     U=(0\,3)(1\,5)(2\,4).
$$
Here $h=(0\,3\,4\,2)(1)(5)$. The based variables are $s_1,s_5$.
The words on $(0\,3)$ and $(2\,4)$ in (1) are $s_1$ and $s_5$.
The second pair is connected plane with cycles
$(0\,4)(1\,3)(2\,5)$ and $(0\,2\,5)(1\,4\,3)$. Take $J=\{1,5\}$
and add $6,7$ in that order. Thus
$$
\begin{aligned}
 A&=(0\ 1\ 6\ 2)(3\ 4\ 5\ 7),&
 HA&=(0\ 6\ 1)(2\ 3)(4\ 7\ 5),\\
 B&=(0\ 4)(1\ 7\ 3)(2\ 5\ 6),&
 HB&=(0\ 2\ 7\ 5)(1\ 4\ 3\ 6).
\end{aligned}
$$
On reachable lists the move is
$$
           (u,u^{-1},1,1,w,w^{-1},1,1)
               \mapsto(1,u^{-1},w,u,1,w^{-1},1,1).
$$

For any group element $f$ take the admissible input
$$
                  x=(1,f^{-1},1,1,1,f^{-1},f,f).
$$
Its outputs are exactly
$$
       y=(d,d f^{-1},d,d^{-1},d^{-1},d^{-1} f^{-1},f,f),
                  \qquad f d f^{-1}=d^2.
$$
Indeed set $d=y_0$. The fixed names give $y_6=y_7=f$.
The $B$ word on $(0,4)$ gives $y_4=d^{-1}$. The mixed pairs
$(0,3)$ and $(2,4)$ force $y_3=d^{-1}$ and $y_2=d$.
The other two $B$ words determine $y_1,y_5$. The remaining mixed
word is $f d^{-1} f^{-1} f d f^{-1}=1$. The $HB$ words are
$d^2 f d^{-1}f^{-1}$ and $d f^{-1} d^{-2} f$, equivalent to the
same condition.

In the symmetric group on $\mathbb Z/m\mathbb Z$ for odd $m\ge3$,
let $f$ act by doubling. Each of the $m$ translations $d$ gives
an output. This happens with the same eight-name jump for every $m$.

[Checks of the cycle counts, group equations and examples](verify_reachable_lists.py)
