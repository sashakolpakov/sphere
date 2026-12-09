# Reversing an interval between two sphere edge fans

Start with the two parameter balls \(e_0*C_q\) and \(e_1*C_q\), where \(C_q\) is a simple cycle of length \(q\geq3\) and \(e_0,e_1\) are distinct edges between the same two true vertices \(u,v\). Identify the boundary suspensions by matching vertices. Use the five-tetrahedron deposits in [the packet table](reusable-enrichment-headless-result.md), leaving the next stellar subdivision until its site is chosen. After each deposit there is again a moving fan with centre edge \(e_0\). The original stationary fan with centre edge \(e_1\) is still present below the inserted stacks.

For any distinct cycle vertices \(x,y\), the four face occurrences \(e_0*x,e_0*y,e_1*x,e_1*y\) form an embedded sphere. Each pair from one fan forms a disk. Its boundary consists of the four true edges \(ux,xv,vy,yu\). A deposit on a window with endpoints \(w,w'\) leaves \(uw,vw,uw',vw'\) as the very same rim edges on the renewed interface. Inserting the two tetrahedra along the complementary door separates the central \(uv\) edge, while their matching outer-door faces identify both copies of every rim edge. The stationary fan faces are untouched, including those incident to \(e_1\). This proves the four face occurrences and shared rims persist through arbitrary deposits. Their interiors are disjoint and their only other identifications are the two distinct centre edges.

Cut the four-face sphere and exchange \(x,y\) on one side, fixing \(u,v\) and each centre edge. This face permutation extends over the side ball. Around both centre edges the intervening interval is traversed in reverse order from its fixed external end, while the other interval stays in place. The stacks at gaps in the reversed interval travel with their gaps, including the corresponding interchange of their two end roles. Thus the two fan circles again have identical vertex orders and each gap still has its own stack. Reversals can be interleaved with deposits at zero extra tetrahedra per reversal. For an interval with exactly one interior cycle vertex, the operation interchanges its two gap stacks and leaves the cyclic vertex order fixed. This operation alone supplies no second order on archived records.

## Exposing the last bead

At the last window \(xy\), the stored packet is the tetrahedron \(uvxy\) stellarly subdivided at \(m\), capped by \(Q^-\) along the faces \(uvx,uvy\). Transfer \(Q^-\) out of the stationary ball along its exposed disk \(uxy\cup vxy\), adjoining it to the moving ball. Transfer the tetrahedron \(muvx\) through the now exposed \(uvx\) as well. On the stationary side the remaining three stellar tetrahedra are a ball attached along the original \(uxy\cup vxy\). On the moving side the successive attachments are along a two-face disk and a single triangle. The true edge \(mu\), the edges from \(m\) to the window ends, and the record vertex \(m\) survive. The new interface contains \(m\) and differs from the old interface only at this window. This is a reassignment of two existing tetrahedra. Connecting this tip to a remote window and restoring the interface while retaining previous records still requires a separate construction.

## Archiving a remote pair with three parallel edges

Start with two edges \(E,F\) having the same distinct true ends \(u,v\), the same circular list of distinct tips \((m,p,X,t,r,Y)\), and the same radial edge germs \(us,vs\) for each tip \(s\). Here \(X,Y\) are intervals; take each to have an interior station to identify the sides below. The double fan supplies these hypotheses. Make an ordinary two-tetrahedron lune on the two triangles \(E*m,E*t\). Its new true edge is \(mt\); its two opposite edges are the distinct rails \(A=(m,p,X,t)\) and \(B=(m,t,r,Y)\), where a list means the cyclic order around that actual edge. All radial rim edges survive.

Use the triangles from \(A,B\) at \(t\), those from \(A,F\) at \(p\), and those from \(B,F\) at \(r\). Each pair meets on both its radial edges and is a disk bounded by its two parallel \(uv\) edges. The three disks form an embedded two-sphere. In the link of \(u\) its meridian ordering reads \(A,t,B,r,F,p\), with distinct actual germs; the link at \(v\) has the same six incidences. The side containing \(X\) uses the arcs \((p,X,t)\) on \(A\), \((p,X,t,r)\) on \(F\), and the single segment \((t,r)\) on \(B\). Indeed the opposite side contains \(m\) through the complementary arc of \(A\), so the arc of \(B\) containing \(m\) is on that opposite side as well. The two new lune tetrahedra lie there.

Reglue the first side by the simplicial reflection exchanging \(A,B\) and \(p,r\), fixing \(F,u,v,t\). The true edge \(mt\) and its two tetrahedra on the opposite side survive. Writing \(\bar X\) for the reversed interval, the result reads

\[
 A=(m,p,t),\qquad B=(m,t,\bar X,r,Y),\qquad F=(m,p,t,\bar X,r,Y).
\]

The two long rails \(B,F\) share their actual radial germs at all their common tips. This follows inside either side by the original identifications and at the three reflection tips by the prescribed edge maps on the cut sphere. At \(A\) a three-to-two move leaves the two tetrahedra \(u m p t,v m p t\); subsequently flattening the now degree-three edge \(mt\) would make both long lists equal and erase that record.

Keeping the true record instead makes \(m,t\) consecutive in the active list. In the direct scheme that reserves the two boundary neighbours of every recorded tip for permanent edges, each fresh record takes one such neighbour at each endpoint. This gives at most degree two on one circular register. Additional physical portals or an independently recoverable register would be needed to use this step to realize many graphs of higher degree. The three-edge operation alone incurs only the two tetrahedra of the initial lune.

## A five-pole construction that preserves the original station order

Take the simplicial join of two circles, the pole pentagon \((u,v,r,h,p)\) and the station circle \(C\). This is a triangulated three-sphere. Orient \(C\), choose two non-neighbouring stations \(m,t\) with room on both arcs, and let \(b,m,c\) and \(d,t,a\) be their respective triples of consecutive stations. Assume these six stations distinct. In the tetrahedra \(uvmc,upmc\) make the two-to-three move through \(umc\); it inserts \(p\) between \(m,c\) in the link of \(uv\). In \(uvta,vrta\) make the two-to-three move through \(vta\); it inserts \(r\) between \(t,a\). All station names are unchanged.

Define the simple path

\[
 P=(u,a,\ldots,b,h,d,\ldots,c,v).
\]

Here \(a,\ldots,b\) follows the original station orientation, and \(d,\ldots,c\) goes backwards. Thus every station other than \(m,t\) occurs exactly once on \(P\). The two cones \(p*P,r*P\) consist of material triangles. Along the station arcs these are the original page triangles. At \(h\) they use the old pole edges \(hp,hr\). At \(ua\) the \(p\) face is old and the \(r\) face comes from the second move; at \(cv\) the \(r\) face is old and the \(p\) face comes from the first move. In particular these are the actual pole-edge germs used at the ends of the path.

Make the lune at \(uv*m,uv*t\), with split rails \(A=(m,p,c,\ldots,d,t)\) and \(B=(m,t,r,a,\ldots,b)\). Use the two-face disk at \(t\) between \(A,B\), and the two disks \(p*(A\cup P),r*(B\cup P)\). Their union is an embedded sphere: \(P\) is simple, misses \(p,r,t\), and meets the two rails only at its ends. In the link of \(u\) the six seam germs form the simple cycle \(A,t,B,r,a,p\); at \(v\) the station \(c\) replaces \(a\). Along the interior of \(P\) precisely the two cone faces meet. The reflection exchanges \(A,B\) and \(p,r\), fixes \(P\) pointwise, and fixes \(t\). The side away from \(m\) takes the long \(p\)-to-\(t\) arc at \(A\) and the short \(t,r\) segment at \(B\). Thus the lune's true edge \(mt\) survives on the opposite side. The new long rail reads \((m,t,d,\ldots,c,r,a,\ldots,b)\) and the small rail reads \((m,p,t)\). Every designated station retains its true name. The two preliminary moves and the lune add four tetrahedra in total.

There is an independent material readout of the original order. The link of \(h\) before the reflection is the suspension of \(C\) by \(p,r\). The seam there has the four edges of \(p,b,r,d,p\). It divides both poles' copies of the station circle at the same two positions: each side carries precisely the same \(b\)-to-\(d\) station interval at \(hp\) and at \(hr\). Swapping those two poles on one side exchanges identical interval charts. The two resulting true edge links at \(hp,hr\) consequently retain the full original cyclic station order. This argument applies again whenever a later proposed seam uses the same kind of path through \(h\) and the same two full fans are present.

The independent readout makes a single unrestricted perfect matching on this station set a sufficient lower-bound construction if it can be deposited at linear total cost. The verification above supplies one arbitrary pair. It leaves a registration problem at the other poles. For example the move creating \(ur\) initially gives this edge three tetrahedra. The reflection exchanges part of its link with part of the older \(up\) link; different unused station intervals can thereafter use different pole-edge germs. A later move can create a further parallel \(ur\) or \(vp\). A valid next cap must have the same physical edge on its rail triangle and on its first or last path triangle. Equality of the endpoint names or preservation of the \(hp,hr\) station order does not verify that condition.

### The eight local tetrahedra and the cap attachments

A subsequent two-to-three move creates a fresh diagonal occurrence even if an older edge has the same true endpoints. A reflection exchanges subintervals of the particular \(up,ur\) and \(vr,vp\) that appear on its seam. A parallel edge omitted from the seam is carried whole with its side; this does not join its link to either cut link.

After the preparations and lune, before the reflection, take the interval balls \(R_A=A*[d,t,m,p,c]\) and \(R_B=B*[b,m,t,r,a]\). Each bracket is a four-edge path. Pair the two copies of \(umt\) and the two of \(vmt\) between their lune tetrahedra. Those two faces form a disk, giving a parameter ball \(R\) of eight tetrahedra. Undo any further exterior pairings when specifying this parameter ball. Its sixteen boundary triangles are

\[
 A*d,\ A*c,\ B*b,\ B*a,\qquad \{u,v\}*[d,t,r,a],\qquad \{u,v\}*[b,m,p,c].
\]

The last two terms mean six triangles each. The ends of the long \(A\)-interval outside this ball are \(A*c,A*d\); those of the long \(B\)-interval are \(B*a,B*b\). At \(u\) the boundary link has cyclic list \((A,d,t,r,a,B,b,m,p,c)\), where \(A,B\) are distinct germs of edges to \(v\). The same incidences hold at \(v\). A stellar subdivision of the interior degree-two edge \(mt\) inserts one auxiliary tip into both rail circles and leaves a two-edge path recording \(m,t\).

For the reference path starting at \(ua\) and ending at \(cv\), the comparisons are the \(up\) at \(A*p\) versus that at the old triangle \(upa\), and the \(vr\) at \(B*r\) versus that at the old triangle \(vrc\). The edges \(pa\) and \(rc\) of the reference cones do not occur on \(\partial R\).

At the target one can attach the preparatory tetrahedron \(urta\) along \(urt\cup ura\), then the old supporting tetrahedron with vertices \(u,p_t,t,a\) along \(uta\). Here \(p_t\) is a fresh parameter occurrence of the true pole \(p\). At the source attach \(vpmc\) along \(vmp\cup vpc\), then the tetrahedron with vertices \(v,r_m,m,c\) along \(vmc\), using a fresh parameter occurrence \(r_m\) of the true pole \(r\). Each attachment is along a disk. This twelve-tetrahedron parameter ball exposes the true edges \(p_ta\) and \(r_mc\). The rail sides use the original parameter occurrences \(p\) and \(r\). A subsequent replacement would still have to address the two comparisons \(up,up_t\) and \(vr,vr_m\).

The enlarged boundary admits an exact simplicial involution. Write \(p'=p_t,r'=r_m\). Its ten pairs of faces are

\[
\begin{array}{cc|cc}
A*d&B*b&A*c&B*a\\
udt&ubm&vdt&vbm\\
vtr&vr'm&vra&vr'c\\
up't&ump&up'a&upc\\
rta&r'mc&p'ta&pmc .
\end{array}
\]

Exchange \(A,B\), \(m,t\), \(b,d\), \(c,a\), \(p,p'\), and \(r,r'\), fixing \(u,v\). Each displayed pair is interchanged by precisely these maps, including the two distinct rail germs. Thus the map extends over the parameter ball topologically. For a retabling, leave its twelve tetrahedra in place and precompose *every* boundary attachment by this involution, treating both occurrences of any external self-pairing. The old interior edge joins the same unordered true pair \(\{m,t\}\) afterwards. The two windows, as well as the two occurrences of each pole, exchange positions. This calculation alone does not register the reference cones along \(p c,p'a\) and \(r'c,r a\) for the next write.

In fact the two comparisons keep exactly their previous truth values for any fixed exterior. The map exchanges the two boundary occurrences \(up,up'\) and separately exchanges \(vr,vr'\). Interchanging the members of a pair preserves whether the exterior identifies them. The two rail intervals also exchange windows without coalescing. [Occurrence-level check](verify_r12_registration.py)

### A solid torus containing the complete reference fan

Adjoin the preserved ball \(Z=h*(\{p,r\}*C)\) to the twelve-tetrahedron parameter ball along \(D_m=(p,r')*mc\) and \(D_t=(p',r)*ta\); here each parenthesized pair means two cone tips. The two attaching disks are disjoint on the twelve-tetrahedron side. Their images on \(\partial Z\) meet at \(p,r\). The links at those points in the union remain disks. In the link disk \(h*C\), the two tabs from the old ball are attached along the disjoint boundary edges \(mc,ta\). All other links are those of ordinary disk attachments. In the resulting domain \(H\), the disk \(D_m\) is proper with boundary

\[
 \mu_m=(p,m,r,c,p).
\]

Cutting along it leaves the two balls attached only on \(D_t\), hence a ball; at \(p,r\) the cut separates the corresponding source tab. Thus \(H\) is a solid torus and \(\mu_m\) is a meridian. Similarly \(\partial D_t=(p,t,r,a,p)\) is a meridian. The loop from \(u\) to \(p\) along the source occurrence and back to \(u\) along the target occurrence represents a generator of \(\pi_1(H)\). In the two-ball description it travels through the source attachment and returns through the target attachment. The identical convention with \(v\) and \(r\) gives the same generator up to choice of base tether. The boundary link of \(p\) reads \(C\) with the two \(u\)-germs inserted between \(m,c\) and between \(t,a\). At \(r\) the corresponding inserted germs point to \(v\).

There is a second literal involution. On the twelve-tetrahedron boundary exchange \(u,v\), \(p,r'\), and \(p',r\). Keep both rails as unoriented edges and fix every station vertex. On \(Z\) exchange \(p,r\) and fix \(h\) and the station circle. The face pairs agree on \(D_m,D_t\). The resulting map extends over \(H\) because it extends on both balls. It preserves the source and target attachments individually. Consequently its induced sign on \(\pi_1(H)\cong\mathbb Z\) is positive: the two \(up\) occurrences go in source-to-target order to the two \(vr\) occurrences. This trades the two comparisons. A meridian disk twist likewise has positive sign and cannot by itself exchange the two ordered \(up\) germs with both endpoints fixed; that exchange would invert their longitude. This still allows other boundary rechartings that satisfy the meridian extension condition.

For a family of otherwise legal writes using disjoint, guarded pairs of stations, each earlier pair has a constant-size parameter ball of its own. Keep the two tetrahedra of its lune and their internal faces \(umt,vmt\). An old \(mt\) is a boundary-parallel arc there, with spanning triangle \(umt\) and boundary companion \(m,u,t\). The later local preparations avoid those guarded tetrahedra. A later six-disk construction uses either a rail face at its *new* target or a face of a cone at \(p\) or \(r\), so it does not cut either of those two old internal faces. Thus old record balls keep their two tetrahedra and their marked arcs under such a sequence. This observation supplies bounded archive pieces whenever the next seams exist; it supplies no new seam by itself.

### Inserting a guard in a cap face

Suppose \(spx\) is an interface triangle incident to the tetrahedron \(spxw\) on the chosen side; take its four true vertices distinct. Stellarly subdivide that tetrahedron at a private interior vertex \(z\). Transfer \(spxz\) across \(spx\) to the other side. The exposed triangles are \(spz,sxz,pxz\). On the first side the two tetrahedra \(sxwz,pxwz\) meet on \(xwz\). Replace those two by the three tetrahedra on a new diagonal \(e_1\) from \(s\) to \(p\); the old edge is \(e_0\). Including the tetrahedron already transferred, the five output tetrahedra are

\[
 e_0*xz,\quad e_0*wz,\quad e_1*zx,\quad e_1*xw,\quad e_1*wz.
\]

Transfer \(e_1*zx\) across \(sxz\cup pxz\), a two-triangle disk. The modified interface at the old face consists of \(e_1*x\) and the two triangles \(e_0*z,e_1*z\). The latter share the same \(sz,pz\) germs through the two transferred tetrahedra; they form a disk whose boundary is the two distinct parallel \(sp\) edges. The two transfers are along disks in the working parameter balls. The stellar subdivision adds three tetrahedra and the two-to-three adds one. In the five-pole chart the choices \(spxw=vpcm\) and \(spxw=urat\) implement this refinement at the fresh \(vp\) and \(ur\) ends. This verifies a local symmetric guard disk. Maintaining common accessible pole-edge germs at later writes remains open.
