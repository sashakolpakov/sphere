# Cyclic registrations on an ordered tree of Schreier paths

Use the [moving-sheet description](restricting-square-registrations-to-the-moving-white-sheets.md). Let $(X,R)$ be connected and planar, $U=RX$, and let every $U$-cycle meet $H$, of size $h\geq1$. Cutting the outgoing arrows of $U$ on $H$ leaves exactly $h$ paths, named by their ends. Let $l(i)$ be the end of the path containing $Xi$ for $i\in H$, and let $\theta$ be the first return of $U$ on $H$. The fixed linear orders on the paths order each list $l^{-1}(j)$, by the positions of the sheets $Xi$. Let $\pi$ range over full cycles on $H$. Close each path end $i$ to the start of path $\pi i$ to form $S$ and set $Y=XS^{-1}R$. In particular $S$ is full and $Y$ is supported on $XH$.

Assume $l\theta=l$. Suppose $l$ has a connected functional graph, with unique directed cycle of length $k$. Then the square group at every planar white registration is cyclic of order $k$. In particular, if $k=1$, every planar registration passes automatically. In this last case the number of possible **named** cycles $\pi$ is at most $C^h$ for an absolute constant.

## Square words and the planar test

After contracting the fixed-sheet identifications, put one generator $g_i$ on each path $i$, and set one to $1$. The remaining squares are
$$
          g_{l(i)}g_{l(\theta^{-1}\pi i)}^{-1}g_{\pi i}g_i^{-1}=1.
$$
The assumption $l\theta=l$ rewrites these as $g_{l(\pi i)}^{-1}g_{\pi i}=g_{l(i)}^{-1}g_i$. Since $\pi$ is full, all the differences equal one element $z$. Following the unique $l$-cycle imposes $z^k=1$. Each tree attached to that cycle has its successive variables determined by $g_i=g_{l(i)}z$. With the tree edge chosen on the cycle this eliminates every other generator and leaves precisely $\langle z\mid z^k=1\rangle$.

In the cyclic order of $S$, the sheets of $XH$ appear in the order $\kappa(\pi)$ defined by reading $\pi$ and concatenating the corresponding nonempty child lists. Here and below we identify $Xi$ with $i$ on that subset. Deleting the $Y$-fixed leaves off $XH$ leaves the white pair $(\pi^{-1}\theta,\kappa(\pi))$. Thus the white planar condition is exactly
$$
             q=\theta^{-1}\pi\ \leq\ \kappa(\pi)
$$
in transposition geodesic order, meaning $c(q)+c(q^{-1}\kappa)=h+1$. On positions around the $\kappa$-circle this says $q$ is a noncrossing partition permutation, giving at most $4^h$ choices.

## Counting orders on the fixed rooted tree

For a nonempty child list $J=l^{-1}(j)$ of size $m$, the restriction of $\theta$ to $J$ has an anonymous code of $O(m)$ bits in the fixed order of that list. To see this, restrict both rotations of the black plane map $(X^{-1},U)$ to $J\cup XJ$, keeping cyclic order. This restricted map is connected since all $Xi$ with $i\in J$ lie on the same $U$-path, and each pair $i,Xi$ stays on one $X$-cycle. It is planar and has at most $2m$ edges. Mark the two subsets, and specify the first $X$-image in the order of the original path. In that order the other images are recovered by reading their $U$-cycle. The inverse first-return black rotation takes each $i$ to the retained site $Xi$. Reading first return of $U$ on $J$ now recovers $\theta|_J$, since $J$ is a union of entire $\theta$-cycles. Rooted planar rotation maps on $O(m)$ edges have exponential inventory. For instance a spanning tree with cyclic corner orders is a plane tree; the remaining edges can be specified by their ends in ordered corner slots and a noncrossing pairing in the tree contour. The marks and the designated site also cost $O(m)$ bits.

Use the cyclic $\kappa$-positions as anonymous sheets. Record the following data.

1. The noncrossing permutation $q$ and the cuts into nonempty child lists, starting at a list boundary.
2. The local code for $\theta$ on each list. Together these local codes use $O(h)$ bits.
3. The subset of positions whose sheets are themselves nonempty parents, and a cyclic alignment of the ordered parents with the ordered child lists.

These data recover $\theta$ and $q$ on the anonymous positions, hence $\pi=\theta q$. Traverse this full $\pi$-cycle and read its marked parents. The alignment, with at most $h$ choices, matches them in sequence to the recorded child lists; this is their actual order by the definition of $\kappa$. Each list supplies the ordered children of its now identified parent. When $k=1$, the finite functional graph has a unique fixed root, giving a rooted tree after dropping the self edge. An isomorphism respecting that root and the ordered child lists is unique. Consequently the reconstructed tree identifies all sheets with the prescribed named tree and recovers the named $\pi$. The code count gives $C^h$ uniformly in the height and degrees of this tree.

The group computation isolates a full-cycle sector with automatic square cancellation. Its register is controlled by the single noncrossing condition because $\theta$ preserves each child set. If $l\theta\ne l$, the differences in the square calculation no longer remain constant along the full $\pi$-cycle.

## Sparse changes of parent

Keep the ordered parent tree with a unique fixed root, but now let $t$ be the number of sites $i$ at which $l(\theta i)\ne l(i)$. There are at most $C^h h^{2t}$ named full orders $\pi$ with a planar white pair, regardless of the square group. The local code above on $J\cup XJ$ always recovers the first return of $\theta$ on $J$. Take the disjoint union of those first returns over the nonempty child lists. This permutation agrees with $\theta$ on every input $i$ such that $l(\theta i)=l(i)$. Record the other $t$ assignments as ordered pairs of anonymous positions. The same decoding now recovers $\theta$, $\pi$ and the rooted tree.

The group calculation also simplifies at this parameter. The differences $d_i=g_{l(i)}^{-1}g_i$ obey
$$
            d_{\pi i}=g_{l(\pi i)}^{-1}g_{l(\theta^{-1}\pi i)}d_i.
$$
Along the full $\pi$-cycle they remain constant except at $t$ places. The root generator can be set to $1$, and all other $g_i$ can be expressed successively by differences along the tree. Thus at most $\max(1,t)$ difference generators generate the filled stabilizer.
