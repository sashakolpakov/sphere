# Decoding arbitrary six-index contacts in the four-block mother

Use the [four-block family](oriented-triple-registrations-in-the-positive-klein-cube.md#a-four-block-family-with-an-explicit-reduction-to-one-letter-per-fibre-index).
Write $m=3t+1$ and let $S$ consist of $t$ triples and a fixed index
$o$. Write $J=S^{-1}$, $B=HJ$ and
$$
                         L=A J A H J H J.
$$
We study the separate cycle counts
$$
             c(A)+c(H)=4t+2,\qquad c(L)=t+1.                \tag{1}
$$
Assume the action is transitive as in that family. In particular
$\langle A,H,S\rangle$ is transitive. For the group test put
$$
 b'_i=p_{A^{-1}i}^{-1}p_i p_{S i},\qquad
             \ell_i=b'_{S i},\qquad r_i=p_i b'_i .
$$
The relations are exactly $\ell_i r_{H i}=1$, by reindexing the
four-block words. A group of order three has no nonzero binary
solution. The counting argument uses just this weaker condition.

## One insertion in any host

Add six indices numbered $0,\ldots,5$ disjoint from the host. On
them use
$$
          S=(0\,1\,2)(3\,4\,5),\qquad
          A=(2\,3),\qquad H=(0\,5\,2).
$$
Insert index 4 into any host $H$ arrow $j\to H j$, replacing it by
$j\to4\to H j$. The group is unchanged, with unique extension of
the six new letters.

Indeed, for $p_0,\ldots,p_5=a,b,c,d,e,f$, the lists are
$$
\begin{aligned}
 \ell&=(c,d^{-1}ca,b,f,d,c^{-1}de),\\
 r&=(ab,bc,cd^{-1}ca,dc^{-1}de,ef,fd).
\end{aligned}
$$
The five unchanged rows at $0,1,2,3,5$ give successively
$f=c^{-1}d^{-1}$, $d=cabc$, $a=b^{-2}$, $e=d^{-1}c^2$ and
$c^2d^{-1}cb^{-2}=1$. Since $d=cb^{-1}c$, the last equation forces
$c=b$. These reversible steps give
$$
            (a,b,c,d,e,f)=(b^{-2},b,b,b,b,b^{-2}),
                \qquad \ell_4=b,\quad r_4=b^{-1}.
$$
The two new connecting rows say $b=\ell_j$ and $b r_{Hj}=1$ with
the old $Hj$, proving the assertion over every group.

Transitivity persists. In the four-block test one can use $JHS$
in place of $B^2J=H(JHS)$. The insertion subdivides one arrow
each of $H,JHS$ and the four local permutations already connect
the six indices. The first count of (1) increases by eight, as
required. The second increases by two exactly when the host indices
$$
                      S j,\quad S H^{-1} S j
$$
are on the same old $L$ cycle. In fact in the disjoint union the
new $L$ cycles are $(0\,3),(1\,2\,4\,5)$. Putting $\sigma=(j\,4)$,
the change $H\mapsto H\sigma$ right-multiplies $L$ by
$$
        (J H J)^{-1}\sigma(J H J)\ \cdot\ J^{-1}\sigma J .
$$
These swaps use slots $1,5$ respectively in the second new cycle.
One joins a host cycle to that cycle. The other splits the joined
cycle or joins it to a second host cycle, giving the stated test.

## Count with all contacts allowed

Partition the triples of $S$ into singletons and pairs, called
packets. Choose $A_0,H_0$ acting within packets and fixing $o$.
Write $|P|=m-c(P)$. In each packet of $k=1,2$ triples impose the
following conditions locally.

* $|A_0|+|H_0|=k$, and $\langle S,A_0,H_0\rangle$ connects that
  packet.
* Draw the transpositions in shortest factorizations of $A_0,H_0$
  as edges on its $3k$ indices. Add also the $S$ images of the
  $A_0$ edges and the $J$ images of the $H_0$ edges. The resulting
  $2k$ edges form a forest, counting multiplicities.

For instance, on the six indices above one can take $A_0=1$ and
$H_0=(0\,5\,2)$ or $(0\,3)(1\,5)$. On one triple a single
transposition in either permutation works.

Allow **arbitrary permutations on all the indices** in
$$
          A=A_0 P,\qquad H=H_0 Q,\qquad |P|+|Q|=t+2g .
$$
Here $g\ge0$ is an integer by (1), the triangle inequality and
parity. Up to simultaneous renaming, the number passing (1),
transitivity and the binary test with this parameter is at most
$$
                             K^m (4g)!                         \tag{2}
$$
for an absolute $K$. Packet choices need not be fixed in advance.
In particular this is exponential for $g=O(m/\log(2m))$. At
$g=0$ the local permutations are prefixes of the actual permutations,
meaning $|A|=|A_0|+|P|$ and $|H|=|H_0|+|Q|$. This includes the
[six-index insertions](permuting-six-index-extensions-in-the-klein-mother.md)
with arbitrary permutations of the links starting with $o$, and
allows the contacts to move at both occurrences of both permutations.

### Two copies of each rotation

Use four slots $U_i,V_i,q_i,D_i$ per index, for the first and
second $P$ and the first and second $Q$ in traversal order. Let
$\pi$ act as $P,P,Q,Q$ on these copies. Define $\tau$ by
$$
 U_i\mapsto V_{J A_0 i},\qquad V_i\mapsto q_{J A_0 i},\qquad
 q_i\mapsto D_{J H_0 i},\qquad D_i\mapsto U_{H_0 i}.
$$
The first return of $\tau\pi$ to $q$ is $J L S$, so
$c(\tau\pi)=c(L)$. At identity local permutations the cycles are
$$
                  (U_i,V_{J i},q_{S i},D_i).                  \tag{3}
$$
Passing to $\tau$ right-multiplies by the two copies each of
$A_0,H_0$. The corresponding swaps of slots in (3) join exactly
the pairs of initial cycles specified by the forest. As each
swap joins two different current cycles, the resulting cycles
consist of whole initial cycles. There is one per singleton
packet, two per paired packet and one at $o$. Hence
$c(\tau)=t+1$. With $H_0=(0\,5\,2)$ on a pair, one of its cycles
is $(U_3,V_5,q_4,D_3)$ and the other uses all twenty remaining
slots.

### The binary test

Let $w_i$ be any binary colors of the initial cycles (3) that
are constant after the joins to $\tau$ cycles. The two colors at
the $P$ slots of $i$ are $w_i,w_{S i}$, and at its $Q$ slots
they are $w_{J i},w_i$. Write
$$
              x_i=w_i+w_{S i},\qquad y_i=w_{J i}+w_i.
$$
The joins make $x$ constant on $A_0$ cycles and $y$ constant on
$H_0$ cycles. If $x$ is also constant on $P$ cycles and $y$
on $Q$ cycles, then $p_i=x_i$ solves the group equations additively
over $\mathbf F_2$. In fact $b'_i=x_{S i}$, and both $\ell_i$
and $r_i$ equal $y_i$, which is $H$-invariant. Thus $x=0$.
Consequently $w$ is $S$-invariant and, by the joins, invariant
under $A_0,H_0$. It is constant throughout each packet.

Taking colors constant on the $\langle\tau,\pi\rangle$ orbits
meets these conditions, and then $w$ is invariant under $P,Q$
as well. Transitivity of $\langle A,H,S\rangle$ forces one
color, proving transitivity of $\tau,\pi$. Their cycle defect is
$$
 4m+2-c(\tau)-c(\pi)-c(\tau\pi)
  =4m+2-2(t+1)-2(c(P)+c(Q))=4g.
$$
The [ordered permutation pair bound](six-occurrences-in-the-index-six-cubic-subgroup.md#using-the-cyclic-orders-at-the-joint-vertices)
gives $K_1^m(4g)!$ possibilities for $\tau,\pi$ up to renaming.

### Recovering which two cycles belong together

Mark the slots with their packet type, local positions and roles.
Each type uses at most six indices, so these markings cost only
exponentially many choices. They give all information except
which two $\tau$ cycles form each paired packet. In particular
a slot whose two visits lie on the same $\tau$ cycle already has
a known mate. The mate involution exchanges $U_i,V_i$ and
$q_i,D_i$ and commutes with $\pi$. A known mate therefore forces
all mates on its $\pi$ cycle. If even one mate joins two different
$\tau$ cycles, it identifies that entire packet and hence all
its mates. Use these two rules until they stop.

Suppose some paired packets remain unidentified. In each such
packet color one $\tau$ cycle zero and the other one, and color
all other slots zero. Now $x$ indicates exactly the $P$ slots with
unknown mate, and $y$ does the same for $Q$. Indeed mates within
a cycle were known initially, and a single known mate between
the two cycles would have identified the whole packet. Closure
under $\pi$ makes these indicators invariant under the required
permutations. The binary test forces the colors constant in each
packet, a contradiction. Thus no packet assignment needs to be
sent. The recovered packet labels and $\pi$ give $S,A,H$ and
prove (2).

### Scope

This argument requires an admissible local choice with small $g$
to give an exponential bound. It does not provide such a choice
for arbitrary $A,H$. If several triples are grouped in larger
pieces with three or more unregistered cycles, the binary coloring
used at the end would require every unknown pair to have opposite
colors. It need not exist on an odd circuit. Nor would a single
crossing mate automatically identify a larger piece.

[Checks of the group substitutions, rotations and recovery](verify_arbitrary_six_index_contacts.py)
