# How many names a collection of paired target slots must retain

Here is a source for a partial-cancellation argument with just one numerical edge. At width $k$ it has $92k$ tetrahedra. The first $2k$ selected positions on an edge are targets, the last $k$ are sources. Each source is the same true vertex as exactly two targets. Every ordered list of unordered target pairs occurs. The starting manifold is the connected sum of $2k$ copies of $S^1\times S^2$.

Suppose that one can cancel one handle per group, retain the entire target partition, and still tell which source owns each of $t$ of its pairs. The names for the other $k-t$ pairs can disappear. If all inputs admit this operation in linear size with linear total reducing-sphere area for the remaining handles, some size $N=O(k)$ satisfies
$$
                      \log S_N \ge t\log k-O(k).
$$
In particular $t=\lceil k\log^* k/\log k\rceil$ suffices. The named subset can depend on the input. The operation preserving these data is a hypothesis.

## A physical source of all the assignments

Take the join of a four-cycle on $P,Q,U,V$ with a circle of $9k$ rim vertices, a triangulated three-sphere. In the link of the edge $PQ$, take every third corner as a slot. At each such vertex $x$, stellarly subdivide $Ux,Vx$ using private vertices. Each old edge has degree four at the time of its subdivision, hence the two subdivisions together cost eight tetrahedra. Slots have distinct guards, and after subdivision two different slots have no common adjacent vertices except $P,Q$.

Use one chamber on the following guard side of each target and two chambers on opposite guard sides of each source. For the old tetrahedron on $U,V,x$ and the given guard, take the chamber on $x$, the two private vertices and that guard. Star its interior, keep the subtetrahedron containing $x$ and both private vertices, then star twice more, each time retaining $x$ and the previously inserted centres. This makes a tetrahedron whose closure meets the boundary of its starting chamber only at $x$. Remove its open interior to make a pocket. The three stars and removal have net cost eight tetrahedra. Only the two pockets of an individual source share a vertex. There are $3k$ slots, $4k$ pockets and $36k$ initial tetrahedra. Thus the count is $36k+24k+32k=92k$.

Choose any bijection between the $2k$ source pockets and the $2k$ target pockets. Glue each pair of tetrahedral boundary spheres reversing boundary orientation, matching the source slot vertex to the target slot vertex. The two boundary spheres at a source share just their tip before this sewing. That does not create a singularity. The link there has a disk removed for each incident source pocket. Each target contributes a sphere link with one disk removed, attached along precisely the associated circle. The resulting link is a sphere. Equivalently do the sewings one at a time in the original closed sphere. After one sewing the two balls used in the next sewing are still embedded balls with disjoint closures from one another. Removing their interiors and identifying their boundaries adds one $S^1\times S^2$ summand. This argument allows a future ball to touch a *previous* seam at its tip. It gives the claimed manifold after all $2k$ sewings. The four faces of each seam exhibit the corresponding reducing sphere. The two seams of a group meet just at the ordinary material vertex. If disjoint representatives are wanted, move their disjoint link circles onto separate caps in that vertex ball. Its size is uniformly bounded because each group has only three slots.

A tetrahedron flag initializes a directed walk around $PQ$, with its origin at target zero. None of the pocket faces contains $PQ$. Its sectors therefore keep their entire original order. Inspecting every third sector recovers both target slots assigned to each source from true vertex equality. There are
$$
                  \frac{(2k)!}{2^k}
$$
distinct flagged assignments and at most $24(92k)$ possible flags on any unmarked output. Reading only the targets and forgetting source order still gives $(2k-1)!!$ partitions. The [face-table verifier](verify_paired_targets_on_one_edge.py) reconstructs a fresh table from the unmarked isomorphism signature, transports only the ordered flag to that table, and decodes the assignment there.

## Counting after a hypothetical partial cancellation

Take one output per original assignment. Suppose finite incidence colours suffice to read the entire target partition and $t$ correct source names on its associated pairs. Once these have been read, the remaining source assignment has at most $(k-t)!$ completions. This holds even if different inputs choose different subsets of names to retain, since the output specifies the named pairs. If the outputs have $O(k)$ tetrahedra, removing their colours costs a factor of at most $\exp(O(k))$.

Suppose also that each output has at most $k$ remaining handles, and admits a system of total area $O(k)$ cutting it to a punctured three-sphere. Capping one cut-open copy erases at most $(2k-1)!!$ possible pairings of the cap banks. All cap roles, internal bank isomorphisms and exact-size pigeonholing together cost $\exp(O(k))$. [One-copy counting theorem](recovering-the-whole-table-across-a-nonseparating-sphere.md#one-cut-open-copy-and-the-cost-of-the-erased-bank-matching)

Using $(2k-1)!!=(2k)!/(2^k k!)$, the surviving lower bound before the exponential factor is exactly
$$
       \frac{(2k)!}{2^k (k-t)! (2k-1)!!}
       =\frac{k!}{(k-t)!}.
$$
Its logarithm is at least $t\log k-k$, uniformly from $t=0$ to $t=k$. For example, subtract $(k-t)\log k$ from $\log k!\ge k\log k-k$. This gives the stated threshold. It also quantifies the distinction between keeping a target partition and identifying some of its groups after surgery. The explicit host supplies the original assignments. The remaining geometric question is whether enough names survive together with the entire partition after reducing the rank to $k$.

## Keeping only a prefix of every source name

Partition the $k$ ordered source positions in advance into bins of sizes $b_1,\ldots,b_B$. Suppose the same partial cancellation retains the full target partition and tells which bin owns each pair. Positions inside a bin may become indistinguishable. For any one decorated output the remaining assignment has at most $\prod_i b_i!$ possibilities. Replacing $(k-t)!$ by this product in the calculation above gives
$$
       \max_{N\le Ck}\log S_N
          \ \ge\ \log\frac{k!}{\prod_{i=1}^{B}b_i!}-O(k).
$$
All constants in the linear size, cutting area, and marking bounds must be independent of $B$. For equally sized bins, or sizes differing by at most one, the right side is $k\log B-O(k)$, uniformly for $1\le B\le k$. Indeed $b_i\le2k/B$ and $\log k!\ge k\log k-k$. Even $B=\log^*k$ suffices. For consecutive equal-size bins and powers of two this asks for just the leading $\log_2 B$ bits of each source position.

Bins do not need individual names on the output if the loss $\log(B!)$ can be paid. An unlabelled partition of the pairs into target bins has at most $B!$ associations with the original bins. For $B\log B=O(k)$ this changes only the linear error. Thus a slowly growing number of *shared*, physically distinguishable bins would suffice, with no inter-bin labelling scheme. The size of a decoder that writes a separate prefix at every pair has to be counted in the tetrahedron budget. The construction above has yet to retain those common bins through the cancellations.
