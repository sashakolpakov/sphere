# An arbitrary trivalent permutation in the five-point lifts

Use the [five-point quotient](branching-over-the-five-point-opposite-cycle-quotient.md) of the positive word model in the index-48 subgroup of $\Gamma=A_4*_{C_3}S_3$. The fibre now has $d=3n$ names. Let $W$ be **any** product of $n$ disjoint triples and $J$ **any** involution, including fixed points. Put
$$
 A=JW,\qquad D=JW^2,\qquad J'=\eta^{-1}J\eta.
$$
The returning permutations $\eta,\gamma$ are arbitrary with $|\eta|=|\gamma|=e$, where $|X|=d-c(X)$. Products are in traversal order. Use the same five-position lift with
$$
 H=W^{-1}\eta W,\quad E=J\gamma W,\quad
 U_i=(1,1,H,1,1),\quad V_i=(W^{-1},W,W^{-1}A,W,WE).
$$
These are the transports over $u=(0\,2)(1\,3\,4)$ and $v=(0\,1)(2\,3\,4)$ in source order. Thus there are $5d$ sites. As before put $F=V^{-1}UV$ and require $\langle U,F\rangle$ transitive and $2c(U)+c(UF^{-1})=5d+2$. Require full binary rank of the positive words. Both restrictions hold for normally generating connected inputs in the common full-cycle comparison.

Let $\operatorname{orb}$ count joint orbits. Set
$$
 o=\operatorname{orb}(W,J),\qquad
 h=\operatorname{orb}(W,J'),\qquad
 l=\operatorname{orb}(W,J,J'),\qquad
 \beta=n-o-h+l .
$$
Make a bipartite graph joining the first two sets of orbits by their shared $W$-triples. It has $l$ components and cycle rank $\beta$.

**Theorem.** Both permutation pairs $(W,J),(W,J')$ are plane on all their orbits. The total number of simultaneous conjugacy classes of $(W,J,\eta,\gamma)$ at fixed $n,\beta$ obeys
$$
                              C^n\,\beta!                              \tag{1}
$$
as an upper bound with an absolute constant $C$. This remains true with all choices of the full-cycle extension $P,K$. In particular the bound is exponential if $\beta=O(n/\log(n+1))$. The proof locates the $\beta$ independent cycles on the actual fibre and gives a further nonabelian quotient when the positive words normally generate.

## The first two inequalities

From the five positions, after eliminating the $x$ names we get
$$
 y_i=y_{i\eta},\qquad
         \prod_{i\text{ along a }\gamma\text{ cycle}}r_i=1,
              \qquad r_i=y_i^{-1}y_{iA}y_{iD}.
$$
Indeed the second $V$ cycle starts at $iW$ over 2 and visits $iA,iD$ over 3 and 4 before returning to $i\gamma W$ over 2. For $F$ the transports from 1 to 3 and back are $A,A^{-1}\eta$. The other three transports in order from 0 to 4 to 2 to 0 are $1,E,E^{-1}$. Put
$$
 B=\eta W\eta^{-1}J,\qquad \rho=J\eta J\gamma,\qquad
 h_0=\operatorname{orb}(W,J,\eta).
$$
Then the three terms of $c(UF^{-1})$ are $c(A),c(HE),c(E^{-1}\eta^{-1}A)$, with the last two equal to $c(B\rho),c(\rho)$. Thus
$$
                 2=c(A)-2e+c(B\rho)-|\rho| .
$$

Write $p=|J|$, and $r=p-n+o$. The permutation Euler inequalities and the transposition joins across the $h_0$ orbits give
$$
       c(A)\le p-n+2o,\qquad c(B)\le p-n+2h,\qquad
       c(B\rho)-|\rho|\le c(B)-2(h_0-1).
$$
Here $B$ is conjugate to $WJ'$ and $\langle W,J,\eta,\rho\rangle$ is transitive by the transports. Consequently
$$
                              e-r\le h-h_0 .                          \tag{2}
$$

Take the real row span $R$ of the exponent vectors of the separate $r_i$ before identifying any names. Its orthogonal complement consists exactly of the functions $z$ with
$$
                 z(iJ)=-z(i),\qquad
                 z(i)+z(iW)+z(iW^2)=0.
$$
Indeed the raw equations read $z(iJ)=z(iW)+z(iW^2)$. On a triple the sum of squares of the three right sides exceeds the sum of squares of the three entries by their squared sum. Summing over all triples proves the claim. These are the real flows on the graph of $W$-triples with edges the transpositions of $J$, so $\dim R^\perp=r$, including loops and isolated vertices.

Project $R$ by summing coordinates on each $\eta$ cycle. This has full rank $d-e$ by the binary rank hypothesis on the joined rows, which implies full real rank by an odd minor. The kernel on $R$ has dimension $e-r$.

For a permutation $a$ let $P_a$ be the subspace of functions constant on its cycles. If $f\in P_W\cap P_{J'}$ then $f$ and $f\circ\eta$ both lie in $R$. The former is constant on each triple, the latter on each $J$ pair. Thus $f-f\circ\eta$ lies in this projection kernel. The difference map has image dimension $h-h_0$.

This proves equality in (2) and in all three preceding permutation bounds. In particular both claimed pairs are plane, and every vector in the projection kernel arises from such a difference.

## The forest and the signed rotations

Put $v_*=\operatorname{orb}(J,J')$ and $t=\operatorname{orb}(J,\eta)$. Apply the same difference map to $f\in P_J\cap P_{J'}$. Its difference also lies in the projection kernel, hence
$$
                     f=b+a,\qquad b\in P_W\cap P_{J'},\quad a\in P_\eta.
$$
Since $a$ is $J'$-invariant and $\eta$-invariant, it is $J$-invariant too. Therefore $b$ is $J$-invariant. Taking dimensions gives
$$
                              v_*=l+t-h_0 .                           \tag{3}
$$
In permutation terms the $v_*$ alternating paths and circles of $(J,J')$ join the $l$ components of $(W,J,J')$ to the $t$ components of $(J,\eta)$. This incidence graph is a forest because it has $h_0$ components.

Use the [signed rotations](branching-over-the-five-point-opposite-cycle-quotient.md#recovering-the-permutations) with vertex permutation $\eta$, a twisted edge for each transposition of $J$ and a leaf for each of its $q=d-2p$ fixed points. There are $q$ alternating paths of $(J,J')$ including isolated points. The other $v_*-q$ orbits are circles, each giving a face. Let $b$ be the number of the $t$ components with no leaves. Each of the other $t-b$ components has an additional face meeting a leaf. Thus
$$
  2t\ \ge\ (d-e)-p+(v_*-q)+(t-b)
          =2t+\beta-b .
$$

For the reverse inequality take binary functions constant on each leafless component and zero elsewhere. Each is constant across $J$ and $J'$ pairs and vanishes at both types of fixed point. Its triple sums are therefore a binary cycle in the bipartite graph defining $\beta$. Indeed around a vertex on either side, adding those triple sums counts each paired value twice. This map to the cycle space is injective. Vanishing of the triple sums makes the function a solution of the raw equations modulo two, and it is already constant along $\eta$. The joined equations have full rank. This proves
$$
                            b=\beta .
$$
Consequently every signed rotation above is plane, and every component with leaves has just one face meeting them.

## The remaining choices

Together, $(W,J,J')$ is determined by its two lists of plane components and the identifications of the triples in the first list with those in the second, respecting $W$. Retain a spanning forest of the bipartite graph on those components. Transmit the rooted plane maps in a rooted traversal of the forest. At each vertex indicate which triples are used in the forest and the incoming one if present. A root dart orders its entire component by deterministic traversal, so child attachments have a known order. There are at most three shifts on a matched triple. In both lists together this costs $O(n)$ bits. The $\beta$ remaining triples in each list can be matched in $\beta!$ ways with at most $3^\beta$ shifts.

Attach the signed rotations by (3). Their overlaps are alternating paths and circles, with at most twice the number of sites in each as identification cost. The incidence graph for $(B,\rho)$ and the $h_0$ components is a tree by equality in the transposition bound, exactly as in the [five-point proof](branching-over-the-five-point-opposite-cycle-quotient.md#recovering-the-permutations). The overlaps there are $B$-cycles. These two forest readings take only $O(n)$ further bits and give $\eta,\rho$, hence $\gamma$. The full-cycle extension costs at most $4^{5d}$ choices. This proves (1).

## A nonabelian quotient on precisely the cycle rank

There is a generator $z_T$ for each of the $\beta$ leafless $(\eta,J)$ components. Assign opposite signs to its two vertex classes. This is possible because its signed rotation is plane and all its edges are twisted. Explicitly, straighten every tree edge by reversing the rotation at one end as needed. Every extra edge must then be untwisted by the one-vertex Euler argument. The vertices whose rotations were reversed form one of the two classes.

Put $s_i=z_T^{\pm1}$ according to the sign at the $\eta$-cycle of $i$ in a leafless component, and $s_i=1$ on every other component. Then $s_{i\eta}=s_i$ and $s_{iJ}=s_i^{-1}$. Under $y_i\mapsto s_i$ the unjoined word $r_{jJ}$ goes to
$$
                             s_j s_{jW} s_{jW^2}.
$$
Thus the actual positive group surjects onto the group with these $\beta$ generators and one such triangular relation per $W$-triple. Each generator occurs in the image, and cyclic shifts of each relation suffice. On any pass these triangular words normally generate. The binary column vectors of this smaller system are the cycle basis just proved, with at most $3n$ occurrences in total. The argument needs no commutation of the assigned letters.

[Permutation and word verifier](verify_trivalent_five_point_lifts.py)
