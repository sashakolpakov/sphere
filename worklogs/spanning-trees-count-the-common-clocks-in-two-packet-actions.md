# Spanning trees count full clocks for an involutive comparison

Fix permutations R,T on h named sites, with ⟨R,T⟩ transitive and

    |R| + |R⁻¹T| + |T| = 2(h−1),      |P| = h−c(P).

Here c counts permutation cycles. Write U≤V when |U|+|U⁻¹V|=|V|. For each full cycle Z above both R and T, the [two-packet flag action](three-positive-cycle-systems-from-complementary-packet-transports.md) realizes the same three positive systems W(q), W(Rq), W(Tq) with 4h tetrahedra. The multiplicity below applies independently of q.

## Counting the clocks before and after relabelling

Set D=R⁻¹T. The common full cycles are precisely Z=RU for the following U:

* On each D-cycle take an independently chosen noncrossing partition in its cyclic order. Cycle each block in the induced order to obtain U.
* Make one vertex per R-cycle and one per U-cycle, and join their two corresponding vertices by one edge at every site. Require this bipartite multigraph to be a tree.

Indeed the noncrossing rule is the description of U≤D. For a common full clock the displayed length identity gives |R⁻¹Z|+|Z⁻¹T|=|D|. Set U=R⁻¹Z. The incidence graph is connected since RU is full, and |U|=h−1−|R| gives c(R)+c(U)=h+1 vertices for its h edges. Conversely suppose the graph is a tree. Its vertex count gives |U|=c(R)−1. Factor each cycle of U using a tree of transpositions on that cycle's sites, in a shortest factorization with its prescribed product. The resulting graph on R-cycles is connected with c(R)−1 edges, hence is a tree. Multiplying R by the factors in their product order joins two current cycles at every step. Therefore RU is full and R≤RU. Since U≤D, the initial length identity gives |(RU)⁻¹T|=|D|−|U|=h−1−|T|, so T≤RU as well. This also bounds the named multiplicity B(R,T) by the product of the Catalan numbers of the D-cycle lengths, at most 4ʰ.

When D is an involution, form the multigraph G on the R-cycles, with one edge for each transposition of D connecting the R-cycles of its sites. Retain distinct parallel edges. The fixed sites contribute nothing. Every U≤D is a product of a chosen subset of those named transpositions. Suppressing their degree-two vertices and removing the singleton leaves in the incidence test gives exactly the chosen spanning subgraph of G. Thus B(R,T) is its number of spanning trees, with the one-vertex convention B=1. Equivalently compute any principal cofactor of the graph Laplacian, omitting loops.

**Exact lower-bound contribution at the original degree.** For the native old table with rows 1,R⁻¹,T⁻¹,q on h sites per shore, the passing full-cycle choices of the moving permutation q are precisely q=Z⁻¹ for these same clocks. Indeed when q is full its two side cycle tests reduce to c(R)+c(Rq)=c(T)+c(Tq)=h+1, equivalent to R,T≤q⁻¹. For every such choice the incidence graph with one edge per q-cycle consists of a single edge. Its free group is trivial, so the [normal-generation criterion](fixed-orbit-partitions-and-native-sphere-substitution.md) gives the sphere. In particular for an involutive comparison the number of passing full q is exactly the Laplacian cofactor at the original 2h tetrahedra. No new packet is needed for this lower bound. It counts the moving row itself, while the doubled construction below can retain a separately prescribed q.

For a fixed old input (R,T,q) up to simultaneous conjugacy, let K be its simultaneous centralizer. With the colour roles, shore and packet zero distinguished, there is exactly one output class per K-orbit of common clocks. Indeed in the new chart the rows give the three permutations a,b,w. Their actions interchange the two packets, whose choice is fixed by one site since ⟨a,b⟩ is transitive. From packet zero use a to identify packet one, and read Z from b, α from a on the return, and p,τ from w. This recovers R=αZ, T=τZ and q=Z⁻¹p. A conjugacy of old inputs and clocks conversely acts on both packets to give the output isomorphism. The K-stabilizer of Z is K∩⟨Z⟩. In particular the exact marked count is the orbit count, and it lies between B(R,T)/|K| and B(R,T). Forgetting the packet, shore and four colour names costs at most 2·2·24 choices. Also |K|≤h by transitivity of the old anchor. For a passing q the bare sphere count at size 4h is therefore at least B(R,T)/(96h) from this one input.

## A family with independently recoverable parallel-edge choices

Take a path of r links and double each link, keeping the two parallel edges distinct. Use the dart set, of cardinality h=4r. Let D exchange opposite darts of each edge. Let R rotate the darts at the vertices of the plane doubled path and set T=RD. The graph is connected and has r+1 faces, one digon for each link and one outer face. Thus c(R)=r+1, c(D)=2r and c(T)=r+1, giving the required length identity. Its spanning trees independently select one of the two edges on every link. As moving rows these give 2ʳ named spheres already at 8r tetrahedra, or at least 2ʳ/(192r) unmarked spheres by the transitive centralizer bound and the 48 colour and shore choices. As auxiliary clocks above the fixed input q=1, for which all Xᵢ die, the same choices give at least 2ʳ/(384r) unmarked spheres with 16r tetrahedra.

## Exact multiplicity when the output is fed back in the same row order

Let the old site count be h, write P=∏_{C a cycle of R}|C|, and keep the row order 1,t,a,y of the two-packet formula. The next old input is R′=t⁻¹, T′=a⁻¹, q′=y. It satisfies the connected plane anchor hypothesis. The new comparison D′=(R′)⁻¹T′=ab⁻¹a⁻¹ is a fixed-point-free involution since b=(Z,Z⁻¹) is one. On the two packets t=ab⁻¹ restricts respectively to R and Z⁻¹. Every D′-edge crosses packets. Hence its graph G′ has a central vertex from the full packet-one rotation and one peripheral vertex of degree |C| per old R-cycle. All its edges join a peripheral vertex to the centre. It has precisely P spanning trees. The product of the cycle lengths for R′ is hP.

With hⱼ=2ʲh and k≥1 doublings, the exact number of named histories from a single input with fixed copies of each packet is

    B(R,T) · P^(k−1) · h^binom(k−1,2) · 2^binom(k−1,3).

Each stage's multiplier depends only on the old size and cycle lengths, so they multiply. The sequence of outputs recovers its preceding clocks recursively when the successive packet registrations are retained. For a fixed finite seed the log history count grows as O(k³) at 2ᵏh sites. Even allowing a fresh selection or permutation of the four old colour roles and a shore at each stage, there are only a bounded number of role choices up to isomorphism. The general B≤4ʰ bound at each doubling gives log multiplicity O(∑_{j<k}2ʲh)=O(2ᵏh) for that variant. Thus the spanning-tree multiplicity is real and can be exponential for variable seeds, but these single-input iterations do not yield unbounded normalized log count.

The [permutation verifier](verify_two_packet_clock_trees.py) compares the incidence criterion to direct full-cycle enumeration, constructs the doubled paths and checks the multiplicity recurrence on successive native rows.
