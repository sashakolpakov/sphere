# Five tetrahedra join two one-vertex spheres and return to the collar-free inventory

Apply the [four-tetrahedron join](four-tetrahedron-joins-at-the-one-vertex-growth-rate.md), then a single \(2\to3\) move across either of its two faces between the twin pairs. The output remains a one-vertex \(S^3\). The move destroys the join's visible four-cell collar. Its five-cell replacement has an intrinsically visible wheel as dual graph. The result accepts another join as a primitive input.

In the notation of [exact reassembly](exact-reassembly-from-collar-free-spheres.md), let \(h_N\) count all flags on spheres with no visible four-cell collar and \(H(x)=\sum h_N x^N\). The opening inventory \(B(x)=H(x)+18x^4B(x)^2\) counts flags for which no old collar survives opening the chosen face. In particular

$$
                    h_N\ \ge\ 15[x^{N-5}]B(x)^2 .
$$

Both ends may contain an old collar internally hit by the opening. They may also carry earlier five-cell joins.

## Local geometry and disjointness

On one bank of the four-cell collar write its adjacent tetrahedra as \(P=pABC\) and \(Q=qpAB\). They share \(pAB\). Write \(P',Q'\) for their twins on the opposite bank. The extra exit of \(P\) goes to the old guest \(X\), and the extra exit of \(Q\) to the old host \(Y\). The respective exits of \(P',Q'\) go to the same two old sides, possibly to the very same outside chamber within one side. The two old sides are disjoint and nonempty. The second pillow has been slit at \(qpA\).

Flip \(P,Q\) at \(pAB\) in their parameter bipyramid, retaining its six outside face maps. The three new chambers \(T_p,T_A,T_B\), opposite the respective shared-face vertices, are mutually adjacent around the new degree-three edge \(qC\). The other two neighbours of \(T_p\) are \(X,Q'\), those of \(T_A\) are \(P',Q'\), and those of \(T_B\) are \(P',Y\). The old adjacency \(P'Q'\) survives. Thus \(T_A\) is the hub of a five-vertex wheel with induced rim

$$
                         T_p,\ T_B,\ P',\ Q' .
$$

Opposite rim ports attach to \(X\), and the other opposite pair attaches to \(Y\). Each rim chamber has exactly one exterior pairing. In particular every wheel chamber has four distinct dual neighbours even if \(X\) or \(Y\) has only one tetrahedron. Every four-cell collar chamber has a double neighbour. Therefore the two types of genuine support are disjoint.

Call a wheel genuine when it is such a replacement in an actual sphere join. Two genuine wheels have disjoint chambers unless they are the same support. A rim chamber \(r\) cannot itself be the hub of another wheel. Its four neighbours are the hub \(v\), the adjacent rim chambers \(r_-,r_+\), and one outside chamber \(x\) on its own side. The hub has no outside adjacency, and \(r_-,r_+\) have their outside ports on the *other* old side, so \(x\) cannot complete a four-cycle in this neighbour set. For the same reason, \(x\) cannot be a hub with \(r\) on its rim: none of \(r\)'s other neighbours is adjacent to \(x\). Every proposed overlap puts the second hub in the wheel or next to the wheel. A hub itself determines its rim.

The exterior pairing on each opposite pair of ports after full suppression matches their three parameter vertices. It is independent of which inverse triangle is used. One explicit wheel model takes a central tetrahedron with corners \(u_0,u_1,u_2,u_3\) and a cone from a single fifth name \(a\) on each of its four facets. Pair the central facets to their cones by identity. Between neighbouring cones in the cyclic rim order pair the common triples by identity as well. The four remaining boundary facets are the two copies of each of the two triples consisting of \(a\) and the appropriate pair of opposite central corners. This is exactly the flip above (the fifth name is the omitted corner \(A\)). Every symmetry of this cyclic four-set extends to the cone tables by permuting the \(u_i\) and fixing \(a\). Consequently the dihedral group permutes the four hub-and-two-rim triangles transitively and preserves the equality pairings on each opposite pair, allowing the two sides to be exchanged. All four corner triangles support the inverse \(3\to2\), give a four-cell collar, and restore the same two unflagged old fillings. A triangle here means a three-cycle of adjacent chambers about the corresponding genuine degree-three primal edge.

The [native Regina fixture](verify_five_cell_primitive_join.py) checks 456 repaired sphere joins and all 1,824 inverses after relabelling. It also opens a previous four-cell collar internally, reuses a previous wheel at an external site, and breaks a previous wheel at an internal site.

## Which old supports survive

The four-cell collar and the five-cell wheel are relative triangulations with the same four port triangles. On either old side of either join, the support together with the opposite donor is an actual triangular ball with just three vertices, all on its boundary. For the collar this is the two-pillow construction. For the wheel perform the displayed relative \(2\to3\) inside that ball. The opposite bank has the same property by symmetry.

When a new join is made, every previously genuine support whose internal faces are intact survives: insert the new two-terminal ball in the appropriate old side, including at its outside bank. A pairing internal to a four-cell support or to a five-cell support is destroyed when it is opened, so that particular support disappears. Conversely, a different genuine support \(D\) in a joined table is disjoint from the new support. For the same four-cell type use the [original disjointness theorem](rooting-a-sphere-inside-a-four-tetrahedron-join.md); all other cases are above. Then \(D\) is wholly in one old donor \(X\). Of the two wings outside \(D\), at least one misses the entire new connected support. Together with \(D\) that wing is an actual three-vertex triangular ball \(R\) lying entirely in \(X\). Suppressing the new support and restoring \(X\)'s face preserves all internal gluings of \(R\). The exterior of \(R\) in \(X\), if nonempty, is connected: a connected even dual has no bridge, so two different components cannot share just two exits between them. Flattening \(R\) gives an actual one-vertex sphere on that side, since the identity matching of its banks keeps exactly the outside edge and corner identifications. The case \(R=X\) would close the two boundary triangles of a ball having three distinct rim vertices. A one-vertex quotient needs a three-cycle on the corners, whose boundary quotient gives a single edge and one face of degree three. Attaching the ball's three-cell leaves fundamental group \(\mathbb Z/3\), contradicting \(X=S^3\). Hence \(D\) was genuine before insertion. This also treats direct adjacency of different supports along their outside facets.

In particular the number of four-cell collars after a five-cell join is exactly the number of old collars surviving the two openings. This fact alone suffices for the initial primitive inequality. Alternatively undo the flip first: any purported surviving collar uses none of the five chambers, so its wing not containing the flip would be present in the four-cell joined sphere, in addition to the planted collar.

## Flag weights and an exact two-colour reassembly

Let \(U(z,y,v)\) count unflagged one-vertex spheres with weight \(1/|\mathrm{Aut}|\), where \(z\) counts tetrahedra, \(y\) counts visible four-cell collars, and \(v\) counts genuine five-cell wheels. Let \(G\) count full flags weighted by the supports surviving their opening. A four-cell collar has six internal face pairings and a wheel has eight, all disjoint among supports. Each face has 12 possible full flags. Thus

$$
    G=24\bigl(zU_z+3(1-y)U_y+4(1-v)U_v\bigr),\qquad
    U_y=\frac{z^4}{4}G^2,\qquad U_v=\frac{z^5}{8}G^2 .
$$

The middle formula uses the four framings of the old marked join. From each such unframed join there are exactly two choices of cross face to flip, and every marked output wheel has exactly four inverse degree-three edges. This explains the last denominator, also when the two old sides are isomorphic. The counting is with automorphism weights, or equivalently with temporarily numbered chambers and then their names removed. The established support survival charges all other marks to the old sides, with only the internally hit support at each opening excluded.

At \(y=0,v=1\), \(G=B\) is precisely the previously known opening stock. Marking a wheel gives unflagged mass \(z^5B^2/8\). Every such marked occurrence supplies \(5\cdot24\) flags inside it and no flag can lie in two wheels. This gives \(h_N\ge15[x^{N-5}]B^2\). For any primitive floor polynomial \(H_0\) through size 15 and any census bounds \(c_i\ge a_i\) through ten it is therefore safe to use

$$
 H(t)\ \ge\ H_0(t)+15t^5\max\left(0,\,
        B(t)^2-\sum_{i+j\le10}c_i c_jt^{i+j}\right)
$$

where defined. This counts only new output sizes above the polynomial. A separate lower bound on the same residual mass can be combined by taking the maximum.

There is also a reassembly from the spheres avoiding both kinds of support. Let \(H_{00}(x)=24xU_z(x,0,0)\) and \(A(z)=24zU_z(z,1,1)\). The result has the same form as the one-colour construction:

$$
\begin{aligned}
 B_{00}(x)&=H_{00}(x)+(18x^4+12x^5)B_{00}(x)^2,\\
 T&=z(1+(6T^4+3T^5)B_{00}(T))^2,\\
 A(z)&=B_{00}(T)(1+(6T^4+3T^5)B_{00}(T)).
\end{aligned}
$$

To see this directly, put \(y=v=\tau\), \(K(z)=z^4/4+z^5/8\), \(k(z)=zK'(z)/K(z)-1\), and \(V(z,\tau)=U(z,\tau,\tau)\). Then
\(V_\tau=K G^2,\quad G=24(zV_z+(1-\tau)k V_\tau)\).
The formulas at \(\tau=0\) give the displayed \(B_{00}=G(x,0)\). In coordinates \(s=z^{-1/2}\), \(r=(\tau-1)K(z)/z\), the derivative at fixed \(r\) is \(V_s=-G/(12s)\), while \(V_r=zG^2=144V_s^2\). Therefore \(V_s\) is constant on \(ds/dr=-288V_s\). Starting at \(z=x,\tau=0\) and ending at \(r=0\) yields \(z^{-1/2}=x^{-1/2}(1+24K(x)B_{00}(x))\) and the last two equations. The same calculation works coefficientwise along the formal characteristic, as for the single collar type. For a finite inventory supported through size 15, a safe floor for its wheel-free part is
\(h_{00,n}\ge\max(0,h_{0,n}-3n\sum_{i+j=n-5}c_i c_j)\), by counting all flags on a primitive sphere with one marked wheel.
