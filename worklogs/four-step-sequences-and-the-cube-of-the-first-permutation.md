# Four-step sequences and the cube of the first permutation

Take the [positive sequences in the flag mother](positive-products-along-a-sequence-of-permutations.md)
$\Gamma=A_4*_{C_3}S_3$ at length four. Products act rightmost first.
Write $c$ for cycle count and $|R|=n-c(R)$ for transposition length.
For a prescribed full cycle $g$, the two permutation conditions are
$$
 \begin{aligned}
 (P_0,P_1,P_2,P_3)&=(\pi,U\pi,W\pi,Z\pi),\\
 Z\pi W\pi U\pi^2&=g,\qquad 1\le U\le W\le Z\le g ,
 \end{aligned}
$$
where $\le$ denotes a shortest prefix in transposition length.
The count below allows all such sequences, even before applying
the positive presentation or choosing any pins.

Define the signed change in cycle count
$$
               t=c(W\pi U\pi^3)-c(W\pi U).
$$
Then $0\le t\le|\pi^3|$. The number of sequences in the given
names with $t\le d$ is at most
$$
                         \exp(O(n))\,n^{O(d)}.                 \tag{1}
$$
Thus even a large support of $\pi^3$ leaves only exponentially many
choices if the increase in cycle count is $O(n/\log n)$.

## An exact orbit identity

Set
$$
 D=WU^{-1},\quad E=ZW^{-1},\quad
 \delta=|D|,\quad\epsilon=|E|,\quad L=UW .
$$
Let $e$ count even cycles of $U$. Then
$$
                  U^2\le L,\qquad c(L)=c(U)+e-\delta .
$$
Indeed $L=(UDU^{-1})U^2$. Every transposition in a shortest
factorization of $D$, applied successively on the left of $U$,
joins distinct cycles since $U\le W$. Conjugation by $U$ preserves
this statement. Starting instead from $U^2$ refines the initial
partition, so all the same joins are still between distinct cycles,
by induction. Squaring splits precisely the even cycles.

By cyclic shifts of factors and $Z\le g$ we have
$$
 c(W\pi U\pi^3)=c(Z^{-1}g)=n+1+\delta+\epsilon-c(U),\qquad
 c(W\pi U)=c(L\pi).
$$
Consequently $c(L)+c(L\pi)=n+1+e+\epsilon-t$.
Let $\ell=o(L,\pi)$ count the orbits of $\langle L,\pi\rangle$.
The cycle inequality for $L,\pi^{-1}$ gives
$$
 2h=n+2\ell-c(L)-c(\pi)-c(L\pi)\ge0 .
$$
Adjoining $U$ to the subgroup merges at most $e$ orbits, since
each $U^2$ cycle lies within an $L$ cycle. Adjoining $E$ merges
at most $\epsilon$ more. The enlarged group contains
$W=U^{-1}L$, $Z=EW$ and hence $g$. Thus
$$
 \boxed{\,2h+(c(\pi)-\ell)+(1+e+\epsilon-\ell)=t\,}.           \tag{2}
$$
Each summand is nonnegative. The other inequality $t\le|\pi^3|$
holds since a transposition changes cycle count by one.

## Recovering the simultaneous class

Encode the $\ell$ components of $L,\pi^{-1}$ in an order specified
below. By the [rotation pair count](two-involutions-in-the-four-permutation-test.md#two-counts-for-the-unrestricted-number-of-cycles)
the cost is $O(n)+O(h\log n)$ bits in total, since component
deficits sum to $2h$. Specify $U^2$ as a shortest prefix of $L$
at cost at most $4^n$ choices.

Use a bipartite graph with these components on one side.
An even cycle of $U$ gives a vertex on the other side incident
to the two components of its two $U^2$ cycles. A nontrivial
cycle of $E$ gives a vertex incident to the components of all
its sites, one incidence per site. Keep repeated incidences.
The transitivity argument above proves connectivity, so its
cycle rank is
$$
                         b=1+e+\epsilon-\ell .
$$
Cut $b$ incidences to obtain a tree. Keep marked slots for them
at both ends. Order the tree from a component root, using the
following conventions.

* At component vertices mark the used $U^2$ cycles and the used
  sites, keeping these two kinds of slot separate. Order slots
  by their decoded local names, indicating the parent and cut
  slots. List children in the remaining order.
* At an $E$ vertex use the forward cyclic order beginning with
  the parent slot. At an even-cycle vertex there is just one
  other slot.

Give the tree in traversal order, with component descriptions
in the resulting order. Its size and all slot marks cost $O(n)$
bits. Pair the cut slots at cost $O(b\log n)$ bits. This recovers
$E$ and which $U^2$ cycles are paired. For a pair of cycles of
length $s$, choosing one image on the other cycle determines
the interleaving by commutation with the square and the prescribed
second step. All such offsets together cost $O(n)$ bits. Each
unpaired cycle has odd length and its square root on that cycle
is unique.

This recovers $U,W,Z,\pi$ up to simultaneous conjugacy. Naming
the resulting full cycle as $g$ costs at most $n$ choices.
Now (2) gives (1).

[Checks](verify_four_step_cube.py) exercise the prefix, orbit
identity, incidence rank and recovery of the square roots.
