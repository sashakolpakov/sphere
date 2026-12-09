# Sparse sets of expanding involutions from cyclic orbits

Let \(k\) be sufficiently large and even, \(m=4^k/4\), \(N=(k-1)!!\), and let \(h\) be a power of two with \(2\le h\le k/32\). Write \(D=m/h\). There are at least
\[
 K=\frac{(cN/h)^D}{D!}
\]
different numbered \(m\)-element subsets of the fixed-point-free involution class in \(S_k\), for an absolute \(c>0\), with the following properties.

* On the same \(k\)-cycle \(C\), every member of a set gives a simple cubic graph with edge expansion bounded below by one absolute constant. All \(m\) resulting graphs are pairwise nonisomorphic as graphs with their undirected Hamilton cycle distinguished. Each row acts on the full \(k\)-letter alphabet.
* The joint relative permutation tangle on the \(mk\) terminals has size \(O(B)\), where \(B=mk+Dk\log k\). Passing to sets up to simultaneous \(S_k\)-conjugation leaves at least \(K/k!\) classes.
* One correlated square-packing trial in \(Q_{2k}\) gives uncoloured three-spheres of size at most \(AB\), for an absolute \(A\). For some exact size in that range the logarithm of their number is at least
\[
  \big[1-(1-p_k)^h\big]\log K
          -\log\!\big(2^{2k}(2k)!\big)-\log(1+AB),\qquad
  p_k=(1-1/k)^{2(k-1)}\ge e^{-2}.
\]
  Independently, ordered moving-frame spheres recover the complete set at size \(O(B)\).

## A common Hamilton cycle

Use the numerical cycle \(C\). Put \(k_0=h\lfloor k/(2h)\rfloor\), and let \(g\) rotate the first \(k_0\) consecutive sites by \(k_0/h\), fixing the rest. It has order \(h\). For each \(i\), \(C_i=g^{-i}C\) denotes the image of the undirected edge set of \(C\). At most three edges of \(C_i\) lie outside \(C\). Indeed the two consecutive intervals realizing the rotation of the first block, together with the fixed interval, keep all their internal adjacencies. If \(C\cup\mu\) has edge expansion \(\eta>0\), then \(C_i\cup\mu\) has boundary at least \(\eta s-3\) on a set of \(s\le k/2\) vertices, and at least two by the cycle alone. These bounds imply expansion at least \(\eta/3\) for every \(i\). Relabel by \(g^i\) to put the same cycle \(C\) in every row.

A positive absolute fraction of the \(N\) seeds \(\mu\) give simple expanding graphs for all the rows. Under a uniform matching the probability of avoiding the edges of \(C\) tends to \(e^{-1}\). For every fixed \(j\) the \(j\)-th factorial moment of the number of hits tends to one, by counting ordered \(j\)-tuples of disjoint cycle edges and multiplying by \(1/[(k-1)(k-3)\cdots(k-2j+1)]\). Conditional on simplicity the Hamilton-cycle-plus-matching model is contiguous to the uniform simple cubic model, whose edge expansion exceeds an absolute \(\eta>0\) with probability tending to one. Fixing the numerical cycle gives the same probability by symmetry. In the unconditioned matching model the probability of hitting any of the at most \(3h\) additional edges in \(\bigcup_i(C_i\setminus C)\) is at most \(3h/(k-1)\). Hence simultaneous simplicity and the asserted expansion retain a positive fraction throughout the stated range. [Hamilton-cycle model and contiguity](https://users.monash.edu.au/~nwormald/papers/hamedges.pdf#page=4) · [Expansion of random cubic graphs](https://doi.org/10.1137/120891265)

## Distinct members and distinct sets

Write \(\mu_i=g^i\mu g^{-i}\). A dihedral equivalence between \((C,\mu_i)\) and \((C,\mu_j)\), \(i\ne j\), would make \(\mu\) commute with \(\pi=g^{-j}\delta g^i\) for some \(\delta\in\operatorname{Dih}(C)\). With \(\delta=1\) this moves all \(k_0\) sites of the first interval. Every other \(\delta\) fixes at most two letters of the fixed complementary interval. For an \(x\) in that interval, \(\pi(x)=x\) requires \(\delta(x)=x\). Thus \(\pi\) moves \(u\ge\min(k_0,k-k_0-2)\) sites, an absolute positive fraction of \(k\).

For any given permutation moving \(u\) sites, a commuting matching pairs its fixed sites among themselves. On the other sites it sends each cycle to another of the same length or to itself. Two paired cycles of length \(\ell\) have \(\ell\) possible alignments. A cycle paired with itself has at most one fixed-point-free involutive alignment, its antipodal map. There are \(p\le u/2\) moving cycles. Their pair or singleton arrangements number at most \(2^p \max(1,p)^{p/2}\), by choosing the paired subset and matching it. The product of the alignment factors is at most \(\exp(O(u))\) since the sum of all cycle lengths is \(u\). The number of commuting matchings is therefore at most
\[
 \exp\!\left[\left(\frac{k-u}{2}+\frac u4\right)\log k+O(k)\right].
\]
Since \(\log N=(k/2)\log k+O(k)\), even the union over \(2kh^2\) tests discards \(o(N)\) seeds. In particular each remaining orbit has its full \(h\) distinct members. Call an orbit eligible when it contains at least one of the positive fraction of seeds retained above. Every member expands uniformly, is simple, and gives a different marked Hamiltonian graph within that orbit. There are at least \(c_0 N/h\) eligible orbits.

One eligible orbit excludes at most \(1+2kh\) orbits, including itself, if all selected rows must stay pairwise dihedrally inequivalent. Indeed take a member and its image by any dihedral symmetry; the image belongs to exactly one \(g\)-orbit. Since \(D(1+2kh)=o(N/h)\), sequentially choosing \(D\) compatible orbits always leaves at least \(cN/h\) choices for a smaller absolute \(c\). Forgetting their order costs \(D!\). Their union recovers the orbits in the numbered alphabet, proving the lower bound. Relabelling the entire set costs at most \(k!\). The graph distinction here preserves the Hamilton cycle and allows both its orientations and all rotations.

## Geometry of the shared ports

In each selected orbit take one representative \(\mu\). A generic \(k\)-site relative port for it costs \(O(k\log k)\) by stable binary partitions. Cable the completed port by width \(h\), keeping copy identity at both ends. Transpose the \(k\)-by-\(h\) site and copy arrays at each end. Those steps cost \(O(hk+k\log k)\) together. In copy \(i\), put \(g^{-i}\) before the port and \(g^i\) after it. Each truncated rotation of a consecutive interval exchanges two adjacent subintervals and costs \(O(k)\) including its boundary collars. This gives precisely the \(h\) distinct full-width maps \(\mu_i\). Concatenating the \(D\) ports costs \(O(B)\). An arbitrary prescribed ordering of the \(m\) row packets needs only an additional coarse \(O(m\log m)\) port, cabled once with width \(k\), of total cost \(O(mk)\). Use its inverse on the other end to keep all row addresses. [Relative cabling and transposes](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order) · [Joint row transport](joint-tangle-for-cube-square-actions.md#reusing-arbitrary-full-width-permutations)

The moving-frame construction applied to one canonical listing of each numbered set reads all the actual \(\mu_i\) back from its successive stations, with \(O(B)\) tetrahedra per ordinary uncoloured sphere. Its geometric cancellations and handle inverse are independent of the internal geometry of this joint port. [Exact moving-frame inverse](moving-permutation-frames.md)

## Independent observations in one cube trial

The \(m\) writing centres of \(Q_{2k}\) form the binary subspace of even parity in each half. In its first half take \(\log_2 h\) disjoint supports of size six and use their characteristic vectors to span \(L\). There is enough room for all sufficiently large \(k\), since \(6\log_2 k\le k\). Distinct points in a coset of \(L\) have Hamming distance at least six. Assign the \(D\) orbit representatives canonically to the \(D\) cosets and place their \(h\) conjugates in fixed order within each coset. The row reordering above pays for this placement.

Take a uniform numbered set from the constructed family and write \(Z\) for its array of canonical orbit representatives. At each centre apply an independent uniform cyclic output shift, propose all \(k\) squares of that shifted permutation and retain the proposals with no edge conflict. Let \(U\) be the shift array and \(Y\) the resulting numbered packing. For each coordinate \(x\) of one representative, copy \(i\) proposes the coordinate at \(g^i x\) in its row. Given all raw data, each of these proposals survives with probability \(p_k\). Besides its own shift it depends only on shifts at possible competing centres at Hamming distance two. Indeed, these centres differ from the writing centre by changing the prescribed direction and an alternative direction in the same half. The two sets of \(k-1\) competitors for the two far edges are disjoint. The radius-two neighbourhoods for the \(h\) writing centres are disjoint. Thus conditional on all raw data the \(h\) survival indicators for this coordinate are independent. [Single-entry law and cube chart](joint-tangle-for-cube-square-actions.md#correlated-catalogues-and-repeated-trials)

From \((Y,U)\), a survived entry yields the original value by removing its shift and conjugation. The erased-or-read coordinate therefore has erasure probability \(\epsilon=(1-p_k)^h\), independent of the **entire** representative array. In any fixed coordinate order the chain rule gives
\[
 H(Z\mid Y,U)\le \sum_j H(Z_j\mid Z_{<j},\text{erased-or-read }Z_j)
                 =\epsilon H(Z).
\]
The array \(Z\) recovers its input set, so \(H(Z)\ge\log K\). Independence of \(U\) gives \(H(Y\mid U)\ge(1-\epsilon)\log K\). Some fixed shift array attains this entropy. The one-trial sphere chart costs \(O(2^{2k}(2k)+B)=O(B)\); here \(2^{2k}(2k)=8mk\). It recovers the square packing up to at most \(2^{2k}(2k)!\) cube automorphisms. Taking one exact size proves the asserted sphere bound. This cube sphere records the surviving observations; full catalogue recovery uses the moving-frame sphere above.

With \(h\) within a factor two of \(\log k\), the joint mesh is \(O(mk)\), the logarithmic set count is \(\Omega(mk)\), and the single-trial loss fraction is \(k^{-\Omega(1)}\). With \(h\) within a factor two of \(\log\log k\), both the lower bound for logarithmic multiplicity and the upper bound for the mesh have order \(mk\log k/\log\log k\), and the retained fraction again tends to one. At these sizes the proved sphere growth is exponential. The \(D\) unrelated full-width matchings still incur the term \(Dk\log k\) in the geometric cost.

## A single trial with complete recovery

For \(h\ge c_1\log k\) with a sufficiently large absolute \(c_1\), every input admits shifts that leave at least one observation of **every** representative coordinate. Keep the raw input fixed. The bad event for a single coordinate has probability \(\epsilon=(1-p_k)^h\). It is determined by at most \(O(hk^2)\) shifts, taking the radius-two neighbourhoods of its \(h\) possible observing centres. A given shift belongs to at most \(O(k^3)\) such event neighbourhoods. There are \(O(k^2)\) centres within radius two of its site and \(k\) candidate coordinates at each centre. The variable dependency graph therefore has maximum degree \(\Delta=O(hk^5)\). The choice \(x=2\epsilon\) satisfies \(\epsilon\le x(1-x)^\Delta\) for all sufficiently large \(k\) throughout the stated range of \(h\). The product form of the local lemma gives
\[
             \Pr(\text{complete recovery}\mid Z)\ge (1-2\epsilon)^{Dk}.
\]
Indeed, the local lemma induction bounds the probability of any one bad event conditional on avoiding an arbitrary collection of other bad events by \(x\). Multiply the \(Dk\) successive conditional lower bounds \(1-x\). [Variable local lemma](https://www.ma.rhul.ac.uk/~uvah099/Maths/Combinatorics11/MT4542011Notes.pdf#page=32)

Averaging over inputs fixes one shift array giving complete recovery on at least \(K(1-2\epsilon)^{Dk}\) sets. Under that fixed convention their numbered proper packings are all different. The same cube symmetry and exact-size factors give the uncoloured sphere count. This strengthens the entropy estimate by making every representative entry readable on this subfamily.

For a sphere with complete recovery on **all** the inputs, choose admissible shifts separately for each input and store them in the mesh of the same trial. At each even-even centre use its first \(\lceil\log_2 k\rceil\) old edges in the first block of directions for the bits of its shift. No two centres use the same edge because changing one bit leaves the even-even centre set. Give the old edge-handle pieces one binary role in addition to their existing roles. From the cube graph and one choice of coordinate frame, the positions of all these bits and the shifts are determined. The existing fixed-palette subdivision prices this extra role at \(O(mk)\), even when all bits are used. Read the surviving squares, remove the recorded shifts and known conjugations, and use an unerased observation for each representative coordinate. The resulting one-trial sphere determines all \(m\) original rows up to the single cube-frame ambiguity. Naming one origin and its directions by the existing \(O(k^2)\) unary star marker removes that ambiguity if desired. Shift bits here are material roles in the sphere; the preceding fixed-shift subfamily also decodes from the proper packing itself under its common numerical convention. [Cube handle roles and intrinsic frame](binomial-cube-scaffold-and-square-switches.md#relative-charts-and-the-sphere)
