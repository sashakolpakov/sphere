# Two fixed rim lanes with variable permutation completions

Let t be the fixed long site cycle and R the exchange of the two lanes at each site. Use the black orders (x0,S0,y0,x1,S1,y1). T acts by t on lane 0 and its inverse on lane 1. For the slot permutation P put E=P⁻¹RP⁻¹. The white permutation h transposes y_j with x_(Pj) and acts on the remaining slots by h(S_j)=S_(TEj). Put τ=hg and k=τhτ⁻¹ as in [the native completion](fixed-link-dihedral-alignments.md).

Then k pairs y_j,S_(Tj) and its x-slot permutation is PTP⁻¹RP⁻². Indeed τ carries y_j to y_(P⁻¹Rj), x_j to S_(TEj) and S_j to x_(Pj). The full rows at these slots are H_j=H_(TEj)X_j, Y_j=X_(Pj)H_j and X_(Rj)=Y_(P⁻¹Rj)Y_j. Eliminating X,Y gives exactly H_j H_(P⁻¹j)=H_(TEj) H_(Ej)⁻¹.

In both constructions below k pairs x_(0,i) with x_(1,t⁻¹i). Suppressing white bivalent vertices in K leaves three parallel edges from i to ti. At i the right-facing germs occur as y0,x1,S1. At ti their left-facing counterparts occur in reverse edge order y1,x0,S0. Thus the specified ribbon is connected and planar, and the common noncrossing helper gives the native realization.

## Preserving the lanes

Take involutions w,z with wz=t. For any involution s commuting with w, let P act by u=sz and v=zsw on its two lanes. Substitution gives vt⁻¹v⁻¹u⁻²=t⁻¹ and utu⁻¹v⁻²=t, precisely the required x pairs. With A_i=H_(0,i) and D_i=H_(1,zi), the two rows become

    A_i A_(z s i) = D_i D_(t⁻¹ i)⁻¹
    D_i D_(t⁻¹ s i) = A_i A_(t⁻¹ i)⁻¹.

There is a free product quotient with one involution per orbit of ⟨t⁻¹st,t⁻¹wt⟩. Put A_i=D_i equal to the involution named by its orbit. For j=t⁻¹i, the index zsi=t⁻¹wstj is in the orbit of j, as is t⁻¹si. The two conjugated involutions commute, so the number of factors is at least n/4 on n sites.

## Exchanging the lanes

Set P(0,i)=(1,ui), P(1,i)=(0,vi). The required x pairs are equivalent to tut=vu² and t⁻¹vt⁻¹=uv². Choose a fixed-point-free reversing reflection w of t on n=4l sites. Take any square root u²=w and put v=tu⁻¹t⁻¹. Then tut=tu⁻¹t⁻¹w and v²=twt⁻¹ give the two equations. Pairing the 2l transpositions of w and orienting the resulting 4-cycles gives (2l)!/l! choices for u. In the preceding family the involutions s pairing those transpositions likewise give factorially many choices.

With A_i=H_(0,i), b_i=H_(1,ti), the full rows are

    A_i b_(u t⁻¹ i) = b_(w i) b_(t w i)⁻¹
    b_j A_(u⁻¹ t j) = A_(w j) A_(t⁻¹ w j)⁻¹.

There is a free product quotient with one involution per u-orbit: put A_i=b_i equal to the involution of its orbit. Both rows hold since u²=w and tw=wt⁻¹. There are l orbits.

In each construction the fixed g,k action is transitive, so its simultaneous centralizer acts freely on a root dart. The material x,y-pairs of h recover P. Hence the indicated counts lose at most a linear divisor to simultaneous gap renaming. The full groups have the stated quotients, so this registration alone does not yield spheres.

## The complete group of parameters for exchanging the lanes

The two permutation equations above have an equivalent presentation in which the free square-root choice is explicit. Put \(b=t^{-1}vt,\ Z=u^2,\ s=ub,\ y=Z^{-1}t\). The new relations are
\[
 u s u^{-1}=s^{-1},\qquad y^2=u^{-4}s,
 \qquad t=u^2y,\quad v=t u^{-1}s t^{-1}.
\]
Indeed eliminating \(v=tut u^{-2}\) from the second original equation gives \(v^2=t u^{-2}t^{-1}\), hence \(b^2=Z^{-1}\). This last relation is equivalent to the displayed Klein bottle relation on \(u,s\). The first original equation now reads \(t Z^{-1}t=u^{-1}b=Z^{-1}s\), precisely the square-root relation. Reversing these substitutions proves sufficiency. Thus the group parameterizing these completions adjoins one square root of the slope \(u^{-4}s\) in a Klein bottle group. It differs from the group of an individual covering manifold.

Write \(r=Z^{-1}s=u^{-1}b\), \(A_i=H_{0,i}\), and \(D_i=H_{1,ti}\). The full single-cone presentation is equivalently
\[
 D_i=A_{ri}A_{yi}^{-1}A_{u y i}^{-1},\qquad
 D_{b^{-1}j}D_{Z j}A_{u j}A_j=1.
\]
For the first row substitute \(t Z^{-1}t=r\) into the lane-one equation. The lane-zero equation is \(A_i=D_{r^{-1}i}D_{Zt^{-1}i}^{-1}D_{b^{-1}t^{-1}i}^{-1}\). Replacing its first factor with the first displayed row and taking \(j=t^{-1}i\) gives the second, using \(bZ=b^{-1}\). These manipulations keep word order.

## A transitive Klein bottle action and the actual first Betti number

Allow the site permutation \(t\) to have several cycles. The three-edge ribbon above gives one planar component of \(K\) per cycle. If the cover is connected, the single-cone group is the free product of its actual truncated-manifold group with a free group of rank \(c(t)-1\). [Separate vertex components in the theta cover](trefoil-tunnel-permutation-covers.md)

Take an odd integer \(m\ge3\) and let \(u\) be the full cycle on \(2m\) sites, carrying even site \(j\) to odd site \(j\), and odd site \(j\) to even site \(j+1\). Thus \(Z=u^2\) is \(C:j\mapsto j+1\) on each parity. Put \(s=Z^2\) on even sites and \(s=Z^{-2}\) on odd sites. Then \(u s u^{-1}=s^{-1}\). On the even sites choose any involution \(M\) as \(y\); on the odd sites take \(y=Z^{-2}\). This solves the square-root equation, gives \(t=CM\) on the even sites and \(t=C^{-1}\) on the odd sites. The original \(g,h\) action is transitive, since the material \(h\)-transpositions join each black site to its successor under \(u\), and \(g\) cycles through the six slots at each site. The matching is recoverable from the marked lanes, \(u\), and \(t\). Naming the origin of \(u\) costs at most \(2m\) choices.

Let \(a_j,c_j\) denote the rational abelianizations of the even and odd \(A\)'s, and \(d_j,e_j\) those of the even and odd \(D\)'s, respectively. The preceding two full rows on the two parities yield precisely
\[
 d_j=a_{j+1}-a_{M j}-c_{M j},\quad e_j=c_{j-3}-c_{j-2}-a_{j-1},
 \qquad e_{j+2}+d_{j+1}+c_j+a_j=0,\quad d_{j-1}+e_{j+1}+a_{j+1}+c_j=0.
\]
Use the second equation to eliminate \(e\) and the third to write \(d_j=a_j-a_{j-1}-c_{j-2}\). The last equation then becomes \((C-1)(C^2+1)(c+Ca)=0\), with \((Ca)_j=a_{j+1}\). Since \(m\) is odd, \(c_j+a_{j+1}\) is one constant. The first equation now says \(a_{M j+1}-a_{M j}=-(a_{j+1}-a_j)\). There is one independent increment per transposition of \(M\), and none at fixed sites. Their sum around \(C\) vanishes automatically. The remaining two degrees of freedom are \(a_0\) and the constant above.

Hence if \(M\) has \(k\) transpositions, the single-cone Betti number is \(2+k\), and the actual theta-cover Betti number is \(2+k-c(CM)\). The oriented ribbon surface of the circle and the matching has genus \(g(C,M)\) given by \(c(CM)=1+k-2g(C,M)\), including fixed sites as extra unpaired darts. The actual rank is therefore \(1+2g(C,M)\). This computes exactly how much of the matching genus survives after the distinct spherical vertex lifts are capped separately.

### The other endpoint for arbitrary lane-exchanging solutions

Every lane-exchanging solution in the general parameter group above has spherical links at both ends of the spatial theta graph, allowing disconnected \(t\). To see this, the opposite peripheral white permutation is conjugated by \((g\tau)^{-1}\). The relocated site of an old white dart is therefore the site of \(h^{-1}g^{-1}\) applied to that dart, as in the [two-link calculation](cone-three-rotation-alignment.md#both-vertex-links-of-the-covering-manifold). For an \(h\)-edge \(y_j,x_{Pj}\), the relocated sites are obtained by applying \(U=PR^{-1}P\) to \(T^{-1}j,j\) and forgetting the lanes. The two resulting families of site adjacencies follow the cycles of \(ZtZ^{-1}\) and \(v^2t v^{-2}\), respectively, with directions immaterial. These permutations coincide: \(v^2=tZ^{-1}t^{-1}\) gives \(v^2t v^{-2}=r Zt^{-1}\), and \(r Z=Z^2y^2=ZtZ^{-1}t\).

The stem permutation is an involution pairing \((0,i)\) with \((1,Zt^{-1}i)\). The opposite black site of a stem \(S_j\) is the site of \(P^{-1}j\). Thus its opposite edges connect \(u j\) to \(t b^{-1}j\). The resulting site permutation is \(t b^{-1}u^{-1}=t s^{-1}=(ZtZ^{-1})^{-1}\). Hence the opposite vertex also has precisely \(c(t)\) lifts. The Euler characteristic of the union of its links is \(2c(t)\) since both base vertices use the same three edge meridians. Every opposite link is a sphere. When the original action is transitive, the output is a closed connected orientable manifold with the relative theta group computed above.

The group substitutions and the rational Betti number calculation were independently checked in the project review.
