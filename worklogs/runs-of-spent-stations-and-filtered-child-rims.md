# Charging the runs of spent stations on a cyclic register

Suppose every station of the original marked spatial circle is assigned to one bucket, and the buckets are retired in some order. Label each bucket by its rank in this particular order. Write \(f_i\in\{1,\ldots,b\}\) at the \(i\)-th station and take indices modulo \(m\), the number of stations. Each rank occurs. For a proper nonempty set of positions \(A\), let \(r(A)\) count its maximal cyclic runs. Then the total number of inherited spent runs across the \(b-1\) cutoffs is exactly
\[
 Q(f)=\sum_{j=1}^{b-1}r(\{i:f_i\le j\})
     =\frac12\sum_{i=1}^m |f_i-f_{i+1}|.
\]
Indeed \(2r(A)\) counts changes in its indicator across rim edges. The edge from \(i\) to \(i+1\) changes indicator at exactly \(|f_i-f_{i+1}|\) thresholds.

Thus the transition multigraph on buckets (one undirected edge for each consecutive pair of stations) measures the cost of the best order by half of its minimum linear arrangement. Even with an order chosen separately for each input, the number of **anonymous** station partitions admitting \(Q\le q\) is at most
\[
 b\,2^m {2q+m\choose m}.
\]
Choose the initial rank, signs, and \(m\) absolute increments of sum at most \(2q\). This recovers the cyclic word with a fixed origin and orientation. Forgetting its rank names can only decrease the count. In particular this stock has at most \(O(m+q)\) logarithmic size. This applies to a construction that pays at least a fixed positive cost for each inherited run. The local tetrahedral refund \(q_{\rm bad}+2r_{\rm regular}\) in an actual chart uses different quantities and requires its own geometric comparison. [Native refund](refunding-regular-runs-when-retiring-a-bucket-vertex.md)

## Even an optimal order on a random balanced input

Suppose each bucket occurs \(s\ge2\) times and choose a uniformly random word with these multiplicities, with \(m=sb\). With probability \(1-\exp(-\Omega(m))\) as \(b\to\infty\), **every** bucket order satisfies \(Q=\Omega(mb)\). This includes anonymous pair partitions at \(s=2\).

For a fixed subset of \(j\) buckets, \(b/4\le j\le3b/4\), its indicator word is uniform among the binary words of weight \(js\). There are at least \(2^{mH_2(1/4)}/(m+1)\) such words, where \(H_2\) is binary entropy. At most \(2\sum_{h\le m/32}{m\choose h}\) binary words on the cycle have at most \(m/32\) transitions, by giving a first bit and the set of switch edges. There are at most \(2^b\le2^{m/2}\) possible subsets. Since \(1/2+H_2(1/32)<H_2(1/4)\), the union of these low-transition events has exponentially small probability. On the complementary event each of the middle half of the cutoffs in *any* order contributes at least \(m/64\) runs. The rank order can depend on the entire realised partition.

## Which circular order a recursive cut uses

Let the bucket names instead be vertices of a rooted tree \(T\). For each tree edge \(e\), remove it and take the set \(A_e\) of *original positions* mapping to one component. Put \(r(A_e)=0\) for an empty or full set. On this single circle the exact formula becomes
\[
 \sum_{e\in E(T)}r(A_e)=\frac12\sum_i d_T(f_i,f_{i+1}).
\]
A rim transition crosses precisely the cuts of its tree geodesic. For maximum degree bounded by a fixed \(\Delta\), all the resulting cyclic words up to renaming have a code of \(O_\Delta(|T|+m+\sum_e r(A_e))\) bits. Give a plane embedding of the finite rooted tree using its balanced-parentheses description, choose the initial vertex, then encode the walk formed from these geodesics and the ends of the \(m\) steps. A bounded-degree walk uses boundedly many bits per edge. Arbitrary rooting, repeated visits, zero steps, and a tree chosen for the input are all allowed.

If instead each split works on the **filtered circle** of its own descendant stations, there is an actual counting gain. For the bounded-run binary family already in the repo, take depth \(d\), \(2^d\) buckets, and \(m=3d\,2^d\) stations. Its total number of runs on the filtered circles is exactly \(2m/3\), while the logarithm of the number of anonymous cyclic partitions is \(\Omega(m\log d)\). Thus recomputing a child rim and transferring its inherited geometric data at cost proportional to newly separated runs would suffice. The full-circle count and the filtered-circle count can differ by an arbitrarily large factor. [Exact source with anonymous colours](splicing-sparse-run-partitions-in-triangulated-balls.md) · [Earlier hierarchical permutation estimate](hierarchical-permutation-ports.md)

## A two-sided peel on a single unmodified join

Start from the join of the axial triangle \(w,P,D\) and a guarded spatial circle. Partition the stations into alternating runs of types L and R with a guard between each consecutive pair of runs. For a run with endpoints \(a,b\) and internal stations \(g_1,\ldots,g_k\), peel the stations in that order. For L use the 4-to-4 move on \(Pg_i\), replacing its quadrilateral fan by the one on the new shortcut between the two surviving neighbours. For R use \(Dg_i\), with \(P,D\) interchanged. Work with at least four distinct guards so the coarse spatial cycle is simplicial, and use a true 4-to-4 with distinct corners and fresh diagonal.

The result is exactly the join of the unchanged axial triangle with the guard circle, except for **one subdivided tetrahedron per run**. For L the tetrahedron is \(wDab\). Its interior is filled by successively inserting \(g_k,\ldots,g_1\), always by stellar subdivision of \(wDa g_{i+1}\), with \(g_{k+1}=b\). The remaining two coarse cells \(wPab,DPab\) are intact. For R the subdivided tetrahedron is \(wPab\). To see the induction for L, removing \(g_i\) replaces the two live \(wP,DP\) sectors on \(a g_i,g_i g_{i+1}\) by their sectors on \(a g_{i+1}\) and the two chambers \(w a g_i g_{i+1}\), \(D a g_i g_{i+1}\). The closing \(wD\) sectors persist. These are exactly the four sons of the indicated old tetrahedron at the appropriate reverse step. Distinct runs touch along guard faces only, so the prescription applies on both sides. Every original station edge of the spatial circle remains.

Consequently the actual \(wD\) link reads all L interiors in filtered order, with just the guards at R runs. The true \(wP\) link reads all R interiors, and the \(PD\) link reads only guards. All three statements hold at zero net cost. This gives two distinct true edges already carrying the two marginal lists. To iterate a binary fork one must supply the additional live and closing sectors needed by each child and keep the original station order recoverable through the resulting subdivisions. The two filtered edge links by themselves provide no such mounting. [Two-sided face tables and three link checks](verify_two_filtered_station_rims.py) · [Direct native single-side station move](verify_direct_bucket_station_flips.py)
