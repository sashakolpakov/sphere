# Two block orders and a noncrossing matching

The [paired chord transfer](arbitrary-paired-noncrossing-chords-in-the-mother.md)
gives the following sufficient condition. A single noncrossing
matching can be chosen before varying the registration of two
lists of blocks. There is no permutation cycle-count test after
checking the paths and their group.

## The test

Take $m\ge1$ blocks of lengths $d_i\ge1$, with $N=\sum_i d_i$.
Make one circle with two consecutive lists. Give each list its
own arbitrary linear order of the blocks. The entries for block
$i$ in the two lists are respectively
$$
 \begin{array}{ll}
       E_{i,d_i},\ldots,E_{i,1}, &\text{first list},\\
       L_i,I_{i,1},\ldots,I_{i,d_i},R_i, &\text{second list}.
 \end{array}
$$
Give the circle a noncrossing perfect matching. Also pair
$I_{i,t}$ with $E_{i,t}$. These second pairs have no
noncrossing requirement.

* Following matching edges alternately with the second pairs must
  give paths from $L_j$ to $R_j$ for all $j$, with no closed circuits.
* Direct each path from $L_j$ to $R_j$. For a traversal of a second
  pair from $E$ to $I$ put $x_j$ at its $I$ position. For a traversal
  from $I$ to $E$ put $x_j^{-1}$ there. Require triviality of
  the group
  $$
                 \left\langle x_1,\ldots,x_m\ \middle|
                    \prod_{t=1}^{d_i} x_{j(i,t)}^{\epsilon(i,t)}=1
                       \quad (1\le i\le m) \right\rangle .       \tag{1}
  $$
  Here $j(i,t)$ and $\epsilon(i,t)$ are the path and sign at
  $I_{i,t}$. Products use increasing $t$. A path of length one
  cannot occur in a pass, since its generator would be absent.

Let $A_{m,N}$ count the passing inputs up to simultaneous naming of the
blocks, including both linear orders and the matching. Put
$$
                    r=N+2m+3(m\bmod 2).
$$
For an absolute $C$ we have
$$
                      A_{m,N}\le 48(4r) C^r S_{16r+4}.            \tag{2}
$$
Thus unbounded $\log(1+A_{m,N})/N$ suffices for the desired lower
bound. In fact the lengths in both orders and the matching have
only exponentially many possibilities in $N$, by compositions and
a parenthesis code. So one may seek a fixed such input with many
registrations of its first blocks to its second blocks of equal
length.

For odd $m$ add one block of length one, last in the first list
and first in the second. Pair its $E$ with its $L$ and its $I$
with its $R$. This inserts an isolated equation $x_*=1$ and
changes $N+2m$ by three. The rest of the proof uses the enlarged
parameters, so $m$ is even and $r=N+2m$.

## Arranging the two orders

We need a circle on $2m$ sites with an involution $\lambda$ interchanging
$a_i,b_i$ for $1\le i\le m$. We will number these sites starting
from zero in a full order $T$ such that $\phi=\lambda T$ is also full.
In the linear reading of $\phi$ starting at $\lambda 0$ we require

* the first site is of type $a$,
* the order of the $a_i$ is the reverse of the first list,
* the order of the $b_i$ is the order of the second list.

These requirements can always be met. Start with the desired two
sublists of $\phi$. Take the second half of the $a$ sublist and
the $b$ entries whose indices are **absent** from that half.
Match these two shorter lists in order. Interleave the full lists
so that each matched pair is consecutive, putting the first half
of the $a$ list first. To do this, output the unused $b$ entries
up to each selected $b$, putting its chosen $a$ immediately before
it. At the end output the rest of the $b$ entries. The two members
of each adjacent pair may be swapped independently.

For the chords $a_i,b_i$ let $K$ be the symmetric binary matrix
with zero diagonal and an entry one for each crossing pair.
Each swap toggles precisely the two symmetric entries for the
two indices involved. The $m/2$ index pairs partition the indices.
Over the binary field consider
$$
                 \sum_{D}\prod_{\{i,j\}\in D} K_{ij},
$$
summed over perfect matchings of the indices. This polynomial in
the swap bits is multilinear with full-product coefficient one.
Its sum over all bit assignments is one in the binary field,
so some choice makes it one. This is exactly the determinant at
a binary assignment. In the determinant expansion cycles longer
than two cancel in pairs by reversing the first such cycle, and
$K_{ij}^2=K_{ij}$.

To see why this gives $T$ full, assign binary values before each
mark, constant on cycles of $\lambda\phi$. The value just after
a mark equals the value before its mate, hence the changes at
the two ends of each chord agree. Conversely given changes
$z_i$ at both ends, walk from one prescribed initial value.
The desired condition at a chord is that the changes strictly
between its ends sum to zero. These are exactly $Kz=0$.
Thus $c(\lambda\phi)=1+\dim\ker K=1$ for the chosen swaps.
Take $T=\lambda\phi$ and call the mate of the first entry of
$\phi$ site zero. In this numbering $T$ is cyclic successor
and no $a_i$ is zero. This existence argument charges no search
cost to the output.

## The old chord pairs and the new insertions

Use the paired chord conventions with composition rightmost first.
Use the following cyclic order of old marks with the cut just
before $p_0$.
$$
            (p_j,w_j)_{j=0}^{2m-1},\qquad
            (u_j,q_j)_{j=2m-1}^{0}.
$$
The old red pair at $j$ is $p_j,u_j$ and the old blue pair is
$w_j,q_j$. Register the red at $j$ with the blue at $\lambda j$,
so its four-cycle is $(p_j\ w_{\lambda j}\ u_j\ q_{\lambda j})$.
Subscripts on old marks here denote positions before registration.

For each block $i$ insert the following new red pairs around $q_{b_i}$,
immediately before and immediately after it.
$$
        I_{i,1},\ldots,I_{i,d_i},\quad q_{b_i},\quad
                         E_{i,d_i},\ldots,E_{i,1}.
$$
For each path $j$ let $e_j\ge1$ be the number of second pairs
traversed. Insert new blue pairs around $p_{a_j}$ in the order
$$
          B_{j,1},\ldots,B_{j,e_j},\quad p_{a_j},\quad
                         J_{j,e_j},\ldots,J_{j,1}.
$$
The two old colour families are nested separately. In each case
the inserted pairs are nested about a single mark of the other
colour, preserving both noncrossing conditions.

If the $k$-th traversal of path $j$ uses the pair $I,E$,
register that red pair with $B=B_{j,k},J=J_{j,k}$. Use $w=B,q=J$
and assign the red roles by the following table. The matching
$M$ on the last column is $(w\ p)(q\ u)$.
$$
 \begin{array}{c|cc|c|c}
 \text{sign}&p&u&P=(p\ w\ u\ q)&M\\ \hline
 +&I&E&(I\ B\ E\ J)&(I\ B)(E\ J)\\
 -&E&I&(E\ B\ I\ J)&(E\ B)(I\ J)
 \end{array}                                                       \tag{3}
$$
In particular the two four-cycles are inverses. Write $H$ for
the full new order, $P_0$ for the old four-cycles, and $P_1$
for the new ones, extending by fixed points when needed.

## The group

Let $y_j$ be the old red letter at $j$ and $z_{i,t}$ the new one
on $I_{i,t},E_{i,t}$. The path from the new $B$ to the new $J$
uses just the old red mark $p_{a_j}$, so the corresponding
equation is $z_{i,t}=y_{a_j}$. The old blue endpoints
$w_{a_i},q_{a_i}$ give $y_{b_i}=y_{a_i}^{-1}$. Indeed the
intervening complete red pairs cancel freely. The other old
blue endpoints $w_{b_i},q_{b_i}$ give
$$
           y_{a_i}= y_{b_i}^{-1}
                       \prod_{t=1}^{d_i} z_{i,t}^{\epsilon(i,t)} .
$$
The inner list of inserted red marks lies after $u_{b_i}$ and
before $q_{b_i}$, giving exactly this product order. These
substitutions, with $x_i=y_{a_i}$, give (1) and are reversible
over arbitrary groups.

## The cycle count

Before inserting the new marks the old permutation $P_0 H_{\rm old}$
has the $2m$ two-cycles $(p_j,u_{\lambda j})$ and one long cycle
on the other marks. On the $w$ marks away from the seam its
successor is $w_j\mapsto w_{\phi j}$, and on $q$ away from the seam
it is $q_j\mapsto q_{\lambda T^{-1} j}$. Since
$\lambda T^{-1}=\lambda\phi^{-1}\lambda$, the two seam
arrows $q_0\mapsto w_{\lambda 0}$ and
$w_{2m-1}\mapsto q_{\lambda(2m-1)}$ join the two full lists.
Thus the $w$ reading is the prescribed linear $\phi$ list and
the $q$ reading is its reverse with indices changed by $\lambda$.

Take the first return of $P_0 H$ to the new marks, and call it
$D$. Its interior cycles, one per block, are
$$
               (I_{i,1},\ldots,I_{i,d_i},J_{i,e_i},\ldots,J_{i,1}).
$$
They come from the old two-cycles through $p_{a_i},u_{b_i}$.
The other $m$ two-cycles stay untouched. In the long cycle,
$E_i$ is inserted after $q_{b_i}$. The list $B_i$ is inserted
after $w_{T^{-1}a_i}=w_{\phi^{-1}b_i}$. Since the first $\phi$
entry is of type $a$, no such predecessor wraps across the seam.
Consequently the exterior cycle of $D$ reads all the $E$ lists
in the specified first order, then all the $B$ lists in the
specified second order. The first return after installing $P_1$
is $P_1 D$. Hence
$$
                      c(P_1 P_0 H)=m+c(P_1D).
$$

Use the graph with edge matching $M$ from (3) and rotation
$M P_1 D$. The permutation $M P_1$ just swaps $B_{j,k}$ and
$J_{j,k}$ for each blue pair, independently of signs. The
rotation therefore has $N-m$ two-cycles
$(B_{j,k},J_{j,k+1})$ for $k<e_j$ and one remaining cycle.
This last cycle has the original two lists in their given order,
with $L_i$ represented by $J_{i,1}$ and $R_i$ by $B_{i,e_i}$.

Suppress the bivalent vertices. Every $M$ edge meets the last
cycle, since one end is red. The induced matching on the last
cycle is precisely the chosen noncrossing matching. Indeed the
first link from $J_{j,1}$ enters $E$ on a positive traversal
and $I$ on a negative traversal. The opposite end of that red
pair links to $B_{j,1}$. At a bivalent vertex this continues
from $J_{j,2}$ into the next traversal's entry, and so on to
the final $B_{j,e_j}$. This checks consecutive traversals of
different signs as well.

The suppressed graph is thus connected and plane, and so is the
unsuppressed graph. Its vertex and edge counts are $N-m+1$ and
$2N$. Its number of circuits is $c(P_1D)$ since
$M P_1 D M$ is conjugate to $P_1 D$. Therefore
$$
                      c(P_1D)=N+m+1,\qquad
                      c(P_1P_0H)=N+2m+1=r+1 .
$$

## Recovery

Use the [inverse for paired chords](arbitrary-paired-noncrossing-chords-in-the-mother.md#the-two-rotations)
to recover $H$, the chord roles and their registrations. It costs
at most $48(4r)2^{O(r)}$ readings. Mark old versus new and the
old origin. Restrict to the old marks to read both old lists,
the position indices, and $\lambda$. The new blue lists at
$p_{a_i}$ specify the selected positions $a_i$, all present.
Their mates give $b_i$. Temporarily naming blocks by their $a_i$
positions suffices. The runs at $q_{b_i}$ and $p_{a_i}$ then
identify $I,E,B,J$, even with mixed red orientations. Compute
$D$ and the last rotation above. Reading from the beginning of
the $E$ portion and suppressing the bivalent vertices recovers
the two linear orders and the original matching. If padding was
used, delete the designated end block. These marks cost at most
exponentially many possibilities in $r$, proving (2).

The same construction works for finite groups. If (1) has order
$d$ instead of being trivial, use the
[finite-group version](arbitrary-paired-noncrossing-chords-in-the-mother.md#exact-inverse-and-finite-groups)
to obtain an upper count $2^{O(rd)} S_{(16r+4)d}$ for such inputs.

## A passing chain

Take both orders increasing, $d_1=1$ and $d_i=2$ for $i>1$.
Pair $L_i$ to $I_{i,1}$, and for $i<m$ pair $R_i$ to
$I_{i+1,2}$ and $E_{i,1}$ to $E_{i+1,2}$. Complete the
matching by $R_m$ to $E_{m,1}$. This is noncrossing. The first
row reads $x_1^{-1}$, while the other rows read
$x_i^{-1} x_{i-1}$. Thus the group is trivial. The two-order
criterion still requires a family with many distinct passing
registrations to obtain an unbounded logarithmic rate.

[Checks of interleaving, both signs, cycles, words and the inverse](verify_two_block_orders.py)
