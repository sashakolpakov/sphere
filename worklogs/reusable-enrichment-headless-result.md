I did not obtain the required lower bound. I did find an **explicit, iterable five-tetrahedron deposit/reset** for the proposed boundary. Its failure is precise: it preserves target stacks, but not chronological order. A natural way of adding chronology at the fixed pole is obstructed by its planar vertex link. This does **not** rule out an off-pole tether repair.

Everything below is read-only and uses actual disk attachments.

**The constant-cost deposit/reset.** Write \(x=w_j,\ y=w_{j+1}\), and let the moving ball be
\[
B=[u,v]*C_q.
\]
It has \(q\) tetrahedra and boundary \(\Sigma=\{u,v\}*C_q\). Stellarly subdivide its distinguished tetrahedron \(uv w_0w_1\) at an interior record vertex \(m\), costing three additional tetrahedra. Rotation sends this packet to any chosen tetrahedron \(uvxy\).

Put
\[
D_j=(uxy)\cup(vxy),\qquad
D'_j=(uvx)\cup(uvy).
\]
These are the two complementary boundary disks of the parameter tetrahedron \(uvxy\).

Let \(T^*\) be its stellar subdivision. The following replacement is completely explicit:

1. Remove \(T^*\) from the moving ball and attach it to the stationary ball along \(D_j\). The remaining moving ball is
   \[
   [u,v]*(C_q\setminus\operatorname{int}(xy)),
   \]
   a join of two intervals, hence a ball. The stationary side is also a ball, being two balls joined along \(D_j\). Their new interface uses \(D'_j\) instead of \(D_j\).

2. Insert two ordinary tetrahedra \(Q^-,Q^+\), each with parameter vertices \(u,v,x,y\). Pair their faces \(uxy\) with \(uxy\), and \(vxy\) with \(vxy\), by the identity on named vertices. Their union is a ball whose boundary consists of two copies of \(D'_j\).

3. Attach one boundary copy to the stationary side and the other to the moving side. Assign \(Q^-\) to the stationary ball and \(Q^+\) to the moving ball.

Thus the stationary ball has gained the five-tetrahedron packet
\[
P_j=T^*\cup_{D'_j}Q^-.
\]
Its two boundary doors are copies of \(D_j\). The moving ball is again exactly \([u,v]*C_q\), using \(Q^+\) as its replacement tetrahedron. Its interface is again exactly the bipyramid sphere.

All pairings above are specified by named vertices and physical face occurrences. In particular, the two \(uv\) edges in the inserted two-tetrahedron ball are **different physical edges**. This is essential.

Finally, stellarly subdivide \(Q^+\) to prepare the next pending packet. Relative to the preceding prepared state, the increase is
\[
\boxed{\Delta N=2+3=5.}
\]
A further boundary rotation normalizes the pending packet to the reference sector. It does not move any archived packet.

The archived vertex \(m\) retains actual edges to \(u,v,x,y\). A finite role mark can select \(mx\) as its target record. Every stage consists of two actual balls glued along their whole boundary, so the entire space is \(S^3\).

**Why this genuinely reusable reset still loses the word.** For distinct \(j\), the interiors of the disks \(D_j\) are disjoint. In the construction just specified, inserting packets at different disks commutes: the resulting stationary ball is the original ball with a stack of \(n_j\) identical packets inserted at each \(D_j\). The common rims introduce no additional choice of pairing.

Consequently, after normalizing the pending packet, the terminal construction depends only on
\[
(n_0,\ldots,n_{q-1}),\qquad \sum_j n_j=s,
\]
rather than on the word of length \(s\). It therefore supplies at most
\[
\binom{s+q-1}{q-1}
\]
terminal marked states in this particular implementation.

The physical edge links make the loss visible. Each deposited packet has a private \(uv\) edge with link cycle
\[
x,m,y,
\]
whereas the live moving \(uv\) edge again has link \(C_q\). There is no common edge whose terminal word orders the deposited \(m\)'s. The subgroup dictionary reads these existing links; it does not recover their insertion chronology.

**A concrete obstruction to the simplest fixed-pole tether repair.** Suppose one tries to retain chronology through record vertices \(m_1,\ldots,m_s\), while keeping both kinds of triangles
\[
u\,m_i\,w_{a_i},
\qquad
u\,m_i\,m_{i+1}.
\]
The first triangles are already present in the deposited packets. The second would realize chronological bypasses directly at \(u\).

Then \(\operatorname{lk}(u)\), a triangulated sphere, contains the graph
\[
m_1-m_2-\cdots-m_s,
\qquad m_iw_{a_i}.
\]
This cannot accommodate even the word
\[
abc\,abc\,abc
\]
on three distinct targets. Contract each of the three consecutive three-vertex blocks of the \(m\)-path, and delete the two edges between blocks. Each contracted block is adjacent to all of \(a,b,c\), giving a \(K_{3,3}\) minor in the vertex link.

Thus a repair that keeps all target spokes and all chronological connections **cofacial with \(u\)** is impossible, regardless of its tetrahedron budget. A successful tether must leave this common vertex link somewhere.

Merely using the two-edge paths \(m_i-u-m_{i+1}\) avoids that planar graph only by losing the chain: their union is a hub. Supplying a chronological pairing of its spokes externally would be precisely the forbidden history ordering.

The remaining constructive obligation is therefore narrower than “restore the symmetric boundary”:

> After the explicit packet deposit, create an actual connection from the previous archive endpoint to \(m\), leaving the common \(u\)-link, and expose the next pending connection while retaining all previous connections and the two-ball interface. Its total retained cost must be \(o(\log q)\) per deposit.

I have neither face pairings nor a disk decomposition accomplishing that off-pole reset. The displayed construction pays for target selection, deposit, and renewed \(\Sigma\); it does **not** pay for chronological transfer. Accordingly, \(N=B(q)+5s\) here is not a \(q^s\)-word construction and gives no superexponential lower bound.