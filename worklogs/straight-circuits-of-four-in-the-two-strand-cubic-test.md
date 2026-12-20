# Straight circuits of four in the two-strand cubic test

Take the [quarter turns of the two-list construction](one-extra-permutation-in-the-two-strand-cubic-test.md#the-square-of-a-quarter-turn).
Let $p,M$ be fixed on $m>0$ names. Require that $M$ be a free
involution, that $p,M$ be transitive together, and that
$c(p)+c(pM)=m/2+2$. Consider all
$$
          D^2=M,\qquad S=p^{-1}D,\qquad S^3=(SM)^3=1.          \tag{1}
$$
Products act rightmost first. **There are at most $m^2$ choices of $D$**,
even without using the group equations. Up to simultaneous renaming
the entire numerical family is therefore exponential by the
[plane rotation count](recovering-bundles-in-the-two-strand-modular-graph.md#recovering-a-second-involution-across-plane-components).
The same count holds if one subsequently replaces $g=M$ by any
submatching and recomputes the remaining data, at cost at most one bit
per $M$ pair.

## Three known involutions

Write
$$
                 V=p^{-1}Mp,\qquad U=pMp^{-1}.
$$
Since $D$ commutes with $M$, we have $V=SMS^{-1}$ and
$S^{-1}MS=MV$ by (1). The involution $MV$ implies commutation
of $M,V$. The three nonidentity elements of $\langle M,V\rangle$
are all free, so its orbits are blocks of size four.
Furthermore,
$$
        D M D^{-1}=M,\qquad D V D^{-1}=M U,\qquad
                         D U D^{-1}=M V.                       \tag{2}
$$
Indeed conjugating $V$ by $S$ gives $MV$, which $p$ takes to
$UM=MU$. The third identity follows by conjugating $U$ first
by $D^{-1}$ and using $D^2=M$. Thus a value of $D$ at one name
determines all its values on the orbit of
$\Delta=\langle M,V,U\rangle$ there. We bound the number of
these orbits by a straight-circuit calculation.

## A parity rule without a drawing

Form a directed graph with vertices the $M$ pairs and with one
arc $i$ from $[i]$ to $[pi]$. Write $\mathrm{in}(j)$ for the
head of arc $p^{-1}j$, and $\mathrm{out}(j)$ for the tail of arc $j$.
Use the cyclic order
$$
       \mathrm{in}(j),\ \mathrm{out}(j),\
       \mathrm{in}(Mj),\ \mathrm{out}(Mj)
$$
at the vertex. A straight passage joins opposite half-edges.
Its circuits on the arc names, ignoring direction, are exactly
the blocks of four above. Indeed on departures the opposite is $M$,
and on arrivals it is $V$.

Any two distinct straight circuits meet at an even number of
vertices. Here is a binary proof, including loops and parallel arcs.
Use the binary cycle space of the underlying graph. The vectors of
the $p$ and $Mp$ cycles lie in it. Each arc is in one cycle of each
kind and the only dependence is the sum of all these vectors.
In fact the coefficients of a dependence agree on the two cycles
at every arc, hence everywhere by transitivity. Their rank
$c(p)+c(Mp)-1=m/2+1$ is the entire cycle rank by connectedness.

Fix one straight circuit $a$. For a binary cycle $x$ put
$$
     I(a,x)=\sum_v\sum_{h<k} a_{v,h}\,x_{v,k}
                      +\sum_e a_e x_e\quad\bmod 2,
$$
where the first sum uses the displayed linearized order of
half-edges at each vertex, and a half-edge has its arc's value.
For a turn on consecutive half-edges the local contribution is
the value of $a$ on the earlier half-edge in cyclic order.
This includes the last-to-first turn since $a$ is locally even.
In a $p$ cycle this picks the incoming half-edge of every turn.
In an $Mp$ cycle it picks the outgoing one. In both cases the
first sum thus counts every shared arc once, cancelling the
second sum. This holds also if the cycle visits one vertex twice.
Hence $I(a,x)=0$ for all cycles. For a different straight circuit
$x$ there are no common arcs. At a common vertex the two opposite
pairs alternate and contribute one. This proves the parity rule.

## The incidence graph of the blocks

Put one vertex per block and an arc per $M$ pair $[j]$ from the
block of $p^{-1}j$ to that of $j$. This is well-defined since
$p^{-1} M p=V$. Each block has indegree and outdegree two.
The graph is connected, and distinct vertices are adjacent by an
even number of arcs in total, by the parity rule.

There are $b=m/4$ blocks. At $b\le2$ there are already at most
two $\Delta$ orbits. Otherwise the simple graph is a path or
cycle, since each vertex has at most two neighbours. Every link
is doubled, with one loop at each endpoint of a path. Indeed
any link has at least one endpoint with two neighbours. A path
must have one arc each way at every link by balance. On a cycle
this same rule holds unless both arcs at a link point the same
way, in which case every link is directed twice around the cycle.

For the first possibility form the bipartite graph with a left
and right copy of the blocks and one edge from left to right per
arc just described. Its components are in bijection with the
$\Delta$ orbits. Right copies amount to the blocks on the
present names, and left copies to their images under $p$,
namely the orbits of $\langle U,M\rangle$. The incidence of
these two partitions on $M$ pairs gives the claimed bijection.
If all nonloop links go both ways, this graph has at most two
components. Lift the simple graph's spanning tree starting at
either copy of its root to reach all copies. Now (2) bounds the
number of roots by $m^2$.

Finally, on a consistently doubled directed cycle both $p$ and
$pM$ project to the successor on its $b$ vertices. Each has at
most four cycles. The required count $2b+2$ therefore gives
$b=3$ in the remaining case. The three $\Delta$ orbits are
the three blocks. By (2), $D$ permutes these, acting on them by
an involution since $D^2=M$. If all are fixed, the two possible
square roots of two transpositions at each block give at most
eight choices. Otherwise choose the exchanged pair in three
ways, choose one image in the paired block in four ways, and
choose the root on the fixed block in two ways. The return
from the paired block is forced by $D^2=M$. In total at most
$8+24=32<12^2$ choices suffice.

## Fixed sites admit a factorial numerical family

Here is why fixed sites matter. Let $n$ be positive and even.
Use $2n$ slots in order, with $E=(0\,1)(2\,3)\cdots$ and $F$
pairing $1,2$ then $3,4$ and so on up to $2n-3,2n-2$, fixing
the first and last slots. On the $n$ pairs of $E$ choose an
arbitrary perfect matching. On each matched pair of pairs let
$A$ be one of the two four-cycles squaring to the two given
transpositions, so $A^2=E$.

Use three lists $U_i,Z_i,V_i$ of these slots. Define
$$
\begin{array}{lll}
 M U_i=U_{E i},& M Z_i=Z_{E i}, & M V_i=V_i,\\
 S U_i=Z_{A i},& S Z_i=V_{A^{-1} i},& S V_i=U_i,\\
 p U_i=V_{F i},& p Z_i=U_i,& p V_i=Z_i .
\end{array}
$$
Both $S$ and $SM$ cube to one, using $EA=AE$.
On $U,Z,V$ respectively the maps of $D=pS$ are $A,A^{-1},F$,
so $D^2=M$. Both $p,pM$ have $n+1$ cycles, as the returns
on $U$ are $F$. With $c(M)=4n$ this gives plane equality.
The action is transitive by the $E,F$ path. Even keeping $p,M$
fixed there are at least $(n-1)!!/(6n)$ simultaneous classes of
these triples, since $S$ recovers $A$ and a commuting renaming
is determined by one image.

One can even turn off matched pairs of incidences. In the
two-list test keep $S,p$, replace $g=M$ by a submatching as
follows and set $T=p^{-1}Sg$. On any chosen set of $E$ pairs
$i,Ei$, remove the transposition on $U_i,U_{Ei}$ and that on
$Z_{Ai},Z_{AEi}$. Let $C$ be the product of the chosen
transpositions of $E$ on slot indices. Then on $U,Z,V$,
$g$ acts by $EC,\ AEC A^{-1},\ 1$. With $q=S^{-1}TS$ one gets
$$
       q U_i=V_{FEC i},\qquad q Z_i=U_{E i},\qquad
       q V_i=Z_{C i}.
$$
In fact the first formula uses $A^{-1} (AEC A^{-1}) A=EC$,
and the last uses $A^2 EC=C$.
Thus $q^3$ on $U$ is $EC F EC$ and $c(q)=n+1$.
On $U,Z,V$ the product $g p^{-1}q$ acts by $1,\ A C A^{-1},\ C$.
Its transposition length exactly balances the increase of $c(g)$
over $c(M)$. Connectivity persists since $p^{-1}q$ acts by $E$
on $Z$. This proves (1) of the two-list test.

## The residual group under all those changes

For the two families in (3) of that test choose arbitrary group
values $u_i$ with $u_{A i}=u_i^{-1}$, so $u_{E i}=u_i$. Set
$$
\begin{array}{lll}
 a_{U_i}=u_i,& a_{Z_i}=u_i,& a_{V_i}=1,\\
 b_{U_i}=1,& b_{Z_i}=u_i,& b_{V_i}=u_i .
\end{array}
$$
The first rows hold by the formula for $S$. For the second rows
$g$ leaves each $a$ value unchanged. The map $T$ sends
$U_i$ to $V_{AEC i}$, $Z_i$ into the $U$ list, and $V_i$
to $Z_i$. Thus the three values of $b_j b_{Tj}^{-1}$ are
$u_i,u_i,1$ in order. Taking one free letter per $A$ cycle gives
a free quotient of rank $n/2$. In particular the numerical
matching choices survive the rotations but these changes never
give a group pass.

[Checks of the parity rule, root recovery and fixed-site family](verify_straight_circuits_of_four.py)
