# Shortening a rear filling by folding its rim

A local fold removes two edges of a filling curve and four tetrahedra of its cap. The fold can identify spatial vertices. The selected *edges* of the numerical circle still recover the permutation whenever the folds preserve their partition. This gives a way to spend previously distinct vertices on shortening later fillings.

## A cap and a turn of its boundary

Start with the [six-pole sphere construction](a-permanent-numerical-edge-after-two-different-torus-fillings.md), after the front filling at $K$. Let the rear curve have $d$ edges in the link torus of $L$. It is simple in that link, even when different directions have the same material endpoint. Use the actual oriented triangular face flags of the curve. The two sides of the slit have parameter disks $L_+*C$ and $L_-*C$ on the same rim circle $C$. Glue in the cone on their union, with centre $Z$. Its tetrahedra are $ZL_h v_jv_{j+1}$, one for each bank $h$ and each rim edge. Its outer face pairings are those of the slit, including any identifications among the material images of the $v_j$. In the link of $L$ this caps both banks of the cut slope. Along the rim the link of the parameter attachment is a collar. This is the same meridional solid-torus filling as the flag cap. It uses $2d$ tetrahedra when the two banks are given by distinct, consistently oriented face occurrences. A two-edge rim uses two distinct faces on each bank.

Suppose $d\ge4$. At a turn $p,a,q$ the spoke $Za$ has four tetrahedra. A $4$–$4$ move through the $pq$ diagonal puts all four on the new edge $pq$. If that diagonal admits an ordinary edge contraction, collapsing it removes all four. It identifies $p$ and $q$ and glues the $Lpa$ and $Laq$ flanks on each bank, reversing their rim orientations. All other rim flags survive. The cone on the shortened rim has exactly $2(d-2)$ tetrahedra. The native test checks the move and contraction, then extends the identity on every old tetrahedron and its four corners to the whole reduced table. This last check certifies the face pairings needed by later operations.

For a digon, try a degree-two edge move on one $ZL$ edge and a degree-two vertex move at the remaining $Z$. When both moves are legal, the entire four-tetrahedron cap disappears. The two old faces on each bank are paired. Both arguments concern the completed sphere at that step. Each move preserves its PL type.

## Reading a register after vertex identifications

Travel once around the original $VW$ edge from one ordered tetrahedron. In every sector take the true edge opposite $VW$. At the two selected numerical slots of an old write, these edges became equal in the page gluing. The exterior still contains a face path witnessing the equality. Before accepting a fold, compare the partition of the selected left and right edges for all writes, including fresh slots. Each spent pair must form its own class, and each unspent slot must still be alone. The verifier also preserves the distinct material endpoints of the future pages and checks the next guards. The page and slit tests still apply at each subsequent operation.

At the end only the order of the tetrahedron's four corners is needed. An unmarked $N$-tetrahedron table allows at most $24N$ decodings. This argument permits many more vertex identifications than reading the ordered pair of endpoint names.

## What the size calculation requires

Write $r_i$ for the number of surviving rim edges after the certified turns at job $i$. Set $c_i=0$ if its digon was erased and $c_i=2r_i$ otherwise. A successful $k$-job run has exactly
$$
N=78k+12+\sum_i c_i.
$$
In particular, only the surviving rim length is charged. For a stock of $P$ permutations built with $\sum_i c_i\le F$, and $M=78k+12+F$, counting the flags and then the sizes gives
$$
\max_{n\le M} S_n\ge \frac{P}{24M(M+1)}.
$$

For the order $(1,3,0,2)$ the four raw rear lengths are $2,6,2,8$. All four reduced caps disappear and the sphere has 324 tetrahedra. The original flag-cap replay used 432. On all 24 width-four inputs, Regina verifies spherehood and the new reader decodes the permutation after unmarked isomorphism-signature reconstruction. The 24 signatures are distinct, and the maximum size is 330. [Native verifier](verify_reducing_a_rear_cap_at_its_rim.py)

```sh
python worklogs/verify_reducing_a_rear_cap_at_its_rim.py --all-width 4
```

Different directions to the same material vertex can survive on a long reduced rim. A prospective $pq$ diagonal between equal material endpoints is a loop and fails the edge-contraction test. The required asymptotic estimate is $F=o(k\log k)$ on a stock with $\log P=\Omega(k\log k)$, or more generally an unbounded ratio $\log P/(k+F)$.
