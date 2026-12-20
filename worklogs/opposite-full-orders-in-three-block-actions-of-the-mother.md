# Opposite full orders in three-block actions of the mother

Use the [three-block action](character-defects-in-three-block-actions-of-the-commuting-mother.md)
on three copies of $d$ names. Products act rightmost first. Recall
$$
 H=pF,\quad [p^2,E]=[H,R]=1,\quad q=Jp^{-1},\quad X=qH .
$$
In $\langle a,A,b,B\mid [a,A]=[b,B]=1\rangle$, the permutations
$a,A$ swap blocks 0 and 1 by $1,p$ respectively, using the same
transport both ways, and act by $H,R$ respectively on block 2.
The permutations $b,B$ swap blocks 1 and 2 by $1,q$ respectively
and act by $p^{-2},pE$ respectively on block 0.

Assume a transitive action. Let $b_1$ be the rational character
dimension of the stabilizer quotient with all mixed returns
$Ba,bA,bBaA$ and one lattice word per commuting-pair orbit.
We count actions up to simultaneous renaming, allowing arbitrary
choices of the lattice words. Write $c$ for cycle count, $o$ for
joint orbit count and $|D|=d-c(D)$ on $d$ names. Put
$$
 r=o(b(Ba)b^{-1},bA),\qquad l=o(J,X).
$$
The count with
$$
 m\ \ge\ b_1+r-1+|E|+|R|+|JX|+2(l-1)
$$
is at most $C^d d^{O(m)}$. In particular if $E=R=1$ and $J,X$
act transitively together then $r=l=1$ and the bound is
exponential for $b_1+|JX|=O(d/\log(2d))$. To see $r=1$ here,
$bA$ takes every orbit through all three blocks, carrying names
unchanged from 2 to 1. The product $bBaA$ acts by $J,X$ on
blocks 1 and 2.

## A cycle incidence test

Let $N(q,p,H)$ have one column per name and one characteristic
row for each cycle of each of the three permutations. Then
$$
 \dim\ker N(q,p,H)\le b_1+r-1+|E|+|R|.                         \tag{1}
$$
Indeed take $u$ in this kernel and choose potentials $f,w,z$
linearly by
$$
 u_i=f_i-f_{p^{-1}i}=w_{qi}-w_i=z_i-z_{H^{-1}i}.
$$
Impose $f_{Ei}=f_i$ and $z_{Ri}=z_i$, at cost at most $|E|+|R|$.
Take $g=(u,-u,-u)$ and $h=(y,0,0)$ where $y_i=u_i+u_{pi}$.
For the [arrow labels](signed-permutations-of-three-consecutive-letters-in-the-mother.md#the-change-of-presentation-on-arbitrary-sites)
$$
 \ell_i(a)=-g_{aAi},\quad \ell_i(A)=h_{Ai},\quad
 \ell_i(b)=-h_i,\quad \ell_i(B)=g_{b^{-1}i},
$$
both commuting pairs have potentials, with values by block
$$
 (f_{pi},f_i,z_i)\quad\text{and}\quad(f_{pi},-w_i,-w_i)
$$
respectively. For example $f_{p^2Ei}=f_{p^2i}$ by commutation,
and $z_{HRi}-z_{Ri}=z_{Hi}-z_i$. Thus both commutations hold
and every closed path on either pair has sum zero. The arrows of
$b(Ba)b^{-1}, bA$ have zero labels by substitution. The $B$
labels recover $u$. Site changes preserving these zero labels
are constant on each of the $r$ orbits and contribute at most
$r-1$ dimensions. This proves (1).

## Exact defects for two opposite orders

Fix a full cycle $s$. First take $J=s$, $X=s^{-1}$. Define
$$
 U=p^{-1}=s^{-1}q,\quad V=s^{-1}Hs=s^{-1}q^{-1},
 \qquad U^{-1}V=q^{-2}.
$$
Set $t=o(U,V)$ and
$$
 2g=d+2t-c(U)-c(V)-c(q^{-2}).
$$
Use the $t$ orbits as vertices of a graph. Each even cycle of
$q$ pairs two cycles of $q^{-2}$, giving one edge between their
vertices, possibly a loop. Each odd cycle stays in one vertex.
The graph is connected since $s=qU^{-1}$. With $e$ even
cycles its cycle rank is $\beta=e-t+1$. We have the identity
$$
             \dim\ker N(q,p,H)=\beta+2g.                      \tag{2}
$$

To prove it, all vectors with zero $q$ sums have the form
$u_i=w_{qi}-w_i$. Put $z_i=w_{si}-w_i$. The sums of $u$ on
$p$ cycles are the sums of $z$ on $U$ cycles because $q=sU$.
For an $H$ cycle $C$, the sum of $u$ is minus the sum of $z$
on the $V$ cycle $s^{-1}C$ because $q=s^{-1}H^{-1}$.
As $w$ varies, $z$ ranges over all zero-total vectors. The
$U,V$ sums on unrestricted $z$ have rank $c(U)+c(V)-t$ by
bipartite incidence, with one dependency per component.
Restriction to zero total reduces the rank by exactly one since
total sum is itself in the row space. The sums depend only on
$u$, so their rank on the zero-$q$-sum space is precisely this
restricted rank. We obtain
$$
 d-c(q)-c(U)-c(V)+t+1=2g+e-t+1,
$$
using $c(q^{-2})=c(q)+e$. This proves (2).

## Alignment and encoding

For arbitrary $J,X$ choose a full $s$ with
$$
                  |J^{-1}s|+|Xs|=|XJ|+2(l-1).                 \tag{3}
$$
Start at $s=J$. While two $s$ cycles meet the same $Xs$ cycle,
multiply $s$ on the right by a transposition joining those cycles
and splitting that $Xs$ cycle. The partition into joint orbits
with $X$ stays fixed since only $s$ cycles in the same orbit
were joined. When no such move remains each joint orbit is a
single $s$ cycle. Join these last $l$ cycles by $l-1$ moves
each joining two $Xs$ cycles as well. This gives (3).

Replace $p,H$ by $q^{-1}s,q^{-1}s^{-1}$ respectively. The total
transposition distance is (3). A transposition changes a family
of cycle sums by a split or a merge, changing the stacked rank
by at most one. Applying (1) before the replacement and (2) after
it gives $\beta+2g\le m$.

Encode the rooted transitive components of $(U^{-1},V)$ by the
[rotation pair bound](character-defects-in-three-block-actions-of-the-commuting-mother.md#counting-when-the-defects-are-small).
This costs $C_0^d d^{O(g)}$ including the component sizes. Their
face cycles give $q^{-2}$. Mark each face as unpaired, parent,
child or excess according to a rooted spanning tree of the graph
defining $\beta$. An unpaired face has odd length and $q$ on it
is the unique power with inverse square the given cycle. For a
pair, one arrow $q i=j$ between the faces fixes all arrows on
both since $q$ commutes with $q^{-2}$ and $qj=(q^{-2})^{-1}i$.
At a parent take child faces in deterministic order from its
rooted pair. For each child face choose $i$ deterministically
on that face and use $j$ as the root of the new component, supplied
next in preorder. Thus no matching of component names is needed.
The $\beta$ excess edges take $d^{O(\beta)}$ choices of arrows.

Now $s=qU^{-1}$ is known. Restore $J,X$ by the transpositions
in (3) and transmit $E,R$ by their shortest transposition lists.
These lists cost $d^{O(m)}$, absorbing lengths into the exponential
factor. Finally $p=q^{-1}J$, $H=q^{-1}X$, $F=p^{-1}H$.
This proves the count. For transitive plane $J,X$ the alignment
cost is $c(J)+c(X)-2$, which can still be linear.

[Verification of the incidence identity and alignment](verify_opposite_three_block_orders.py)
