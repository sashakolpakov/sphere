# Two cancellation diagrams for an Artin permutation

Let \(F_n\) have the ordered free basis \(x_1,\ldots,x_n\), and put \(P=x_1\cdots x_n\). Suppose a basis change sends \(x_i\) to \(w_i x_{\sigma(i)}w_i^{-1}\) and preserves the conjugacy class of \(P\). Measure the separately chosen conjugators around the output numerical list, using cyclic indices, by
\[
 q_i=\operatorname{red}(w_i^{-1}w_{i+1}),\qquad
 D=\sum_i |q_i|.
\]
The number of possible permutations with cost at most \(d\) is at most \(\exp(O(n+d))\). The bound allows arbitrary shared prefixes and arbitrarily long individual conjugators. It is also valid if one minimizes \(D\) over choices of conjugators for each basis change.

Indeed \(q_1\cdots q_n=1\). Free cancellation supplies a noncrossing perfect matching of these auxiliary letter positions, pairing inverse letters. Place them in gaps of sizes \(|q_i|\) after \(n\) distinguished centre positions in cyclic order. On the complete array the cyclic word
\[
 W=x_{\sigma(1)}q_1x_{\sigma(2)}q_2\cdots x_{\sigma(n)}q_n
\]
is conjugate to \(P\). Cyclic free reduction supplies a second noncrossing matching on a subset of its positions. The \(n\) survivors carry the positive basis letters in the known cyclic order. Specify the survivor carrying \(x_1\). Give each survivor a new terminal edge ending at its known reference letter. Now every auxiliary position has degree two, every centre and every reference has degree one, and all edges preserve the *underlying* basis label, without regard to sign. Each label occurs at precisely two degree-one vertices, one centre and one reference. Their component is a path joining them, so the two matchings and the reference origin recover \(\sigma\). The gap sizes and each noncrossing partial matching require \(O(n+d)\) bits by a composition code and matched parentheses with unused positions. This proves the bound.

The same estimate cannot be applied just once to the sum of the gap costs over successive, independently based numerical cuts. In any ordered peripheral basis, take a consecutive block \(A=y_i\cdots y_{j-1}\), followed by \(y_j\). The new list on this interval is
\[
 y_j,\quad y_j^{-1}y_i y_j,\quad\ldots,\quad y_j^{-1}y_{j-1}y_j.
\]
The interval product is unchanged. This is a composition of elementary Hurwitz interchanges and extends to an automorphism. Its induced order moves the last member of the interval to its first place. Relative to the current basis all its conjugators are empty or the same one-letter word, with exactly two transitions when the move is nontrivial. Starting from one site, successively insert site \(j\) at any of \(j\) positions in the first \(j\) sites. The resulting permutations have \(n!\) different orders, with total successive gap cost at most \(2(n-1)\). Deleting the newest name successively inverts the insertion choices.

Thus in a single punctured-page reading a superlinear logarithmic count requires superlinear total length of the cyclic conjugator differences. Across many pages the algebraic insertion family already supplies factorial entropy in linearly many changes of these differences. A triangulation bound in that family would have to account for the numerical charts and the material needed to change the conjugation of every member of a contiguous block.

## A typical single numerical permutation costs quadratically

Let \(G_\sigma\) be the graph on the basis names with edges of both cyclic orders \((1,\ldots,n)\) and \((\sigma(1),\ldots,\sigma(n))\). Every Artin reading of difference length \(D\) supplies a vertex separator of \(G_\sigma\) of size \(O(\sqrt{n+D})\) whose complementary components have at most \(2n/3\) vertices.

Place the two cancellation matchings on opposite sides of the same equatorial circle. Include the circle to obtain a planar graph on \(n+D\) positions. The paths from the centres to their corresponding survivors are vertex-disjoint, allowing the path of length zero if a centre is itself its survivor. To the path of each label adjoin the equatorial interval from its centre to the next centre and the interval from its survivor to the next survivor, including the ends. The resulting connected traces meet for every adjacency of \(G_\sigma\). Each position belongs to at most five traces, counting one matching path and at most two intervals of each kind. Give an equatorial position weight one if it is a centre, zero otherwise. A weighted planar separator of size \(O(\sqrt{n+D})\) leaves at most \(2n/3\) centres per complementary component. Remove all labels whose traces meet the separator. Every remaining component of \(G_\sigma\) has all its centres in one complementary component of the planar graph. [Lipton and Tarjan, *A Separator Theorem for Planar Graphs*](https://doi.org/10.1137/0136016)

There are absolute constants \(c,c'>0\) such that all but an \(e^{-cn}\) fraction of permutations have \(D\ge c'n^2\), even after minimizing over all Artin readings. To see this, put \(K=2\sum_{j\le\epsilon n}\binom{n}{j}\). There are at most \(K\) subsets with at most \(\epsilon n\) boundary edges in the fixed cyclic order, since the transition edges and the initial bit determine the subset. For a fixed set of size \(a\) the probability of at most \(\epsilon n\) transitions in the random order is at most \(K/\binom na\). For \(n/4\le a\le 3n/4\), summing gives a total probability at most \((n+1)K^2/\binom n{\lfloor n/4\rfloor}\), exponentially small for sufficiently small fixed \(\epsilon>0\). A balanced separator of size at most \(\epsilon n/4\) would contradict this event: choose a union of complementary components of size between \(n/4\) and \(3n/4\), using a single such component if available and otherwise accumulating smaller ones. All its boundary edges meet the separator and the maximum degree is four. Thus the separator supplied by the Artin diagram must have linear size, giving the quadratic lower bound.
