# Square roots of a clock shift in two hub rotations

A nonclock variable rotation can carry a factorial matching at linear physical cost. For $n\ge3$ use names $z,h,q_t,x_t$ for $t\in\mathbb Z/n$ (with $z,h$ shared), and take the rows
\[
                  B_t=(z,q_t,x_t,q_{s(t)}),\qquad X_t=(h,x_t)
\]
for a permutation $s$. In the variable rotation of $z$ fix the order of the $B$ sites to be $R=(0\,1\cdots n-1)$. The $6n$-column array is native for a choice of $h$ rotation exactly when
\[
                            s^2=R^d
\]
for some $d$. A single additional unary $z$ row always fits. Adding both unary rows $(z),(h)$ fits exactly when $d=0$, with synchronized insertion gaps.

A marked origin at $z$, the two row roles, and the direction of the $z$ rotation read the labelled $s$ itself: the next letter following its $t$th marked $z$ occurrence names $q_t$, and the final letter in that same row names $q_{s(t)}$. Thus the root count below is realized by the physical arrays and does not require a numerical address on every site. In particular for even $n$ there are $(n-1)!!$ fixed-point-free involutions with both unary pins. These have group $F_{n/2}$, so this count alone supplies no spheres.

## The two synchronized orders and the group

In the plane turn graph one component consists of the internally disjoint paths
\[
              O_z\,-\,I_{q_t}\,-\,O_{x_{s^{-1}(t)}}\,-\,I_h .
\]
The other consists of paths $O_h-I_{x_u}-O_{q_u}-I_z$. The path starting at $X_u$ terminates at the $B_{s^{-1}(u)}$ occurrence of $I_z$. All internal rotations are bivalent. Paths between two poles in a plane embedding meet them in opposite circular orders; the incoming variable rotation already has its orientation reversed. Thus the circular variable order at $h$ must be $s^{-1}R s$ by the first component, and its image under another application of $s^{-1}$ must be $R$ by the second. Conversely these orders give plane embeddings of both components. The centralizer of the full cycle $R$ consists of its powers. [Native rotation criterion](projecting-chord-relations-along-a-spanning-tree-of-pins.md#local-version-at-a-singleton-relator)

A unary $z$ row joins the components across a bridge and can be inserted at any chosen $z$ gap at both poles. If a unary $h$ row is added as well, each of its endpoints must be in the face of its component already used by the bridge. The gap specified at $z$ is transported to $h$ through each bundle. The two prescribed $h$ gaps agree precisely when their round-trip permutation $s^{-2}$ fixes the chosen oriented gap. A nonidentity power of $R$ fixes no oriented gap. For $s^2=1$ the unique transported gap works; the two components and both joins then form an ordinary plane embedding.

With just $z=1$, the $X_t$ eliminate $x_t=h^{-1}$, and the $B_t$ give $q_{s(t)}=h q_t^{-1}$. For an even $s$-cycle of length $2k$ this identifies all its names in terms of one $a$ and imposes $[h^k,a]=1$. For an odd cycle of length $2k+1$, it gives $q h^k q=h^{k+1}$, equivalently $a^2=h^{2k+1}$ for $a=q h^k$. The cycles have no other common name than $h$. With both unary pins the group is a free product of one infinite cyclic factor per even $s$-cycle and one cyclic factor of order two per odd cycle. All these calculations use the nonabelian words.

## Regular representatives and short additional rows

Put $H=\gcd(n,d)$ and $l=n/H$. A square root commutes with $R^d$, hence pairs or fixes its $H$ residue cycles, each of length $l$. For each paired pair of cycles there are $l$ phase choices for the root map in the first direction and the second direction is then forced. This produces an $s$-cycle of length $2l$. On a single fixed cycle an internal square root exists exactly for odd $l$, when it is unique. Consequently the number with exactly $e$ pairs is
\[
             \frac{H!}{(H-2e)!\,2^e e!}\,l^e ,
\]
provided $H=2e$ or $l$ is odd. These orbit representatives repeat at regularly spaced clock positions. Their number alone does not implement independent kills.

There is a necessary local test for repairs which keep the displayed turns and rotations. A new turn drawn between interiors of paths in one of the two components can touch only equal or neighboring paths: these are the only ones incident to a common face. Index paths of the first component by their $B$ start at $O_z$, and of the second by their $B$ end at $I_z$. A new row containing a consecutive stretch $q_t x_u q_j$ therefore requires
\[
              s^{-1}(u)=R^\epsilon s^{-1}(t),\qquad
              j=R^\delta s(u),\qquad \epsilon,\delta\in\{-1,0,1\}.
\]
Substitution gives $j=R^{\delta+\epsilon}s(t)$. The same two turns in a $q_t x_u$ bigon have $j=t$. Such a bigon can occur only when the paired residue classes of $t$ and $s(t)$ are at circular distance at most two modulo $H$, even if $l$ is large. This is a necessary condition; it does not assert joint compatibility of extra rows.

Once the two bundles are connected by a bridge, each whole bundle occupies a single face of the other in the embedding after erasing the extra turns. An additional direct edge crossing between the interiors of their paths must attach to the two bounding strands of those faces. In particular, additional direct unary $q$ pins can hit at most two track labels in either component, irrespective of the number of regularly spaced representatives. The test allows other repairs that change the old rows, pole pairing, or permutation sites.

The [permutation and plane-rotation check](verify_square_root_hub_clocks.py) enumerates every permutation on three through seven slots. It tests the unpinned criterion, every possible second-pin gap with the first gap fixed, the root count for each shift, and the two-turn locality identity.
