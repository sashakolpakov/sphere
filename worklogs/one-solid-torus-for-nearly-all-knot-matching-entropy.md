# One solid torus carries both matching meridians at nearly full factorial multiplicity

Take rows of \(p=rs\) numbered contacts, where \(r\) is an odd prime and \(s\) is odd. There is a family whose variable part is a **single cycle** on \((r-1)s\) contacts and whose directed displacements there are all different. In the branch-cover sphere the two matching meridian disks together have just **one solid torus** as regular neighbourhood on all active sheets. The other components are balls. The full record includes a third disk that numbers the sites. For \(r\asymp\log s\) the number of distinct records in one row is at least \(p!\exp(-O(p\log\log p))\), even after allowing a cyclic reindexing. Thus requiring just one nontrivial torus for these two readings retains asymptotically all the original logarithmic count.

## Choosing all bank transports with one prescribed return

Let \(c_s\) count permutations \(f\) of \(\mathbb Z/s\) for which \(f(t)-t\) is also a permutation. The additive-triples theorem gives \(c_s\ge s!\exp(-Cs)\) for an absolute \(C\) and odd \(s\). Indeed normalizing the first bijection to the identity divides the additive-triple count by \(s!\); a sign change switches sums and differences. The set \(\mathcal O_s\) of such permutations is closed under inverse, and postcomposing with a translation preserves it. [Eberhard, Manners and Mrazović, Theorem 1.2](https://arxiv.org/pdf/1510.05987)

Let \(k=r-1\) and \(S(t)=t+1\bmod s\). How many ordered \(k\)-tuples \(f_i\in\mathcal O_s\) have product \(S\)? Write \(k=2h\) and let \(a_H\) be the number of \(h\)-tuples with product \(H\in S_s\). Inverse closure and reversal of the tuple give \(a_{H^{-1}}=a_H\). The number of \(k\)-tuples of identity product is \(\sum_H a_H^2\ge c_s^k/s!\). Left-composing the last applied factor with \(S\) bijects these tuples with those of product \(S\). This forces a single return cycle while retaining at least \((s!)^{k-1}\exp(-Cks)\) independent choices on the numbered banks.

Choose a primitive root \(\lambda\bmod r\). Number the nonzero residue cosets by \(i_l=\lambda^l\bmod r\), \(0\le l<k\), using representatives in \([1,r-1]\). On them put
\[
             \beta(i_l+r t)=i_{l+1}+r f_l(t)\pmod p ,
             \qquad  f_{k-1}\cdots f_0=S .
\]
Fix every site divisible by \(r\). On the reference coset \(1+r t\), the power \(\beta^k\) advances \(t\) by one. All \(ks\) active sites therefore form one cycle. In each coset \(\beta(a)-a\) takes every value in a single residue class modulo \(r\) because \(f_l(t)-t\) is a permutation. These \(k\) classes are distinct: they are \((\lambda-1)i_l\bmod r\). Consequently every residue modulo \(p\) outside the multiples of \(r\) occurs exactly once as a displacement.

A numbered \(\beta\) recovers every \(f_l\). One can choose a prime \(r\) between \(\lceil\log s\rceil\) and twice that quantity at every sufficiently large odd \(s\). Stirling's bounds give
\[
 (r-2)\log(s!)-O(rs)
 \ \ge\ p\log p-p\log r-2s\log s-O(p)
 \ =\ p\log p-O(p\log\log p).
\]
Given the cyclic orientation and losing its start changes this by at most \(\log p\). Independently prescribed rows multiply the counts. These are ordinary bijections of the two original knot-contact banks. Their inactive positions can be paired identically.

## The geometric meaning of having only one cycle

Use the unlink disk cover with one \(p\)-cycle \(X\) on the old sites \(x_a\). Add a private \(z_a\) precisely for each active \(a\), and let \(Y_j\) swap \(x_a,z_a\) when \(j=\beta(a)-a\). There is just one pair for each used \(j\). The action is transitive on \(D=p+ks\) sheets and the disk index sum is \(p-1+ks=D-1\). The branched disk cover is a disk; the doubled trivial tangle is \(S^3\). The boundary reading \(P=XU,\ U=\prod_jY_j\), numbers the sites with their inserted private partners from one starting station. The second matching \(W=\prod_j X^jY_jX^{-j}\) pairs \(z_a\) with \(x_{\beta(a)}\). These are all the partners of the original row. On the old active sheets \(WU\) is \(\beta\), while on the private ones it is \(\beta^{-1}\). In particular \((WU)^k\) gives the reference coset's cyclic clock intrinsically, in its indicated direction.

Choose meridional disks for \(U\) and \(W\) simultaneously, with interiors disjoint and with a single common boundary point. They may also be chosen off the interior of the \(P\)-disk. Use distinct small normal disks on each satellite for its appearances and disjoint bands realizing the basing conjugators, as in the [simultaneous disk construction](two-lifted-probe-loops-for-independent-contact-permutations.md#simultaneous-spanning-disks-for-both-readings). In each of the two disks the local meridian transpositions are disjoint. Each of their nontrivial disk lifts is therefore a double disk branched once; singleton lifts are disks as well. Take the regular neighbourhood of their union in the covering sphere. It is one ball per lifted disk joined at the spots over the common boundary point, one per sheet. On the active sheets the incidence graph alternates the \(U\)- and \(W\)-pairs. Following two steps on old sites follows the cycle \(\beta\). Thus this graph is a single cycle, and the corresponding marked neighbourhood is a solid torus. An inactive sheet gives just two disks with a single common boundary point, hence a ball. All these pieces have a literal \(O(p)\) intrinsic triangulation in total. The solid torus is embedded in the covering sphere, so its complement, after absorbing the inactive ball pieces, is a knot exterior.

The solid torus in isolation remembers the single alternating cycle; all cycles of that length are isomorphic. The independent numerical order from \(P\) supplies the matching information. The relevant exterior estimate must therefore retain its ordered visits to the actual spots on this torus. An exterior construction, including its gluing and indexed rim, at \(O(p\log p/\log^*p)\) on a subfamily of logarithmic size \(\Omega(p\log p)\) would give the requested iterated-log bound after the [intrinsic removal of markings](two-lifted-probe-loops-for-independent-contact-permutations.md#turning-the-marked-closed-mesh-into-distinct-bare-triangulations). The binary matching construction gives \(O(p\log p)\) in a freely chosen sphere embedding. It does not estimate the particular knot exterior above.
