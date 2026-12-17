# A factorial full-root family with one height per clock cycle

In the [fifteen-square table](a-square-root-retained-by-a-fifteen-square-fission.md) replace the middle port of square 14 by \(13_K\). The row is now \(13_{iK}=0_i\), where \(0_i\) on the right is ordinary letter number zero. All address permutations in this note act on the right. Use \(B=1\). Set \(h_i=0_i\), and let \(z_i\) denote ordinary letter number one. Row 0 gives \(13_i=h_i\), so the new row makes \(h_i\) constant on cycles of \(K\). The previous unit rows give \(3_i=7_i=1_G\), and the remaining substitutions give
\[
 11_i=h_{iA}^{-1},\quad 4_i=10_i=h_{iA},\quad
 8_i=z_i,\quad 9_i=z_i^{-1},\quad 5_i=12_i=z_i,\quad
 6_i=h_i z_i,\quad 2_i=h_{iA}z_i^{-1}.
\]
In row 2 the matching left factors \(h_{iA}\) cancel. The exact remaining group is
\[
       \langle z_i,h_i\mid h_{iK}=h_i,\quad
                         z_i^{-1}=h_{iD}z_{iD}\rangle .
\]

## The planar returns

On each separate cut side, all components of the base are trees except one unicyclic component. Its exposed ports occur on one side of the cycle, so every lifted component is planar and has all its ports on a single face. There are two base joint components, and the isolated square has trivial monodromy. Write \(E=D^{-1}A\) and assume \(EK=KE\). Tracing the joint table by the first-return conventions of the fifteen-square verifier gives the subgroup of its main component
\[
                     \langle K,E K^{-1}E^{-1},E K D^2\rangle .
\]
Before commuting \(E,K\), the nontrivial cycle words on the first cut rotation, second cut rotation, and two-step face rotation are respectively
\[
             (K^{-1}),\qquad (),\qquad
                (E K D^2K^{-1},\ K,\ D^{-1}A^{-1})
\]
up to cyclic conjugation. The first two base cycle counts are both 14 and the third is 5, on 29 ports. The main base component is planar. Put \(F=EKD^2\) and assume \(F\) is a full cycle. The main component lifts transitively. The third-cycle words have types \(FK^{-1},K,(ED^2)^{-1}\), and \(ED^2=K^{-1}F\). Thus the total defect above the base sphere is
\[
                       2|K|+2|FK^{-1}|,\qquad |p|=n-c(p).
\]
The chart is planar if and only if \(|K|+|FK^{-1}|=n-1\). In particular \(K\) may be a noncrossing matching in the numerical \(F\)-order.

## Counting the full roots

On \(n=2b+1\) sites take \(F\) in ascending order, \(K=(0\ 1)(2\ 3)\cdots(2b-2\ 2b-1)\), with \(2b\) fixed. For any \(\pi\in S_b\) put
\[
   V(2i+r)=2\pi(i)+r\quad (r=0,1),\qquad V(2b)=2b,\qquad
   X=VF,\quad E=V^{-1}K .
\]
The exceptional site inserts one subdivision into an orbit of \(X\). After suppressing it, the two-step map on even sites is \(i\mapsto\pi^2(i)+1\bmod b\). Hence \(X\) is a full cycle whenever this latter map is full. Put \(D=X^{b+1}\) and \(A=DE\). Then \(D\) is full, \(D^2=X\), and \(EKD^2=F\) as required.

This works for every involution \(\pi\). There is a larger stock at odd \(b\ge3\). Require \(\pi\) itself to be full and its square times the fixed \(b\)-cycle to be full. Squaring is a bijection on the full cycles at odd degree. There are exactly \(2(b-1)!/(b+1)\) such permutations by the [full-cycle product count](closing-joint-arrays-of-cyclic-orders-at-one-station.md). The role-marked ordinary incidence recovers all four phased occurrences through the fixed unphased connecting paths from the original table. Thus it recovers \(E,F,V\), and the fixed \(F\)-order and its origin read \(\pi\). Passing to unmarked linear-size tables costs at most \(\exp(O(b))\).

In this stock the actual group is free of rank \(b+1\). Start at the fixed \(K\)-site \(j=2b\) and proceed once around the full \(D\)-cycle. Each step before returning to \(j\) eliminates its new \(z\)-letter by \(z_{iD}=h_{iD}^{-1}z_i^{-1}\). The last row eliminates \(h_j\), which occurs just there. This leaves the rooted \(z_j\) and one free height per \(K\)-pair. Killing all the heights gives exactly \(C_2\) since \(n\) is odd. There is a selective substitution with exactly this group: on one sheet per \(K\)-cycle revert the new middle slot in row 14 to a port. The other slots identify every height on that cycle with the height set to one by the reverted row. That substitution changes the planar-return test, which must then be checked again. The factorial count above is for the unbroken height clock and does not assert planarity after pinning.

[Literal permutation and presentation verifier](verify_hidden_full_root_height_clock.py)
