# Three planar links pass pairwise cusp support and admit no realization

The smallest counterexamples to the pairwise cusp-partner test occur at four tetrahedra. Among the 692 oriented planar links that pass the test at this size, 689 arise from tetrahedral gluings. Each of the other three admits a matching with specific offsets such that **every two chosen assignments** are compatible. The five assignments together violate a tetrahedral relation in every case. One pair of the counterexamples are mirror images. The third is isomorphic to its mirror.

| Four-tetrahedron census | Number |
|---|---:|
| Rooted planar cubic maps with 16 vertices | 184,549,376 |
| Rooted maps with even multiplicity of every cusp width | 571,082 |
| Oriented unrooted maps with even multiplicities | 13,942 |
| Passing the single-pair graph test | 4,185 |
| Passing the partial cubic test | 3,262 |
| Passing pairwise support and perfect matching | 692 |
| Realizable oriented unrooted links | 689 |
| Oriented one-vertex manifold triangulations | 769 |

The full rooted count agrees with Sebbar and Besrour’s index-48 count. Their orientation-preserving unrooted count, before the parity filter, is 3,848,001. Our rooted search generates each map by exposing the mate of the first free dart. It either discovers the next triangle or pairs two free darts on the same ribbon-boundary cycle. Connecting two different boundary cycles in this connected exploration would increase the genus. After checking cusp parity, the program keeps the lexicographically least table over all roots. A second calculation sums the numbers of different rootings of the 13,942 representatives and recovers 571,082. [Sebbar–Besrour, *Modular Groups and Planar Maps*, §4](https://mysite.science.uottawa.ca/asebbar/publi/planar-maps.pdf#page=10) · [Rooted enumeration](planar_link_candidates.cpp)

For each of the 692 survivors, an exact search enumerates compatible cusp matchings and offsets and divides the resulting gluings into orbits under link automorphisms. Independently, Regina enumerates all ordinary one-vertex orientable closed manifolds of this size, constructs the oriented link for each triangulation, and obtains exactly the same 689 canonical links with the same multiplicities. At smaller sizes, the corresponding complete censuses give no counterexamples. [Census comparison](verify_link_census.py) · [Regina computation](sphere_fibres.py) · [Smaller censuses](link-census.md)

## A certificate on 48 darts

Let $b=(0\;1\;2)(3\;4\;5)\cdots(45\;46\;47)$. The side-pairing involution $t$ is the product of the following transpositions.

```text
(0,3)   (1,6)   (2,9)   (4,11)  (5,12)  (7,14)
(8,15)  (10,18) (13,21) (16,23) (17,24) (19,26)
(20,27) (22,30) (25,33) (28,36) (29,31) (32,39)
(34,42) (35,45) (37,47) (38,40) (41,43) (44,46)
```

The map is connected and $b^{-1}t$ has ten cycles, giving Euler characteristic $16-24+10=2$. Number the cycles from 0 to 9, starting each at its smallest dart and ordering by decreasing width, then increasing first dart. The widths are $7,7,6,6,4,4,4,4,3,3$. For cycles $C_i,C_j$ of common width $w$, the assignment $(i,j,s)$ pairs $C_i[k]$ with $C_j[s-k\bmod w]$. A possible completion must pair all cusps this way.

There are 36 assignments that individually embed in oriented tetrahedral blocks. Successive pairwise support checks leave 14, then 8, then 5. The survivors are
\[
 (0,1,3),\quad (2,3,0),\quad (4,6,2),\quad (5,7,2),\quad (8,9,0).
\]
They pair all ten cusps, and each pair among the five passes the joint embedding test. Their union fixes the complete dart involution $u$. In an oriented tetrahedron $a=u b^{-1}$ has order three. Here $a$ sends $0$ to $34$, then to $21$, then to $37$. Consequently $a^3(0)\ne0$, ruling out the unique candidate.

For the mirror witness the same check gives a single matching and the path $0,43,8,45$. For the third witness, pairwise pruning gives domain sizes $64,24,14,10$. Exactly two complete choices are pairwise compatible. Their respective paths are $0,37,8,32$ and $0,25,18,44$. All dart tables, offsets and paths are included in the short verifier, which also independently runs the exact cusp completion search on each witness. [Three certificates](verify_link_census.py)

## Reproduction

The three certificates require only Python and the two local modules imported by the verifier. The forward comparison uses the Regina Python package. Add the SAT check to compare the counts on the labelled link and up to oriented isomorphism of every surviving link with the Boolean solver, using the Python Z3 package. The binary candidate file contains consecutive 48-byte dart tables. Its SHA-256 is `0d9644c620097f0163384830b9c7535be637185262812625e612557ad5b8c622`.

```sh
python3 -B verify_link_census.py
c++ -std=c++17 -O3 planar_link_candidates.cpp -o /tmp/planar_link_candidates
/tmp/planar_link_candidates 4 /tmp/planar-link-candidates-4.bin
python3 -B verify_link_census.py --candidates /tmp/planar-link-candidates-4.bin --regina --sat
```
