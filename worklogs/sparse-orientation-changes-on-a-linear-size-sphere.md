# Sparse orientation changes about a linear-size sphere

For every sufficiently large even width \(j\), set \(h=\log^*j\) and \(L=\lceil e^h\rceil\). The rigid one-cycle construction has a fixed reference sphere of size \(O(j)\) and a family of distinct numerical root matchings described by changing at most \(j\) binary signs in its recursive description. The logarithm of the number of matchings is \(j h+O(j)\). Every change specifies an address in a node of that description. The reference sphere has a compressed triangulation. Realizing many independently addressed changes in that triangulation at the same volume is the geometric step still required. All logarithms below are natural, except for the fixed convention for the iterated logarithm. [Rigid fragment decoder](restoring-contact-matchings-from-unordered-path-fragments.md#one-alternating-cycle-with-two-independent-banks-of-additional-adjacencies) · [Binary orientation construction](factorial-contact-orders-from-binary-orientations-alone.md)

## A cube of legal changes about one reference sign word

At a node of even width \(m\), let \(u\) be the largest even integer at most \(m/2-1\). Use the fixed template with the common run of \(m/2-u\) ears. On each shore choose the reference sign of every fragment according to the parity of its canonical index in \(\mathbb Z/u\). Neighbours on the canonical circle have opposite reference signs, including at its wrap. This sign convention works for any fragment order on the shore.

Cut the linear order of the fragments into maximal runs of consecutive canonical-circle neighbours. Every run of length at least two follows one direction around the circle. On an ascending run an accidental ear requires two successive positive signs. On a descending run it requires two successive negative signs. On the former allow changes only from positive to negative, and on the latter only from negative to positive. Changing any subset of the allowed entries introduces no accidental ear. Between runs either sign is allowed at the join, and a singleton run permits its sign to change freely. Every run of length \(r\ge2\) supplies at least \(\lfloor r/2\rfloor\ge r/3\) independently changeable entries. Thus **every** child order has at least \(u/3\) independently changeable signs on either shore. The allowed set is determined by the given order. Each changed coordinate is read by comparing its sign with the canonical parity convention. [Run test](iterating-one-cycle-fragment-orders-and-sharing-their-ports.md#a-uniform-factor-for-prescribed-smaller-permutation-stocks)

## Counting the changes across all levels

More generally, choose any integer \(L\to\infty\) with \(L=o(\log j)\). Put \(m_0=j\), obtain \(m_{i+1}\) from \(m_i\) by the width rule above, and stop at depth \(L\) with the identity at every leaf. At every node of level \(i<L\), change exactly \(b_i=\lfloor m_{i+1}/L\rfloor\) signs on each shore, chosen independently from its allowed set. All active widths tend to infinity, since \(j/2^i-4\le m_i\le j/2^i\). There are exactly

\[
 M=\sum_{i=0}^{L-1}2^{i+1}b_i=j-O(2^L)
\]

changes in every record, with \(M\le j\). The total number of available sign addresses, counting even those that a particular order cannot change, is \(H=\sum_{i<L}2^{i+1}m_{i+1}\le jL\). An address consists of an ordered binary node, a shore and a canonical fragment index. The reference word and all leaf orders are fixed. Given a set of changed addresses one recovers the entire description from the leaves upwards. In the other direction the rigid equal-ear decoder recovers both signed fragment orders from the root and then recursively from each child. Thus the following counts distinguish the original numerical matchings even when the allowed coordinate sets depend on their child orders.

At a shore of width \(u=m_{i+1}\), at least \(\binom{\lceil u/3\rceil}{b_i}\ge (L/3)^{b_i}\) choices are available for large \(j\). The lower estimate uses \(\binom{n}{b}\ge(n/b)^b\). Conversely there are at most \(\binom{H}{M}\) global records. Consequently

\[
 M\log L-O(j)\ \le\ \log |\mathcal S|\ \le\ M\log L+O(j).
\]

For the upper estimate use \(\binom{H}{M}\le(ejL/M)^M\) and \(M\log(ej/M)\le j\). Since \(2^L\log L=o(j)\), the two bounds give \(j\log L+O(j)\). The choice \(L=\lceil e^{\log^*j}\rceil\) meets the depth requirement and produces \(j\log^*j+O(j)\) nats from \(j-o(j)\) changes. The direct, separate realization of the port at every active node gives \(O(jL)\) tetrahedra for an arbitrary member of this family. [Additive cost for independent children](iterating-one-cycle-fragment-orders-and-sharing-their-ports.md#a-uniform-factor-for-prescribed-smaller-permutation-stocks)

## A single shared port for the reference and for synchronized copies

Take the reference description at every node. The two child permutations at any node agree since all widths, templates, parity conventions and leaf permutations are fixed by depth. Cable the one prepared child port with separate subpackets for the two shores, apply the parent half-turns in their packet disks, and put the canonical return shift across the two subpackets. The shared-port construction charges the prepared child once, so the prepared reference cost obeys \(T(m_i)\le T(m_{i+1})+C m_i\). Identity terminals cost \(O(m_L)\), and \(\sum_i m_i\le 2j\). The fixed-knot banks and final closure cost \(O(j)\), giving a marked reference sphere with \(O(j)\) tetrahedra. The sparse argument permits identity registration at every level. If an affine multiplier is desired at a width, use the same predetermined unit on both shores and compose its linear torus port with the common child port **before** cabling. This adds \(O(m_{i+1})\) at that width and preserves the linear estimate. [Shared shore ports](iterating-one-cycle-fragment-orders-and-sharing-their-ports.md#using-a-shared-portion-of-the-two-child-ports) · [Multiplier port](distinct-chord-lengths-for-every-knot-contact-matching.md#a-linear-sphere-port-for-every-field-multiplier) · [Fixed-knot sphere closure](longitudinal-surgery-with-a-different-return-matching.md)

One can realize sparse changes at all \(L\) levels simultaneously in linear volume by synchronizing the two children at each node. At every width choose one child order for both shores, but choose the two shore sign sets independently. Use this one resulting order wherever the width occurs in the tree. Its two signed orders are still recovered by rigidity. The same geometric recurrence \(T(m_i)\le T(m_{i+1})+C m_i\) applies at every step, including the independent shore half-turns. The number of independently specified changed signs is now \(Q=2\sum_{i<L} b_i=(2+o(1))j/L\). Filling the repeated occurrences of each selected description reproduces the same total \(M\) changes counted above. The number of distinct numerical matchings in this synchronized subfamily has logarithm \(Q\log L+O(Q)\). Apply the same binomial lower bound per shore and the binomial upper bound on \(2\sum_{i<L}m_{i+1}\le2j\) distinct address slots. This realizes simultaneous changes in every level of the actual sphere. Synchronization reduces their independently specified entropy to \(O((j/L)\log L)\).

## How much independent information has to survive

Suppose that at least an \(e^{-Cj}\) fraction of the full family admits a sphere of at most \(Kj\) tetrahedra with finite-palette markings from which one reads at least \(s\) different true changed addresses. One can pick a deterministic \(s\)-subset when more are read. All addresses use the depth, shore and fragment conventions above, so a certificate can come from any selection of levels. The number of complete records consistent with it is at most

\[
 \binom{H-s}{M-s}\le \exp\big((M-s)\log L+j\big).
\]

This follows as before from \(q\log(ej/q)\le j\) for \(q=M-s\), also at \(q=0\) by continuity. A triangulation on at most \(Kj\) tetrahedra has at most \(\exp(O(j))\) finite-palette readings. It follows that the unmarked sphere counts satisfy \(\log\sum_{n\le Kj}S_n\ge s\log L-O(j)\). Keeping \(s=\omega(j/\log L)\) independent changed addresses is therefore sufficient for superexponential growth along a subsequence. Keeping a positive fraction of \(j\) gives the full order \(j\log L\) in the logarithm. [Marking and size accounting](marking-budget-for-iterated-log-sphere-growth.md)

The changes counted by \(M\) live in the canonical charts of their respective recursive nodes. A shared port can represent many occurrences of one numerical order. Its existence gives neither a separate physical location for every changed address nor a bound on the cost of exposing those locations. The synchronized construction supplies an explicit simultaneous realization. The outstanding geometric estimate for the full stock is the cost of distinguishing enough independently chosen addresses across different copies of the same-width child.

## Writing the sparse changes into the original knot banks

For dyadic \(j\), there is an unconditional way to close the **entire** sparse family in \(O(j\log L)\) tetrahedra when numerical recovery after cutting is sufficient. In particular this uses \(O(j\log^*j)\) tetrahedra at \(L=\lceil e^{\log^*j}\rceil\). The independent geometric routing of the constituent layers costs \(O(jL)\).

Number the \(H\) address slots by level, ordered node, shore and canonical fragment. Rank the sorted subset of the \(M\) changed addresses among all \(\binom HM\) subsets of size \(M\). This is one integer code with an inverse at the fixed parameters \(j,L\). Before unwelding the \(j\) contacts, write its rank into the two banks and one chain rooted at the designated first leaf. The bank capacity is \(A=28^{2j-2}\); let \(t\) be the least nonnegative even integer such that
\[
                        \binom HM\le A\,8^{\max(0,t-1)} .
\]
The closed native sphere then uses exactly \(q[26(4j-2+t)+4]\) tetrahedra for the fixed knot pair of size \(q\). The chain has added exactly \(26qt\). The inverse reads the integer after all the old matches have been cut, recovers all the changed signs, and computes the original numerical matching from its two child orders at each node. This construction retains the full matching as a readable inscription. The longitudinal construction retains the actual contact graph as a subcomplex. [Native bank register and exact size](physical-permutation-repair-from-a-common-sweep.md#a-marking-in-the-original-fixed-knot-cover-with-an-exact-tetrahedron-price)

Since \(M=j-O(2^L)\) and \(H=jL-O(2^L)\), one has \(\log\binom HM=j\log L+O(j)\). In particular \(t=j\log L/\log 8+O(j)\). At most \(24q\) projected records give one bare native triangulation. At this one exact size there are consequently at least \(\exp(j\log L-O(j))/(24q)\) different **unmarked** sphere triangulations from the sparse family. The present size and log count have the same order.

One can choose any prescribed \(s\) true changed addresses from the input and write just this subset. Replace \(M\) by \(s\) throughout the rank and capacity test. With **zero** added tetrahedra every input can retain any prescribed \(s\)-subset for
\[
               s=(2\log28-o(1))\frac{j}{\log L}.
\]
For example take \(s=\lfloor(2j-2)\log28/(\log L+2\log\log L+3)\rfloor\). Then \(\log\binom Hs\le s\log(ejL/s)\le\log A\) for large \(j\). This explicit physical registration reaches the order \(j/\log L\) in the preceding sufficient criterion. An unbounded multiplier above that order at unchanged asymptotic volume would give superexponential growth.

If the decoder may accept whichever true addresses the encoder can mark, the same register holds more of them. Set \(p=\binom Ms/\binom Hs\) and \(Q=\lceil(1+\log\binom HM)/p\rceil\). Take \(Q\) independent uniform \(s\)-subsets. For any \(M\)-subset the chance of containing none of them is at most \(e^{-pQ}\). Summing over all \(M\)-subsets gives a bound strictly below one. Fix the first covering list in lexicographic order at these parameters. Write the index of any contained list member into the bank. This deterministic code works on **every** input, with zero added tetrahedra whenever \(Q\le A\).

For \(s=O(j/\log L)\) the list costs at most \(s\log L+O(s^2/j+s2^L/j+\log(j\log L))\) nats. Indeed the reciprocal probability is \(\prod_{i<s}(H-i)/(M-i)\), and expanding the logarithms costs \(O(s^2/M)\) beyond \(s\log(H/M)\). This removes the \(s\log(j/s)\) address overhead in the prescribed-subset archive, which matters for the number of free marks at finite widths. It still uses the capacity of one physical register.

The [native verifier](verify_sparse_orientation_native_register.py) builds a 128-contact matching with 98 changes among 452 addresses. It recovers the child orders at all 15 internal nodes, writes the address rank into the fixed-knot sheet action, renames the sheets, cuts all 128 contacts, renames the sheets again, and reads back the original matching. The first run uses the existing bank slots on 13,264 sheets. A second run exercises a four-module chain. These checks test the sheet actions and the plat; the sphere and triangulation-size assertions use the geometric construction.
