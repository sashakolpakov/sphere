# Twin pairs give an exact inverse for nested cube grafts

In a rooted bipartite table with named colours, contract the reference matching \(c\). Its three remaining permutations on sheets are \(\sigma_1,\sigma_2,\sigma_3\). A sheet is simple if none of these permutations fixes it. A paired cube graft at a simple sheet replaces it by the bidirected \(Q_3-\{0\}\), connecting the old incoming and outgoing arcs of colour \(j\) at \(e_j\). Grafts avoid the root sheet. Reduction caps an induced copy with its six specified arcs going outside, disjoint from the root and with at least two exterior sheets. We work with connected tables of size at least three throughout.

For a reduced sphere host \(H\), make groups of one or two sheets as follows. Group \(x,y\) together if **at least two** permutations interchange them, each taking \(x\) to \(y\) *and* \(y\) to \(x\). Call them twins. Two different prospective twins for the same sheet would require a shared permutation and hence be equal. All three permutations cannot interchange \(x,y\) since their two sheets would form a component. A group is active if it has any simple sheet outside the protected root.

**Every graph grown from \(H\) has exactly one ordinary seven-child tree for each active group. This holds with arbitrary old odd cuts.** If \(g(H)\) counts these groups and \(z\) counts grafts, the exact series over this host is \(D(z)^{g(H)}\), where \(D=1+zD^7\). Different reduced hosts have disjoint outputs. For ordinary position records that permit both eligible sheets of a twin pair, the maximum inverse multiplicity at \(\ell\) grafts relative to a reduced host is \(2^\ell\). We prove an exact formula below.

## Recovering the original groups and their boundary arcs

Each sheet inside a visible \(Q_3-\{0\}\) has three distinct out-neighbours. Even a neighbour of the missing sheet has two distinct internal neighbours and one outside. Thus no vertex of a visible patch belongs to a twin pair. Capping never disrupts a pre-existing twin pair. Indeed a twin's two mutual permutations go between its two surviving sheets and are unchanged. Any new twin must involve the new cap, since an arc between surviving sheets cannot have been created by the contraction.

Overlapping visible patches have exactly one possible rival. Their union has eight sheets with every arc of the cube forced except possibly those in one colour \(i\) between two exceptional adjacent corners. Contracting either leaves these two positions as twins in the other colours, with the external \(i\)-arcs at exactly the same exceptional corners. Both remaining positions may have their \(i\)-arcs going outside. An \(i\)-arc between these positions also retains its direction and endpoints under the natural identification. [Cube chart overlap proof](cube-bonds-preserve-the-ordinary-donor-exclusion.md#competing-paired-inverses)

Give each current group the set of original physical sheet names it represents and each arc between groups its original physical arc name. Begin with the actual sheets and arcs. On contraction, collect the seven singleton weights into the new cap. If it is now a twin, combine the two weights. Every arc between resulting groups descends from exactly one original arc across the six-port attachment or from an unchanged arc. Names on arcs internal to a group can be discarded since groups never split.

Two rival contractions yield identical records. Both give the twin group with all eight original sets from the overlapping union and retain the same physical arcs to the outside at the corresponding positions. Disjoint contractions commute on these records. Their groups cannot combine prematurely with any site of the other puncture because that puncture remains exposed and contains no twins. If two newly contracted caps eventually become twins, the final weight is the union of their two sets and arcs internal to that union are discarded in either order. The root and the complement-size condition are preserved. Contractions strictly decrease size, so induction on size gives a unique final rooted table, its group partition of physical sites, and its external arc names. Named colours and the root also determine individual *core* sites by propagation.

Capping any visible patch preserves the underlying 3-manifold. Its parameter tetrahedra with their internal gluings form the complement of an embedded bipyramid in the cross-polytope sphere. Replacing this ball by the bipyramid fixes its boundary before taking the quotient by the exterior identifications. The resulting cap is simple. Consequently every connected rooted sphere table on at least three sheets reduces to a connected sphere table on at least three sheets and is obtained from it by allowed forward grafts. At eight sheets a seven-sheet occurrence has singleton complement and is excluded. At sizes one and two one can count the tables separately. Allowing a first graft from the two-sheet graph with three transpositions would duplicate the eight-sheet cross-polytope core.

An arbitrary inverse cap need not be an atom. For example, contracting the paired cube contained in an ordinary puncture can create a pair of chambers joined by three parallel edges. The statement for any specified family of reduced atom hosts holds because each forward graft at a simple bond preserves atom status. The exact group decomposition of an arbitrary atom still makes sense as a decomposition into sphere tables. Forward grafts on atoms also preserve the absence of ordinary cube punctures. [Proof for physical sphere atoms](cube-bonds-preserve-the-ordinary-donor-exclusion.md#the-mixed-overlap-is-impossible)

## One normalized tree per group

Consider a simple singleton in the recovered core. All its descendant sheets belong to its recovered group, with one incoming and one outgoing port of each colour. This follows by undoing the actual construction in reverse, in which each graft assigns its seven descendant sets to its cap. A one-sheet region is the empty tree. Otherwise add a new cap sheet at its six ports. The first cube is now \(Q_3\) with the cap protected, and successive cubes replace any of its other seven sheets and their descendants. The three-vertex-strong inverse recovers the ordered tree. Inactive sites stay as they are. [Tree inverse with a protected sheet](paired-bond-splices-and-the-six-cut-inverse.md#arbitrary-depth-and-the-exact-positional-cost)

Suppose now \(x,y\) are twins, interchanged in colours \(j,k\), with remaining colour \(i\). Initially designate one sheet \(x\) as frozen. If only one is eligible, freeze the other. If both are eligible, choose one by rooted colour traversal. With fixed \(x\), every graft in this group takes place in the single slot of \(y\) or its descendants. This gives a copy of the same tree stock \(D\).

The frozen physical sheet can be recovered within its group. If it is the root, it is known directly. If it is nonsimple, it has a loop of colour \(i\), and every new sheet has no loop. Otherwise \(x\) is incident with an \(i\)-arc to an exterior group. Indeed if all its \(i\)-arcs are internal and it has no loop, \(i\) must also interchange \(x,y\), which would be a two-sheet component. At least one named exterior arc therefore identifies \(x\). This also covers a single directed \(i\)-arc from one twin to the other. Delete \(x\) from the recovered group region. What remains is the single inflated \(y\) slot with its three pairs of ports, including any formerly meeting \(x\). Capping and the singleton argument recover the tree uniquely.

It remains to allow original histories in which *both* twins receive grafts. Compare one initial graft at \(x\) with one at \(y\). In the first diagram the old \(y\) is the missing cube point \(0\), and the \(i\)-port of the old \(x\) is carried at \(e_i\). In the second the old \(x\) is at \(0\), with the \(y\)-port at \(e_i\). Translation by \(e_i\) identifies the resulting eight-sheet diagrams relative to the labelled outside arcs. It preserves any \(i\)-connection between exceptional sites under their original endpoint names. At the \(x\)-side graft, its six child positions off the \(i\)-axis map by translation to the six off-axis positions of the \(y\)-side graft. Its child at \(e_i\) becomes a tree still waiting at \(x\). The old tree at \(y\) becomes the new \(y\)-side child at \(e_i\). Substitutions at distinct sites commute even when they are incident, since each connecting arc has specified ports at both ends. All six attached subtrees are consequently transported with their sites.

Repeat until the waiting \(x\)-tree is empty. Each step removes one node from the chain at \(x\) obtained by always taking child \(e_i\). The result is precisely a tree at \(y\) with \(x\) fixed, as claimed. Conversely let \(L\) be the number of nodes of that chain in the normalized \(y\)-tree. There are exactly \(L+1\) ordered input pairs of trees with that normalized result. Choose the length of the initial segment to transport back to \(x\), from zero through \(L\), reversing the transfers and the six position translations. Each choice has a different chain length at \(x\), and the forward procedure forces the inverse on every decoration. Thus the exact raw-record multiplicity is
\[
         \prod_{\text{groups with two eligible twins}}(1+L).
\]
Since the sum of these lengths is at most \(\ell\), the product is at most \(2^\ell\).

In particular all connected rooted sphere tables on at least three sheets have the exact expression
\[
       \sum_{\substack{\text{paired-reduced sphere hosts }H\\ |H|\ge3}}
                t^{|H|}D(t^6)^{g(H)} .
\]
A fixed collection of reduced atom hosts gives the same expression restricted to it, now counting all their descendants within the atoms.

## What survives when the starting host already has paired cubes

Fix the paired-reduced core of a final table and use the normalized group trees. For a singleton or a group with one eligible site, any earlier tree continued by grafts is an ancestor-closed prefix of the final tree, with ordered child positions retained. In a group with two eligible twins, list the nodes on the distinguished \(e_i\)-chain in order and attach their six off-axis trees. An earlier chain is a **contiguous segment** of the final chain. At each retained node every earlier off-axis tree is an ancestor-closed prefix of the corresponding final tree.

Indeed a graft away from the frozen sheet appends a node at a vacant ordinary tree position. A graft at the frozen sheet inserts a new first chain node by the coordinate translation above. Repeated insertions can prepend or append arbitrary chain segments and extend all off-axis trees. Conversely these operations realize every indicated earlier record. Different segment positions can specify the same earlier host when the decorations agree. Taking distinct normalized earlier trees gives the exact set of earlier hosts, and prescribing the size difference prescribes the number of newer grafts. This characterizes all older records compatible with a final table and a size difference.

## An all-size equality for the one-layer ambiguity bound

There are ordinary-cube-free sphere atoms attaining **both** factors of \(2^\ell\binom{p+\ell}{\ell}\), the general one-layer inverse estimate with old disjoint packing bounded by \(p\). Start from the four-pair sphere atom with rows \((0123,1023,1032,2301)\), in zero-based image notation with the first matching as reference. All eight chambers have a doubled neighbour. Sheets \(0,1\) are simple twins, interchanged by the first two nonreference permutations. The verifier checks the two-edge cuts and sphere claim directly. [Native four-pair fixture](verify_paired_cube_twin_normal_form.py)

Form a chain of \(n\) copies. At each join remove black chamber \(2\) of the left copy and white chamber \(3\) of the right copy, and join equal-colour ports. The removed chambers both have doubled colours \(c,1\), so their former partners acquire this same doubled bond to one another. All other doubled neighbours survive. Within an intermediate copy the two deleted chambers lie on different doubled bonds. These chamber connected sums preserve sphere and atom status and give \(3n+1\) sheets. Each original \(0,1\) twin pair survives with its reference bonds and its two interchanging permutations unchanged. Take the root outside these pairs. Every chamber has a doubled neighbour, whereas every chamber in an induced ordinary or paired cube puncture has four distinct neighbours, counting any prescribed outside neighbour. Hence this chain has neither kind of puncture. [Chamber sum and edge connectivity](odd-four-edge-cuts-and-recursive-chamber-replacements.md#recognizing-the-ball-after-gluing)

Choose \(b=p+\ell\le n\) of the twin groups. Expand each just once, taking either twin. The normalized output has a single node at each chosen group, independent of the choice of twin. Select any \(\ell\) of those groups as new; the remaining \(p\) determine a distinct rooted intermediate host by the group inverse. Each of its \(p\) groups has one pair of overlapping visible choices. The choices at different groups are disjoint. There are no further visible copies: starting from the puncture-free chain, any visible copy after a graft either avoids the new patch and already existed, or meets it and is its unique rival. Thus the maximum old disjoint packing is exactly \(p\). In each new group there are two distinct simple sites on that intermediate host giving the prescribed final output. Hence the number of host-and-subset records is at least \(2^\ell\binom{p+\ell}{\ell}\), and the general bound gives equality. Taking \(n\) much larger than \(p+\ell\) makes all these densities arbitrarily small. The example proves sharpness over arbitrary hosts and does not assert that the equality examples attain the full exponential rate. [One-layer bound](cube-bonds-preserve-the-ordinary-donor-exclusion.md#a-bounded-inverse-for-one-simultaneous-layer) · [Full-rate packing problem](simple-bond-density-on-full-growth-reduced-hosts.md#existing-paired-copies-on-the-same-erasure)

## Marking the maximum visible packing

For a final rooted table, let \(p\) be the maximum number of disjoint exposed paired cubes and \(a\) its number of two-copy rival clusters. Every exposed patch lies entirely within a single recovered core group. To see this, contract that patch as the *first* step of the weighted inverse. Its seven physical sites go into one weight and no later step separates them. Uniqueness of the terminal weights proves the claim for arbitrarily deep constructions, including sites attached across original groups.

In a singleton or one-eligible twin group, the exposed patches are precisely the leaf nodes of the normalized tree. A leaf is a physical untouched graft. Conversely shrinking any exposed patch and replaying its insertion adds one node at an ordinary leaf position of the earlier record. In a two-eligible twin group there is one other possibility. Replaying the insertion at its designated frozen sheet prepends a first \(e_i\)-chain node with all six off-axis trees empty. Conversely when the final first node has this property, the coordinate translation realizes it as precisely such an insertion.

If the entire tree consists of that one node, the two choices overlap and are one rival cluster. If its \(e_i\) child is nonempty, the extra patch is disjoint from every normalized leaf. Indeed any rival pair creates twins when contracted, whereas undoing this first chain node leaves a nonempty earlier normalized tree in this group. Its original twins were destroyed by the first graft, and subsequent grafts create no twins. Distinct ordinary tree leaves are disjoint. These statements also identify every rival cluster: each arises in a two-eligible group whose normalized tree is a single node. A one-eligible group with a protected or nonsimple twin has no second eligible inverse.

Write \(u\) for the maximum-packing mark, \(v\) for the rival-cluster mark and \(z\) for the number of grafts. The stocks for a single eligible group position and for a two-eligible twin group respectively satisfy
\[
 \begin{aligned}
  D(z,u)&=1+z\bigl(D(z,u)^7-1+u\bigr),\\
  E(z,u,v)&=D(z,u)+z(u-1)\bigl(D(z,u)-1\bigr)+zu(v-1).
 \end{aligned}
\]
In the second line the first correction marks an extra disjoint patch when the six first-node off-axis trees are empty and the \(e_i\) continuation is nonempty. The second correction marks the genuine rival in the single-node case. Thus a reduced host with \(g\) active groups and \(b\) two-eligible groups contributes exactly \(D^{g-b}E^b\) before its own size weight.

Put \(D_0=D(z,1)\). At \(u=v=1\) the logarithmic derivatives of this contribution are
\[
 \partial_u\log(D^{g-b}E^b)
 =\frac{g z}{D_0(1-7zD_0^6)}
       +\frac{b z(D_0-1)}{D_0},
 \qquad
 \partial_v\log(D^{g-b}E^b)=\frac{b z}{D_0}.
\]
Indeed implicit differentiation gives \(\partial_u D(z,1)=z/(1-7zD_0^6)\). These are formal series identities, also valid on the branch analytic at zero. A fixed class of reduced hosts can be summed with its actual \((g,b)\) weights. Restricting which intermediate or final tables are atoms or exclude the ordinary donor can require further conditions.

For a fixed final sphere table, the exact number of one-layer inverses over all connected rooted sphere tables of prescribed size \(m-6\ell\ge3\) is
\[
                     [w^\ell](1+w)^{p-a}(1+2w)^a .
\]
Choose disjoint visible patches and cap them. Each restored site is simple and the rooted host with its selected sites determines the forward placement. Different physical choices give different rooted records since a colour-preserving automorphism fixing the root fixes every sheet. Thus this coefficient can be used before imposing any extra conditions on the recovered host. [Native normal-form and visible-packing checks](verify_paired_cube_twin_normal_form.py)
