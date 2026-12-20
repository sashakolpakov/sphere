# Two rotations on the active letters of the positive square

The [positive triple substitution](positive-triples-with-fixed-letters-in-the-universal-twisted-square.md)
can be counted with **two permutations and two subsets of the same
$k$ names**. No matching test or separate coefficient data are needed.

Take $P,Q$ jointly transitive, composing rightmost first. Take bits
$l_i,r_i$ and put $s=\sum_i(2-l_i-r_i)$. On two copies of the names
write
$$
 E_P(i,0)=(i,1),\qquad E_P(i,1)=(P i,0),\qquad
 J_P=\prod_{l_i=1}((i,1)\ (P i,0)),\qquad L_P=J_P E_P J_P.
$$
Use $Q,r$ for $L_Q$. These are two rotations of the same connected
bipartite graph with vertices the cycles of $P$ and $Q$. In the
first give each name one edge. In the second give it two parallel
edges and order the ends by $L_P,L_Q$. Each $L_P$ cycle consists
of both copies of a $P$ cycle, since each swap is internal to an
$E_P$ cycle. In particular $c(L_P)=c(P)$, and $L_P,L_Q$ are jointly
transitive.

The two tests are
$$
             c(PQ)+c(L_P L_Q)=k+2,                                  \tag{1}
$$
$$
     \left\langle a_i\ \middle|\
         a_i a_{P i}^{\,l_i} a_{Q i}^{\,r_i}=1\ \text{for all }i
     \right\rangle=1.                                               \tag{2}
$$
Let $A_{k,s}$ count simultaneous relabelling classes of $(P,Q,l,r)$
satisfying both. For $k\ge2$ and an absolute $H$,
$$
        A_{k,s}\le96(2k+s) S_{6(2k+s)},\qquad
        S_N\le H^N\sum_{72N\le s<132N} A_{360N,s}.                  \tag{3}
$$
In the second inequality one may impose the following profiles.
Here $m=12N$ and $j^b$ denotes $b$ cycles of length $j$.
$$
\begin{array}{c|l}
 P  &4^{3m}\ 18^{m}\\
 Q  &6^{3m}\ 12^{m/2}\ 18^{m/3}\\
 PQ &1^{8m}\ 2^{3m}\ 3^{4m}\ 4^{m}\\
 L_P L_Q &\text{cycle count }14m+2
\end{array}
$$
For $s=0$ the two-layer term is
$c(P^2 Q^{-1})+c(P^{-1} Q^2)$, since $L_P$ maps
$(i,0)$ to $(P^{-1}i,1)$ and $(i,1)$ to $(P^2i,0)$.
These are the cycle tests of the
[positive cube](three-symmetric-cycle-tests-for-the-positive-klein-cube.md)
with $X=Q P^{-1},Y=P$. At $s=0$ the constant quotient of order
three prevents (2). The zero bits allow this quotient to be killed.

## The two first returns

Take one active pair per name, with $B$ exchanging the two ends.
Let $D$ act by $P$ on the first bank and $Q$ on the second, inserting
one or more new $B$-fixed sites after each zero bit, and none after
a one. Thus every $D$ cycle meets the active set. Put
$$
                Z=BD,\qquad Y=DBD^{-1}.
$$
The equations of the linked positive triple substitution are
exactly (2), because the immediate $D$ successor supplies the
letter in that bank. The first return of $Z$ from the second bank
to itself on active sites is $PQ$, and all cycles meet that set.

For $YZ$ use its conjugate $BD^{-1}BD^2$. Follow a $B$ step
by $D^{-1}$ in phase 0 and $D^2$ in phase 1, alternating phases.
Measure from arrival just after a crossing by $B$ into a bank to
the next crossing by $B$ out of that bank. A fixed $B$ step keeps
the bank and switches the phase as usual. On the first bank the
result, including the phase available at the next bank, is

| Input | Bits | Output |
|---|---|---|
| $(i,0)$ | $l_{P^{-1}i}=1$ | $(P^{-1}i,1)$ |
| $(i,0)$ | $l_{P^{-1}i}=0,\ l_i=1$ | $(P i,0)$ |
| $(i,0)$ | $l_{P^{-1}i}=0,\ l_i=0$ | $(i,1)$ |
| $(i,1)$ | $l_i=0$ | $(P i,0)$ |
| $(i,1)$ | $l_i=1,\ l_{P i}=0$ | $(P i,1)$ |
| $(i,1)$ | $l_i=1,\ l_{P i}=1$ | $(P^2i,0)$ |

For example, on entering a nonempty gap in phase 1 the first
$D^2$ reaches the next active site or a second fixed site. In the
latter case $D^{-1}$ moves back one, so the two steps advance by
one and the procedure repeats. The other cases take at most three
steps. The table equals $J_P E_P J_P$ directly. There is no cycle
using only fixed sites, since two consecutive phases would advance
by one on a $D$ cycle. Each circuit meets both banks at active
crossings. Thus $c(YZ)=c(L_P L_Q)$.

If there are $n$ sites, $c(Y)=n-k$. This proves that (1) is
precisely the coefficient cycle equality. The coefficients are
also transitive under (2). Indeed any integral $h$ constant on
$Y,Z$ orbits gives an additive solution
$$
     x_i=h_{D i}-h_i,\qquad x_i+x_{D i}=x_{Z i}
$$
because $D^2=YDZ$. By the exact substitutions giving (2), every
such solution vanishes. Then $h$ is constant under $D$ and
$B=D Z^{-1}$. Their action is transitive by transitivity of $P,Q$
and the fact that all $D$ cycles hit active sites.
Conversely, when compressing a transitive coefficient system
with $k>0$, a $D$ cycle containing only fixed sites of $B$ is
impossible. It would form a proper invariant set for $D,B$,
hence for $Y,Z$.

## Counting and the profiles

Use one new site at every zero, giving $n=2k+s$. The
[three-block reading bound](a-twisted-square-in-the-three-block-mother-action.md#the-fixed-action)
counts all triples $(Y,Z,D)$ simultaneously after taking a common
full extension and numbering it in order. There are at most $48n$
readings of an unmarked output, since the fixed two permutations in
that construction have simultaneous centralizer of order $n$ for
$n\ge3$. Recover $B=D Z^{-1}$. The bank of one site determines
all banks since $D$ preserves them and the active $B$ pairs exchange
them. Deleting the fixed sites and recording nonempty gaps recovers
the original data up to simultaneous renaming. This proves the
first bound of (3).

For the other direction apply the
[twelve-site substitution](positive-triples-with-fixed-letters-in-the-universal-twisted-square.md#applying-the-substitution-to-the-flag-action)
to the all-I flag construction. No two fixed sites are consecutive
on a $D$ cycle. Each original insertion follows a distinct old site
in $D$, and the two new fixed sites of a replacement are separated
by active sites. Thus compression retains the data exactly, and
$k=30m$, $6m\le s<11m$. The exponential marking cost of the flag
inverse gives the second bound.

To see the $P,Q$ profiles, the four old role circuits have lengths
$9,6,9,6$ with returns of lengths $2,2,2,3$
[on the chamber indices](an-involution-and-short-cycles-in-the-universal-twisted-square.md#insertion-i-throughout).
Thus after deleting insertions the first and third give $m$
cycles of length 18 together. The second gives $m/2$ cycles of
length 12, the fourth $m/3$ of length 18. Each replacement adds a
four-cycle on the first bank and a six-cycle on the second.

Finally the old $Z$ is conjugate by $B$ to the node rotation of
the [thirty-dart table](pinning-the-visible-components-of-a-universal-twisted-square.md#from-a-four-colour-action-to-two-permutations).
Insertions lengthen these cycles only by fixed sites. The replaced
pairs are exactly the steps of the two connector paths, of lengths
one and two. In $Z$ each old replaced step now contributes four
active visits, by the phase-0 table of the substitution. Each other
old step contributes one. Hence each of the $4m$ trivalent nodes
gives $4+1+1=6$ active visits. The $8m$ internal nodes on the four
length-three paths give two each. The $m$ internal nodes on the
longer connector give eight each. The $3m$ new internal $Z$ cycles
each give four. Halving these counts for first return to the second
bank yields the displayed $PQ$ profile. Equation (1) gives the
last row of the table.

[Checks of the first returns, reconstructed groups and profiles](verify_two_rotations_positive_square.py)
