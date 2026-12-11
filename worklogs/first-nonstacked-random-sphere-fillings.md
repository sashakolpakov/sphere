# The first nonstacked balanced sphere filling

Let \(K\) be a balanced simplicial 3-sphere on \(v\) vertices and \(t\) tetrahedra, with defect \(g(K)=2t+24-7v\). Defect one is impossible. Every defect-two sphere is a connected sum of \(C_4*C_6\) and zero or more boundaries of 4-cross-polytopes, with the gluings respecting the four colours. Here \(C_k\) denotes the cycle on \(k\) vertices, and the star denotes simplicial join.

## Rigidity and the defect gap

For each colour \(i\), let \(G_i\) be the induced graph on all vertices of the other three colours. This graph is generically rigid in \(\mathbb R^3\) by Klee and Novik's three-colour rigidity lemma. Under one generic placement of the whole vertex set, its stress dimension is therefore \(s_i=|E(G_i)|-3|V(G_i)|+6\). Each edge belongs to two of the four graphs and each vertex to three. Since \(f_1(K)=v+t\), summation gives \(\sum_i s_i=g(K)\). [Klee–Novik, Lemmas 3.5 and 4.2](https://arxiv.org/pdf/1409.5094#page=9)

Suppose \(abc\) is a missing triangle, so its three edges exist and its face does not. For each of its vertices, say \(a\) of colour \(i\), the link of \(a\) is a triangulated two-sphere contained in \(G_i\) at graph level. Its graph is generically 3-rigid. It contains \(b,c\) but lacks the edge \(bc\). Adjoining this edge gives a stress, since the old graph already had full rigidity rank on these vertices. Extending this stress by zero gives \(s_i\ge1\). Applying this to all three vertices gives three different contributions, hence \(g(K)\ge3\). This uses the missing-face argument of Klee and Novik separately for each of the three vertices. [Klee–Novik, Lemmas 3.5 and 4.4](https://arxiv.org/pdf/1409.5094#page=12)

Cut along the boundary of any missing tetrahedron and cap both sides. The rim is an embedded PL two-sphere in \(S^3\), so both capped sides are spheres. Its four vertices have different colours. The factors are balanced and simplicial, and their defects add by the connected sum face counts. Each factor has fewer tetrahedra, so this ends in factors with no missing tetrahedra. Every factor has nonnegative defect by the balanced lower bound. If \(g(K)\le2\), all factors have neither missing triangles nor missing tetrahedra and hence are flag: no five vertices form a clique in a four-colourable graph. [Balanced lower bound and the cut along a missing facet](https://arxiv.org/pdf/1409.5094#page=12)

For each flag factor the Davis–Okun theorem in dimension three gives \(0\le\gamma_2=f_1-5v+16=t-4v+16=(g+8-v)/2\). It has at most ten vertices. Each colour class has at least two, because a triangle of the other three colours lies in two distinct tetrahedra. Whenever a colour class consists of exactly two vertices, the sphere is a suspension. In fact all maximal faces of the induced complex on the remaining colours are triangles, by purity, and each such triangle extends to both vertices of the removed colour. Its induced complex is the link of either vertex and is a two-sphere. The same argument applies in lower dimensions. [Davis–Okun inequality in face numbers, Theorem 5.3](https://msp.org/involve/2020/13-4/involve-v13-n4-p11-s.pdf#page=15)

At most ten vertices force at least two colour classes of size two. Removing these suspension pairs leaves a balanced simplicial circle, hence an even cycle of length at least four. Up to ten vertices the only possibilities are \(C_4*C_4\), with eight vertices and defect zero, and \(C_4*C_6\), with ten vertices and defect two. This proves the classification. It also gives a root-independent test for recognising the unique smallest nonstacked support.

## Exact rooted probability benchmark

Use the [four-colour random experiment](rooted-random-fillings-and-the-balanced-sphere-count.md) at \(p=n^{-2/7}/L\), with \(L\to\infty\) and \(L=n^{o(1)}\). Let \(F\) require a witness outside the entire stacked cross-polytopal class. Then

\[
 \liminf\frac{\Pr(F)}{n^{-4/7}L^{-23}}\ge6,
 \qquad S_t\le C^t\ \text{for all }t\ \Longrightarrow\
 \frac{\Pr(F)}{n^{-4/7}L^{-23}}\longrightarrow6.
\]

For \(C_4*C_6\), tetrahedron injectivity already forces vertex injectivity. Any two vertices of the same colour in either cycle share a neighbour, so, after joining with an edge of the other cycle, identifying them would give two identical tetrahedron images. Choose the two colours of the 6-cycle in six ways, one additional vertex in each of the two 4-cycle classes, and an unordered pair of additional vertices in each 6-cycle class. On the six vertices of the latter classes, the 6-cycle is \(K_{3,3}\) minus a perfect matching. Four choices of this matching retain the prescribed root edge. The facets and the root together determine these choices by projecting the support onto the two pairs of colours. Thus the mean number of supports is

\[
 6(n-1)^2\binom{n-1}{2}^2\,4p^{23}
   =6(n-1)^4(n-2)^2p^{23}\sim6n^{-4/7}L^{-23}.
\]

Condition on a single such support. A competing support with \(q\) vertices outside its label set has \(O(n^q)\) possible choices. To lower-bound the required new tetrahedra, remove these \(q\) vertices from the competitor. In the 4-cycle, deleting \(0,1,2\) off-root vertices leaves at most \(4,2,1\) edges. In the 6-cycle the analogous list is \(6,4,3,2,1\), since every proper induced subgraph is a forest. Maximising the product over all splits of \(q\) and subtracting from 24 gives the following bounds.

| \(q\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| New required tetrahedra, at least | 0 | 8 | 12 | 16 | 20 | 22 | 23 |

For every \(q>0\) the entry exceeds \(7q/2\). For \(q=0\) there are boundedly many distinct competitors, each requiring at least one further sampled tetrahedron. Thus the expected number of competitors conditional on one support tends uniformly to zero. Bonferroni gives the unconditional lower bound with coefficient six. [Direct overlap and rooted-support verifier](verify_first_nonstacked_support.py)

Under finite exponential rate, the original rooted first-moment inequality bounds all \(g\ge3\) contributions by \(O_C(n^{-5/7}L^{-15})\). This is negligible since \(L=n^{o(1)}\). All remaining defect-two domains beyond the 24-tetrahedron join have at least 38 tetrahedra by the classification and contribute \(O_C(n^{-4/7}L^{-37})\). Finally the stacked domains are exactly the zero-defect spheres. Thus any fixed subsequential excess above the coefficient six in this experiment implies unbounded exponential rate. The excess itself remains unproved. [Rooted first moment](rooted-random-fillings-and-the-balanced-sphere-count.md) · [Zero-defect characterization, Theorem 4.1](https://arxiv.org/pdf/1409.5094#page=11)
