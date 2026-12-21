# Positive products of length three

Use the [positive sequence test](positive-products-along-a-sequence-of-permutations.md)
at $k=3$. Write
$$
 P_0=\pi,\qquad P_1=U\pi,\qquad P_2=W\pi,\qquad
 D=W U^{-1},\qquad \delta=|D|.
$$
No repetition of permutations is assumed. All passing sequences
in the given names number at most $\exp(O(n))$. Rational rank
suffices.

## Component equalities

Put $V=U\pi^3$, $o=o(U,\pi^3)$ and let $e$ count the cycles of
$\pi$ divisible in length by three. Then
$$
              o=c(\pi)=1+2e+\delta.                            \tag{1}
$$
Moreover $U,\pi^{-3}$ are plane on each joint orbit. The split
cycles of $\pi$ and all nontrivial cycles of $D$ join these
components in a single tree.

Indeed the length test says $U\le W\le g$ in transposition length.
Now $g=W\pi U\pi^2$, so $W^{-1}g$ is conjugate to $V$. The
prefix equalities give
$$
            c(U)+c(V)=n+1+\delta.
$$
The cycle inequality for $U,\pi^{-3}$ gives
$$
            c(\pi)+2e=c(\pi^3)\le2o-1-\delta.
$$
Passing from $\pi^3$ to $\pi$ can merge at most two parts per
split cycle. Adjoining $D$ can merge at most $\delta$ further parts.
Since $g$ is full and belongs to $\langle U,\pi,D\rangle$,
$o\le1+2e+\delta$.

Choose rational labels $z_i$ constant on the $o$ joint orbits.
Along any $\pi$ cycle they have period dividing three. Require
$$
               z_{\pi^{-1}i}+z_i+z_{\pi i}=0.
$$
This costs at most one condition per $\pi$ cycle. It enforces
$z_0=0$ since $\pi(0)=0$. As $P_1=U\pi$, the three terms are
exactly the additive relation starting at $\pi^{-1}i$ in the
positive test. Thus $o\le c(\pi)$ at a pass. Combining
$$
     2o-1-\delta\ \ge\ c(\pi)+2e\ \ge\ o+2e\ \ge\ 2o-1-\delta
$$
proves (1) and plane equality on all components.

## The tree and the count

Form an incidence graph with the $o$ components on one side.
On the other side use one vertex per split cycle of $\pi$ and
one per nontrivial cycle of $D$. The former has one edge to each
component containing one of its three $\pi^3$ cycles, counted
with multiplicity. The latter has one edge to the component of
each of its sites. This graph is connected by the same full
cycle argument. The sum of degrees minus one per vertex on the
second side is $2e+\delta=o-1$, so the graph is a tree.

Root it at a component. Each component carries a transitive plane
pair $U,\pi^{-3}$ costing linear bits in its size. Mark the
$\pi^3$ cycles used at split vertices and the sites used at $D$
vertices, indicating the parent incidence if present. List children
in the order of these marks in the decoded component. A cycle and
a site are separate types of mark, so they may overlap. At a
$D$ vertex use the forward order of its cycle, starting from the
parent site, to list its children. This recovers $D$.

At a split vertex order the other two components by the forward
action of $\pi$ starting from the parent incidence. The three
marked cycles have the same size $d$. Choose the images of one
specified parent site under $\pi$ and $\pi^2$, costing at most
$d^2$ choices. This determines $\pi$ on all three cycles by
commutation with its cube and its prescribed third step. On each
unused cycle the length is coprime to three and $\pi$ is the
unique cube root within that cycle. The tree, maps, marks and
offsets together cost $O(n)$ bits. This recovers the simultaneous
class of the entire sequence. Finally $g$ is full and fixed,
so there are at most $n$ choices of names.

[Checks](verify_cubic_sequence.py) verify the cycle identities and
both types of joins with a rank test in characteristic five.

## The original pin actually forces a single site

Over $\mathbb F_3$, assign a value to each of the $o$ orbits of
$\langle U,\pi^3\rangle$. Every nonsplit cycle of $\pi$ now
annihilates its three-term rows automatically. A split cycle
requires at most one linear equation. With $p$ pins replacing
products this leaves nullity at least $o-e-p$. The same cycle
inequality as before gives
$$
 \operatorname{nullity}_{\mathbb F_3}
       \ \ge\ o-e-p\ \ge\ \frac{c(\pi)+1+\delta}{2}-p .
$$
For $p=1$ and $\pi(0)=0$ a pass forces $c(\pi)=1$ and
$\delta=0$. A full cycle fixing $0$ has length one. Conversely
the singleton passes. In particular the bound from rational rank
alone misses an obstruction even in the first nontrivial degree.

The [distributed-pin count](three-step-products-with-arbitrarily-distributed-pins.md)
allows the removal of the fixed-point requirement and pins in both
interior positions.
