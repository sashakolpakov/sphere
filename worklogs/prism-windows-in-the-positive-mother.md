# Prism windows in the positive mother

Here is a family specified by an even length $b\ge4$ and a
transitive list $\sigma_0,\ldots,\sigma_{b-1}$ of permutations on
$h$ names. Use rightmost-first composition. Write $c$ for cycle
count, $o$ for joint orbit count and set
$$
 \lambda_0=1,\qquad\lambda_{i+1}=\lambda_i\sigma_i,\qquad
 \phi=\lambda_b,\qquad o_i=o(\sigma_i,\sigma_{i+1}).
$$
Extend $\sigma$ periodically, so $\lambda_{i+b}=\phi\lambda_i$.
The local condition is
$$
 c(\sigma_i)+c(\sigma_{i+1})+c(\sigma_i\sigma_{i+1})=h+2o_i.       \tag{1}
$$

## A group with two sets of words

At level $i$ use a vertex $H_i(j)$ for each joint orbit of
$\sigma_i,\sigma_{i+1}$, indexed by any member $j$.
Use a label $D_{i,j}$ per $\sigma_i$ cycle on the edge
$H_{i-1}(j)\to H_i(j)$. Use indices modulo $b$ for these data.
This graph is connected since one can traverse all levels at a
fixed name and change names within the indicated orbits.
Impose the following two lists of equations.

1. For each name $j$, impose
   $\prod_{i=0}^{b-1}D_{i,j}=1$.
2. For each cycle of $\phi^{-1}$, impose
   $$
       \prod_{k\ \text{in that order}}
         \left(\prod_{i=0}^{b-1}D_{i,\lambda_i^{-1}k}\right)=1.     \tag{2}
   $$

Read products from left to right with increasing $i$. Both lists
are closed walks since between levels $i$ and $i+1$ the second
list changes its current name $j$ to $\sigma_i^{-1}j$. Require
that every solution in any group have the form
$$
          D_{i,j}=g_{H_{i-1}(j)}^{-1}g_{H_i(j)}.                 \tag{3}
$$
Equivalently the presentation with the edges of any spanning
tree set to one is trivial. Indeed a vertex change of coordinates
$D_{uv}\mapsto f_u^{-1}D_{uv}f_v$ preserves closed words equal
to one and can set the tree edges to one.

A necessary rank inequality is
$$
           \sum_i(c(\sigma_i)-o_i)\le h+c(\phi)-2.                 \tag{4}
$$
Over the rationals the two lists have equal sums of rows.
Consequently at most $h+c(\phi)-1$ independent equations act on
$\sum_i c(\sigma_i)$ variables. The space in (3) has dimension
$\sum_i o_i-1$, proving (4).

For each list passing (1) and (3) we obtain a passing pair for
the [positive free mother](free-mother-actions-with-one-list-of-positive-returns.md)
on
$$
                  n=9bh+h+c(\phi)+\sum_i o_i-1\le11bh             \tag{5}
$$
sites. For fixed $b,h$ and $n$, the number of lists up to
simultaneous conjugacy is at most $C^{bh}\,576 S_{24n}$, for an
absolute $C$. In particular superexponential growth per $bh$
in these lists would suffice, even allowing $b$ to vary.

## Positive words and rotations

Use letters $a_{i,j}, b_{t,j}, c_{i,k}$ with rows
$$
             a_{i,j}\ b_{i+s,j}\ c_{i,\lambda_{i+s} j}=1
            \qquad(s=0,1,2).                                   \tag{6}
$$
Take $0\le i<b$ and all $j$. The $a,b$ letters are periodic in
their level and $c_{i+b,k}=c_{i,\phi^{-1}k}$. This makes (6)
periodic too. Each letter occurs once per $s$. At an $a,c$ of
level $i$ or a $b$ of level $i$, rotate the slots by
$s\mapsto s+(-1)^i\bmod 3$. This is independent of the chosen lift
of the level.

Let $U$ be the slot rotation, $V$ the forward row rotation. Draw the
incidence graph of the cycles of $U$ and $W=V^{-1}UV$ with edge for
each occurrence. In letter terminology each turn $xy$ gives an edge
from the source copy of $x$ to the target copy of $y$. The rotations
are the prescribed order at a source and its inverse at a target of
the same letter. Thus faces are counted by $c(U^{-1}W)$. We give
the components and check Euler equality separately on each.

* Turns $ab$ give a component $X_j$ for each name. On the $a$ and
  $b$ levels the edges run $i\to i+s$. This is a prism with two
  cycles using the slots $0,2$, distinguished by level parity,
  and the edges in slot $1$ running between them. With the given
  rotations the squares are
  $a_i,b_{i+1},a_{i+1},b_{i+2}$, one for each $i$. Indeed the
  slot increments at these four turns are $-, -,+,+$ in the
  displayed order, agreeing with the rotations or their simultaneous
  reversals. The remaining two face walks use slots $0,2$.
  There are $2b$ vertices, $3b$ edges and $b+2$ faces.
* Turns $bc$ give a component $Y_{[k]}$ per $\phi$ cycle. On the
  lifted strip relabel $b_{t,j}$ by $k=\lambda_t j$, so that each
  edge joins $c_{i,k}$ and $b_{i+s,j}$ at the same $k$. A period
  in the levels identifies $k$ with $\phi^{-1}k$ one period back.
  Thus a cycle of length $l$ gives the same prism on $bl$ levels,
  with all rotations reversed.
* Turns $ca$ give the components $H_i(j)$. Identify the $c$ names
  at level $i$ by $c_{i,\lambda_i j}\leftrightarrow j$.
  From the $a$ bank to the $c$ bank the three matchings are
  $1,\sigma_i,\sigma_i\sigma_{i+1}$. Their consecutive differences
  give the three cycle counts in (1), since the two banks have
  opposite rotations in the slots. With $2h$ vertices and $3h$
  edges, (1) is exactly Euler equality summed over these components.
  Each component satisfies the Euler inequality, hence equality
  holds individually.

## Eliminating the rows

On the graph of components a letter $\ell$ has endpoints the
components $T(\ell),S(\ell)$ of its target and source copies.
A solution given by vertex labels has
$\ell=g_{T(\ell)}^{-1}g_{S(\ell)}$, so all rows telescope.
In (6) the three letters have respective endpoint pairs
$$
 (H_i(j),X_j),\quad (X_j,Y_{[\lambda_{i+s}j]}),\quad
 (Y_{[\lambda_{i+s}j]},H_i(j)).
$$
For the third pair use $\lambda_i^{-1}\lambda_{i+s}j$ in the
same joint orbit as $j$. This component graph is connected.
In particular the $a$ edges alone connect the $H$ and $X$
vertices by transitivity, and the $b$ edges attach all $Y$.

Set
$$
 \begin{aligned}
 D_{i,j}&=c_{i-1,\lambda_i j}^{-1}c_{i,\lambda_i j},\\
 E_{i,j}&=b_{i,j}c_{i,\lambda_i j}=a_{i,j}^{-1}.
 \end{aligned}
$$
The rows with $s=1$ are equivalent to
$E_{i+1,j}=E_{i,j}D_{i+1,j}$. Given these, the rows with $s=2$
say precisely that $D_{i+1,j}=D_{i+1,\sigma_{i+1}j}$. Indeed
substituting the $s=1$ row at level $i+1$ gives
$$
 b_{i+2,j}c_{i,\lambda_{i+2}j}
    =E_{i+1,j}D_{i+1,\sigma_{i+1}j}^{-1}.
$$
Closure of the $E$ recurrence gives the first list of words.
Closure of
$c_{i,k}=c_{i-1,k}D_{i,\lambda_i^{-1}k}$ gives the second list,
using $c_{b-1,k}=c_{-1,\phi^{-1}k}$. Conversely these closures
suffice to construct a solution from any such $D$, by choosing
one starting value of $E$ for each $j$ and of $c$ along each
$\phi$ cycle, then reading off $a,b$.

For vertex-label solutions $D$ has form (3). Conversely if (3)
holds, $E_{i,j}g_{H_i(j)}^{-1}$ is independent of $i$ by the
recurrence, defining $g_{X_j}^{-1}$. Likewise
$c_{i,k}g_{H_i(\lambda_i^{-1}k)}^{-1}$ defines $g_{Y_{[k]}}^{-1}$,
since $H_{i-1}(\lambda_i^{-1}k)=H_{i-1}(\lambda_{i-1}^{-1}k)$.
Then $a,b,c$ are exactly the corresponding vertex-label solution.
Thus (3) characterizes the required group property of the rows.

## Joining the components and recovering the list

Choose a spanning tree of the component graph. For each tree
letter $\ell$ append the singleton row $\ell=1$, inserting its
occurrence anywhere in the rotation of that letter. Each insertion
adds a bridge between distinct incidence components, preserving
Euler equality. There are $h+c(\phi)+\sum_i o_i-1$ insertions.
When (3) holds all vertex labels must now agree, so the positive
presentation is trivial. This gives the connected Euler equality
and the group test in the free mother on the size (5).

Finally the singletons are visible as the fixed sites of $V$.
Delete them from $V$ and from the $U$ cycles. Colour the remaining
occurrences by their letter type and slot $s$ using a fixed
alphabet. In each $X_j$ mark the level-zero $a$ vertex, at a cost
of at most $b^h$ possibilities. Slots zero and one on this prism
propagate the level numbering in order, and the prisms themselves
are the names up to a simultaneous permutation. To read $\sigma_i j$
take the $c$ letter in the slot-one row of $a_{i,j}$, then read
the name on the $a$ of its slot-zero row. This is $\lambda_i^{-1}
\lambda_{i+1}j$ as required. Total decoration cost is at most
$C^{bh}$ even for variable $b$. Applying the free mother bound gives
the claim.
