# Counting face matchings through sphere-preserving swaps

Fix a rooted dual tree of \(N\) tetrahedra. Cutting along the remaining face pairs gives a stacked ball with \(2n\) boundary faces, \(n=N+1\). Fix an ordered left bank and an ordered right bank of \(n\) faces and a cyclic chart at every face. Specify an orientation-reversing pairing map from these charts for every permissible left–right pair. The state \(\pi\in S_n\) pairs left face \(i\) with right face \(\pi(i)\). Swapping \(i,j\) means replacing \(\pi\) by \(\pi\circ(ij)\) with the same chart convention. In the original mother group each of these states is a transitive action of \(\Gamma=A_4*_{C_3}S_3\), free on its finite factors, with stabilizer of index \(12N\). The full edge-return normal closure test selects the spheres. [Subgroup dictionary](../subgroup-enumeration.md) · [Full normal generation](../sphere-subgroup-upper-bound.md)

Let \(U\) be any nonempty subset of \(S_n\). For \(\pi\in U\) put

$$
d_i(\pi)=\#\{j\ne i:\pi\circ(ij)\in U\}.
$$

Then

$$
\boxed{\displaystyle
\log |U|\ \ge\ \frac18\,\mathbb E_{\pi\in U}
    \sum_{i=1}^n\log(1+d_i(\pi)).}
$$

The expectation is uniform. The permitted partners may vary with the entire state. Any reversible subgraph of the internal swaps gives a valid lower bound on the right.

**Proof.** Fix a reveal order for the positions. At a specified prefix, condition on the values already revealed; the state remains uniform on that fibre. Let \(i\) be its next position, \(D\) the number of internal \(i\)-swaps that stay in the fibre, and \(R\) the rank of the observed value \(\pi(i)\) in order of decreasing conditional probability. Break ties in a fixed order. Its conditional Shannon entropy \(H_i\) satisfies \(H_i\ge\mathbb E\log R\), because the probability of the rank-\(r\) value is at most \(1/r\).

For \(L\ge1\), call the first \(L\) possible values the head. A head state with \(D\ge2L-1\) has at least \(L\) swap neighbours in the tail, since its other possible head values number at most \(L-1\). Each tail state has at most \(L\) reverse neighbours in the head: each head value occupies precisely one position, so it specifies the swapping partner. Counting these edges gives

$$
\Pr(\lceil D/2\rceil\ge L)\ \le\ 2\Pr(R-1\ge L).
$$

Summing the tails with weights \(\log(L+1)-\log L\) gives

$$
\mathbb E\log(1+D)
\le 2\mathbb E\log(1+\lceil D/2\rceil)
\le 4\mathbb E\log R\le4H_i .
$$

Now take a uniformly random reveal order independent of \(\pi\). For fixed \(\pi,i\), its \(d_i(\pi)\) initially permissible partners survive exactly when their positions follow \(i\). Their number is uniform from \(0\) to \(d_i(\pi)\), by the position of \(i\) within these \(d_i(\pi)+1\) items. Thus, writing \(d=d_i(\pi)\),

$$
\mathbb E_{\rm order}\log(1+D)
=\frac{\log((d+1)!)}{d+1}
\ge\frac12\log(d+1).
$$

The last inequality pairs the factors \(k\) and \(d+2-k\), whose product is at least \(d+1\). Sum over positions and average the conditional entropies; the chain rule gives \(\log |U|\) for each reveal order.

**Bounded-support moves.** For each \((\pi,i)\) choose \(d_i(\pi)\) moves to other states of \(U\) with distinct new \(i\)-values, all different from \(\pi(i)\). Assume that every move changes at most \(b\) positions. For each target state and each prescribed old \(i\)-value suppose at most \(K\) chosen states move into that target for position \(i\). Then

$$
\log |U|\ \ge\ \frac{1}{2b(K+1)}
\mathbb E_\pi\sum_i\log(1+d_i(\pi)).
$$

In the same conditional prefix fibre, a head state with \(D\ge 2L-1\) still has at least \(L\) surviving moves into the tail. A tail state receives at most \(KL\) moves from the head. Consequently \(\Pr(\lceil D/2\rceil\ge L)\le(K+1)\Pr(R-1\ge L)\), giving \(\mathbb E\log(1+D)\le 2(K+1)H_i\). A chosen move survives whenever \(i\) comes first among its changed coordinates, with probability at least \(1/b\). For \(d=d_i(\pi)>0\), concavity on \([0,d]\) gives \(\log(1+D)\ge (D/d)\log(1+d)\); the random-order expectation is at least \(\log(1+d)/b\). The chain rule completes the proof. A three-cycle through one fixed buffer admits a bounded reverse multiplicity after fixing its sense. Allowing an arbitrary extra position requires checking that multiplicity.

**Consequence for the subgroup count.** In a sequence of fixed frames take \(U\) to consist of certified sphere states. The unmarked inverse loses at most \(C^N\): in a connected uncoloured output mark a rooted oriented tetrahedral flag and its dual spanning tree, with at most exponentially many such markings. Cutting this marked tree recovers a rooted stacked ball. A root flag determines its isomorphism to the fixed rooted frame by propagation across the tree. The remaining face partners then determine \(\pi\). Forgetting the orientation contributes at most two. Consequently \(\mathbb E\sum_i\log(1+d_i)=\omega(n)\) on such families would give superexponential sphere counts along the corresponding sizes. For example it suffices that a fixed positive proportion of all state–position pairs admit an unbounded number of certified partners. This is a criterion: no sequence of native sphere families satisfying it has been exhibited here.
