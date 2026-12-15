# A ten-face return for a private four-page source

A private source can undergo three genus reductions while leaving every later source on a common donor edge. The [native verifier](verify_private_four_page_sphere.py) executes the same local instructions for the permutation supplied on its command line. At width eight, the permutation `1 3 5 0 4 7 2 6` gives a closed 992-tetrahedron triangulation. Regina recognises it as the 3-sphere.

## Construction

Take a donor sphere equal to the join of a 4-cycle and a \(7k\)-cycle. For each \(i\), attach a fresh copy of the join of a 4-cycle and a 7-cycle by the [transverse four-page weld](verify_coidentifying_cohort_tips.py). In cyclic order the four welded spots in its private 7-cycle are \(A,A',B,C\), with private unwelded spots between the first three successive pairs. On the donor, weld \(A,A',C\) to positions \(7i,7i+2,7i+4\), and \(B\) to position \(7\pi(i)+5\). Thus the donor sites are disjoint for any permutation \(\pi\). The welds produce a genus-\(3k\) handlebody with \(56k\) tetrahedra.

In each source, compress on the outgoing \(C,A\) banks and print a lune on the \(B\) rim against the opposite numerical vertices. The nine-panel cap includes the private ghost between \(B,C\). In the donor return strip the sequence of internal material vertices is
\[
   H_i,\ T_i,\ H_i,\ T'_i,\ H_i.
\]
Here \(T_i,T'_i\) are the two donor spots between successive members of \(A,A',C\). The formal strip has ten triangles. The three formal copies of \(H_i\) have closed fans of three, four and three triangles respectively. At each of these fans, cap at the finite vertex and retip its triangles through the new centre. The resulting embedded bigon can be folded. Its two boundary arcs are the two populated copies of the donor direction. There are four new tetrahedra for the first compression, two for the mark, eighteen for the nine-panel cap, twenty for the three finite caps and twenty-four for the fold. Together these give \(68\) per source and \(124k\) overall. The script checks the true-edge disk and the full ideal-vertex Euler list after each operation on a source.

## What the marked output records

The native \(B\) edge can still meet the private numerical vertex and the donor rail. Recovering \(\pi(i)\) also requires associating that private vertex with an \(A\) spot in the donor's numerical order. The ten-face return can separate the two spots. At widths one, two and three, exhausting the input permutations gives one unmarked isomorphism signature at each width. These data distinguish the genus reductions from the matching count.

At width eight the verifier can be run as follows in a Python environment containing Regina.

```sh
python worklogs/verify_private_four_page_sphere.py --permutation 1 3 5 0 4 7 2 6
```
