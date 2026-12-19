# Full alternating image already in the modular subgroup

Write the [flag mother](mother-group-permutation-coordinates.md) as
$$
 \Gamma=\langle a,b,t\mid a^3=b^3=(ab)^2=t^2=(at)^2=1\rangle ,
 \qquad P=\langle b,t\rangle,\qquad p=b^{-1}t .
$$
All actions have free restrictions to the two finite factors. Write $A=a,B=ab,C=at$, so $p=BC$. Products act rightmost first.

**Theorem.** On any $12m$-site action with $P$ transitive and $p$-cycle lengths at most 24, a fixed substitution adds 360 sites and preserves the entire group of the point stabilizer modulo the based first returns. On its output
$$
                {\rm im}(P)={\rm im}(\Gamma)=A_{12(m+30)} .
$$
For a fixed output there are at most 94 input classes up to simultaneous conjugacy. All new return lengths are at most 47.

In particular take $D_j$ to count simultaneous conjugacy classes of passing actions on $12j$ sites with this alternating image already on $P$ and maximum width 47 or less. The unmarked one-vertex count satisfies
$$
          g_n\le 94\sum_{m=n}^{7n}109^m D_{m+30},
          \qquad D_j\le 2g_j .
$$
This uses the [width reduction](../bounded-degree-one-vertex-recoding.md) and the two choices of orientation. Together with the [one-vertex reduction](../sphere-reduction.md#starting-from-generalized-face-pairings) it gives equivalence for unbounded logarithmic rate and for exponential upper bounds. Thus even requiring the modular permutations alone to generate the full alternating group leaves the growth problem intact.

## A replacement on 60 sites

The [standalone calculation](verify_alternating_flag_marker.py) gives the three literal arrays $A,B,C$ of the piece, with sites numbered from zero. It is the five-copy table underlying the [four-extra-copy join](four-tetrahedron-joins-at-the-one-vertex-growth-rate.md). Here are the substitution and the group check entirely on the permutations.

There are five regular $A,B$ orbits numbered 0 through 4. Open the $C$ pairs between the $A$ triple of site 37 and its mate. On the host choose any site $i$. For $j=0,1,2$ put
$$
                  u=A^j i,\qquad v=A^{-j}37
$$
in the respective copies. Replace the two pairs $(u,Cu),(v,Cv)$ by $(u,v),(Cu,Cv)$, with the right sides using the old arrays. This preserves order reversal and the regular finite-factor actions. The $A,B$ copies in the piece are connected through internal $C$ pairs, so the new action remains connected.

Of the $BC$ cycles in the piece, six meet the open triples and each contains just one exposed site. The widths at $37,45,44$ are $2,4,2$ respectively, equal on their partners. Thus a host $C$ step from $u$ follows an inserted path starting at $v$, then exits from the old $Cv$ to the old $Cu$. It adds the indicated width to the original return. All old cycles survive, even if one cycle visits several of the six sites. The other ten cycles lie entirely inside and have lengths $2,2,2,2,4,4,5,5,9,9$.

For $P$, remove the $t$ arrows at the six sites in the piece. The three remaining $\langle b,t\rangle$ components have sizes $42,12,6$, each joining one original $t$ pair of exposed sites. In particular $A^{-1}v$ and $Cv=t A^{-1}v$ remain connected.
The two new $t$ pairs connect these sites to $u$ and the old $tu$, respectively. Hence transitivity of $P$ survives.

Use the stabilizer presentation on the graph of $A,B$ orbits with one directed letter for each pair of $A$ triples exchanged by $C$. Pin a spanning tree. On walking a $BC$ cycle read the signed letter of every $C$ step. These are the return words by the free action on the finite factors, or directly by contracting the two types of finite-factor orbits in the amalgam tree.

Number the nine internal letters by the first unseen $A$ triple in increasing site order, using the positive direction on that triple. Pin letters $1,3,4,7$, a spanning tree inside the piece. One direction from each pair of internal return words is
$$
\begin{gathered}
 (1,4,8,-7,-3),\quad (2,3,-6,-1,-2,-2,3,-5,-1),\\
 (4,9,-7,-6),\quad (6,-5),\quad (8,-9).
\end{gathered}
$$
They kill $8,9,6,5$ successively and then $2$ by exponent $-1$ in the second word. Extend the old tree by the internal tree and one of the new connections to the host. If the replaced letter belonged to the old tree, replace it there by both connections. After eliminating the internal letters the two connections in series read exactly one old letter or the identity for a tree letter. This recovers the entire old group.

## An isolated three-cycle

Start with the sixty-site arrays and insert four more pieces successively at **site 1**, then one at **site 0**, keeping the old names and appending the new ones. Insert this combined piece in the host using the original exposed pair at 37. These substitutions are equivalently performed by first inserting the original piece in the host and then making the five insertions within it.

The six exposed paths are unchanged. Each old host cycle increases by at most eight, since each $C$ pair has its two sites on opposite cycles of $BC$ in an alternating circuit. The combined piece has sixty internal cycles. Exactly two have length 47, the others at most nine. Thus a power $R$ of $p$ acts as $p$ on the two long cycles and trivially elsewhere, by choosing the exponent zero modulo the other lengths and one modulo 47. Put
$$
             S=b R b^{-1},\qquad T=b^{-1}R b,\qquad W=S^{-2} T R^3 .
$$
Everything moved by these permutations is in the piece since $b=A^{-1}B$ acts within twelve-site copies. The [array check](verify_alternating_flag_marker.py) gives nontrivial lengths $121,3,4,52$ for $W$, and
$$
                  W^{52\cdot121}=(9\ 10\ 11).
$$
Sites $9,10,11$ form a $b$ cycle in this order. Also $p^{24}(10)=11$ on one of the 47-cycles and $p(t9)=11$.

Join the three sites in the support of every $P$-conjugate of this three-cycle. The resulting components are permuted by $P$. The component containing $9,10,11$ is invariant under $b$ and $p^{24}$. It contains the whole 47-cycle of 10 since $24$ is coprime to 47, so contains $t9$ and is invariant under $t$. By transitivity it contains all sites.

Three-cycles with connected supports generate the alternating group. Indeed start with one triple. An additional triple meeting the known set in two points extends its alternating group by one point, by conjugation and inversion. If it meets in only one point, conjugate to change that point inside the known set. Multiplying by the inverse of this conjugate gives a triple meeting the known set in two points, then the original triple adds the remaining point.
All three mother generators act evenly, since $a,b$ have order three and $t$ is a product of $6(m+30)$ transpositions. This proves the image assertion.

Finally site 1 lies on a 47-cycle. There are just 94 choices for its image. From this one image the named internal table propagates along $A,B$ and the internal $C$ arrows, because the open piece is connected. Reconnect the external partners of each of the three exposed pairs to recover the original table. Thus at most 94 classes can yield the output.
