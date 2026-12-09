# Searching for marked sphere blocks

Cut one oriented face pairing of a closed, connected, one-vertex triangulation of the 3-sphere. Keep the cut when the resulting complex is a valid 3-ball with exactly three vertices. Its two exposed triangle occurrences are distinguished as source and target. Choose a positive tetrahedral frame on the source with the missing corner last. Transfer its three ordered corners to the target by the gluing that was cut.

Two sites have the same record when their full oriented modular links admit an isomorphism taking each of the three source corner-side darts to the corresponding dart, and their parameterized boundary records agree. The opposite darts give the three target marks. The boundary record gives the identifications of all six corner occurrences and of the six directed edge occurrences, including their signs. Equivalently one can cut the three marked pairs in each link, ask for an isomorphism respecting all six free darts, and check the boundary record.

| Tetrahedra | Records with one marked realization | Records with two | Total marked realizations |
|---:|---:|---:|---:|
| 1 | 6 | 0 | 6 |
| 2 | 12 | 0 | 12 |
| 3 | 138 | 0 | 138 |
| 4 | 1,158 | 12 | 1,182 |
| 5 | 13,404 | 60 | 13,524 |
| 6 | 157,692 | 816 | 159,324 |

There are no larger multiplicities in this search. The one unmarked six-tetrahedron link with four oriented sphere triangulations has 24 nonempty marked records, each with two realizations. Before the cut its members are both orientations of each of `gLALQcbbfeefiiclbgj` and `gLALQcbbfeefiiclbgw`. [Closed sphere census](sphere-fibres.md)

In particular, among constant-size interchangeable blocks with these marks and closures, sizes through six offer no better exponential base than the four-tetrahedron pair. This search fixes one source occurrence and all its corners. A construction using several faces or allowing a change of marking at a neighboring block has different constraints.

The program generates all connected closed orientable finite triangulations at each requested size using Regina's face-pairing and gluing enumeration, with empty purge flags. It selects one-vertex spheres by exact recognition, distinguishes orientations unless a reversing automorphism exists, and quotients source frames by positive automorphisms. A rooted traversal of the two link permutations gives an exact code, including the positions of the other two marked darts. Each marked ball and its closing map reconstruct the marked closed triangulation, so the quotient removes precisely the duplicates among the parameterized sites. [Regina recognition algorithms](https://regina-normal.github.io/docs/tri-analysis.html) · [Reproducer](sphere_block_search.py)

The same reproducer can independently enumerate all tetrahedral completions of the link of the cyclic four-tetrahedron block family. For one through six blocks Z3 returns respectively 2, 4, 8, 16, 32, 64 solutions on fixed darts, giving 2, 3, 4, 6, 8, 14 oriented triangulations. Every one belongs to the binary sphere family. The following separate proof establishes that statement for all lengths. [Chain classification](sphere-chain-rigidity.md) · [SAT formulation](link-completion.md)

With Regina and, for the optional chain calculation, z3-solver installed, run

```sh
python3 -B sphere_block_search.py 1 2 3 4 5 6
python3 -B sphere_block_search.py --chains 6
```
