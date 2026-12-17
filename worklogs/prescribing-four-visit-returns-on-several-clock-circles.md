# Prescribing four-visit relators on several clock circles

Both four-cycles alternating a packet's two positive and two negative slots are available in **every chronological order**. The two pairs can be disjoint intervals. Multiple clock circles and unbounded vertex degrees are allowed at a cost of at most \(32m\) tetrahedra for \(m\) packets.

Let \(R\) be a permutation of \(4m\) slots, one cycle per clock. Packet \(i\) has slots \(0,1\) of type \(A\) and \(2,3\) of type \(B\). Its exit permutation \(T_i\) can be any element of \(S_4\) except the identity and the two products of disjoint \(A\)-to-\(B\) transpositions. These 21 choices are independent. Let \(T\) be their product.

In the first rotation system take a disk per clock and one edge per \(A\)-pair attached at its positions on the disks. Use the \(B\)-pairs for the second. Require genus zero on every component of both systems. Make a bipartite graph \(I\) on the first and second components, including isolated disks, with one edge per clock between its containing parts. Suppose \(I\) is a forest. Build \(G\) on the components of \(I\), with one oriented edge \(g_i\) from the part of packet \(i\)'s \(A\)-pair to that of its \(B\)-pair. Require \(G\) connected.

The actual filled group is \(\pi_1(G)\) modulo the following normal relators. Read every cycle of \(RT\). At entrance \(v\) to packet \(i\), use \(g_i\) if \(v\mapsto Tv\) goes from \(A\) to \(B\), its inverse in reverse, and no letter on a same-type passage. Give spanning-tree edges in \(G\) identity transport. When \(I\) is a tree all \(m\) letters are free before these relations.

In particular take any proposed relator list using every letter twice positively and twice negatively, and make its cyclic words the cycles of \(F\). Choose either alternating \(T_i\) per letter and put \(R=FT^{-1}\). The genus and forest tests now use explicit permutations. With \(I\) a tree the chart realizes exactly the proposed group. For a forest include the tree-letter eliminations above. Superexponentially many successful charts up to clock and packet renaming would suffice.

## Independent timing of private switches

Give each clock its own sheet. Packet \(i\) has private sheets \(a_i,b_i,j_i\). At \(A\) switch the clock and \(a_i\) in red, and at \(B\) switch the clock and \(b_i\) in blue. Between its public visits use one or two private red transpositions \((b_i,j_i)\) and one or two private blue transpositions \((a_i,j_i)\) at independently chosen times. Concatenate the clock cycles in any order, insert each private switch just after its designated public visit, and pad the banks by identity phases.

Enter a public transposition and stop on the first return to any public sheet. This determines its exit slot. One may identify the public sheets for this local computation because a token stays on this packet's private sheets until the exit. The [executable catalogue](verify_multiclock_four_visit_presentations.py) enumerates both private-switch counts, the binary order of their colours, and the weakly increasing assignment of that list to the four time gaps. For each of the six chronological orders rooted at slot 0 it gives exactly the stated 21 choices. In order \(0,1,2,3\), taking private red then blue after both 0 and 2 gives images \(3,2,0,1\). Taking colours blue,red,blue,red in gaps \(0,0,1,2\) gives images \(2,3,1,0\). Both are alternating four-cycles despite the chronological order \(A,A,B,B\).

In the red-selector graph each public pair is an edge of the first rotation system subdivided at \(a_i\). The separate component on \(b_i,j_i\) has one or two parallel edges, hence is planar. The blue argument interchanges the types. Filling the pure-selector returns gives spheres component by component. Their intersections are the individual sheets. Public sheets give the edges of \(I\); each packet's three private sheets give a length-three path joining the parts of its two pairs. Contract the forest and suppress the private internal vertices to get \(G\). For transport, label the public switch from its clock to \(a_i\) by \(g_i\), with inverse on return, and all other switches by the identity. This telescopes on each pure bank. A crossing of the private chain gives its corresponding graph edge, and any entirely private circuit has identity transport. The full-selector returns therefore impose exactly the sign rule above.

At most eight transpositions per packet cost at most \(32m\) tetrahedra by [support-size compression](compressing-idle-seams-in-alternating-permutation-actions.md). The occurrences and orders on each sheet survive. The private paths reconstruct which public visits belong together, with a finite palette for clock, private and slot roles. Thus forgetting all roles costs at most \(\exp(O(m))\) readings. A trivial group gives a sphere by the native group criterion. The verifier constructs the two \(A,A,B,B\) examples above and recognizes both compressed native triangulations as 18-tetrahedron spheres.

## A common control across arbitrary paired addresses

For a fixed-point-free involution \(s\) on \(n\) addresses take \(2n\) packets \(x_i,a_i\) with numbered slots as above. The main clock runs through the following five slots for each \(i\) in decreasing numerical order:
\[
 (a_i,1),\ (x_i,0),\ (x_{si},2),\ (x_i,1),\ (a_i,0).
\]
Add a two-slot clock \(((x_{si},3),(a_i,2))\) per address and one outside clock \(((a_i,3))_{i\ {\rm increasing}}\). The red pairs nest locally in the main clock and leave all other clocks isolated. The blue graph is a planar dipole with its parallel edges subdivided by the two-slot clocks: the main and outside clocks see their incidences in opposite orders. Thus \(I\) is a tree centred at the one blue component.

Give each packet transfer with images \(2,3,1,0\). The cycles of \(RT\) give
\[
       x_i x_{si} a_i^{-1},\qquad a_i x_{si}^{-1} x_i^{-1},
       \qquad a_i a_{i+1}^{-1}.
\]
For instance the first cycle goes from slot 0 of \(x_i\) to slot 1 of \(x_{si}\), then slot 2 of \(a_i\), then back. All controls become the same \(a\), and the two forward comparisons at opposite ends of each transposed pair force \(x_i\) to commute with \(a\). The group is exactly \(F_{n/2}\times\mathbb Z\). The verifier builds the native charts and checks their first Betti numbers at two and four addresses.

The main clock reads the two \(A\)-visits of \(x_i\) and the intervening \(B\)-visit of \(x_{si}\). Thus the registered chart with fixed slot roles and one marked start recovers \(s\). All \((n-1)!!\) paired registrations and the common control fit in linear size. The displayed exit choice leaves one free root per transposed pair. Other exits change its return words on the same registered chart.
