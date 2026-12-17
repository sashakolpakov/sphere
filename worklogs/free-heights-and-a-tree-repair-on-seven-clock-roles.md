# Free heights and a tree repair on seven clock roles

In the [shared-height construction](two-barbell-returns-on-the-same-sheet-heights.md), let the seven roles be numbered from zero. A permutation is listed by its consecutive images. Take
\[
 x=(0,4,6,1,3,5,2),\qquad y=(1,2,3,0,5,4,6),\qquad f=(0,0,1,1,-1,0,-1).
\]
On \(k\) macro indices choose two arbitrary permutations \(S,T\). Each clock sends \((r,i)\) to \((xr,P^{f_r}i)\), using \(P=S\) or \(P=T\). Write \(X,J\) for the resulting two clocks. The gate permutation \(Y\) acts by \(y\) at fixed macro index.

## The two independent clocks

For either clock \(L\), each row has the form \(h_{Q_L(r,i)}=h_{r,i}h_{L^{-1}Y(r,i)}\). The following columns give the target roles and exponents applied to \(i\) in the final two subscripts.

| \(r\) | \(L^{-1}Y\) | \(Q_L\) |
| --- | --- | --- |
| 0 | \((3,-1)\) | \((3,-1)\) |
| 1 | \((6,1)\) | \((1,0)\) |
| 2 | \((4,1)\) | \((4,1)\) |
| 3 | \((0,0)\) | \((5,0)\) |
| 4 | \((5,0)\) | \((2,-1)\) |
| 5 | \((1,0)\) | \((6,1)\) |
| 6 | \((2,-1)\) | \((0,0)\) |

Rows zero, one and two kill every height at roles zero, six and two. The remaining rows say exactly
\[
 h_{3,i}=h_{5,i}=z_i,\qquad h_{1,i}=h_{4,i}=z_i^{-1}.
\]
All remaining nontrivial occurrences have unchanged macro index. This gives inverse substitutions, so the joint height presentation is the free group on the \(k\) letters \(z_i\), for every \(S,T\).

## Splitting one gate cycle at every macro index

Replace \(y\) by \(y'=(3,2,1,0,5,4,6)\), which splits its four-cycle into \((03)(12)\). Keep both clocks unchanged. The integers
\[
               p=(0,1,1,0,1,1,2)
\]
are constant on the cycles of \(y'\) and satisfy \(f_r=p_{xr}-p_r\). In the coordinates that divide the macro labels at role \(r\) by \(S^{p_r}\), the entire first clock and gate act just on the roles. For these pure roles the lists of images of \(x^{-1}y'\) and \(Q_x\) are \((4,6,3,0,5,1,2)\) and \((4,1,3,2,0,6,5)\). The first three height rows kill \(h_0,h_6,h_2\), as before, and rows three, six, four and five then kill \(h_3,h_5,h_4,h_1\), respectively. The first clock alone kills all heights in every macro copy.

Put \(a=T^{-1}S\), \(b=T^{-1}aT\). In these coordinates all dependence of the target on its schedules is through
\[
      G_0=1,\quad G_1=a,\quad G_2=ba,\qquad G_p=T^{-p}S^p.
\]
A second-clock step from \(r\) to \(xr\) carries the macro permutation \(G_{p_{xr}}^{-1}G_{p_r}\). The pure first-clock source generators \(x,Q_x\) are transitive on the seven roles, as their image lists show. Among the second-clock steps there is a step between levels zero and one and another between levels one and two. Thus the source components are exactly the joint orbits of \(a,b\). Indeed the steps generate \(G_1,G_2\) after composing with pure role paths, and every remaining generator lies in their group.

For the full Euler check set \(V_L=LY^{-1}LYL^{-1}\). The external face of the stated shared-height rotation has monodromy \(V_J V_X^{-1}\). At the role level both \(V\)'s are \(v=(6,1,4,3,2,0,5)\). The nonzero values of \(p_{vr}-p_r\) are \(2,-1,-1\), so the total defect of \(V_JV_X^{-1}\) is \(\delta(ba)+2\delta(a)\), with \(\delta(u)=k-c(u)\). For example on the target role \(vr\) this face acts by \(T^m S^{-m}\) for \(m=p_{vr}-p_r\), which has the same cycle count as \(T^{-m}S^m\). The four monogons have total defect \(12k\), since \(x\) and \(y'\) have four cycles on the seven roles, and each defect is counted twice.

Writing \(o\) for the number of joint orbits, the total source genus is consequently
\[
                g=o-k+\delta(a)+\tfrac12\delta(ba).
\]
Since \(a,b\) are conjugate this is exactly the total genus of the permutation map \((a,b)\) on the \(k\) macro indices. In particular a transitive planar \((a,b)\) gives a connected planar source, with trivial native group as proved above, and hence an unmarked sphere. Every such pair is attained by taking a conjugator \(T\) with \(T^{-1}aT=b\) and setting \(S=Ta\). The schedules \(S,T\) induce the same table whenever their pair \((a,b)\) is unchanged up to simultaneous renumbering. Rooted plane bipartite maps of \(k\) edges have only exponential inventory, so this repair succeeds at the cost of retaining just a planar map. [Recovery of plane-edge registrations](realizing-any-directed-plane-edge-map-with-visible-guards.md)
