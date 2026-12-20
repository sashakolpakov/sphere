# Two independent prefixes in the Klein power equation

Use the [three-power base](arbitrary-three-powers-from-one-moving-klein-return.md)
for $p,q\ge2$, $r\ge1$, $\epsilon=\pm1$. Write
$$
       a=(p+q)r+\epsilon,\qquad k=(p+q-1)(2r+1)+\epsilon .
$$
Choose two prefixes $U,V$ of the same full cycle $S$ on $m$ sites.
For $|X|=m-c(X)$ this means
$$
                  |U|+|U^{-1}S|=|V|+|V^{-1}S|=m-1 .
$$
Then the equation with the single unknown $M$ is
$$
                       M^a=(M^r U)^p(M^r V)^q.                 \tag{1}
$$
Actions compose rightmost first and group labels multiply in
traversal order. Keep $U,V$ bare, and require that (1) force every
label on $M$ to be one over every group. The number of passing
numerical solutions at these fixed data is at most
$$
                           48(4km)^2 S_{8km}.                   \tag{2}
$$
The [finite group version](finite-label-groups-in-the-klein-mother.md)
applies at the same $k,m$. No shortest factorization by $U^{-1},V$
is required. Even $c(U)+c(V)<m+1$ is allowed. The
[three quotient argument](three-quotient-actions-for-commuting-klein-powers.md)
for the original coefficients uses their tree assumption.

For a transitive pair $U,V$ the existence of $S$ is equivalent to
$$
                     c(U)+c(V)+c(U^{-1}V)=m+2.
$$
The triangle inequality through $S$ gives the lower bound on
the sum and transitivity gives the reverse. For the converse use
the [transposition construction of the common cycle](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions).
This also supplies a common full cycle if each joint orbit has
the corresponding equality. In that case join the separate full
cycles successively by transpositions, extending both prefixes.

## Changing the two labelled lifts

Retain all $k$ base squares, all three base permutations $H,A,Z$,
and the two lists named $T,F$ in the three-power construction.
Here $T=U^{-1}$ and $F=V$. Let $t,f$ be the tail slots of the
two reference loops as there. In particular $A$ and $Z$ are XOR
with $1$ and $2$, and at turn zero the slots
$t+2,t,f+2,f$ occur consecutively in this order.

The new bare transports are one except for
$$
               h_t=S,\quad a_t=U,\quad a_{t+1}=U^{-1},
                      \quad z_f=V,\quad z_{f+2}=V^{-1}.
$$
These are involution lifts for $A,Z$. Both lifted pairs with $H$
are transitive by the full return at turn zero. For $H Z$ the
singleton at $f$ has return $V$. The consecutive steps $t+2,f+2$
contribute $V^{-1}S$, with every other step unchanged.

For $H A$ the steps $t$ and $t+1$ have transports $U$ and
$S U^{-1}$ respectively. They lie in distinct base cycles.
Indeed, in the plane graph of $A$ edges on the $H$ turns the
edge $t,t+1$ is not a bridge. From the tail of the last $T$
in reading order one can follow the remaining tail comparisons
in the $T$ list to the first $T$ in reading order. This turn
contains the head of the last positive $M$. Follow the head
comparisons in the $M$ list to the first negative $M$ in reading
order, whose head is at turn zero. This gives an alternate path.
An edge on a cycle in a connected plane rotation has different
returns on its two sides, also seen by deleting it and applying
the cycle inequality.

Both prefix equalities now give the required $km+1$ lifts of
the respective rotation cycles. The $H$ count is unchanged.

## The group test

Normalize the registration at turn zero to one. Write $g_i$ for
the value at slot $i$, constant on each base $H$ cycle, and put
$u_i=g_{Zi}^{-1} z_i g_i$. By the
[registration equations](imprimitive-registrations-in-the-klein-square-mother.md#a-system-of-equations-over-the-symmetric-group)
the square with tail $t$ gives
$$
              a_{Zt} u_t=u_{t+1} a_t,\qquad 1=u_{t+1}U.
$$
Thus the first ordinary $T$ entry still has value $U^{-1}$.
The $F$ reference imposes $V$ as before, and all remaining
comparisons equate consecutive entries. This works with labels
since all root labels vanish by the single pin. The recursion
around the main cycle therefore reads
$$
                       (U^{-1}M^{-r})^p M^a=(M^r V)^q,
$$
which is (1). The inverse recursion and the cost of forgetting
the two lift alignments are exactly the same as for the original
three-power base. This proves (2).

## A direct pure-return consequence

Take $r=1$ and write $X=M U$, $Y=M V$. Restrict numerically to
$M^a=X^p=Y^q=1$, with $U,V$ transitive together. If there are
no nonzero additive rational labels satisfying (1), then every
pair of $M,X,Y$ is plane on its joint orbits.

Indeed give the $M$ arrow ending at $i$ the label $x_i$.
The arrows of $X,Y$ ending there have the same label. Zero
sums on all cycles of $M,X,Y$ suffice for (1), so the three
cycle lists together have rank $m$. Let $h_1,h_2,h_3$ count
the joint orbits of $(M,X),(M,Y),(X,Y)$ respectively.
On each joint orbit, subtract the total of one list from the
total of the other. These dependencies have rank
$h_1+h_2+h_3-1$. Orient the three subtractions cyclically.
A dependence between them forces the weights of the three
joint orbits meeting at each site to agree. They are then
globally constant by transitivity. Consequently
$$
              c(M)+c(X)+c(Y)\ge m+h_1+h_2+h_3-1.
$$
Summing the three pair inequalities gives the reverse bound,
using $M^{-1}X=U$, $M^{-1}Y=V$, $X^{-1}Y=U^{-1}V$ and the
common-cycle equality. Thus all three are equalities.

[Checks with overlapping and disconnected prefix pairs](verify_independent_klein_prefixes.py)

## A positive word of length $p+q-1$

There is another choice of the three-power lists with $r=a=1$.
Here the base has a nontrivial finite group, so we use the finite
group estimate. This extension realizes
$$
                       W^p(C W)^{q-1}=D                        \tag{3}
$$
for arbitrary $p,q\ge2$ and fixed transitive $C,D$ satisfying
$c(C)+c(D)+c(CD)=m+2$. In particular it gives a longer-list
alternative to the [positive cube](a-positive-cube-equation-in-the-klein-mother.md)
at $p=q=2$. The number of squares is $k=2(p+q-1)$.
For normalized label group order $h<\infty$, the number of
solutions is at most
$$
              48(4km)^2(192kmh)^{\lfloor\log_2 h\rfloor}
                           S_{8kmh}.                            \tag{4}
$$
Every such group maps onto the cyclic group of order $p+q-1$
by giving all $W$ arrows the same generator.

To see the substitution, use
$$
 U=(D C)^{-1},\qquad V=U C,\qquad W=M U .
$$
Then $U^{-1} V=C$, $U^{-1} C^{-1}=D$ and $V$ is conjugate to
$D^{-1}$. Thus $U,V$ have the required common prefix extension.
The identity $M=(M U)^p(M V)^q$ reads
$W U^{-1}=W^p(W C)^q$. Cancelling the first $W$ and last $C$
gives (3), including with labels. The $M$ and $W$ arrows are
related by the bare permutation $U$.

For completeness, in the three-power construction use the same
letters in reading order, now
$$
                 (M^{-1}F^{-1})^q\,T\,(M^{-1}T)^{p-1}.
$$
The $M$ list simply follows reading order. The $F,T$ lists,
reference loops, comparison slots and turn orders are unchanged.
There are $2p+2q-1$ turns. The $H,Z$ argument and reference
merger work as before. To check $H,A$, the six-vertex graph
now has no internal $M$ turns. There is a new edge $u'$ between
$F^+$ and $T^+$, replacing the transitions through the positive
$M$ run. Using the edge names of the
[three-power rotation calculation](arbitrary-three-powers-from-one-moving-klein-return.md#checking-the-two-rotations),
after suppressing parallel families the rotations are
$$
\begin{array}{c|cc}
       &+&-\\
 M &(a,g)&(f',b)\\
 F &(u',b,d')&(d',a)\\
 T &(u',g,h)&(h,f').
\end{array}
$$
These give the three returns $a d' u' g$, $g h f' b d' a$
and $f' h u' b$. Thus the same long return contains the
three merger corners in the same order, and the rotation
is plane. The $A$ edge $t,t+1$ again has an alternate path.
Follow the tail comparisons to the first $T$ in reading order,
then the $F$ tail comparisons from this same turn to the
$F$ reference at turn zero. This verifies the two independent
transports above. The inverse recursion now closes at (1)
with $r=a=1$. The [finite label group estimate](finite-label-groups-in-the-klein-mother.md)
uses only the balanced base, the registrations and the resulting
group, so it applies here and gives (4).
