# Ternary products in the moving braid

Use right-action words in the [two-permutation transfer](two-permutations-and-the-moving-braid-relator.md). Put \(a=xy, b=xyx\), so \(x=a^{-1}b,y=b^{-1}a^2\). Suppose the permutation \(a\) satisfies \(a^3=1\). The comparison rotations become \(P=ba^{-1},Q=ab\), with \(PQ=b^2\). Consequently over a named connected planar comparison, the inverses are exactly its face-rotation square roots \(b\) for which \(a=Qb^{-1}\) has order dividing three. A root with all cycles odd is determined by its square. Only its exchanges of equal-length face cycles can carry independent registrations.

On a connected planar comparison the native group has the exact presentation
\[
                 e_{ib}=e_{ia^2}e_{ia}\qquad(i\text{ a site}).
\]
Indeed the triangular rows say \(e_q=e_{qy}e_{qx^{-1}}\); substitute \(q=ib\). A real character has values \(v_{ib}=v_{ia^2}+v_{ia}\). On each triple the right-side operator has eigenvalue 2 on constants and \(-1\) on its sum-zero plane. It doubles each fixed-site coordinate. Since \(b\) preserves norm, every triple sum and every fixed-site coordinate vanish, and \(v_{ib}=-v_i\). Conversely these conditions are sufficient. They give the rational first Betti number as the dimension of the alternating values on even \(b\)-cycles satisfying those local linear constraints.

For example, on nine sites take \(a=(0\ 1\ 2)(3\ 4\ 5)(6\ 7\ 8)\) and \(b=(0\ 3\ 1\ 4\ 8)(2\ 6)(5\ 7)\). The comparison is connected and planar. Every arrow of \(b\) joins different triples. The checker reduces the signed group to a one-generator group with abelianization \(C_3\), which proves the entire group is \(C_3\).

## Two free registers and their planar inventory

Suppose \(a\) has \(t\) triples and no singleton. In each triple choose one \(b\)-arrow joining two distinct sites of the triple. Name it \(2_i\to0_i\); the remaining site is \(1_i\). Each triple can independently have the cyclic order \((0_i,1_i,2_i)\) or its reverse. Apart from the prescribed arrows, \(b\) is an arbitrary bijection from the \(0,1\) sites onto the \(1,2\) sites. Write \(s\) for the permutation of the \(2t\) source sites given by \(xs=1_j\) if \(xb=1_j\), and \(xs=0_j\) if \(xb=2_j\).

The row at \(2_i\) kills \(e_{1_i}\) by cancellation. Write \(h_i=e_{2_i}\). The row at \(0_i\) now says \(e_{0_i b}=h_i\); at \(1_i\) it eliminates \(e_{0_i}\) in favour of the \(h\)'s, in either orientation. Thus the entire group is free, one generator per cycle of \(s\) consisting wholly of zero sites. In particular the construction with \(0_i b=1_{\sigma i}\), \(1_i b=2_{\pi i}\) kills every generator for arbitrary independent \(\sigma,\pi\) whenever its comparison passes the planar test.

Let \(t_+,t_-\) swap the sites \(0_i,1_i\) in their respective orientation classes, and \(t_0=t_+t_-\). Directly suppressing the site \(2_i\) gives
\[
 c(P)=\#\{+\}+c(st_+),\qquad c(Q)=\#\{-\}+c(st_-).
\]
For example at a positive triple \(2_i\) is fixed in \(ba^{-1}\), and an incoming \(b\)-arrow at \(1_i,2_i\) continues to \(0_i,1_i\) respectively. At a negative triple \(2_i\to1_i\) in \(ba^{-1}\) and suppressing it leaves the assignment of \(s\). Interchanging signs treats \(ba\), which has the same cycle count as \(Q\). The map \((st_+,t_0)\) is connected: its orbits are those of \(s,t_0\) since \(t_+\) preserves each such orbit and the same argument works backwards. The latter orbits are sites of the original triples connected by \(b\)-arrows. Let \(g\) be its genus, so \(c(st_+)+c(st_-)=t+2-2g\).

Each \(s\)-cycle \(D\) gives one \(b\)-cycle after reinserting the \(2_i\)'s. Its parity is that of the number \(o(D)\) of one sites in \(D\), since a zero site contributes two steps. Comparison planarity then gives
\[
         t+2g=c(b^2)=\sum_D\big(1+\mathbf1_{o(D)\ {\rm even}}\big).
\]
Finiteness of the free group requires every \(o(D)\ge1\), so each summand is at most \(o(D)\). Their total is \(t\), forcing \(g=0\). Thus this entire sector has at most exponentially many finite inputs: encode the planar map \((st_+,t_0)\), the choice of zero end on each edge and its sign. This recovers \(s,b,a\) up to simultaneous relabelling. A choice among several available internal arrows can only increase this upper count.

The [checker](verify_ternary_braid_pivots.py) verifies the counting identities and the exact nine-site native group.
