# Multiscale counting with planar vertex links

The refined encoding of corner hierarchies removes the \(\log(2+\log^* N)\) factor from the error below, giving \(U_{N,V}\le C^N N^{(N-V)/3}\) uniformly and \(\log U_N=(N/3)\log N+O(N)\). This note develops the nested partitions and the original encoding. [Sharp multiscale theorem](sharp-multiscale-planar-links.md)

Let $U_{N,V}$ count connected closed 3-manifold triangulations with $N$ tetrahedra and $V$ vertices, with arbitrary affine identifications of distinct face occurrences and either orientability. Write $\log^* N$ for the number of logarithms to base two needed to reach at most two. Then

$$
 U_{N,V}\le N^{(N-V)/3}\exp\!\left(O\!\left(N\log(2+\log^*N)\right)\right).
$$

The estimate is uniform in $V$. All losses other than the local description of when two corners of the same tetrahedron separate into different clusters are $\exp(O(N))$. In particular this proof gives $\exp(O(N))N^{(N-V)/3}$ when the four corners of every tetrahedron are distinct global vertices. This includes arbitrarily large vertex links and requires no global proper colouring.

## Link partitions at nested scales

Fix a sufficiently large absolute integer $D_*$. Start with $D_0=4N$. While $D_i>D_*$, set $D_{i+1}=\lceil(\log D_i)^4\rceil$, stopping at $D_L\le D_*$. Take $D_*$ large enough that $D_{i+1}\le D_i/16$ on every step. Small $N$ can be absorbed into absolute constants. We have $L=O(1+\log^* N)$. Indeed, for $f(x)=\lceil(\log x)^4\rceil$ one has $f(f(x))\le\log x$ for sufficiently large $x$, and the remaining number of steps below that absolute threshold is bounded.

For each sphere link build one recursive planar-separator tree on its corner triangles. At an internal node with $s$ triangles remove $O(\sqrt s)$ nodes of the planar cubic dual graph into singleton children, leaving components of size at most $2s/3$ as the other children. At scale $i$ take the first clusters of size at most $D_i$ on each branch. Start at the global vertex links at scale zero. These partitions refine each other, every cluster has at most $D_i$ corners, and the number of paired link sides crossing at scale $i$ is at most $C N/\sqrt{D_i}$. This follows by charging $O(1/\sqrt{s})$ per triangle at a split above the threshold and summing the geometric series along its branch. A paired tetrahedral face is exceptional at scale $i$ if at least one of its three matched corner sides crosses. There are at most $C N/\sqrt{D_i}$ such pairs, and exceptionality persists at finer scales. All face pairs are nonexceptional at scale zero. [Single-scale proof and separator reference](planar-link-growth.md)

Choose a leaf order of the partition forest in which each cluster is an interval, by ordering the roots and the children of every node. This choice by the encoder induces compatible orders on the clusters at every scale.

## Random colours and tetrahedron records

Put $w_i=2^{\min(i,L-i)}$, $B_i=D_i w_i$, and $h_i=\lceil (\log_2 B_i)/3\rceil$, for $0\le i\le L$. Write $q_i=2^{h_{i-1}-h_i}$ for $1\le i\le L$. The $B_i$ decrease. The palettes need no field operations. We have

$$
 Q=\prod_{i=1}^L q_i=2^{h_0-h_L}=\Theta(N^{1/3}),\qquad
 \left(\prod_{i=s}^j q_i\right)^{-3}\le 8\, B_j/B_{s-1}.
$$

At level $i\ge1$ give cluster $A$ as many slots $(A,1),\ldots,(A,k_{i,A})$ as its maximum multiplicity in a single tetrahedron. Independently colour all slots uniformly from the $q_i$ colours of that level. Use fresh colours at every level, including on a cluster equal to one at the preceding level. Write $K_i=\sum_A k_{i,A}\ge V$.

For each labelled tetrahedron record a permutation of its four corners that puts them in leaf order, breaking remaining ties arbitrarily. At each level its cluster parts are consecutive in this order. For each of the three gaps between successive corners record the first level $1,\ldots,L$ at which its endpoints lie in distinct clusters, with $L+1$ for endpoints still together at level $L$. Endpoints already distinct at scale zero receive level 1. These three integers determine all local partitions at levels $1,\ldots,L$. For each level record the four colours in tetrahedron order, listing slots $1,\ldots,m$ on each part of size $m$. All these records have at most

$$
       [\,24(L+1)^3 Q^4\,]^N
$$

possibilities. On a face, if a part occurs $a$ times, use its first $a$ slots in their order. Concatenate parts in the established cluster order. This gives an **ordered** triple of three distinct slots at each level whose colours are computable from the record. At a nonexceptional matching both sides have the same ordered triple of slots, including when several corners are in one cluster. A corner can use different slot ranks for its different incident faces.

## The expected number of compatible face pairs

Let $M_j$ count unordered pairs of distinct face occurrences whose ordered triples of colours agree at every level from 1 through $j$, and take $M_0=\binom{4N}{2}$. Then

$$
                 \mathbb E M_j \le C N B_j,\qquad 1\le j\le L .
$$

Each face occurrence shares a level-$j$ cluster with at most $9D_j$ others. Its at most three clusters contain at most $D_j$ corner triangles each, each incident to three faces. This contributes $O(ND_j)$ without any randomness. For the remaining pairs let $s\in[1,j]$ be the first level, starting with 1, where their cluster sets are disjoint. For $s=1$ there are $O(N^2)=O(ND_0)$ possibilities. For $s>1$ the pair shares a cluster at level $s-1$, giving $O(ND_{s-1})$ possibilities. At each level $i$ from $s$ through $j$ its six slots are distinct, so its two ordered triples agree with probability $q_i^{-3}$, independently between levels. This contributes at most

$$
            C N D_{s-1} B_j/B_{s-1}= C N B_j/w_{s-1}.
$$

The sum of $1/w_i$ over $0\le i\le L$ is bounded absolutely, proving the claim. Pairs still sharing even one cluster at the last tested level all received the trivial probability bound.

By Markov's inequality and a union bound, at least half the colourings simultaneously satisfy $M_j\le C' 2^{L-j} N B_j$ for $1\le j\le L$. Choose a sufficiently large absolute $C'$ and sum $2^{-(L-j)}$. At level $L$ this gives $M_L=O(N)$. At $j<L$ the factor $2^{L-j}$ and also $w_j$ are at most $D_j$, by geometric decrease of the $D_i$. Thus $M_j\le C' N D_j^3$, also valid at $j=0$.

## Encoding the entire matching

Give a paired face the depth $j$ of the last level at which it is nonexceptional, with $j=L$ if it survives all levels. Its occurrences are a pair on the computable level-$j$ compatibility list. Write $b_j$ for the number of depth-$j$ pairs. For $j<L$ we have $b_j\le CN/\sqrt{D_{j+1}}$. Choosing a subset of the final list of $M_L=O(N)$ pairs costs $\exp(O(N))$.

At $j<L$ select the $b_j$ chosen pairs as a subset of the level-$j$ list. To allow the sizes to vary, set $a_j=\min(2N,\lfloor CN/\sqrt{D_{j+1}}\rfloor)$ with $C$ sufficiently large. For $a_j>0$, by padding each selected subset to size $a_j$ using dummy entries, there are at most

$$
  \left[e\left(1+\frac{C'N D_j^3}{a_j}\right)\right]^{a_j}
$$

subsets of size at most $a_j$. If $a_j=0$, there is one. The function $a\log(e(1+m/a))$ is increasing in $a>0$, so the logarithm is at most $C''N(1+\log D_j)/\sqrt{D_{j+1}}$, since $D_{j+1}\le D_j$. The sum over $j<L$ is $O(N)$: $\log D_j\le D_{j+1}^{1/4}$, and the positive $D_{j+1}$ increase at least geometrically backwards from the last index. Subset choices across all levels therefore cost $\exp(O(N))$. The decoder takes the union of the chosen subsets, with the affine face maps specified in at most six ways per pair. These data recover the entire face table. Invalid codes are discarded.

For a fixed labelled face table fix one partition tree, forest order, and four-corner order per tetrahedron. Each slot occurs in some record. Different colourings yield different records, so at least $\tfrac12\prod_i q_i^{K_i}\ge Q^V/2$ good codes decode to this table. Different tables have disjoint codes. Finally divide by the minimum number $24^N N!/(24N)$ of labelled representatives of a connected isomorphism class. Stirling's formula gives the stated bound.

When all four corners of each tetrahedron are different global vertices, all three separation levels are 1 and can be suppressed. More generally, if at most $B$ tetrahedra contain two corners in the same cluster at level 1, the factor $(L+1)^{3N}$ can be replaced by $2^N(L+1)^{3B}$ by marking those tetrahedra. The logarithmic error is $O(N)$ for this class whenever $B=O(N/\log(2+\log^*N))$.

## A bound using the global vertex identifications

Write $d_T$ for the number of distinct global vertices at the corners of tetrahedron $T$ and $R=\sum_T(4-d_T)$ for the total number of repeated corners. Also store the partition into global vertices at each tetrahedron, in at most $15^N$ ways. In the four-corner leaf order, global vertex parts are consecutive. A gap between distinct global vertices necessarily has separation level 1. Exactly $4-d_T$ gaps internal to global vertex parts remain at $T$, giving at most $(L+1)^R$ choices over the entire table. For triangulations with prescribed $R$ (or $R$ bounded above), the resulting bound is

$$
 U_{N,V,R}\le N^{(N-V)/3}\exp\big(O(N)+R\log(L+1)\big).
$$

This gives an $O(N)$ logarithmic error whenever $R=O(N/\log(2+\log^* N))$, an intrinsic condition on the triangulation.

## An obstruction to removing the separator levels from a tetrahedron's own record

Suppose a stand-alone tetrahedron record lets a decoder recover all four face triples at every level, without consulting the records of other tetrahedra. Suppose it handles arbitrary nested partitions of the four ordered corners with arbitrary independent slot colours at each level. Its code alphabet must contain at least $LQ^4/2$ elements, even when only one gap ever changes. Thus a uniform constant times $Q^4$ cannot suffice for this local coding task.

Number the corners $1,2,3,4$. For a split level $s\in\{1,\ldots,L\}$, take the cluster parts $12|3|4$ before $s$ and $1|2|3|4$ at and after $s$. Before the split, write the four slot colours as $a,b,c,d$, where $a,b$ belong to part $12$. The ordered face triples opposite corners 1 and 2 both equal $(a,c,d)$, while the other two are $(a,b,d)$ and $(a,b,c)$. After the split the triples are the ordinary deletions from the ordered quadruple. The full list of face triples therefore recovers all four primitive colours at each level given $s$. Impose just the condition that the first two independent colours at level $s$ differ. This leaves at least $Q^4/2$ possible outputs for this $s$, since $q_s\ge2$. Indeed $B_{s-1}/B_s\ge8$ in the scale construction, so the rounded dyadic exponents differ by at least one. The first level at which the face triples opposite 1 and 2 differ is now precisely $s$, so the output lists for the $L$ choices are disjoint.

This is a lower bound for independent tetrahedron records queried for their exact face triples. A joint decoder could use actual face identifications or constraints on separator hierarchies realized by sphere links. The example does not assert that the triangulation count itself incurs the $\log L$ factor.
