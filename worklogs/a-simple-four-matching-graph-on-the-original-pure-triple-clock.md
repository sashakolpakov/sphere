# A simple four-matching graph on the original pure-triple clock

Use a transitive four-matching table with colours $0,1,2,3$ as bijections from its black shore to its white shore. Write $T_\ell$ for the numerical passing count in the [pure-triple register](recoverable-mergers-and-the-pure-triple-sphere-fraction.md) on $3\ell$ cosets and $J_\ell$ for the subcount in which the four-colour graph is simple. The following elimination of parallel edges keeps the filled point stabilizer and the pure full-clock condition:
$$
 J_\ell\le T_\ell\le C^\ell\sum_{s=0}^\ell J_{\ell+22s}.
$$
In particular both growth questions for all unmarked spheres are already equivalent to those for simple four-colour graphs in this same numerical family. Here $s$ is the number of black chambers with a repeated white neighbour. Any designated subset of those chambers can be treated independently.

Take colour zero as reference. A clock step in phase $j\in\{0,1,2\}$ crosses colour $j+1$ from black to white, returns along colour zero to black, and advances the phase by one modulo three. This is the $t=qp^{-1}$ walk after a cyclic choice of the starting phase: $p^{-1}$ advances the phase, and $q$ uses that phase's matching with the common reference. A full circuit numbers all $3\ell$ cosets. The native group is the edge-path group of the connected four-colour graph with a face word on every two-colour circuit.

## A finite substitution specified by two grids

Make a graph $G$ on $(a,b)\in\mathbb Z/4\times\mathbb Z/6$, with black shore at even $a+b$ and white shore at odd $a+b$. List each shore in increasing lexicographic order starting at zero. The four neighbours of $(a,b)$ in colour order are
$$
 (a+(-1)^a,b),\quad (a-(-1)^a,b),\quad
 (a,b+(-1)^b),\quad (a,b-(-1)^b).
$$
Take two copies. Remove black chamber zero from the first and white chamber zero from the second. In every colour connect the two exposed neighbours. In the resulting table $H$ the black list is the first remaining list followed by all blacks of the second copy, and the white list is all first whites followed by the remaining second whites. Each shore has 23 chambers and the graph is simple. For the substitution remove white chamber $w=0$ of $H$.

Two finite permutation facts certify the operation.

* Inside $H-w$, start at the old black neighbour of $w$ in colour zero. In phase $j$, follow the clock until the next nonreference arrow would reach $w$. The exit has phase $j$ again. The numbers of black phase states on these three paths are respectively **10, 19, 40**. They are disjoint and together visit all 69 black phase states. The three nonreference exit colours are therefore the same as the three entrance colours would have been at a single black chamber.
* The 45-chamber punctured graph is connected. All its based loops die by imposing just the 56 two-colour face words that miss $w$. Here is a singleton certificate. Number an edge $1+i+23c$ for source $i$ and colour $c$. Take a breadth-first spanning tree from black zero, testing colours in increasing order at both shores. Omit the tree letters in each surviving face word. In the following order each edge letter or its inverse is a freely cyclically reduced singleton row after the preceding letters are set to one:

      7 4 10 2 5 9 6 8 11 17 33 27 41 25 31 34 28 26 29 21 18 35
      23 20 19 22 46 40 43 42 39 74 13 36 16 45 75 80 85 14 37 60 91 89

  These 44 letters exhaust the cotree. The two checks use only the displayed grid and permutations. The [verifier](verify_simple_full_clock_patch.py) also repeats the substitution in independent tables.

## The group, the clock and the inverse

At a chosen black chamber $b$ remove $b$ and insert $H-w$. In every colour join its exposed black neighbour to the original white neighbour of $b$ in that colour. All four exposed black neighbours are distinct. Each has just one new external edge; consequently none of the original parallelisms at $b$ survives, and no new one is formed anywhere. The operation adds 22 chambers to each shore.

Every old two-colour circuit missing $b$ is unchanged. At a given colour pair there is exactly one original circuit through $b$ and one gadget circuit through $w$. Their two open walks join to a single new circuit. All the other gadget faces in that pair are internal. The singleton certificate allows the whole punctured graph to be contracted in the path groupoid. The one joined word then reads precisely its old circuit. Thus the isomorphism of filled stabilizers holds for arbitrary original groups.

An old clock arrival at $b$ ran backwards along colour zero. It now enters at the exposed black neighbour of $w$ in colour zero. The three paths in the first certificate take an arrival in phase $j$ to the original white neighbour in colour $j+1$ and phase $j$, exactly the outgoing step that it replaces. They exhaust the inserted phases. Consequently the clock has the same circuits as before, with each of the old visits to $b$ expanded by its indicated path. This applies also to an old one-chamber circuit or to several visits in a single circuit.

Treat all $s$ old black chambers having a repeated neighbour. All old whites remain, so no two inserted punctured graphs share a chamber or an edge. To invert, mark the vertices of all inserted copies by one bit per chamber. Their connected components in the induced graph are precisely those copies. Collapse each to one black chamber and retain the colours of its four external arrows. This recovers the complete original table, and choosing one of its $3\ell$ original phase states recovers the original numerical naming. The mark costs at most $2^{2(\ell+22s)}$, which proves the inequality. Applying the pure-triple bounds in both directions gives the stated equivalence with unrestricted sphere growth.
