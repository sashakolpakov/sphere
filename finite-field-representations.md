# A uniform bound for projective representations over finite fields

Let \(M\) be a connected closed triangulated 3-manifold with \(t\) tetrahedra and \(v\) vertices. Tetrahedra may have repeated quotient vertices, and orientability is not required. Write \(G_q=\operatorname{PGL}_2(\mathbb F_q)\), where \(q\) is a prime power.

**Proposition.** For \(q+1\ge24t\),
\[
 |\operatorname{Hom}(\pi_1M,G_q)|
 \le
 \frac{2\,15^t(q-2)^t(q+1)q(q-1)}{(q+1)^v}.
\]
In particular this is at most \(2\,15^t q^{t+3-v}\).

This is a finite-field version of the [projective reconstruction](cover-growth-review.md). Its proof counts representations with all possible kernels, including representations that kill edges. A bound for a single fixed nondegenerate kernel would not suffice.

## The finite set of local partitions

Fix paths and lifts in the universal cover once and for all, and fix a reference lift of every vertex. Given a representation \(\rho\), use its kernel cover. In a chosen lift of each base tetrahedron record the partition of its four corners according to equality of their vertices in that cover. There are at most \(15^t\) lists of partitions.

Fix one such list and restrict to representations giving this list. For a base vertex \(x\), let \(k_x\) be the largest size of a part lying over \(x\), among all the tetrahedra, and put \(K=\sum_x k_x\ge v\). These numbers depend only on the chosen partition list.

Independently choose \(k_x\) ordered points \(z_{x,1},\ldots,z_{x,k_x}\) in \(\mathbb P^1(\mathbb F_q)\). Transport them equivariantly by \(\rho\). When a vertex of the kernel cover occurs \(m\) times in a tetrahedron, use its first \(m\) points. This produces four point labels. A face uses the first \(h\) labels at each vertex occurring \(h\) times on that face. It thus gives three of the four labels, and the actual face map identifies these labels with the same three labels of the adjacent tetrahedron.

For two labels depending on different independent choices \(z_{x,i}\), their values coincide with probability \(1/(q+1)\). If they depend on the same choice, they differ by a nonidentity projective transformation: otherwise the corresponding vertices would coincide in the kernel cover and the slot indices would distinguish them. A nonidentity projective transformation fixes at most two points, so the probability is at most \(2/(q+1)\).

There are six pairs in each of \(t\) tetrahedra. The union bound shows that at least half the \((q+1)^K\) decorations make every tetrahedron's four points distinct. The chosen lower bound on \(q+1\) ensures this uniformly in \(\rho\).

## An injective encoding

Order the parts of each local partition by their least corner, and order the slots within each part. Record:

1. the chosen list of partitions;
2. the ordered cross ratio for every tetrahedron, taking one of \(q-2\) values;
3. the first three ordered points of one reference lifted tetrahedron, with \((q+1)q(q-1)\) choices.

The decoder knows the original triangulation. The cross ratio and three points recover the fourth point. Across a face, the local partitions and the affine face map identify the shared three slot labels. These identify three points of the adjacent tetrahedron; its recorded cross ratio recovers the fourth.

Apply this propagation along fixed paths in the universal dual graph. A loop representing a generator of \(\pi_1M\) reaches a translate of the reference tetrahedron. The images of its first three points determine the unique projective transformation \(\rho\) assigns to that generator. These dual loops generate \(\pi_1M\), so the representation is recovered.

Once \(\rho\) is known, every decoration is recovered as well. For each \(x,i\), choose a tetrahedron whose recorded partition has a part over \(x\) of size at least \(i\). Propagate to its fixed lift. The vertex path connecting the selected corner to the reference lift of \(x\) is a fixed word in \(\pi_1M\); applying its now-known inverse projective transformation recovers \(z_{x,i}\). This does not require the decoder to know the kernel beforehand.

Hence distinct decorated representations give distinct codes. Within one partition list,
\[
 \tfrac12(q+1)^K\,|\operatorname{Hom}_{\mathrm{list}}|
 \le (q-2)^t(q+1)q(q-1).
\]
Sum over at most \(15^t\) lists and use \(K\ge v\). This proves the first bound. The second follows from
\[
 (q-2)^t\le q^t,\qquad
 \frac{(q+1)q(q-1)}{(q+1)^v}\le q^{3-v}
\]
for \(v\ge1\).

## Consequences and scope

For the usual normalized homomorphism count
\[
 Z_{G_q}(M)=|\operatorname{Hom}(\pi_1M,G_q)|/|G_q|,
\]
the result is \(Z_{G_q}(M)\le 2\,15^t(q-2)^t/(q+1)^v\). This is a bound for a topological invariant, valid uniformly as the finite field varies; it is not an enumeration of triangulations.

If \(\pi_1M\) surjects onto a free group of rank \(r\), then the left-hand side of the proposition is at least \(|G_q|^r\). Letting \(q\) tend to infinity recovers \(t\ge3(r-1)+v\). The argument also explains why the discrete partition data needed for degenerate representations cost only an exponential factor in the tetrahedron count.

The bound does not characterize the trivial group and does not prove the exponential bound for sphere triangulations. Its finite-field proof is independent of algebraic-geometric dimension arguments. The reconstruction with varying kernels has been independently checked within the project. Literature priority has not been established.
