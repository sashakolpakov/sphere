# One initial shear suffices for whole-register owner welds

Suppose that a weld takes two equal-width circular registers and returns two whole circles. On one output it pairs the two incoming first tracks rank by rank. On the other it pairs the second tracks. Each new arc has one end from each donor, in donor order. Before the join, one may permanently divert a chosen old through-arc from each donor at a common rank and supply two replacement dummy ends in its place. The circle and its angular rank map are preserved, including at this station. New dummies stand for missing owner incidences and are never interpreted as seed owners.

In this model, one fixed starting chart and a version with a single turn suffice for all heights and all retirement histories. Every subsequent registration matches the same rank to itself. Every real owner pair in any register determines its register and rank uniquely. For the parameters below this gives \(\exp(\Omega(B\log^*B))\) unlabelled simple graphs on seed owners. The outstanding geometric requirement is a closed sphere weld with these whole-circle and retirement properties at the stated cost.

## Two choices of the initial grid

Use \(2^h\) initial [material grid charts](starting-the-owner-graph-weld-on-a-material-grid.md), indexed by binary strings \(s\). Each has \(w\) rows and \(w\) stations per row. The two initial banks have distinct owner vertices \(u_{s,\epsilon,j}\), one per circumferential index \(j\in\mathbb Z/w\), with \(\epsilon\in\{0,1\}\). The station in row \(i\in\mathbb Z/w\) and angular rank \(r\in\mathbb Z/w\) has index

\[
             j=r+c_si\pmod w,\qquad c_s=|s|\pmod 2.
\]

Physically the only added convention is the rank-zero site on each row and the common circumferential orientation. In an odd chart these sites form a diagonal seam on the rectangular surface grid, advancing one position as the row index increases by one. A diagonal inside each traversed grid square realizes the marked seam. Its edges can be included in the relative subdivision of the convex level cells by coning their subdivided boundaries. This needs bounded complexity per original grid cell, or \(O(w^2)\) tetrahedra in a chart including all its owner edges. A straight seam works for even charts. Orienting the row paths initially costs at most the same amount. Independent rotations later in the construction are unnecessary.

Set \(R=2^h w\), \(B=Rw\). There are \(R\) registers at every height, \(B\) slots and \(2R\) original owners. Build assemblies on the binary tree by adding the chart-address bits in order \(1,2,\ldots,h\), starting with bit 1. Inside each assembly, registers have row \(i\) and a word giving the ordered sequence of output-track choices along its lineage. Always match identical rows and words across the two donor assemblies. Within a pair join identical ranks with the stipulated orientation. Start with a join without retirement. At each of heights 2 through \(h\), retire one common rank, with both arcs real, in each pair of input registers.

## A real pair decodes globally

At height \(t\ge1\), write the register word as \(d_1\cdots d_t\). Prior to deleting any dummy incidence, its two ancestral tracks both come from original bank \(\epsilon=d_1\). Their addresses agree on coordinates \(>t\), which specify the assembly, and on bits \(s_1=d_2,\ldots,s_{t-1}=d_t\). They differ in coordinate \(t\), the ordered end of the current arc. At the first join the two donors choose the same initial bank \(d_1\). At every later join both take the track specified by the new word bit, fixing the previous donor bit and making the new donor bit variable. This proves the description by induction, with the same ancestry for dummy placeholders.

The apparent candidates from any chart pair can therefore occur at just one height, assembly and word once the common bank is specified. The chart pair is an edge of the hypercube and its two parities differ. In every occurrence the even chart's owner index is \(r\), and the odd chart's is \(r+i\pmod w\). Thus the ordered indices from the even and odd copies recover \(r\) and \(i\) uniquely over every \(\mathbb Z/w\). Distinct real unordered owner pairs can simply be treated as edges. A repeat of the same owner edge is impossible while both of its ends remain real.

When a selected station is replaced by dummies, each outgoing daughter track inherits exactly one old donor track, with at most one additional dummy on it. Thus after \(t\) heights each individual track contains at most \(t\) dummies. A mixed arc can spread its two end histories across different daughter registers, but each end still follows only one of these tracks. At most \(4t\) ranks in a paired set of input registers at height \(t\) are spoiled by any of its four tracks. Hence all \(R/2\) independent register pairs offer at least \(w-4t\) choices for the next retirement. Every choice from this set is admissible.

Read the finished graph on the named original owners, retaining all real archived edges and, if desired, real terminal live edges. The distinct source charts of an edge determine its birth assembly and height by their least common ancestor. An archived arc is necessarily frozen at that assembly's *next* merge, since otherwise its ends were separated into different new arcs with more distant chart addresses. Terminal live edges have the root as their birth assembly. Excluding the root, retain the edges born in the left child of their next merge. These are exactly the designated left donors' retired arcs. Their words, rows and ranks specify every discretionary retirement. Their right partners used the same ranks. This decodes the history directly from the full graph. It also works if only the left donors' retired edges are kept as a marked subgraph. No order around an owner and no marks distinguishing witnesses inside the full graph enter the bound.

With \(w\ge8h\), the number of distinct labelled simple graphs is therefore at least

\[
       \prod_{t=1}^{h-1}(w-4t)^{R/2}
        \ \ge\ (w/2)^{R(h-1)/2}.
\]

Forgetting names costs at most \((2R)!\), whose logarithm is \(O(R(h+\log w))\). For \(h,w\to\infty\) this leaves \(\Omega(Rh\log w)\) nats. In particular choose \(h=\lfloor w\log^* w/\log w\rfloor\) and take \(w\) sufficiently large. Then \(Rh\log w=\Theta(B\log^*B)\). The initial charts cost \(O(B)\). To obtain that margin with a sphere of \(O(B)\) tetrahedra, the \(R h/2\) register pair joins would have to average \(O(w/h)\) additional tetrahedra. The local geometric operation must retain the owner incidences of the retired arcs, supply dummy ends and restore the two fixed-index daughter circles for the next join.

The [round-trip verifier](verify_whole_register_owner_shear.py) forms all the archived and terminal real edges explicitly, forgets their origins, and reconstructs every retirement from the graph alone. It checks odd and even widths and 40 complete schedules through heights two to five.
