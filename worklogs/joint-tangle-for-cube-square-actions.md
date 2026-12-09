# One joint tangle for cube square-switch actions

Write \(M=2^r\), \(n=Mr\). List cube vertices in reflected Gray path order and list the \(r\) directions at each vertex in numerical order. A single relative tangle ball with this rim may contain a partial matching within every packet. Strands from different packets may run through the same parts of the ball. Their interiors are disjoint. If \(T\) is the size of this **one** meshed ball including its port, there is an ordinary uncoloured triangulated \(S^3\) with \(O(n+T)\) tetrahedra recovering all its within-packet pairs, up to cube automorphism. When the pairs give recording corners of edge-disjoint squares, the sphere recovers the square packing. The construction allows a spatially entangled block-preserving tangle. For two-bank permutation input, interleave the two global banks by a stable binary partition or its inverse in a linear-size boundary collar, making the source and target lists of each row consecutive. A fixed end reversal costs linear size. [Relative ports](expanding-theta-port-reduction.md) · [Binomial cube and uncoloured inverse](binomial-cube-scaffold-and-square-switches.md)

## A common vertex for the tangle

Start with the binomial square scaffold on \(Q_r\). Add one vertex \(P\), an edge \(Pv\) to every old vertex, and one triangle \(Pvw\) for each edge of the chosen Gray path. Add a separate private edge between \(v^i\) and \(v^j\) for every recorded pair \(i,j\) at \(v\), where the superscript toggles a bit. Private edges with the same pair of endpoints keep their separate identities.

Use four-dimensional vertex and edge handles. The attaching circle of a recording 2-handle follows the itinerary
\[
                   v^i,\quad v,\quad P,\quad v,\quad v^j,\quad v^i .
\]
The last step uses its private edge. Its two visits to the same \(Pv\) handle use distinct strands. These are handle attachments along specified embedded curves. The itinerary in the abstract graph can repeat an edge. The scaffold squares and the Gray triangles use their usual attaching circles.

At \(v\) the old directions have a linear-size outerplane drawing. Put the new direction to \(P\) in the opposite disk and join it radially to each recorded direction. Add a parallel or new radial arc for each of the at most two incident Gray edges. Put each incoming private-diagonal germ in a private sector at the corresponding old direction as a pendant arc. Each direction receives at most one such pendant from the neighbour across that edge. The chart costs \(O(r)\), with \(O(1+q_e)\) triangles on the old-direction foot at an edge of scaffold occupancy \(q_e\). At the new foot the data appear in the outerplane order and each Gray slot lies beside its own direction. [Linear change of the two known visit orders](binomial-cube-scaffold-and-square-switches.md#the-link-at-a-cube-vertex)

At \(P\), attach a separate ball on a small rim disk of the joint tangle for each packet. Cone its boundary from an interior direction point, extending each data strand radially from its terminal to that point. Truncating the direction foot separates all ends. Reserve two additional slots on the outside side of each packet. Connect successive direction feet to give the corners of the Gray triangles along the outside rim gaps. Two short radial extensions and a strip alongside each packet disk, of length at most \(O(r)\), suffice. Close the remaining boundary by coning. This constructs the vertex three-sphere at \(P\) for \(O(T+n)\). First adding an exterior collar to the original joint ball gives fresh straight slot ends, so high interior valence at an old end does not force a large direction foot.

Along \(Pv\) only the Gray strands will need a geometric single belt intersection. Move their at most two slots into a separate interval at \(O(r)\) cost by a bounded number of stable binary partitions in an end collar. Use the linear change between outerplane and numerical order in the data subdisk, restricting to active directions with dummy sites. Carry the Gray strands in their own subdisk straight across a middle product collar. Each Gray strand then meets the belt once. The spoke cylinders together cost \(O(n)\). Each old cube edge has at most two extra recording strands and one Gray strand above its scaffold occupancy. The monotone braids on those edges cost \(O(\sum_e (1+q_e)^2)=O(n)\). A private cylinder is bounded and has one belt crossing.

Join and drill the disjoint attaching curves and use the local product framings on the 2-handles. The tube meshes and boundary solid tori cost linearly in these charts. First cancel each recording handle against its private edge. No other attaching circle crosses that belt. Next peel the Gray path from its ends. For a current leaf \(v\), only its remaining Gray triangle crosses the \(Pv\) belt, exactly once. After \(M-1\) such cancellations a single spoke connects \(P\) to the old cube. The old scaffold squares cancel in their free-face order and the remaining handles form a tree. The four-manifold is a ball and its boundary is \(S^3\).

Use a fixed palette for the handle indices and old, common-spoke, Gray and private roles. Connected boundary pieces of the same role recover the individual handles. The recording solid torus meets precisely two distinct **old cube-edge** pieces. They intersect at the writing vertex, determining its two recorded directions. Extra visits to the common spoke do not affect the inverse. A bounded facet subdivision encodes the palette in the ordinary uncoloured boundary. For a numbered inverse the unary tags on the \(r\) edges at one vertex cost \(O(r^2)\). [Handle-boundary inverse](binomial-cube-scaffold-and-square-switches.md#relative-charts-and-the-sphere) · [Naming one star](threshold-switches-on-fixed-butterflies.md#a-single-set-of-disjoint-square-switches-suffices)

## Correlated catalogues and repeated trials

Set \(r=2k\) and use the \(m=2^{2k}/4\) even-even centres for two sets of \(k\) directions. Take **any** finite catalogue \(\mathcal B\) of tuples \(Z=(Z_v)\) of permutations of \(k\) sites, one permutation for each centre. Each complete tuple is to have a joint two-bank tangle of size at most \(T\), in the order on centres induced by the Gray path. Take \(Z\) uniformly from the catalogue. The rows may have arbitrary dependencies.

At each centre add an independent uniform cyclic shift to the output alphabet. Each shift exchanges two consecutive runs, so they cost \(O(mk)\) in total. Propose the \(k\) squares of this shifted permutation and keep those whose edges occur in no other proposal. Conditional on the **entire raw tuple** and the shift at its own centre, a fixed raw entry survives with probability
\[
                         p_k=(1-1/k)^{2(k-1)}\ge e^{-2}.
\]
Its two near edges have a unique possible centre. At its two far edges there are respectively \(k-1\) other possible centres, all different. At each, the relevant entry competes with probability \(1/k\) under the independent output shift. [The competing centres](binomial-cube-scaffold-and-square-switches.md#arbitrary-cheap-permutation-catalogues-transfer-to-square-switches)

Make \(L=2^s\) trials with independent shift arrays, using the same raw template. They give one packing in \(Q_{2k+s}\) on disjoint coordinate slices. Write \(U\) for all shifts and \(Y\) for the numbered packing. Given \((Y,U)\), every raw entry surviving any trial can be recovered. For a raw coordinate \(j\), write \(D_j\) for its recovered value or an erasure mark. The conditional probability of erasure is \(\epsilon=(1-p_k)^L\) for every whole raw \(Z\), so its erasure indicator is independent of \(Z\). In any order of the raw coordinates the entropy chain rule gives
\[
 H(Z\mid Y,U)\le\sum_j H(Z_j\mid Z_{<j},D_j)=\epsilon H(Z).
\]
This argument only requires the single-entry probabilities. Thus \(H(Y)\ge H(Y\mid U)\ge(1-\epsilon)\log|\mathcal B|\). Some fixed set of shifts has this much output entropy as well. Divide the count by \(2^{2k+s}(2k+s)!\) for unlabelled packings or named Schreier actions. Alternatively work inside the codimension-two active cube with the single origin marker. Then each numbered packing containing data gives a rigid named action and a different uncoloured sphere, with an absolute constant factor in the size. Discarding the possible empty packing costs at most one output.

Cable the **completed** joint tangle with common width \(L\). Transpose the end arrays from site-major to trial-major at total cost \(O(T+Lmk)\), including the cabling. For reflected Gray order on the enlarged cube the old cube order reverses on alternate slices; reverse the intact row packets there at linear cost. Independently shift the output lists in each trial and forget unused strand designations. Insert empty directions and noncentre packets using linear rim collars. The theorem above gives a tetrahedron budget
\[
                   O\!\left(T+ L\,2^{2k}(2k+\log(L+1))\right).
\]
Even a single trial retains an absolute positive fraction of a correlated catalogue's logarithmic count. A growing number of trials retains a fraction tending to one, charging the original joint geometry once. [Completed cabling and rectangular transposes](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order)

## Lossless conversion of every tuple to one proper colouring

For every raw tuple there is a choice of output shifts and a partition of **all** its proposals into \(g=O(\log k/\log\log k)\) edge-disjoint packings, with an absolute bound for small \(k\). This requires no probability assumption on the raw tuple. For fixed raw input, choose independent uniform row shifts. At a far edge there are \(k\) possible centres, each proposing with probability \(1/k\) independently. Its load is \({\rm Bin}(k,1/k)\), so the probability of load at least \(g\) is at most \((e/g)^g\). One shift variable occurs in at most \(2k^2\) far-edge tests as its value ranges over all shifts: these edges are indexed by the \(k^2\) possible pairs of axes at the centre and the two far sides. Each event depends on \(k\) shifts. The dependency degree is at most \(2k^3\). For example \(g=\lceil 10\log k/\log\log k\rceil\) satisfies \(e(2k^3+1)(e/g)^g\le1\) for all sufficiently large \(k\). The symmetric Lovász local lemma supplies shifts with every far-edge load at most \(g\).

Form a bipartite multigraph with the far edges in the first block of directions on the left and those in the second on the right. Each proposal joins the two far edges it uses. König's line-colouring theorem partitions the proposals into \(g\) matchings. Within each colour there are no far-edge conflicts. A near edge is incident to an even-even centre and a far edge is not. At a centre the proposed pairs are already a perfect matching. Thus each class is a genuine edge-disjoint cube-square packing. Both shifts and class assignments can be chosen deterministically from the input by taking the first admissible choices in a fixed order.

Take \(L\) the smallest power of two at least \(g+1\). In each data slice store exactly one class. Reserve the fixed last slice for the shifts and leave the other unused slices empty. In the reserved slice the squares for the identity matching \(i\leftrightarrow\hat i\) of the two coordinate lists are globally edge-disjoint, even with every centre active. Each coordinate pair tiles the cube by its parallel squares and the different coordinate pairs use disjoint directions. At each centre select its identity squares on the first \(\lceil\log_2 k\rceil\) pairs according to the binary digits of its output shift. The union of the data slices gives every shifted row. The reserved slice gives the shifts inside the same proper cube colouring. Reading them and undoing the shifts recovers the raw tuple exactly. There is no external table. After placing the whole construction inside the marked codimension-two subcube, the named action determines its own coordinate system. The unary star tags give the same numbered inverse on the uncoloured sphere.

Implement the data slices by one cable of the input tangle, using the preceding transposes and shifts, and erase the unneeded strands in each copy. The reserved slice uses a fixed two-bank identity tangle at every centre with only selected records retained, costing \(O(2^{2k}k)\) including all headers. Write \(n_0=2^{2k}(2k)\). The complete sphere has
\[
                    O\!\left(T+n_0\,\frac{\log k}{\log\log k}\right)
\]
tetrahedra for large \(k\). Every raw entry has a physical recording square in exactly one data slice. Distinct raw tuples give nonconjugate stabilizers and nonisomorphic uncoloured spheres, even for correlated catalogues and spatially entangled joint tangles. The same cubes also admit the previous linear-cost expanding-dual enrichment. [Intrinsic marker](threshold-switches-on-fixed-butterflies.md#a-single-set-of-disjoint-square-switches-suffices) · [Expanding sphere enrichment](expanding-sphere-enrichment.md)

For unrestricted rows the logarithm of the input count is \(m\log(k!)=\Theta(n_0\log k)\). The exact registration overhead just proved is \(o(n_0\log k)\). Generic separate permutation routers still give only \(T=O(n_0\log k)\) for that entire family. An \(o(n_0\log k)\) **joint** cost on \(\exp(\Omega(n_0\log k))\) inputs would prove the sphere lower bound; linear cost for any one input is not required.


## Reusing arbitrary full-width permutations

A supplied joint catalogue may list its row packets in **any** order, even one depending on the input, with independent given orders permitted on the two banks. A permutation of at most \(M\) coarse row sites has a relative tangle of size \(O(M(1+\log M))\) by binary stable partitions. Cable the completed transport with the packet widths. The cost, including all fine sites, is \(O(n)\) because \(\log M=r\). Apply this at each end to reach the prescribed Gray order. Only sites within a row retain their numerical order.

In particular let \(m=M/4\), \(r=2k\), and suppose the \(m\) raw rows use \(D\) distinct full-width permutations. There is always a joint tangle of size
\[
         O\!\left(n+\sum_{\pi\ {\rm used}} \tau_k(\pi)\right)
                    \ \le\ O(n+Dk\log(k+1)),
\]
where \(\tau_k\) counts a meshed relative permutation tangle. Group the row packets by their actual permutation at linear coarse-reordering cost as above. At a group of \(h\) identical rows transpose its \(h\)-by-\(k\) array, cable a single completed copy of the permutation port at width \(h\), and transpose back. Restore the row order once. A supplied jointly meshed and ordered dictionary of the \(D\) distinct permutations can also replace the sum by its own cost. After the row regrouping and individual group transposes, give every strand in a dictionary entry the actual multiplicity of that entry and cable the completed dictionary once. [Variable-width catalogue construction](product-star-sparse-catalogues.md#cable-a-whole-library-with-the-actual-occurrence-counts)

For an unconditional growing family take \(a=\lceil\log\log k\rceil\), \(D=\lfloor m/a\rfloor\), and let the first \(D\) rows be any ordered list of distinct permutations of all \(k\) directions. Fill every later row with any one of these \(D\) entries. The number of raw arrays is \((k!)_D D^{m-D}\), where the subscript denotes a falling factorial. Since \(m=4^k/4\) and \(k!\gg m\), its logarithm is \(\Theta(n\log k/\log\log k)\). Both the joint routing and the additional **lossless** cube conversion above cost \(O(n\log k/\log\log k)\) tetrahedra. This saves an unbounded factor against paying for a generic full-width router at each centre. All raw permutations and their row assignments remain recoverable. The count at the proved tetrahedron size is exponential.

[The finite verifier](verify_joint_cube_switches.py) checks the single-entry conditional survival law exhaustively for \(k=2\), the two traversals of the common spoke, and the cancellation incidence order before the old scaffold collapses. It also verifies the sparse colour decoder, exact bipartite edge colouring and binary shift slice on arrays through \(k=6\). These are combinatorial checks. The sphere topology and mesh constants use the handle arguments above. [Symmetric Lovász local lemma](https://www.ma.rhul.ac.uk/~uvah099/Maths/Combinatorics11/MT4542011Notes.pdf#page=32)


## A common finite quotient whose short relations read the raw entries

There is also an algebraic inverse before the cube enrichment. Regard the two-bank raw row tuple as a perfect matching \(\mu\) on its \(d=2mk\) numbered terminals. Add two sheets \(A,B\). In the free product of \(d\) named involutions send the generator indexed by terminal \(i\) to
\[
                              s_i=(A\ i)(B\ \mu(i)).
\]
The image in its transitive action on \(d+2\) sheets is the same abstract finite group for every input. On the \(b=1+d/2\) two-element blocks consisting of \(\{A,B\}\) and the matching pairs, the generators over a given pair are the two possible simultaneous exchanges of the central and that pair block. Choose an orientation of each block. The orientation-preserving exchanges generate the full \(S_b\) of blocks. Composing the two generators over one pair flips both its block and the central one. These operations span the even-parity sign changes, and every generator belongs to the resulting \((C_2)^{b-1}\rtimes S_b\) (the Weyl group of type \(D_b\) for \(b\ge4\)).

For distinct \(i,j\), the word \((s_i s_j)^2\) is the identity exactly when \(j=\mu(i)\). In that case the two block exchanges commute. In the other case their projection to the block permutation group is a three-cycle. Thus length-four kernel membership tests determine the entire raw matching with its fixed generator names. Distinct raw tuples in the lossless construction give different normal kernels as well as different cube-stabilizer conjugacy classes. This second parent group has \(d\) named generators; the cube action uses one generator per cube direction. The exact sphere inverse supplies the common numbering in both readings.


## Exact criterion on unordered subsets of one symmetric-group conjugacy class

For even \(k\) let \(m=4^k/4\) and \(n_0=2k\,4^k\). Let \(\mathcal U_k(C)\) count, up to simultaneous \(S_k\)-conjugation, **unordered \(m\)-element subsets of the fixed-point-free involution class in \(S_k\)**. Count a subset if in some numbering of its letters and some listing of its distinct members the block-preserving permutation on \(mk\) sites has a **joint** relative tangle of size at most \(C n_0\). Thus only which distinct group elements occur can contribute to this count. Then for the uncoloured sphere count \(S_N\) at exact tetrahedron number,
\[
 \limsup_N \frac{\log S_N}{N}=\infty
 \quad\Longleftrightarrow\quad
 \exists C<\infty:\ 
 \limsup_{\substack{k\to\infty\\ k\ {\rm even}}}
           \frac{\log(1+\mathcal U_k(C))}{n_0}=\infty .
\]

For sufficiency choose one numbered and ordered cheap representative of each counted class. Apply the one-trial correlated-catalogue construction. It gives spheres of size \(O_C(n_0)\) whose logarithmic count is at least \(p_k\log\mathcal U_k(C)-\log(2^{2k}(2k)!)\). The cube-symmetry term is \(o(n_0)\). Pigeonholing by exact size costs at most \(O(\log n_0)\) more in the logarithm. For necessity, the opened dual Euler circuit of an \(s\)-tetrahedron sphere gives a numbered matching on \(k=2s\) sites at linear cost with at most \(\exp(O(s))\) original tables per matching. Doubling its strands turns the matching into its actual fixed-point-free transport in \(S_k\) at linear cost. Thus along the required subsequence one has a set \(A_k\) of separately linear-cost involutions with \(\log |A_k|/k\to\infty\). Eventually \(|A_k|>m\). Every \(m\)-subset has a joint tangle of size \(O(mk)\) by placing its chosen individual ports on consecutive rows. Since \(\binom{|A_k|}{m}\ge(|A_k|/m)^m\), removing the row names costs at most \(m\log m=O(n_0)\) against this lower estimate. Passing to simultaneous conjugacy costs at most \(\log(k!)=o(n_0)\). This proves necessity. [Opened Euler circuit and doubled matching](expanding-theta-port-reduction.md#from-a-sphere-to-an-involution-port)

Even if a preferred representative is specified afterwards, a common renaming of all letters costs \(O(n_0)\). Transpose the \(m\)-by-\(k\) array, cable one completed \(k\)-site port for the required symbol permutation at width \(m\), and transpose back. Use the inverse change on the other bank. An arbitrary reordering of the \(m\) members costs \(O(n_0)\) by the coarse row estimate above. The criterion therefore imposes no geometric choice of a favourable root or ordering that could disappear in the uncoloured count.

There is an unconditional \(\exp(c n_0)\) lower estimate for \(\mathcal U_k(C)\) on infinitely many \(k\), with fixed \(C,c>0\). Fix a sufficiently large even \(b\) with \(\log((b-1)!!)/b>\log4\) and take multiples \(k\) of \(b\). Independent perfect matchings in consecutive \(b\)-site windows give \(((b-1)!!)^{k/b}\) distinct involutions of cost \(O_b(k)\). Taking \(m\)-subsets and dividing by \(k!\) gives the estimate. Proving an unbounded logarithmic count per \(n_0\) for such jointly routable subsets remains the missing lower bound.

