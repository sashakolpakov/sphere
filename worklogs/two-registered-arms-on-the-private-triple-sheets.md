# Two registered arms on the private triple sheets

The private triple specialization of the [fifteen-square height table](a-hidden-full-root-with-one-height-per-clock-cycle.md) has a pair of marked slots for which all comparison disks can be based on the identity sheet. Each pair uses one height loop. It does not require a separately translated height filling for its private involution.

Use right actions. Let \(k\) be odd, \(\sigma\in S_k\), and label the \(3k\) blocks by \(a_j=3j,q_j=3j+1,r_j=3j+2\). Put \(\pi=\prod_j(a_j,q_j,r_{\sigma j})\). On the \(9k\) numerical addresses \((s,f)=3s+f\), with \(0\le f<3\), take \(F\) to be the full ascending shift, \(K(s,f)=(s,f+1)\) cyclically and \(V(s,f)=(\pi s,f-1)\). On each cycle of \(X=VF\) take its odd-cycle square root \(D\). In layers 1 and 2, \(X\) acts by \(\pi\). In layer zero its block action is \(s\mapsto \pi(s)+1\), following \(a_j,r_j,q_{\sigma^{-1}j},a_{j+1}\). Thus all cycles are odd. The square phases are \(B=1, A=DV^{-1}K^{-1}\). Use the reference with identity block permutation in place of \(\pi\).

The private product and singleton cap hypothesis means the three heights on the displayed block triple are \(1,x_j,x_j^{-1}\), respectively, in its indicated order. Subsequent material caps killing all \(x_j\) then kill every height. The remaining literal recurrences are \(z_i^{-1}=z_{iD}\). Consequently the actual group is the free product of \(2k+1\) factors of order two, one for each \(D\)-orbit. The contacts below use just layer 1, whose \(k\) private involutions are distinct. Before the height caps, the actual recurrence is already \(z_{iD}z_i=h_{iD}^{-1}\). All these recurrences use a bounded number of cells per address in converting the ordinary fifteen-square rows to the formula.

## Literal slots in the two rooted links

Number base flags by \(4s+t\), where \(s\) is the square type. Base flag 6, square 1 slot 2, reads the raw ordinary letter 1, namely \(z_i\) itself. Let \(R_e\) be the first port return by flipping slot xor \(e\) then taking the ordinary rotation, repeated until reaching a port. Start at reference port 0 with the same address in the two port systems. This joint port identification exists: the based loop subgroup calculated in the [planar-return table](a-hidden-full-root-with-one-height-per-clock-cycle.md#the-planar-returns) has free-word generators evaluating in both tables to \(K,K^{-1},F\). Transporting all addresses across a fixed path is therefore consistent, and the same distinguished completion can be carried across the ports.

On the first side take \(R_3,R_1,R_3^{-1}\), then the slot xor 1. The successive flags are \(8,4,7,6\) and the path voltage is \(D^{-1}\). On the other side take \(R_3,R_1^{-1},R_3^{-1},R_1^{-1},R_3^{-1},R_1^{-1},R_3^{-1},R_1^{-1}\), then slot xor 3 and one forward ordinary rotation. The successive flags are \(8,22,21,20,28,24,36,34,33,6\), with voltage \(D^{-1}AK=V^{-1}\). The [literal address checker](verify_private_triple_two_arm_addresses.py) reads both paths from the original slots.

Thus at flag 6 the comparison map from reference to tested addresses is \(D_{\rm ref}D^{-1}\) on the first side and \(V_{\rm ref}V^{-1}\) on the second. For \(f=1,2\) these act by \(\pi,\pi^{-1}\) on block names, respectively, leaving \(f\) fixed. At the first root retain the positions \((q_j,1)\); at the other retain \((r_s,1)\). Their tested addresses are
\[
 i_j=9\sigma(j)+7,\qquad j_s=9\sigma^{-1}(s)+4.
\]
In particular \(j_{\sigma(j)}=i_jD=9j+4\). The contact path from the first root reads \(z_{i_j}^{-1}\), whereas the other reads \(z_{j_s}\), in the common rooted coordinate. They have equal endpoint coordinate precisely for \(s=\sigma(j)\), after capping the heights.

## What suffices for the sphere transfer

Take the two central rooted link charts truncated near their poles. Unselected incidences stop at the truncation sphere. Extend only the two chosen arms per private factor, the central reference edge, and a lift of the same neutral reference connector between the two pole types on each selected private sheet. This is a linear-size register; the private paths for different factors have distinct endpoint sheets. The two rooted charts are contractible when coned at their own poles. The central reference and one arm path per factor then give a basis of \(k\) comparison loops. Orient each by the *second* path followed by the inverse of the first. Its rooted word in the actual spine is
\[
        z_{j_{\sigma(j)}} z_{i_j}
             = z_{i_jD}z_{i_j} = h_{i_jD}^{-1}=x_j^{-1}.
\]
Here the cyclic start matters. The other order can put the height on the private sheet. With the displayed order every remaining height witness starts at sheet 1.

Suppose that, on an inventory of \(\exp(\Omega(k\log k))\) inputs, the required compatible caps and their material charts have cost \(O(k)\), and the height loops at the common root have native filling diagrams of total size \(o(k\log k)\), or one shared simply connected diagram of that size carrying all their based proofs. The comparison loops then have the same size bound by adding their native recurrence cells. The [folding and oriented thickening lemma](folding-register-fillings-in-an-oriented-spine.md) produces spheres retaining the marked charts and arms. The two rooted chart orders and the private connectors recover \(\sigma\). Finite marks at the resulting size cost \(\exp(o(k\log k))\); this conditional inventory consequently suffices for a superexponential sphere lower bound. A linear filling gives a linear-size sphere.

With exterior bands, the equality of *reduced* voltages on a height cap does not itself count its native filling cells. The relevant cost here is the cost of the height diagrams based at sheet 1, including any necessary restoration of neutral forest paths after a frontier contraction. An exterior \(D\)-strip shared as an actual simply connected diagram at that root can be charged once. The all-sizes inventory with the required caps and native area is still a hypothesis.
