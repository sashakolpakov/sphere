# Half the dipoles suffice as seeds

For the mod-two full-rank planar-dipole tables on a fixed plane map \(G\) in [PR 1](https://github.com/sashakolpakov/sphere/blob/efcbf7d16812a0e683c68728a9d65bc6f492d2e6/worklogs/planar-dipole-cycle-closure-matching-bound.md), the unnamed decoder gives
\[
 |\mathcal M_{\mathbb F_2}(G)|\le |\mathcal D_{\mathbb F_2}(G)|
 \le 2^{41n}\bigl(2\lfloor (n+1)/2\rfloor-1\bigr)!!
 = \exp\bigl(\tfrac12 n\log n+O(n)\bigr).
\]
This closes the gap between \(8/15\) and \(1/2\) for the PR's abstract seed lemma. Sharpness concerns that lemma. The number of actual sphere tables could be much smaller. The separate sphere-wide \(25/84\) estimate uses a different decoder and normalization.

## Seeding by a shortest incidence cycle

Consider a finite family of pairs and triples on \(v\) variables. A variable becomes known when every other member of one of its sets is known. Discard duplicate supports. In any connected incidence component that contains a pair or an incidence cycle, at most half the variables, rounded down, can seed the entire component.

If a pair occurs, seed either endpoint and reveal both. Otherwise take a shortest cycle of the bipartite incidence graph between variables and distinct triples. It uses \(\ell\ge2\) variables and \(\ell\) triples. Each of these triples has a third variable outside the cycle, since an extra incidence with a cycle variable would be a chord giving a shorter cycle. These outside variables are distinct. When \(\ell=2\), coincidence would make the two triples identical. For \(\ell\ge3\), two triple nodes sharing an outside variable would have a two-edge path between them there. Closing it along the shorter arc of the old cycle gives length at most \(\ell+2<2\ell\). Thus seeding the \(\ell\) cycle variables reveals at least \(2\ell\) variables.

From either start, as long as some variable in the component is unknown, choose a set containing both known and unknown members. If just one member is unknown, reveal it for free. If two are unknown, seed one and reveal both. At each stage the number of known variables is at least twice the number of seeds used. This proves the assertion.

If the indicator columns of the sets have full row rank over \(\mathbb F_2\), deleting duplicate supports preserves rank. Rank is full within each incidence component. In a component of triples only, the number \(e\) of distinct triples is therefore at least the number \(v\) of variables. An incidence tree would have \(3e=e+v-1\), hence \(2e=v-1\). A cycle exists. Summing the component bounds proves the half-seed theorem, including the empty system. Disjoint copies of the four triples on four variables require two seeds per copy and have full binary rank.

For signed rational matrices, the only possible exception after deduplicating supports is a triple-only incidence tree. It has \(v=2e+1\) and needs exactly \(e+1\) seeds: each triple can reveal at most one unseeded variable, and starting with two variables of one triple then growing as above attains the bound. If the binary rank deficiency of the entire support matrix is \(d\), each such component accounts for at least \(v-e=e+1\ge2\) units of deficiency. Consequently the seed bound for rational full rank is at most \(\lfloor v/2+d/4\rfloor\), as well as the unconditional \(\lfloor 2v/3\rfloor\). In the unrestricted rational class the latter is attained by signed nonsingular three-by-three blocks with all three supports identical.

## Using the unchanged unnamed decoder

The PR first installs the self-adjacent dipoles from its fixed masks and local offsets. Whenever a known dipole in a mixed triple leaves two unknowns, its reduction can pay one seed to reveal both. The repeated-variable cases use the PR's bridge cancellation. If \(a\) seeds are spent in its preliminary one-for-two reductions, the remaining closed core has \(v\le n+1-2a\) variables. In the mod-two case its pure triple support has full row rank. Thus the total seed count is at most \(a+\lfloor v/2\rfloor\le\lfloor(n+1)/2\rfloor\). Mark the endpoint darts of one active band per seed, record their matching, and apply the original decoder, which needs neither the incidence cycle nor its order. All the masks and subset choices are already included in \(2^{41n}\).

For a nonsingular integral reduced matrix \(\bar B\), a bound \(d\) on its binary deficiency is also a bound on that of the core. Projecting to the surviving rows loses no more rank than the number of deleted rows; the columns discarded in the PR reduction vanish on those rows, including the cancelling repeated-variable column. Hence the same argument gives \(s\le\lfloor (n+1)/2+d/4\rfloor\) in addition to the PR's rational bound. Smith normal form allows \(d\le\nu_2(|\det\bar B|)\).

## Finding the components before receiving the matches

On the \(2n+2\) original faces build a graph \(J\) using only the \(U\)-edges marked by the PR's cycle-triple mask. For a dart \(z\) of such an edge, join \(\operatorname{face}(z)\) to \(\operatorname{face}(Uz)\). Loops can be kept or discarded. This graph is available to the decoder before any seed matches are transmitted. At full rank over either field, the two faces of every true dipole lie in the same connected component of \(J\).

Indeed each column of the signed facial exponent matrix \(B\) is the sum of the three oriented edge differences of its \(U\)-edges. The column space is contained in the incidence space of \(J\). Since those columns have full rank and belong to the span of the \(n+1\) independent dipole differences, they span that whole space. Each mate difference \(e_f-e_{f'}\) belongs to the incidence space of \(J\), forcing \(f,f'\) to be in the same component, also in characteristic two. Conversely, identifying the two faces of every dipole preserves components and each cycle triple then connects its incident variables by its three edges. This identifies the components even for repeated-variable triples with a cancelling exponent. No variable can be absent from all cycle triples at full row rank.

Let the components have \(2m_i\) faces, where \(\sum_i m_i=n+1\). The projected matrix has full row rank in the variables of each component. Preliminary seeds and the half-seed argument can be chosen independently there; opposite cyclic order on a reached dipole recovers its path bands as well. Once the two endpoint darts per seed are marked, their pairing is restricted to the known components. For a fixed cycle mask, the factorial part of the bound therefore improves to
\[
                  \prod_i \bigl(2\lfloor m_i/2\rfloor-1\bigr)!! ,
\]
where \((-1)!!=1\). When summing over masks, take the maximum of this product over the masks admitted in the specified subclass; the previous \(2^{41n}\) factor includes the masks.

In particular any subclass with \(\sum_i m_i\log(1+m_i)=O(n)\) has an exponential count on each fixed \(G\), even when the number of seed dipoles is linear. A sufficient geometric upper-bound target is to prove that every one-vertex sphere has some native dual-tree opening with this component budget. Then choosing one opening per source, decoding it and summing over the exponentially many rooted cubic plane maps proves an exponential sphere bound by the existing one-vertex reduction. The graph \(J\) for a native opening is the vertex-link graph on the two end directions of each physical edge, with just the corner edges of the closed face triples retained. Whether the budget can always be achieved is open. [Original native inverse](face-band-genus-and-the-missing-pair-chord-test.md#stronger-specialization-universal-sources-have-dipole-components) · [Constructive verifier](verify_half_seed_dipole_closure.py)

## How many generators use three different dipoles?

Let \(k\) count cycle triples whose three bands are in three different dipoles. In the binary full-rank class the fixed-\(G\) count with at most \(k\) such generators is at most
\[
                         2^{41n}5^k(4k-1)!!.
\]
Consequently \(k=O(n/\log(2+n))\) gives an exponential count. This also covers the zero-defect case, including relators in which one name conjugates another.

To prove it, reduce the square exponent matrix modulo two. Each column with band multiplicities \(3\) or \(2+1\) is the unit vector at its odd-multiplicity row. All these unit rows are distinct, by full rank. Draw an arrow from each such row \(i\) to the dipole containing its other two occurrences; draw a loop if all three occurrences are in \(i\). Knowing the arrow target registers \(i\) by cycle propagation. An arrow loop requires just its own initial registration (and is already self-adjacent in the PR). All vertices have out-degree at most one. Each weak component of the arrows has either a single directed cycle or a single sink. One seed on that cycle or sink registers the entire component by working back along the arrows.

Inside a visible component of \(J\) with \(k_i\) three-distinct triples, the arrow components become connected upon adding precisely these \(k_i\) hyperedges: the other triples have already contributed all their variable connections through the arrows. One triple can join at most three components. The number of arrow components is therefore at most \(2k_i+1\). Mark one active band per needed seed, exactly as before. These choices do not require transmitting the arrows, witnesses or triple membership; the existing decoder propagates from the supplied seeds.

When \(k_i=0\) there is at most one seed in the entire known component, so its two marked endpoint darts have a unique matching there. For \(k_i>0\) its matching factor is at most \((4k_i+1)!!=(4k_i+1)(4k_i-1)!!\). The product of the first factors is at most \(5^k\), since \(4j+1\le 5^j\) for positive integers \(j\). The product of the remaining double factorials is at most \((4k-1)!!\), by allowing their endpoint matchings to mix across components. At fixed marked endpoint subset, the actual number of endpoints in each component is already visible to the decoder. The masks and subset marks cost the same \(2^{41n}\). This yields the claimed bound without an extra charge for choosing which columns have three distinct rows. It limits lower constructions using such tables: superexponential multiplicity requires inputs on which \(k\log(2+k)/n\) is unbounded. The [literal word-peeling estimate](literal-facial-peeling-and-residual-dipole-seeds.md) treats a different way of certifying triviality.
