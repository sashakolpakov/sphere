# Noncrossing intervals on one path of the mother

Use rightmost-first composition on $m=2k+1$ names, $k\ge1$.
Fix $K(i)=i+1$, $J(i)=-i$, $H(i)=1-i$ modulo $m$.
Choose **any noncrossing matching** $G$ of $k$ pairs, with one
fixed point, in the $K$ order. Match its pairs to the pairs of
$J$ by any signed permutation. This gives a bijection $B$ with
$B G B^{-1}=J$, sending the remaining fixed point to zero.
There are $2^k k!$ candidates for each $G$.

Use $z_0=1$, $z_{-i}=z_i^{-1}$ and require
$$
 \begin{aligned}
           c(B)+c(BH)&=k+2,\\
           z_{B i}&=\prod_{j\in[i,H G i)}^{\longrightarrow} z_j
                              \quad(i\bmod m).                  \tag{1}
 \end{aligned}
$$
The product is in $K$ order, empty when its endpoints agree.
Require the equations to force triviality in every group.
One end per $G$ pair suffices.

Let $A_k$ count **all** passing choices, including all $G$.
Then
$$
                        A_k\le 48\, S_{8m}.                      \tag{2}
$$
This includes the [arbitrary width test](arbitrary-width-signed-windows-in-the-three-bank-mother.md)
even when the shift parameter is not coprime to $m$. Take
$G=K^{-2r}J$ and $B=T K^r$ with $T$ commuting with $J$.
Every such reflection is noncrossing by rotating the matching $J$.
The intervals run from $i$ to $i+1+2r$, and whole turns erase
since the signed product is one in any cyclic order starting at
a site and following $K$. The reflection determines $r$ modulo
$m$ because $m$ is odd, and $B$ then recovers $T$. In particular
$r=(m+1)/2$ contains the
[unrestricted signed lists](a-signed-permutation-and-one-relator-per-position-in-the-mother.md).
Thus unbounded $\log(1+A_k)/k$ is necessary and sufficient for
the superexponential lower bound.

## The three permutations

Apply the [three-bank criterion](three-banks-of-the-twisted-square-from-one-positive-conjugator.md)
directly at $m$ with
$$
                      P=B,\qquad Q=B H,\qquad E=J .
$$
We have $c(P)+c(Q)=c(E)+1$ and $Q^{-1}P=H$.
The product $P E Q^{-1}=B J H B^{-1}$ is full. The prefix
condition on $J$ is equivalent by conjugation to $G\le J H=K^{-1}$,
exactly the stated noncrossing condition because $G$ is an
involution. The fixed-pair cycle equality holds by the first line
of (1).

To see the group calculation start with arbitrary $H$-invariant
values $u_i$ normalized by $u_0=1$. Put
$$
       z_i=u_i u_{K i}^{-1},\qquad
       w_i=u_{B^{-1}i}^{-1}u_i .
$$
The $z_i$ obey the sign rule since $H J=K$. Conversely the
signed letters integrate uniquely by $u_{K i}=z_i^{-1}u_i$.
The full product is one and the recurrence gives $H$ invariance
since $u_{H 0}=u_1=u_0$ and $H K=J$. Now
$$
              w_{J B i}=w_{B i}
               \quad\Longleftrightarrow\quad
              u_{B i}u_{J B i}^{-1}=u_i u_{G i}^{-1}.
$$
This is precisely (1) by telescoping. This identity also shows
why paired indices give inverse equations and the fixed index
is automatic.

Any function $u$ constant on the orbits of $B,H$ has $w_i=1$
everywhere. Hence at a pass $B,H$ are transitive, as are $P,Q$.
The plane equality now permits a common upper order.
The values $w$ give exactly the solutions of the positive
$P,Q$ products, by the
[two-list integration](one-hamiltonian-cycle-in-the-dihedral-and-cubic-mother.md#word-cancellation-on-the-incidence-tree).
Indeed the products telescope since $P^{-1}i$ and $Q^{-1}i$
have the same $u$ value. Use the inverse orders and invert
the letters to integrate in the other direction. Thus the
condition on $z$ is equivalent to the full positive test.

## No loss for varying the coefficients

In the [Hamiltonian construction](one-hamiltonian-cycle-in-the-dihedral-and-cubic-mother.md#the-tree-may-always-be-a-path)
one can recover the **entire rooted input** from the unnumbered
Klein action. This works for arbitrary three-bank passes, with
any root $i_*$. In the notation there, the action gives $F,T$
and the matching $D=L E$ on the two complementary supports.
Start at the unique singleton of $F$, the slot $a_{i_*}$.
The $D$ step lands at $b_{\pi i_*}$. Every arrival at a
four-cycle is at its $b$ slot. Read the four slots in the order
$b,v,u,a$ and follow $D$ from $a$ to the next $b$. The first
triple gives $b,v,u$ of the starting name and closes the order
$\pi$. Thus the $L$ edges are recovered without choosing a
transversal or recording any marks. The matching $T$ now reads
$g,f$ at the respective $a,b$ slots. Inverting the Hamiltonian
substitution gives the entire three-bank input up to rooted
simultaneous conjugacy.

It follows that the number of rooted simultaneous classes of
all three-bank passes of degree $m$ is at most $48 S_{8m}$ by
the [balanced Klein action bound](three-equivalent-square-presentations-in-the-flag-mother.md).
Likewise for the
[test without a full-cycle restriction](dropping-the-full-cycle-by-splitting-the-action-over-two-blocks.md)
the rooted bound is $48 S_{16m}$. Take the lifted root in block
zero. The full cycle alternates blocks, so that block and the
other one are intrinsically distinguished by parity from the
root. The swapping generator registers the two copies. The
two-block inverse recovers the original rooted input.

For (1) the three-bank record gives $B=P$, $J=E$, $H=P^{-1}Q$.
The fixed point of $J$ and the full order $H J$ give the exact
numerical names. Finally $G=B^{-1}J B$. This proves (2).

## The substitution on a path

Contract each $H$ orbit to a vertex. Its $k+1$ vertices form
a path under the $J$ pairs. The path differences $u_i u_{J i}^{-1}$
are exactly the signed letters. Each right side of (1) reduces
to the word along the unique path between the vertices of $i$
and $G i$. This follows by telescoping the same differences.
The projected $G$ edges form one path, possibly an isolated
vertex, and a collection of cycles including loops and double
edges. Indeed the two fixed points of $G,H$ give the two
missing incidences in a graph otherwise of degree two.

If there are $b$ such cycles, the subgroup generated by the
right sides in the free group on the $k$ letters is a free
factor of rank $k-b$. Delete one edge per cycle. All other
differences are generated by the forest differences by telescoping.
Extend the forest to a tree on the same vertices. Its differences
form a basis by integrating from the pinned vertex, exactly as
for the original path. In particular if $G,H$ generate a transitive
group, (1) is the quotient by identifying a free basis with a
signed permutation of another free basis.

[Ordered word, interval, rooted inverse and rank checks](verify_noncrossing_intervals.py).
