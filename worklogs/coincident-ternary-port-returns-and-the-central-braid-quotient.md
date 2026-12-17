# Coincident ternary port returns have exponential finite-group inventory

On \(n\) sites take arbitrary permutations \(l,q\). The three flags of ordinary letter \(x_i\) occur at the left of square \(li\), the middle of square \(i\), and the right of square \(q^{-1}i\), in that cyclic order. The fourth position in each square is a port. Use left permutation actions. For transitive \(\langle l,q\rangle\), the number of simultaneous conjugacy classes with *coincident* port returns and finite material group is at most \(C^n\), for an absolute \(C\). This includes nontrivial imprimitive central-fibre actions.

## The inverse problem on two permutations

The first returns from the ports on the A and B sides respectively are
\[
                         U=lql^{-1},\qquad V=q^{-1}lq .
\]
For A, the excursion from port \(i\) uses its left flag, the middle at \(l^{-1}i\), the right at that same square, and the left at \(lql^{-1}i\). For B it uses the right at \(i\), the left and middle at \(lqi\), and the right at \(q^{-1}lqi\). Each uncut ordinary side piece is a ring with pendant ports, with the pendants all on the same face, as follows from these excursions. Thus the simultaneous port test is planarity of the rotation pair \((U^{-1},V)\). [Port completion criterion](removing-the-long-cycle-from-the-fixed-square-mother.md)

Given \(U,V\), the possible full site permutations are equivalent to the single equation
\[
           T^2=UTV,\qquad l=U^{-1}T,\qquad q=T^{-1}UT .
\]
Indeed \(T=lq\), and the displayed assignments reverse the elimination.

The material square at \(i\) reads
\[
                        x_i=x_{l^{-1}i}x_{qi}.
\]
The inverse on the left letter matters when \(l\) has cycles longer than two. The generator numbered \(j\) was placed at the left of \(lj\), so the letter found at the left of \(i\) is \(x_{l^{-1}i}\).

## Coincident returns

The equality \(U=V\) gives the braid relation \(lql=qlq\). Put \(r=lq,\ s=lql\). Then \(z=r^3=s^2\) is central, since conjugation by \(s\) interchanges \(l\) and \(q\). Its cycles have a common length \(L\) by transitivity. On their \(m=n/L\) orbits \(r^3=s^2=1\). Identifying the material letters along each \(z\)-orbit maps the original group onto the material group of this projected action. From here until the lifting count, all symbols denote the projected permutations.

Here \(l=r^{-1}s,\ l^{-1}=sr,\ q=sr^2\). The actual square rows become
\[
                        x_i=x_{sri}x_{sr^2i}.
\]
Impose the additional relations \(x_{si}=x_i^{-1}\), setting \(x_i=1\) at fixed sites of \(s\). There is one generator left per transposition of \(s\), and one relation \(x_i x_{r^2i}x_{ri}=1\) per \(r\)-orbit, since the other readings on a triple are cyclic permutations. Let \(f_s,f_r\) count fixed sites. The rational first Betti number of this quotient is at least
\[
        \delta=\frac{m-f_s}{2}-\frac{m+2f_r}{3}
              =\frac{m-3f_s-4f_r}{6}.
\]
A finite original group requires \(\delta\le0\).

Write \(a=(m-f_s)/2, b=(m-f_r)/3\). The numbers of named involutions of this shape and named ternary permutations of this shape are respectively \(m!/(f_s!2^a a!)\) and \(m!/(f_r!3^b b!)\). They are bounded by \(\exp(O(m))m^a\) and \(\exp(O(m))m^{2b}\). For a transitive pair, the centralizer has order at most \(m\), so simultaneous conjugacy removes a factor at least \((m-1)!\). Hence all projected candidates of this shape have inventory at most \(\exp(O(m))m^{a+2b-m}=\exp(O(m))m^\delta\). Summing over the fixed-site counts is polynomial.

Choose one representative of each projected action. Name an origin on each central cycle and number the other sheets by powers of \(z\). Each lift of \(l,q\) is then specified by one phase per permutation per base site, giving at most \(L^{2m}\) descriptions per projected action. This is at most \(\exp(O(n))\) uniformly in \(L\). The possible lengths \(L\) contribute at most \(n\) choices. A common restoring order, if recorded, also costs at most exponentially on the connected-port stock by the planar completion count.

## Exact group when the projected contour is single

Suppose \(rs\) is transitive on the projected sheets. Set \(h_i=x_{si}x_i\). On an \(r\)-triple write its values as \(a,b,c\), and the partner values as \(A,B,C\). The native rows read \(a=BC, b=CA, c=AB\). Thus \(Bb=aA\), giving \(h_{ri}=h_{si}\). The same equality holds at a fixed point of \(r\) by its square row. Consequently \(h\) is constant around \(rs\). Its single value \(t\) equals both \(x_{si}x_i\) and \(x_i x_{si}\) and is central. The equivalent presentation is
\[
       t\text{ central},\qquad x_{si}=t x_i^{-1},\qquad
                   x_i x_{r^2i}x_{ri}=t^2 .
\]
Conversely these equations give all the native rows and recover \(t\) from one pair.

If both generators have no fixed sites, the quotient by \(t\) is the one-vertex surface presentation with \(m/2\) edge pairs and \(m/3\) triangles. The unique vertex link is the single \(rs\)-cycle, up to inversion and change of initial corner. The genus is \((1+m/6)/2\). To compute the central exponent choose one orientation per edge, replacing every opposite letter by \(t\) times its inverse. Merge triangle words along a dual spanning tree to obtain the single surface polygon. Summing the central exponents gives \(2(m/3)-m/2=m/6\), up to flipping the orientation of the polygon. The abelianization is therefore \(\mathbb Z^{1+m/6}\oplus C_{m/6}\). These one-face trivalent maps give factorially many plane-return candidates; this central presentation determines where that inventory goes in the material group. [One-face trivalent map stock](trivalent-one-face-universality-and-modular-subgroup-classes.md)

[Literal flag, native row, central projection, and one-contour checker](verify_coincident_ternary_port_returns.py)
