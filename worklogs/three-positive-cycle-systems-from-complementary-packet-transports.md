# Three positive cycle systems on a single numerical cycle

Use left actions and apply the rightmost permutation first. Fix a full cycle z on h names. Write R≤z for c(R)+c(R⁻¹z)=h+1, and W(v) for one positive word per v-cycle, in its cyclic order, on the same free letters Xᵢ. There is an explicit family of imprimitive four-matching actions whose flag stabilizer quotient is

    J(R,T,q) = ⟨ X₁,…,Xₕ | W(q), W(Rq), W(Tq) ⟩,

for any R,T≤z and any permutation q. This includes failed registrations with nontrivial quotient. For this family there is no additional test on q: triviality of J is precisely the mother-group sphere condition. The [earlier full-clock construction](a-full-clock-for-the-unrestricted-nine-comparison-count.md) uses a fourth family W(zq) and establishes a common clock for every connected plane anchor. Here the backward transport eliminates one entire packet of generators and realizes the three families alone.

## Direct calculation in the flag stabilizer

Take two packets of h sites on each shore. Use a=(1,α), b=(z,z⁻¹), w=(p,τ), as in the [two-packet return convention](complementary-returns-on-two-schreier-packets.md). Put α=Rz⁻¹, τ=Tz⁻¹, p=zq. The four matchings of the native table are 1,t=ab⁻¹,a,y=aw. The anchor 1,t,a is connected since a⁻¹b on the first packet is z. It is plane by the opposite-rotation cycle sum: c(a)=c(α), c(b)=h, and c(t)=c(R)+1, with c(α)+c(R)=h+1.

Collapse the filled anchor. Its group is trivial, so one free letter for each y-arrow remains, with relations from each cycle of y, t⁻¹y and a⁻¹y. This computes H/D for the [flag mother](mother-group-permutation-coordinates.md#the-exact-sphere-subset). Each of the three return families is positive: follow a y-arrow and then follow a collapsed arrow backwards. On packet zero the first two cycles are those of αp=Rq and z⁻¹p=q. On packet one they are the cycles of τ and zτ. Their incidence graph has one vertex per cycle in either family and one edge per packet-one letter. It is connected because ⟨τ,zτ⟩ contains z, and it has c(τ)+c(zτ)=h+1 vertices and h edges. Leaf elimination in this tree kills every packet-one letter. Each a⁻¹y=w cycle alternates between packets. With the packet-one letters set to one its remaining positive word is a cycle of τp=Tq. These are all the returns. The native action uses 4h tetrahedra and 48h flags.

## Exact factorization over the common orbits

Let the C's be the orbits of ⟨R,T⟩. A successful q must preserve each C. Indeed the assignment Xᵢ↦v_C(i)⁻¹v_C(qi) to the free group on the orbit names v_C satisfies all three word families by telescoping. If q crosses an orbit its image already contains a nontrivial reduced two-letter word. More precisely the image is free of rank c₀−c₁, where c₀ is the number of C's and c₁ is the number of orbits of ⟨R,T,q⟩. Join C(i) to C(qi) for all i and take a spanning forest. Its edge differences give a free basis of the image, since all other differences telescope along the forest. For orbit-preserving q the presentation is the free product of its restrictions. Consequently for a fixed pair R,T the exact number of successful q is the product of the successful counts of the individual orbits, with their original names.

On a transitive pair this is already the native table with matchings 1,R⁻¹,T⁻¹,q on h sites per shore. Its old three rows are plane: R and T are noncrossing in the same circular order, so the two rotations R,T⁻¹ give a plane incidence map. Equivalently put the two noncrossing cycle partitions on opposite sides of the numerical order, using the reversed rotation on the second shore. Its collapsed anchor gives exactly the three words displayed above. Thus for any fixed transitive pair with M passing q one has S_{2h} ≥ M/(48h), using the transitive centralizer and the 48 colour and shore choices.

Conversely every connected plane anchor admits a full cycle z above its two inverse matchings, by the [common-cycle proof](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions). A short algorithm is to start at F=R. When F has more than one cycle, transitivity gives a site i such that i and T⁻¹i belong to distinct F-cycles. Put s=(i,F T⁻¹i) and replace F by sF. This merges two F-cycles, splits one cycle of FT⁻¹ and preserves transitivity. The equality c(F)+c(T)+c(FT⁻¹)=h+2 therefore holds throughout. At termination F=z is full, above R by the successive mergers and above T by the equality. Renumbering z to the prescribed numerical order costs no existence condition. The [unrestricted flag reduction](projecting-blocks-in-the-flag-stabilizer-count.md#reduction-of-the-unrestricted-counting-question-to-partitions) has a linear size and exponential inverse inventory. At most Cat(h)² choices of the prefixes occur on a named clock. Hence maximizing M over transitive pairs R,T≤z retains exactly the unrestricted exponential-versus-superexponential growth question.

The [permutation check](verify_complementary_positive_systems.py) compares the three-word presentation with the native two-packet quotient and checks that crossed old orbits leave a positive-rank free image.

## An exact sum for both transports over one fixed anchor

Fix z and R and allow both p and τ to vary without restrictions in the displayed two-packet coordinates. Let M(U,V) count the permutations on the named sites of a transitive pair U,V for which the three-word presentation is trivial. The exact number of sphere registrations on this fixed anchor with w exchanging the packets is

    B(z,R) = Σ_{T≤z}  ∏_{C an orbit of ⟨R,T⟩} M(R restricted to C, T restricted to C).

Indeed the old anchor is independent of p and τ. For a passing table the three matchings 1,t,y on packet one are 1,z⁻¹,τ. Their cycle equality is necessary for a sphere and gives c(τ)+c(zτ)=h+1 since z is full. Thus T=τz is automatically a prefix. The preceding computation is sufficient for every q=z⁻¹p on every such term. The maps (p,τ)↔(q,T) are bijective on named sheets, so the sum has no overcount. The centralizer bound on the fixed transitive anchor gives S_{4h} ≥ B(z,R)/(96h).

If each transitive factor satisfies M(U,V)≤Kᵈ on d sites for a common K, the entire sum is at most Cat(h)Kʰ. Conversely any sequence of transitive factors with unbounded normalized log count enters the sum by choosing its common numerical clock. The backward choices multiply the count, while the growth classification is decided by the connected factors.
