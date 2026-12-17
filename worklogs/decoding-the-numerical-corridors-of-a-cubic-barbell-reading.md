# Decoding the numerical corridors of a cubic barbell reading

Consider arbitrary cyclic numerical layouts of the two-active triples in the [partial barbell](completing-partial-injections-on-the-barbell-clock.md). The cycle completion consists of triples
\[
             (a_i,b_{\sigma(i)},g_{\tau(i)}),\qquad 1\le i\le m,
\]
where the \(a,b\) sites are active and the \(g\) sites are guards. Number the three lists independently in numerical order. Mark the supplied arrows on the physical page and the three roles on the numerical clock. The following inverse holds even for nonplanar pages.

From a \(b\)-site, walk forward in the numerical order through successive \(b\)'s. Define \(\mu(j)\) to be the first \(a\)-index reached starting at \(b_j\), or zero if a guard comes first. Likewise \(\nu(i)\) is the first \(a\)-index reached starting just after \(a_i\) and skipping \(b\)'s, or zero at a guard. The nonzero arrows of \(\nu\) are disjoint finite directed paths. Set \(\lambda(i)=\mu(\sigma(i))\). The native presentation, putting \(x_0=1\), is exactly
\[
                 x_{\lambda(i)}x_i=x_{\nu(i)},\qquad 1\le i\le m.
\]
Indeed the row at \(b_j\) identifies its height with that at its numerical successor. Eliminating those heights gives the displayed rows at the \(a_i\).

**Exact inverse.** For a fixed marked physical page and numerical role layout, there is at most one pair \((\sigma,\tau)\) for each function \(\lambda\). In particular, a large numerical fibre of \(\mu\) introduces no ambiguity once \(\lambda\) is specified.

Write \(R=\tau\sigma^{-1}\). There are three physical slots per station, possibly widely separated. Write \(A_j\) for the gap at \(b_j\), and \(D_j,G_j\) for the gap and retained slots at \(g_j\). The slots of the tokens \(a_i,b_j,g_j\) are \(A_{\sigma(i)},D_{R(j)},G_j\), respectively. The known arrow for a numerical \(b_j\)-row starts at \(G_{R(j)}\). Its endpoint is \(D_{R(k)}\) if its immediate numerical successor is \(b_k\), \(A_{\sigma(k)}\) if that successor is \(a_k\), and \(G_k\) if it is \(g_k\). The known arrow of an \(a_i\)-row starts at \(D_{\tau(i)}\) and ends at the slot of its numerical successor.

Process the \(a\)'s backwards along the paths of \(\nu\). To obtain \(\tau(i)\), start at the known physical slot of the next numerical guard or the next \(a_{\nu(i)}\); the latter slot is known from the already recovered \(\sigma(\nu(i))\). Read the \(b\)-rows between that site and \(a_i\) backwards. A predecessor \(G_j\) identifies the current \(b\)-token slot as \(D_j\). The last predecessor is \(D_{\tau(i)}\), as claimed. This part of the algorithm uses only \(\sigma(\nu(i))\) when \(\nu(i)\ne0\).

Now follow the \(b\)-row starting at \(G_{\tau(i)}\). Each time a row ends at \(D_j\), continue at \(G_j\). This traverses the run starting at \(b_{\sigma(i)}\) and hence terminates. Its length is precisely the distance of \(b_{\sigma(i)}\) from the next numerical non-\(b\) site. For a guard endpoint \(G_j\), that numerical site is \(g_j\). For an endpoint \(A_j\), it is \(a_{\lambda(i)}\), known from the supplied function. Read backwards by the measured distance to recover \(b_{\sigma(i)}\). In the latter case this also determines \(\sigma(\lambda(i))=j\). Induction determines the entire reading.

## Unit elimination on an arbitrary layout

Starting with \(x_0=1\), set \(x_j=1\) whenever some row, after the known substitutions and cyclic free reduction, becomes \(x_j^{\pm1}\) up to conjugacy. If at most \(r\) generators survive this operation, there are at most
\[
                             e^{O(m)}m^r
\]
such planar readings, even allowing arbitrary groups on those remaining generators. The rate therefore stays bounded whenever \(r=O(m/\log m)\).

To prove this count we do **not** transmit \(\lambda\). Use the [two-shore graph](cube-registrations-in-the-partial-barbell-page.md#a-two-shore-constraint-graph-for-any-cubic-reading) with the published row-type masks. Its matching encodes \(f(a_i)=b_{\sigma(i)}\), \(f(b_{\sigma(i)})=g_{\tau(i)}\), and \(f(g_{\tau(i)})=a_i\). These three arrows are assigned, respectively, to the component pairs of \(x_i,x_{\lambda(i)},x_{\nu(i)}\). For the middle arrow, \(U_{b_{\sigma(i)}}\) follows the numerical \(b\)-run to \(U_{a_{\lambda(i)}}\), or to a pin at a guard. For the last arrow, \(V_{a_i}\) follows the cross-shore edge and the subsequent \(b\)-run to \(U_{a_{\nu(i)}}\), or to a pin at a guard. Distinct nonzero \(a\)-indices are in distinct component pairs: the numerical paths on this side end at their unique \(U_a\); their mates end at a \(V_b\). Knowing one arrow of a component pair determines its entire matching by directed path propagation. Thus when two of the three arrows of a cubic orbit are known, the third is reconstructed and propagates. The decoder alternates path propagation and cube completion to exhaustion, without a transcript of elimination order.

There is one more way for a row to become a unit while it still has multiple unknown occurrences. Its opposite-signed indices must literally agree, \(\lambda(i)=\nu(i)\ne0\): the other possible opposite-signed equality \(i=\nu(i)\) is excluded because the numerical paths end at guards. Mark these \(i\) in one subset of the \(a\)'s and their corresponding \(b_{\sigma(i)}\) in one subset of the \(b\)'s. For distinct such \(i\) the marked \(b\)-sites lie in distinct numerical runs ending at \(a_{\nu(i)}\), since \(\nu\) is injective at its nonzero targets. These two subsets therefore specify the individual \(f(a_i)\) at total cost \(O(m)\) bits. This seeds every extra cancellation before running the same propagation. Finally send the names of the at most \(r\) other surviving \(a\)-generators as a subset, and the \(\sigma(i)\) at each. Every \(a\)-arrow is then recovered. This also recovers all \(R(j)\) by reading each numerical \(b\)-run backwards from its known terminal slot, hence all of \(\tau\). The physical noncrossing page, the marked supplied arcs and all the masks have exponential inventory. This proves the bound.

For an example where ordinary two-known propagation leaves a nonempty set, take numerical sites \(0,\ldots,8\), with \(a=(0,1,7)\), \(b=(2,6,8)\), \(g=(3,4,5)\). In zero-based station numbering let \(\sigma=(0\;1)\) and \(\tau=1\). Write the heights as \(u,v,w\) in the order of the \(a\)'s. Their rows are \(wu=v,\ v=1,\ uw=u\). Ordinary two-known propagation recovers \(v\). Cancellation in the last row gives \(w=1\), then the first gives \(u=1\). The canonical physical page is reverse noncrossing, so this gives a sphere. Cut the numerical circle immediately after guard 5 and concatenate arbitrarily many identical copies. Each supplied arrow and its relevant numerical successor stay in the same copy, so their canonical plane pages occupy disjoint intervals. Before cancellation there are now two surviving generators per copy. [Exact page and inverse checker](verify_cubic_corridor_decoder.py)
