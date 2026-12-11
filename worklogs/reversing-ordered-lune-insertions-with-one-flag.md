# Reversing an ordered sequence of lunes with one terminal flag

Let a site on a physical edge of a closed generalized three-manifold triangulation consist of a physical triangle together with a specified side of its parameter triangle mapping to the edge. A site gives a point on the cyclic edge link. At such a point the two banks are the two incident parameter tetrahedron facets. The faces and the sites below can be folded. On a four-edge-connected dual the two banks of each physical triangle lie in distinct tetrahedra, apart from the one-tetrahedron convention, which the construction also allows.

Choose an orientation and cut point for the cyclic link and choose sites \(x_1,\dots,x_t\) appearing in that order, with distinct underlying physical triangles and \(t\ge2\). Take a lune at \(x_1,x_2\), namely the native 0–2 move on the given two parameter-side occurrences. The original tetrahedra and their individual parameter facets persist. Call the original bank of each \(x_i\) in the sector immediately following that site its **forward bank**. The move attaches one new tetrahedron to this old bank at \(x_2\). In that new tetrahedron mark the exterior parameter facet glued to this bank and the parameter edge on that facet obtained by transporting the side of \(x_2\). Call the resulting marked site the outgoing gate. Repeat the same operation on the outgoing gate and \(x_3\), then on the resulting outgoing gate and \(x_4\), and so on. In each case the new outgoing gate is on the new tetrahedron opposite the **original forward bank of the fresh site**.

The local link description proves the construction is defined. Cutting at two specified points of a cyclic link splits it into its two intervals, with a new parameter sector closing each interval. The two new tetrahedra have the two resulting carrier occurrences as the parameter edges opposite the fresh degree-two edge. Their exterior facets meet the two banks on the corresponding interval at its endpoints. Any other occurrence of the carrier in an opened physical face has a short interval substituted at its previous location, preserving the circular order of the unopened sites and the specified banks. On the first move the interval on the forward side of \(x_2\) contains all remaining sites. On a later move from gate \(g\) to \(x_j\), the interval on the forward side of \(x_j\) comes back to \(g\) on the bank of the preceding new tetrahedron. That tetrahedron is the sector which closed the previous active interval, immediately before the forward bank at the previous fresh site. This argument tracks parameter sides throughout, so it still distinguishes separate occurrences of one physical edge in a folded triangle.

Consequently the active new tetrahedron has one exterior facet at its outgoing gate and its **other** exterior facet is glued directly to the preceding active tetrahedron, on the preceding outgoing gate. The face map carries its specified side to the preceding carrier parameter side. This is the successor relation that removes the need to register intermediate moves. It describes a face adjacency of tetrahedra, independent of the presence or absence of any other short edges in the host.

**Inverse.** Record just the final degree-two edge, one of its two incident tetrahedra (the active one), and one of the two exterior facets of that tetrahedron (the outgoing gate). The specified carrier parameter side is the edge opposite the recorded degree-two edge in this tetrahedron. Before performing the 2–0 move, cross each exterior facet and transport the carrier side by its affine gluing. The bank across the outgoing gate gives the most recent original selected site after flattening. The bank across the other exterior facet lies in the preceding active tetrahedron, and specifies its outgoing facet and the side opposite its own marked degree-two edge. This tetrahedron survives the flattening. Continue with this recovered mark. On the first lune both of the recovered banks give original sites. The prescribed length tells the inverse when to stop. The last physical site is recovered even from the opposite bank, since both banks give the same parameter triangle and side after flattening.

For a flagged four-edge-connected one-vertex sphere stock \(q_n\), order all choices from the original flag and choose one site for each incident physical triangle of each carrier. Let \(h_T(e)\) count these triangles. The [direct lune construction](edge-degree-tails-at-the-sphere-growth-rate.md) preserves the flag, sphere, one vertex and dual connectivity. With \(N=n+2t-2\) the inverse therefore gives
\[
      \sum_{T:\,|T|=n}\sum_e \binom{h_T(e)}t \ \le\ 4(N+1)q_N .
\]
There are at most \(N+1\) choices for the last edge and four choices of incident tetrahedron and exterior facet. In particular the single-edge moment can be summed at \(x=L^{-2}\) for any finite \(L>\max(1,\limsup q_n^{1/n})\), up to a polynomial factor in \(n\).

For face-disjoint lists on \(b\ge1\) different carriers with \(t\) total sites, order the marked edges from the original surviving flag in the output. Each list only opens original faces assigned to its own carrier and fresh gates internal to its own list. At a different carrier this inserts short sectors at the opened face incidences and preserves the order of all unused incidences. In particular all the forward banks, affine transports and internal gluings of the other lists are unchanged. Each list can be installed last and undone first. Determine the list lengths from an ordered composition of \(t-2b\) into \(b\) nonnegative parts. For fixed \(n,t,b\), all admissible input selections are bounded in number by
\[
 q_N\binom{N+1}b\,4^b\binom{t-b-1}{b-1}, \qquad N=n+2t-2b .
\]
The two-binomial overhead depends on the count of occupied carriers. For \(t\le2n\), \(b\le D/H\) and \(0<D/H\le n\), its logarithm, including the four terminal orientations, is \(O((D/H)\log(\mathrm e nH/D))\). Thus the multi-carrier moment on such a degree-mass stratum can likewise be summed with the single-edge base \(x=L^{-2}\).

The [native Regina verifier](verify_single_flag_lune_chain.py) exhausts all selections with distinct physical faces in two one-vertex sphere hosts with repeated edge sides. It randomly relabels each result, decodes it from its single terminal orientation and the length, and checks every recovered original triangle-side occurrence individually.

### Counting every occurrence on a physical triangle

The inverse distinguishes *which* side of an original parameter triangle was used. Thus in the single-edge count one may replace \(\binom{h_T(e)}t\) by the coefficient of \(x^t\) in
\[
       \prod_{f\ni e}(1+r_{fe}x)
\]
where \(r_{fe}\) counts sides of \(f\) mapping to \(e\). For \(x>0\), concavity of \(\log(1+rx)\) for \(0\le r\le3\) bounds the product below by \((1+3x)^{d_e/3}\). In particular, at finite rate \(\Lambda\), the upper penalty in log rate for requiring a physical edge of degree at least \(\delta n\) is at least \((\delta/3)\log(1+3\Lambda^{-2})\).

There is also no need to give each physical triangle an owner before counting simultaneous lists. On a fixed host take a set \(A\) of edges of degree at least \(H\) and let \(D=\sum_{e\in A}d_e\). On each physical triangle \(f\) one may mark nothing or any one of the \(k_f=\sum_{e\in A}r_{fe}\) sides belonging to \(A\). These choices have total weight \(\prod_f(1+k_fx)\), assigning weight \(x\) per site. Delete every edge list containing a single selected site. For a fixed remaining selection, all preimages together have weight at most its weight multiplied by \(\prod_{e\in A}(1+d_ex)\): each omitted edge can contribute at most one of its sites. Reinstatements which collide on a triangle only reduce the true multiplier. The lawful face-disjoint lists of length at least two therefore have total weight at least
\[
          \frac{(1+3x)^{D/3}}{(1+Hx)^{D/H}} .
\]
Here \(d\mapsto\log(1+dx)/d\) is decreasing on the positive half-line. Each lawful selection is an input to the multi-carrier inverse just proved. In particular for a fixed mass stratum \(D\), every occupied list count obeys \(b\le D/H\). Summing over \(t,b\) multiplies the bound by at most a polynomial in \(n\). Taking \(x=L^{-2}\), the log of the resulting stratum count is bounded above by
\[
 n\log L-\tfrac D3\log(1+3L^{-2})
 +\tfrac DH\log(1+HL^{-2})
 +O\!\left(\tfrac DH\log(\mathrm e nH/D)+\log(n+1)\right)
\]
under \(0<D/H\le n\). The constant term in the logarithm of the count also depends on \(L>\max(1,\Lambda)\), through the uniform finite-rate bound on \(q_N/L^N\).

### The exponential moment at the radius of convergence

For a flagged host \(H\) of size at least two take the root carrier \(e=e(H)\) between its first two parameter corners. The first three corners name a face \(f_0\), its specified side on \(e\), and one bank. Use this bank to orient the circular walk at that site. Independently at each other physical face \(f\) incident to \(e\) choose nothing or one of its \(r_{fe}\) parameter sides on \(e\).

For a nonempty selection insert the fixed three-vertex four-tetrahedron donor of the [path construction](closing-a-chain-of-sphere-blocks-by-one-lune.md) at \(f_0\), matching its embedded entrance side to the root side. The donor exit on the same edge takes the place of the initial site. Form the first lune between this exit and the first selected original site. The one-interface path closes to a four-edge-connected block. Use ordinary ordered lunes on all later selections, recording only the final flag from the one-flag inverse. In particular the active tetrahedron at every fresh original site faces the original forward bank there. The insertion of the donor can add interval sectors at multiple occurrences of \(f_0\); they leave the order of all selected sites unchanged. If \(j\ge1\) faces were selected, the output size is \(|H|+4+2j\). Its single ordered tetrahedron flag can distinguish the specified terminal tetrahedron, its outgoing facet and its directed carrier side.

The decoder does not require \(j\) or \(|H|\). Undo the oriented sequence until the dual first acquires a two-edge cut. Every later forward stage was performed on a four-edge-connected block and preserved it; the first lune alone was performed on a path with a single two-edge bond. The first appearance of a cut is therefore the exact stopping rule. At that stage the just-opened original site identifies the host end (its forward bank is in an original tetrahedron), and the other just-opened bank identifies the expected donor exit and its parameter carrier side. Cut the unique interface and detach the donor. Its entrance and exit now have three distinct true vertices and their common physical carrier specifies a unique side of the entrance. The two old bank maps identify the precise host side even if two or three sides of the restored host triangle are the same physical edge. The root flag of the host has at most four possibilities: either bank at this recovered \(f_0\), and either ordering of the two parameter endpoints on its recovered side. The other two parameter corners are determined. All the other selected original triangle sides have already been recovered by the oriented reversals. Thus each output flag accounts for at most four inputs, uniformly in sizes and selection length.

With \(Q(z)=\sum_{n\ge2}q_nz^n\), put
\[
   P_H(x)=\prod_{f\ni e,\,f\ne f_0}(1+r_{fe}x).
\]
The nonempty construction gives coefficientwise
\[
              z^4\sum_H z^{|H|}\big(P_H(z^2)-1\big)\ \preceq\ 4Q(z).
\]
The subtracted term exactly accounts for the list containing only the initial site. By the [ordered-word inequality](closing-a-chain-of-sphere-blocks-by-one-lune.md#ordered-block-words-and-the-critical-series), finite growth implies \(R=1/\Lambda>0\) and \(Q(R)<\infty\). Since \(r_{f_0e}\le3\), use \(P_H(x)\ge(1+3x)^{(d_e-3)/3}\) to conclude at the endpoint itself that
\[
 \sum_H R^{|H|}(1+3R^2)^{d_{e(H)}/3}
            \ \le\ (1+3R^2)(1+4R^{-4})Q(R)<\infty.
\]
This is an exponential moment of the actual root incidence under the critical probability proportional to \(R^{|H|}\) on flagged blocks. No arbitrary slack in the radius or polynomial weight in the tetrahedron count occurs.

The same [native verifier](verify_single_flag_lune_chain.py) constructs randomly relabelled sentinel outputs using one through seven additional faces of the folded host. In each case it stops at the first actual dual cut without receiving the length, opens the interface, uses the three distinct donor vertices to transfer the entrance side back to the folded host, and checks the original host signature and every selected side.
