# An exact commutator test for positive returns in the Nielsen mother

The [single-permutation flag criterion](a-single-permutation-and-a-nielsen-automorphism-in-the-flag-mother.md) admits a positive construction without searching over the fibre orders or the placement of the controls. Take two permutations \(t,v\) on \(m\) sites with \(q=c(t)=c(v)\). Each \(v\)-cycle gives a letter. For each \(t\)-cycle read its letters in order as one positive cyclic relator. Assume this presentation defines the trivial group. Let \(o\) be the number of joint orbits of \(t,v\).

There exists a passing table of the flag mother with these first returns and exactly one controlled index on each \(t\)-cycle **if and only if**
\[
               c(t^{-1}v t v^{-1})=m+2o-2q.                 \tag{1}
\]
Every such pair satisfying (1) gives a sphere of \(30m\) tetrahedra. The pair is recovered from its flag table up to simultaneous renaming. In particular, the number of simultaneous conjugacy classes of passing pairs is at most \(48S_{30m}\). The control letters can occur arbitrarily often. The test uses the literal positive presentation and one permutation cycle count.

## An incidence-rank bound purely from permutation matrices

Form the \(c(t)\)-by-\(c(v)\) matrix \(M\) of orbit intersection sizes. Without any assumptions of equal cycle counts or normal generation one has, over the reals,
\[
       2(\operatorname{rank}M-o)\ \le\
             \operatorname{rank}(tv-vt)=m-c(t^{-1}v t v^{-1}).    \tag{2}
\]
Regard \(t,v\) as orthogonal permutation operators. Let \(E=\ker(t-I)\), and let \(P,Q\) be the orthogonal projections onto \(E,\ker(v-I)\). The rank of \(Q|_E\) is the rank of \(M\), by using cycle indicators on both sides. For \(L=\{x\in E:vx\in E\}\), the map \(x\mapsto vx-x\) takes values in \(\ker(Q|_E)\) and has kernel of dimension \(o\). Thus \(\dim E-\dim L\ge\operatorname{rank}M-o\).

In the decomposition \(E\oplus E^\perp\), the upper left block of \(tv-vt\) is zero. The lower left block is \((t-I)v|_E\), of rank \(\dim E-\dim L\). The upper right block is \(Pv(I-t)|_{E^\perp}\), of the same rank: \(I-t\) maps \(E^\perp\) onto itself, and the kernel of the adjoint of \(Pv|_{E^\perp}\) is \(E\cap vE=vL\). The ranks of these off-diagonal blocks add to a lower bound for the rank of the whole matrix, by projecting its image onto \(E\) and using its image from \(E\) in the complementary block. Finally \(tv-vt\) has the displayed nullity because one can multiply by permutations on either side to obtain \(I-t^{-1}vtv^{-1}\) up to sign. This proves (2).

For the positive cyclic presentation above, \(M\) is its abelian relation matrix. Triviality forces \(\operatorname{rank}M=q\). It also forces a perfect matching between the \(t\)-cycles and \(v\)-cycles using actual intersections: the determinant expansion contains at least one nonzero term. Each joint component is consequently balanced.

## Necessity from cutting the two first-return permutations

Use \(u_i,w_i\) for the two names at site \(i\), keeping \(v\) for the second return permutation. Let \(\rho_0\) be \(t\) on \(u\) and \(v\) on \(w\). Choose one controlled index \(r\) on each \(t\)-cycle and match that cycle to one \(v\)-cycle; choose its first fibre entry \(h\) on the latter. Joining the two lists gives \(\rho=\Lambda\rho_0\), where \(\Lambda\) is the product of the \(q\) disjoint transpositions \((u_r,w_h)\). Conversely every table with one control per \(t\)-cycle has this form. Eliminating the intervening generators in the equations \(u_i u_{f(i)}=u_{t i}\) gives exactly the positive \(t\)-cycle words over the \(v\)-cycles. The assignment of the names of these \(q\) letters is immaterial.

Put \(A(u_i)=w_i,\ A(w_i)=u_{vt i}\). The permutation \(D_0=A\rho_0^{-1}\) alternates banks, with \(u_i\mapsto w_{t^{-1}i}\) and \(w_i\mapsto u_{vtv^{-1}i}\). Its cycle count equals \(c(t^{-1}v t v^{-1})\). The cycle count required of \(D_0\Lambda\) in the flag criterion is \(m+2-q\). For global connectivity the joining transpositions must connect the \(o\) joint components of the old permutations. Choose \(o-1\) of them as a component spanning tree and apply them first. Every one merges two cycles. Every remaining transposition raises the count by at most one. It follows that
\[
              m+2-q\ \le\ c(D_0)+q-2(o-1).
\]
Applied to full-rank \(M\), (2) gives the opposite inequality on \(c(D_0)\), proving necessity of (1). When \(o=1\), equality means that all joining chords split cycles. For a given \(t,v\) they therefore pair sites within individual \(D_0\)-cycles in noncrossing order. Marking all their selected ends and their noncrossing matchings costs \(O(m)\) bits for this connected case.

## An explicit placement attaining the bound

Take any of the perfect matchings supplied by \(M\). In each matched intersection choose a site \(h\), and use the controlled position \(r=th\) in its \(t\)-cycle. Then \(D_0(u_r)=w_h\). All \(q\) chords have disjoint endpoints and join adjacent positions on their \(D_0\)-cycles. Each splits off a singleton without interfering with the others. For \(o=1\) this attains the required value immediately.

For \(o>1\), reserve one such chord per joint component. Keep all unreserved chords and cyclically reassign the \(w_h\) ends of the reserved chords through all \(o\) components. Apply the unreserved chords first. The ends of each reserved original pair are still on the same cycle in its component. The first \(o-1\) reassigned chords in component cyclic order now join these \(o\) cycles into one; the last one splits it. Thus the total count is \(c(D_0)+q-2(o-1)=m+2-q\). The reassignment matches every \(t\)-cycle to one \(v\)-cycle as before and only renames the abstract letters in the group presentation. It connects the joint components, giving the connectedness required of \(\rho\) and the pairings \(u_i,w_i\). This proves the construction. The recovery and the factor 48 follow by taking the intrinsic two first returns in the flag test.

## Every flag table embeds in this positive problem with lengths two and three

The reduction in the other direction has linear cost and keeps the commutator cycle count **exactly**. Write \(t_0,v_0\) for the two first returns of a mixed-cycle permutation \(\rho\) on \(2n\) names \(u_i,w_i\). Write \(A_0(u_i)=w_i,\ A_0(w_i)=u_{v_0t_0 i}\). From \(\rho\) construct \(t,v\) on \(9n\) sites as follows. Use sites \(a_i,b_i,d_i\) for each index, and \(g_k,X_k,Z_k\) for every original name \(k\). The cycles are
\[
\begin{array}{c|l}
t &(a_i\,b_i\,g_{u_i}),\quad(d_i\,g_{w_i}),\quad(X_k\,Z_k)\\
v &(b_i\,d_i\,X_{w_i}),\quad(a_i\,X_{u_i}),\quad(g_k\,Z_{\rho k}).
\end{array}
\]
Each permutation has \(n\) triples and \(3n\) transpositions. The two families of triples meet exactly at the \(b_i\), once per triple. The \(v\)-cycles are letters \(w_i,u_i,z_{\rho k}\), in the displayed order. The \(t\)-cycles give the positive relations \(u_i w_i z_{\rho(u_i)},\, w_i z_{\rho(w_i)},\, k z_k\). Eliminate \(z_k=k^{-1}\). The resulting presentation is exactly the input Nielsen group. The orbits of \(t,v\) are the components of the original names under \(\rho\) and the edges \(u_i,w_i\): within each index the incidences in the first two displayed columns join the local roles, and the last family joins index \(k\) to index \(\rho k\). In particular connected flag inputs give connected pairs.

Put \(C=t^{-1}v t v^{-1}\). One invariant set consists of the \(Z_k\), where \(C(Z_k)=Z_{\rho^{-1}k}\). In the complement, take first returns on \(a_i,b_i\), read as \(u_i,w_i\). Put \(h_{u_i}=b_i,\ h_{w_i}=d_i\). From either marked name \(k\) the first step reaches \(h_{\rho^{-1}k}\). If the encountered inverse image is \(u_j\), this is already \(b_j\). If it is \(w_j\), start at \(d_j\). The subsequent steps are
\[
 d_j\longmapsto X_{\rho(u_j)},\qquad
 X_{w_i}\longmapsto X_{\rho(w_i)},\qquad
 X_{u_i}\longmapsto g_{w_i}.
\]
Thus the last step of this chain reaches \(g_{w_{t_0j}}\). From \(g_k\) the next site is \(g_{u_i}\) when \(\rho k=u_i\), or \(a_i\) when \(\rho k=w_i\). The first marked site reached is therefore \(a_{v_0t_0 j}\). Since all input cycles are mixed, every complementary circuit meets the marked set. Its first return is \(A_0\rho^{-1}\), proving the identity
\[
                  c(C)=c(\rho)+c(A_0\rho^{-1}).
\]
In particular the original prefix test is exactly (1) on \(9n\) sites with \(q=4n,\ o=1\).

The input is recoverable up to simultaneous renaming. Identify the \(b_i\) intrinsically as the common sites of the two families of triples. Their two cyclic orders distinguish \(a_i,g_{u_i},d_i,X_{w_i}\). Then \(t(d_i)=g_{w_i}\), \(v(a_i)=X_{u_i}\), and \(t(X_k)=Z_k\) distinguish all remaining sites. Reading \(v(g_k)=Z_{\rho k}\) recovers \(\rho\).

Consequently the entire sphere-growth problem reduces, within the exponential factor and linear range of the flag theorem, to connected positive cyclic systems with row and letter degrees only two and three. More explicitly, let \(p_{9n}\) count, modulo simultaneous renaming, connected pairs having these cycle types and triple intersections, trivial positive cyclic presentation, and \(c(t^{-1}v t v^{-1})=n+2\). Then \(r_n\le p_{9n}\le 48 S_{270n}\). An unbounded \(\log p_{9n}/n\) would give the desired sphere lower bound, and a uniform \(p_{9n}\le C^n\) would give the general exponential upper bound. This conclusion needs no choice or enumeration of return orders on control fibres.

## Eliminating every doublet relator at once

There is an additional necessary structure for any passing pair counted by \(p_{9n}\), including pairs outside the displayed recoding. Make a graph on the \(4n\) letters whose \(3n\) edges are the two-letter relators, with incidence counted by occurrence. It has maximum degree two. Each three-occurrence letter meets exactly one triple relator and has two remaining occurrences. Each other letter has only two occurrences in total. A component which is a path with isolated vertices allowed supplies one free variable after imposing the doublets; successive letters are alternately this variable and its inverse. A cycle also supplies one variable modulo two. The number of path components is \(4n-3n=n\), independent of the number of cycles. If even one cycle were present, more than \(n\) independent variables modulo two would remain before imposing the \(n\) triple relators, contradicting triviality. Thus every component is a path. Transposing the integral incidence matrix gives the same conclusion on interchanging the roles of letters and relators.

In particular the full group has an exact presentation with \(n\) path generators and \(n\) signed three-letter relators. The signs on a path alternate along its actual list of doublet edges. A path has two occurrences at its ends in triple relators on two-occurrence letters (both on the same letter for an isolated vertex). Each three-occurrence letter along the path supplies one further occurrence at its marked triple. This permits unbounded use of a control path while keeping the original commutator test on bounded-degree permutations.
