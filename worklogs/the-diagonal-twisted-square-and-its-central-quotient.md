# The diagonal twisted square and its central quotient

In the [twisted square with several coefficient orbits](counting-cubic-extensions-with-several-coefficient-orbits.md)
take the two coefficients equal. Thus $K,Z$ act transitively together
on $n$ names and
$$
                              K^2=ZKZ.                           \tag{1}
$$
The coefficient components are the $Z$-cycles. Take one arrow $i$
from the component of $i$ to that of $Ki$, impose
$x_i x_{Ki}=x_{Zi}$, and pin any spanning tree on the components.
This is the pinned group of (1). Function products act rightmost
first and paths are read in traversal order.

**Theorem.** Up to simultaneous conjugation, at most
$\exp(O(\sqrt n))$ such pairs have zero integral abelianization of
the pinned group. This applies in particular to trivial pinned
groups. No restriction on the cycle type of $Z$ is needed. The
[earlier full-cycle count](branched-lifts-of-the-four-proper-johansson-sphere-bases.md#counting-the-trefoil-sector)
uses the same central element in the trefoil group.

Put
$$
                 T=ZK,\qquad \mu=T^2=K^3 .
$$
The permutation $\mu$ commutes with both generators. Its cycles
have a common length $h$ by transitivity. Denote their number by
$d=n/h$ and the induced permutations on them by $t,k,z$. Thus
$t^2=k^3=1$ and $z=tk^{-1}$. Let $r,s$ be the numbers of fixed
points of $t,k$ respectively. For each cycle $D$ of $z$, the return
$Z^{|D|}$ on a fibre over $D$ is a translation by a power of $\mu$.
Write $e_D$ for the order of that translation. We prove the necessary
conditions
$$
       c(t)+c(k)+c(z)=d+2,\qquad
                   d\,2^r 3^s\prod_D e_D=6h .                   \tag{2}
$$
In particular $d^2\le6n$.

## Schreier arrows and a projected abelian test

Use the $T,K$ arrows on all $n$ sites, filling the equal paths
$T^2=K^3$ at every site. Also fill every first return of the path
$K^{-1}$ followed by $T$, which acts as $Z$. This presents the
pinned group after contracting a spanning tree. Indeed introduce
a $Z$ arrow as this path at each site, then read a $T$ arrow as
a $K$ arrow followed by a $Z$ arrow. The first returns allow all
$Z$ arrows to be made trivial by tree contractions within their
cycles. The path relation becomes $x_i x_{Ti}=x_i x_{Ki}x_{K^2i}$.
Cancel the first factor and reindex by $Ki$ to obtain exactly (1)'s
arrow relations.

Pick origins so the $\mu$-cycles have coordinates $(i,u)$ with
$u\in\mathbb Z/h$ and $\mu$ adds one. Choose integer representatives
$a_i,b_i$ of the shifts in
$$
                 K(i,u)=(ki,u+a_i),\qquad T(i,u)=(ti,u+b_i).
$$
For a $t$-cycle $D$ put $m_D=2/|D|$ and
$A_D=(1-m_D\sum_{i\in D} b_i)/h$. For a $k$-cycle put
$m_D=3/|D|$ and $A_D=(1-m_D\sum_{i\in D} a_i)/h$. The quantities
$A_D$ are integral by the central relation. For a $z$-cycle put
$$
                   u_D=\sum_{i\in D}(b_{k^{-1}i}-a_{k^{-1}i}).
$$
Thus $e_D u_D/h$ is an integer.

Consider the following abelian presentation on the $d$ projected
sites. Take one letter $y_i$ for each $t$ arrow and $x_i'$ for each
$k$ arrow, setting the letters of a spanning tree to zero. Add a
single letter $c$ and impose
$$
 \begin{array}{ll}
  m_D\sum_{i\in D} y_i=A_D c & (D\text{ of }t),\\
  m_D\sum_{i\in D} x_i'=A_D c & (D\text{ of }k),\\
  e_D\sum_{i\in D}(y_{k^{-1}i}-x'_{k^{-1}i})
                       =-(e_D u_D/h)c & (D\text{ of }z).
 \end{array}                                                     \tag{3}
$$

If the pinned group has zero abelianization, this projected
presentation must be trivial. To see it, use the presented letters
themselves as labels in the abelian group of (3). Lift $x_i'$ to
the $K$ arrow out of $(i,u)$ with label
$$
            x_i'+\frac{u+a_i-[u+a_i]_h}{h}\,c
$$
where $u$ and the bracketed residue use representatives
$0,\ldots,h-1$. Lift $y_i$ in the same way with $b_i$. Along
either of the paths $T^2,K^3$ the label is
$(u+1-[u+1]_h)c/h$ by (3). A $Z$ return projects to $e_D$ turns
of the $z$-cycle $D$, and the total carry in its label is
$(e_D u_D/h)c$. Hence this label vanishes by the last row of (3).
These calculations use integer carry coefficients throughout.

Every closed path must now have label zero. In particular $h$
successive central steps have label $c$, so $c=0$. The labels
are differences of vertex potentials constant on $\mu$-cycles,
since each central step now has label zero. These potentials
descend to the $d$ sites, and the projected tree arrows already
have zero labels. Thus all the projected letters vanish.

## The determinant

There are $d+2$ generators in (3). The number of rows is
$c(t)+c(k)+c(z)\le d+2$ by the cycle inequality for the transitive
pair $t,k$. Triviality requires equality and determinant of absolute
value one.

Over the rationals divide the $t$ rows by $-m_D$, the $k$ rows by
$m_D$, and the $z$ rows by $e_D$, writing each equation with all
terms on the left. Every column except the central one is now an
incidence column with a single $+1$ and a single $-1$. These
$d+1$ columns must have full rank, so their graph on the $d+2$
rows is a tree. Deleting one row from this incidence matrix leaves
determinant $\pm1$ by leaf elimination. Summing the rows into
that one row gives a single central entry
$$
 \begin{aligned}
 \sum_{D\text{ of }t}\frac{A_D}{m_D}
  -\sum_{D\text{ of }k}\frac{A_D}{m_D}
  +\sum_{D\text{ of }z}\frac{u_D}{h}
   &=\frac{d/2-\sum b_i-d/3+\sum a_i+\sum(b_i-a_i)}{h}\\
   &=\frac{d}{6h}.
 \end{aligned}
$$
Restoring the row multipliers gives the second equality of (2).

## Counting shifts

There are at most $\exp(O(d))$ simultaneous classes of the projected
pair, by the first equality in (2). For example use the bipartite
rotation with cycles of $t,k^{-1}$ and one edge per projected site.
A rooted plane spanning tree, positions of the other edge ends in
its contour order and a noncrossing pairing of those ends suffice.

For fixed $t,k$ the residues $u_D\bmod h$ determine the shifts up
to choice of fibre origins. Indeed the sums on each $t$- and
$k$-cycle are determined modulo $h$ by $m_D\sum b_i=1$ or
$m_D\sum a_i=1$, respectively. Each multiplier must be a unit
modulo $h$ for a lift to exist. Subtract two sets of shifts with
the same cycle sums and normalize their difference to zero along
the chosen spanning tree by changing the origins. The remaining
differences satisfy the incidence equations above modulo $h$,
with row multipliers removed. Leaf elimination makes them zero.
Here the incidence tree is the one obtained for a passing lift,
and depends only on the projected pair and spanning tree.

By (2) at most $\log_2(6h/d)$ residues $u_D$ are nonzero modulo
$h$. Each can be specified by one of at most $d$ cycles and one
of $h$ values. This gives $\exp(O(\log^2(2n)))$ possibilities,
including the choice of $h$ dividing $n$. With $d\le\sqrt{6n}$
this proves the theorem.

## The minus sign on a partial Latin system

Take a set of ordered pairs $\Omega$. Assume the graph on the
symbols given by these pairs is connected, with every symbol used.
For each pair $(i,j)$ write $t=L(i,j)$ with $(i,t),(t,j)\in\Omega$.
Suppose the maps
$$
             U(i,j)=(i,t),\qquad V(i,j)=(t,j)
$$
are permutations, each row one cycle of $U$, each column one
cycle of $V$. Then $U,V$ act transitively together. Indeed
$K=VU^{-1}$ sends $(i,t)$ to $(t,j)$, and hence joins each row
to every row named by one of its entries.

For each symbol $i$, let $R_i,C_i$ be the rotations on its row
and column, respectively. The map $P_i$ from column to row indices
is given by $P_i(j)=l$ when $L(j,l)=i$. It is the restriction of
$K$ from the column to the row. Suppose
$$
                   P_i C_i P_i^{-1}=R_i^{-1}
                   \quad\text{for every }i .
$$
Then $K V K^{-1}=U^{-1}$, whence $K^2=U^{-1} K U^{-1}$.
With $Z=U^{-1}$ the arrow at $(i,t)$ goes from $i$ to $t$ and
the group relations become
$$
                         w_{it}w_{tj}=w_{ij}.
$$
Thus even requiring just zero abelianization after pinning a
spanning tree gives at most $\exp(O(\sqrt{|\Omega|}))$ systems
up to renaming. In fact the action recovers all rows and columns.
The first index of a site is its $Z$-cycle, the second is the
$Z$-cycle of its $K$-image, and $U$ gives the entry.

For comparison the uniform plus sign gives $K^2=U K U^{-1}$
and a polynomial inventory before the group test. All cycles of
$K$ have odd length since squaring preserves cycle count. The
permutation $U$ therefore permutes the cycles of $K$, in one
orbit by transitivity. All have a common length $a$. Number
them in that order and choose an origin in each by propagation
under $U^{-1}$ until the last step. The map under $U^{-1}$ between
cyclic coordinates is doubling, with just one additive shift on the last step.
The length and that shift suffice.

[Checks of the central action, shifts and determinants](verify_diagonal_twisted_square.py)
