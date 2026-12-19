# Double quadrangulations and the two wheel pairing systems

Use the [connected-pair matching presentation](a-universal-order-three-conjugator-with-one-fixed-site.md#connecting-the-three-pairs-with-no-new-sites). Write $C$ for the matching of $n=2e$ sites and $A,B$ for the two fixed rotations. There are potentials $a,b$ on their respective cycles, one root potential of each kind set to one. Each matched pair requires $a_i b_i=a_{Ci} b_{Ci}$. The two root vertices may be chosen independently: the common left rescaling of all $a$'s and common right rescaling of all $b$'s put any specified two potentials at one, with an inverse change of gauge.

If the fixed connected plane bipartite graph $(A,B^{-1})$ is simple, with at least three vertices, all its faces have length at least four. A two-step face in a simple connected plane bipartite graph would have to be the lone bridge in the one-edge component. Hence $c(A)+c(B)\ge e+2$ by Euler. Finite abelianization gives the opposite inequality by the $e$ matched rows. Thus every face is a quadrangle and $T=AB^{-1}$ is a fixed-point-free involution. This makes $(A,T)$ a plane map with $B=TA$ on its face cycles. The original bipartite graph is its vertex-face incidence graph with one site per corner. When $(AC,BC)$ is also a simple connected plane pair it has the same face permutation $T$ and is a quadrangulation too.

## The square test on opposite corners

Use one letter $d_i=d_{Ci}$ per $C$-pair and pin $d_j=1$ at the original common root corner $j$. The native group has just the face equations
$$
                d_i d_{A^{-1}Ti}^{-1} d_{Ti} d_{A^{-1}i}^{-1}=1
                                 \qquad(i\bmod T).                \tag{1}
$$
Indeed $d_i=a_i b_i$ is an oriented transport from an $A$ vertex to a $B$ vertex. Such transports admit vertex potentials precisely when their words on closed walks are trivial. In a connected plane map it suffices to use its face boundaries: contracting a spanning tree leaves a dual tree of faces, along which the closed walks reduce. A face here goes from $i$ through $B^{-1}i$, $Ti$, $B^{-1}Ti$, giving (1). The vertex gauge and the pin recover exactly the based potentials. Assigning a constant bit to each orbit of $C,T,A^{-1}TA$ satisfies (1), so binary first homology has dimension at least $o(C,T,A^{-1}TA)-1$.

## A wheel with separated hub partners

Fix $c=(0,1,\ldots,k-1)$, $k\ge3$. Use a wheel with central vertex $O$, rim vertices $R_i$, triangular faces $F_i$ and outer face $\infty$. The four corners per index are
$$
 X_i=(O,F_i),\quad Y_i=(R_i,\infty),\quad
 U_i=(R_i,F_i),\quad V_i=(R_i,F_{c^{-1}i}).
$$
Take the $A$ cycle on $X$ in $c$ order and one $(V_i,Y_i,U_i)$ per rim vertex. Take the $B$ cycle on $Y$ in $c$ order and one $(X_i,V_{ci},U_i)$ per triangular face.

Suppose both comparison graphs $(A,C),(B,C)$ are simple and no $X$ is matched to a $Y$. Each hub must be joined to every rim vertex on its shore, since it has degree $k$. The set of $U,V$ corners matched to $X$ therefore meets each $R$ exactly once. The complementary set matched to $Y$ meets each $F$ exactly once, so the first set also meets each $F$ once. These are the two perfect matchings of the alternating $R,F$ polygon. Work with the choice
$$
                    C(X_i)=U_{\sigma i},\qquad C(Y_i)=V_{\tau i}.
$$
The other choice exchanges which side of each spoke is read. The peripheral comparison graphs are the cycle graphs of $\tau,\sigma$ on the two shores. Simplicity is exactly the absence of length-one and length-two cycles in both. Connectivity is automatic.

The two planar tests are exactly
$$
           u=\sigma^{-1}\tau\sigma\le c,\qquad
           v=\tau^{-1}c\sigma c^{-1}\tau\le c.                   \tag{2}
$$
Indeed $AC$ preserves the $Y$ list by $\tau$ and covers the other three lists by its return $c\sigma^{-1}\tau^{-1}\sigma$ on $X$. Likewise $BC$ preserves $X$ by $\sigma$ and has return $c\tau^{-1}c\sigma^{-1}c^{-1}\tau$ on $Y$. These are exactly the two cycle equalities for the prefixes.

Pin $a_O=b_\infty=1$ and write $a_i=a_{R_i}$, $b_i=b_{F_i}$. The full relations are
$$
                a_i=b_{\sigma^{-1}i}b_i^{-1},\qquad
                b_{c^{-1}i}=a_i^{-1}a_{\tau^{-1}i}.               \tag{3}
$$
Thus the remaining group on the $b$'s has the single family of double differences
$$
  b_{c^{-1}i}
   = b_i b_{\sigma^{-1}i}^{-1}
             b_{\sigma^{-1}\tau^{-1}i} b_{\tau^{-1}i}^{-1}.
$$
This test for arbitrary rim cycles has no constant-letter cyclic quotient.

## Full rims have an exponentially large quotient in every registration

If both rims are full, (2) becomes
$$
           \tau\sigma=\sigma c,\qquad
           \sigma c^{-1}\tau=c^{-1}\tau c.                       \tag{4}
$$
Both new maps are wheels and have simple dual graphs. The pair $(AC,BC)$ is also a simple connected plane quadrangulation. For connectivity, $AC,T$ have a full $Y$ orbit, and $T$ takes these sites to all $U$ sites. Each other $AC$-cycle meets $U$. Its Euler count with $BC$ follows from (2). For simplicity, its mixed $AC$ face through $X_i$ contains $V_{\sigma i}$ and $U_{\tau^{-1}\sigma i}$. They lie in $BC$ faces indexed by $\tau^{-1} c\sigma c^{-1}\sigma i$ and $\tau^{-1}c\tau^{-1}\sigma i$ respectively, using the $Y$ site of each such face. These indices cannot agree: substituting $\tau=\sigma c\sigma^{-1}$ would fix a site of $\sigma$. The $X$ sites are distinct incidences of mixed $AC$ faces with the one pure $BC$ face; the same holds for $Y$ with the roles exchanged.

The algebraic cost of (4) can be read exactly. Give $\sigma$ incoming labels $a_i$ and $\tau$ incoming labels $b_{c^{-1}i}^{-1}$, leaving $c$ unlabelled. The two labelled equations (4) are precisely (3). Eliminating $\tau$ gives the fixed group
$$
        P=\langle x,y\mid y=w x w^{-1}\rangle,\qquad
        w=x^{-1}y x y^{-1},
$$
acting with $x=c$, $y=\sigma$. Let $H$ be its point stabilizer. Labelling the two generating steps with their relation gives the path groupoid of the coset action. Trivializing all $x$-step labels uses $k-1$ of those edges as a spanning tree and kills the remaining $x^k$ loop. Thus the group in (3) is precisely $H/\langle\!\langle x^k\rangle\!\rangle_H$. The full $x$-cycle gives $P=H\langle x\rangle$, so its normal closure in $H$ equals its normal closure in $P$. The native group has index $k$ in $P_k=P/\langle\!\langle x^k\rangle\!\rangle$.

Let $M$ be multiplication by $t$ on $\mathbf Z[t]/(t^2-3t+1)$. Map $x$ to $(0,t)$ and $y$ to $(1,t)$ in
$$
       \big(\mathbf Z[t]/(t^2-3t+1,t^k-1)\big)\rtimes C_k,
$$
where the cyclic generator acts by $M$. This is onto since $yx^{-1}$ gives the additive generator $1$ and its conjugates give its shifts. The image of $w$ is the translation $t^{-1}-1$; the relator asks for $(1-t)(t^{-1}-1)=1$, exactly the quadratic identity. The additive group has order $|\det(M^k-I)|=\lambda^k+\lambda^{-k}-2$ with $\lambda=(3+\sqrt5)/2$. The surjection and the index bound show that every registration in (4) has a finite quotient of order at least this large. In particular quotient orders bounded independently of $k$ cannot suffice through either a trivial group or a bounded-degree universal cover here.

For comparison, if the $X$ sites are all matched to $Y$ sites, the two hub roots leave an immediate infinite cyclic quotient: send every peripheral $a_R,b_F$ to the same generator. Each hub-to-hub match reads that generator on both sides and every peripheral-to-peripheral match reads its square. A construction on the wheel therefore needs partial rims in (2) or a mixture of the two sorts of hub partners.

For $\sigma=\tau=c$ the abelian order is exactly the displayed bound: (3) on the cyclic module is $c^2-3c+1=0$ up to a unit and possibly replacing the shift by its inverse. The lower bound on quotient order uses only two additive generators; it supplies no linear bound on how many extra relations are required when the rims split.

[Wheel cycle and word checks](verify_double_quadrangular_wheel.py)

## The common cycle-length divisor for partial rims

Let $d$ be the gcd of all the cycle lengths of $\sigma$ and $\tau$ taken together. For every registration obeying (2), its native group is infinite if $d\ge3$. If $d=2$, it has a finite quotient of order at least five.

For a noncrossing prefix of a full successor, between two consecutive members of any nonsingleton block, every intervening site belongs to a whole other block. Thus if all block sizes are divisible by $d$, each prefix step advances one modulo $d$ in numerical order. This applies to $u,v$ since they have the cycle types of $\tau,\sigma$ respectively. Also $k$ is divisible by $d$.

Here is the group-theoretic transfer applicable even when the permutations do not all respect that residue partition. Let $F$ be free on symbols for $c,\sigma,\tau$ and let $L$ be its subgroup generated by $c,u,v$ with $u,v$ defined as words by (2). Let $H\le F$ stabilize sheet zero. Then the native group is
$$
                              H/\langle\!\langle H\cap L\rangle\!\rangle_H .
$$
Indeed the coefficients act transitively, because $c$ is full. Making all their edges have trivial transport is equivalent to using their spanning tree for access and killing all their based loop words. The other transports are precisely (3): use the same incoming labels as in (4) and the bare right-hand coefficients $u$ in $\tau\sigma=\sigma u$ and $v$ in $\sigma c^{-1}\tau=c^{-1}\tau v$. No identity of the three coefficient permutations is used in this check.

Send the three free generators into the group $P_d$ above as $c\mapsto x$, $\sigma\mapsto y$, $\tau\mapsto yxy^{-1}$. Then $u,v$ both map to $x$. Any word in $H\cap L$, expressed in the three coefficient generators and their inverses, has total exponent divisible by $d$ since it returns to its initial residue. Its image is therefore trivial. The native group surjects onto the image of $H$ in $P_d$. This image has index at most $d$ since $F=H\langle c\rangle$ and $x^d=1$. The preceding finite quotient of $P_d$ proves the claim for $d=2$.

For $d\ge3$ the group $P_d$ is infinite by the following explicit representation. Set $s=\exp(\pi i/d)$ and $q=3-s^2-s^{-2}$. In projective determinant-one matrices put
$$
 x=\begin{pmatrix}s&1\\0&s^{-1}\end{pmatrix},\qquad
 y=\begin{pmatrix}s&0\\-b&s^{-1}\end{pmatrix},\qquad b^2+qb+q=0 .
$$
The power $x^d$ is scalar. The relation $w x=y w$ is valid: multiplication gives $w_{11}=1+2b+b^2-bs^{-2}$, $w_{12}=s(1+b)-s^{-1}$ and $w_{21}=-b w_{12}$. The one remaining equality $w_{11}=(s-s^{-1})w_{12}$ is the displayed quadratic. For $d\ge4$ one has $1<q\le3$. The trace $2+b$ of $x y^{-1}$ is nonreal, so this element has infinite projective order; a finite projective order would force its determinant-one eigenvalues to be roots of unity.

For $d=3$ use instead the coefficient ring $\mathbf C[\epsilon]/(\epsilon^2)$ and $b=-2+\epsilon$. The quadratic is $(b+2)^2=0$. With $D=xy^{-1}$ the trace is $\epsilon$, giving $D^2=\epsilon D-I$. For $m\ne0$ this has $m$-th power $(-1)^m(I-m\epsilon D)$, nonscalar since $D$ is nonscalar modulo $\epsilon$. This proves infinitude also in this case.
