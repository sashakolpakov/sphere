# An exponential count for interleaved double-star comparisons

The compressed positive words in the [shared terminal clock](a-shared-terminal-clock-for-packet-comparisons.md#pure-positive-comparison-systems) have at most exponentially many rooted double-star inputs with zero binary first Betti number. The estimate permits every interleaving of the red and blue chunks, every cyclic phase at the hubs, every independent doublet phase and every full alternating hidden cycle. It applies before any further requirements on the native rotations.

## The compressed inputs

Take red letters \(r_1,\ldots,r_m\), blue letters \(b_1,\ldots,b_m\) and hubs \(A,B\), with \(m\ge1\). In a numerical circle of slots interleave these ordered chunks:
\[
 \begin{array}{c|cc}
 \text{chunk}&\text{first slot (left, right)}&\text{second slot (left, right)}\\ \hline
 r_i&x_i=(A,r_i)&y_i=(r_i,r_i)\\
 b_j&a_j=(b_j,b_j)&d_j=(b_j,B)\\
 \text{bridge}&x_*=(A,A)&y_*=(B,B).
 \end{array}
\]
Root at the bridge and name the red and blue leaves in their numerical order within each species. An externally prescribed list of names in either species can equally be restored after reconstruction. Let \(\delta\) be the full successor on the \(4m+2\) slots. Let \(P\) rotate occurrences of each left letter in forward numerical order. The corresponding rotations of the right slots of each letter also follow forward numerical order.

The full hidden permutation \(\sigma\) has \(\sigma(A)=B\) and visits, after \(B\), a blue leaf, a red leaf, another blue leaf, and so on through all leaves before returning to \(A\). Define \(T\) by matching the occurrences of left \(i\) cyclically to the occurrences of right \(\sigma(i)\). Allow all \(m+1\) phases at \(A\) and both phases at every blue leaf. Set \(V=P^{-1}\delta\). For any slot permutation \(U\), let \(W_P(U)\) give one positive word per cycle, replacing each slot by its left letter. The group tested here has the \(2m+2\) letters as generators, with all the words
\[
                         W_P(T),\qquad W_P(VT)
\]
as relators. The cyclic orders within each displayed chunk are part of the hypothesis.

## Two necessary conditions from the actual words

Use the red chunks and the bridge as \(m+1\) distinguished starts, indexed by \(e\). One nonsingleton \(V\)-cycle at each start has order
\[
                  x_e,\quad y_e,\quad d_{j_1},\ldots,d_{j_t},
\]
where \(j_1,\ldots,j_t\) are exactly the blue chunks before the next start. The other \(V\)-cycles are the \(m\) singletons \(a_j\). Indeed \(P^{-1}\) exchanges the two left occurrences in a blue chunk and sends each \(A\)-slot to the preceding \(A\)-slot. Thus \(c(V)=2m+1\). Put all the slots on the displayed cycle and the \(a_{j_l}\) in its part \(e\).

The pair \((V,T)\) is transitive. Starting at \(y_e\) for a red or bridge chunk, the first \(T\) step reaches \(a_{\sigma(e)}\) when the next hidden letter is blue (here the starting bridge stands for \(B\)). Its second step reaches an \(x\)- or \(y\)-slot of the succeeding red chunk. The terminal red maps directly to \(x_*\). Since \(x_e,y_e\) lie on the same \(V\)-cycle, the full hidden order connects every nonsingleton \(V\)-cycle, and the first steps reach all the singletons.

Write \(b\) for the mod-two first Betti number of the presented group. Summing the binary rows of the first family gives the same vector as summing the second, since each lists every slot once. These are two disjoint **lists of row occurrences** even when some words coincide. Hence
\[
                 c(T)+c(VT)\ge 2m+3-b .
\]
The permutation surface has Euler formula \(c(V)+c(T)+c(VT)=4m+4-2g\), by transitivity (the inverse product counts the same faces). Thus \(2g\le b\). In particular \(b=0\) forces a plane map; its projected rows have exactly one binary dependency. Any repeated pair of equal rows gives an additional dependency in this case because the total number of rows is \(2m+3>2\).

There is a second, independent test. Let \(\psi(e)\) be the part of \(T(x_e)\); this destination is a \(d_j\) or the bridge slot \(y_*\). Form the components of the undirected graph of \(e\mapsto\psi(e)\), and write \(c\) for their number. Each leaf has all its left and right occurrences in a single part. Assign it that part's component, denoted \(C(i)\), and assign both hubs the component of the bridge. Take symbols \(z_C\), setting one chosen symbol to one. Assign generator \(A\) the identity and every other generator \(i\) the element
\[
                             z_{C(i)}^{-1}z_{C(\sigma i)}.
\]
For a left slot other than an \(A\)-slot this is exactly the potential difference from its own component to that of its \(T\)-destination, also in the terminal step to the unique right \(A\)-slot. At every \(A\)-slot the difference is one by the defining edges of \(\psi\). The permutation \(V\) preserves all components. Both families of words therefore telescope. The full hidden cycle visits the component of every part, since each has a red letter or the bridge. Products along prefixes of this cycle generate the free group on the other \(c-1\) symbols. This proves a surjection onto \(F_{c-1}\); in particular \(c\le b+1\).

## Restoring the numerical order

At \(b=0\), encode the connected plane permutation map \((V,T)\) rooted at \(x_*\), and mark the six slot roles \(x,y,a,d,x_*,y_*\). Connected rooted plane maps have exponential inventory in their edge count. The map is the ordinary bipartite map with rotations \(V,T\) and one edge per slot; its bipartition and orientation take at most a constant factor.

The following recovery takes place on the unnamed slots of that map.

1. Each nonsingleton \(V\)-cycle begins at its unique \(x\)-slot; its next slot is the corresponding \(y\). For a \(d\)-slot, \(T(d)\) is an \(x\)- or \(y\)-slot of the red chunk for \(\sigma(b_j)\). Take its mate at the same start (the other of the two adjacent slots \(x,y\)). Its \(T\)-preimage is exactly the singleton \(a\) in the same blue chunk as \(d\). All parts and all chunks are now known.
2. Compute \(\psi(e)\) using \(T(x_e)\). At each part \(e\), list the sources in \(\psi^{-1}(e)\) by target order on its \(V\)-cycle, starting after \(x_e\). This uses all the \(d\)-slots and the single target \(y_*\) on its own part. These lists retain order even when one part has many blue chunks.
3. In the true circular order of the starts, replacing each start by its ordered list of preimages gives back that same circular order. In fact concatenating the target lists gives the entire numerical list of right \(B\)-slots; \(T^{-1}\) takes it to the entire numerical list of left \(A\)-slots up to the allowed cyclic phase. In particular the self-map \(\psi\) preserves cyclic order on each subset on which it is bijective.
4. Since \(c=1\), the map \(\psi\) has one directed cycle. On its \(d\) periodic vertices, an admissible cyclic successor commutes with the full cycle \(\psi\) and hence must be one of its \(d\) powers. Choose that successor. Substitute the ordered preimage lists into this circle \(m+1\) times. Each part occurs exactly once in the resulting word, since its \((m+1)\)-st image is periodic. Each intermediate word has the true restricted circular order by step 3, including when an inverse list is empty. The final word is the full numerical order up to rotation. If only one periodic vertex exists, the first substitution uses the actual linearly ordered target list rooted after its \(x\)-slot, which is also the correct circular order on its full fibre.
5. Start at the bridge. After each start's two slots, restore its blue chunks in the recorded order, putting each \(a\) before its paired \(d\). This reconstructs \(\delta\), all leaf names, and the numerical left and right coordinates of \(T\). Reading the right letter reached from each left letter gives \(\sigma\), and reading the individual slot images recovers every phase.

There are at most \(m+1\) choices in this decoder after the marked plane map. The total number of rooted inputs with \(b=0\) is therefore \(\exp(O(m))\). For instance, repeating independently rearrangeable small groups of chunks with every hub transport internal to its group leaves at least one free generator per extra group. This follows before any nonabelian simplification.

The [verifier](verify_interleaved_double_star_comparisons.py) checks the return surface, the free-quotient rank inequality, and exact recovery of the numerical circle after permuting the slot names. It exhausts the chunk interleavings, hidden orders and phases through three leaves of each colour.

| Leaves of each colour | Rooted inputs | Connected part graph | Zero binary Betti number | Trivial presented group |
|---:|---:|---:|---:|---:|
| 1 | 8 | 6 | 1 | 1 |
| 2 | 288 | 208 | 5 | 3 |
| 3 | 23,040 | 16,128 | 16 | 10 |

Every entry in the last column has a direct sequence of eliminations of a generator occurring once in a relator. Every remaining zero-binary-Betti input in these sizes has nontrivial finite abelianization, detected by the integer determinant after deleting one redundant row. These are counts of the stated presentations; realizing one by the full positive clock also requires its rotation conditions.
