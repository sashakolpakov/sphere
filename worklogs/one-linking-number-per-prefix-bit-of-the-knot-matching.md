# One linking number per prefix bit of the knot matching

Take the two ordered banks of the [fixed-knot construction](positive-genus-sphere-covers-of-one-fixed-hyperbolic-knot.md). Choose a dyadic bank size \(j=2^L\) and a prefix length \(1\le h\le L\). For every matching there is a marked sphere with a probe unknot \(K\) and an unlink of \(h\) readers. The \(h\) absolute linking numbers with \(K\) give the first \(h\) bits of the source partner of **every** target. The explicit general construction takes \(O(jh)\) tetrahedra. Its stationary portion costs \(O(j)\) once, irrespective of \(h\). The same reader format admits errors and does not require any prescribed knot type for the counting argument.

## What the sphere actually reads

For target \(t\in\{0,\ldots,j-1\}\) write \(b_{t,d}\) for bit \(d\) of its partner's source prefix. In one sphere prescribe
\[
             |\operatorname{lk}(K,U_d)|= z_d
                    =\sum_{t=0}^{j-1} 2^t b_{t,d},\qquad 1\le d\le h.
\]
The powers in this integer come from one fixed geometric construction. Use the [triangular surgery](sparse-incidence-products-by-surgery-on-a-stationary-unlink.md#a-chain-of-products-with-the-same-sphere-topology) with one stationary input \(K\) attached to gate \(v_0\). Replace each step from \(v_t\) to \(v_{t+1}\) by a diamond with two distinct length-two paths. The path count to \(v_t\) is exactly \(2^t\), and all \(v_t\) have the same parity. The output page \(U_d\) observes just the sites \(v_t\) for which \(b_{t,d}=1\). The geometric meridian cancellations in the surgery theorem give \(S^3\) and the two indicated unlink classes. The integer filling formula gives the displayed positive sum up to a common sign.

Use consecutive constant-size terminal charts for each diamond, on the rim in chain order. Each fixed gate page uses a bounded interval of that rim. It can connect its own and its parent sites on the inner side of that interval, bypassing unselected sites, with a bounded number of mesh cells. Put a bounded-valence balanced binary tree spanning the same rim sites on the inside, keeping a narrow rim collar for the chain. At each tree access there is only a bounded local overlap with the collar. Fill the complementary regions with bounded-valence disk triangulations of linear total size. This gives an \(O(j)\) common spatial mesh. For any subset of \(s_d\) sites the output disk follows the union of the corresponding root paths, of size \(O(s_d[1+\log(j/s_d)])\). Sparse time prisms charge these supports separately and charge the fixed mesh once. In particular the size bound is
\[
    O\!\left(j+h+\sum_{d:s_d>0}s_d[1+\log(j/s_d)]\right).
\]
For true prefixes each bit has exactly \(j/2\) ones. If desired one may join this marked sphere to the original sphere after cutting and capping, using a protected ball and a fixed recoverable sphere join. The original two banks can be chosen with \(O(j)\) modules. This is an auxiliary record of the matching chosen before cutting. The capped manifold by itself supplies no bits to the decoder. [Flagged joins](two-pillows-for-flagged-sphere-words.md)

In the complete readings, every \(h\)-bit word occurs \(w=j/2^h\) times. Every balanced array occurs, with exactly \((w!)^{2^h}\) original permutations per array. Taking \(h=L\) recovers the full matching. With \(h\) of order \(\log^* j\), recording just these short prefixes gives log multiplicity \(jh\log 2-O(j)\). For example the factorial estimates give \(\log(j!/(w!)^{2^h})\ge j\log(j/w)-j\) at every allowed prefix length. The unordered multiset of readings has at most \(h!\) ways back to the bit positions. For \(h\ge2\) the probe is the unique vertex of degree \(h\) in the graph of nonzero linking when the true masks are used.

## A simultaneous prediction in linear size for every matching

Take the largest odd \(h\le\lceil\log^*j\rceil\) (for the exact and noisy statements one may use any prefix length). At target \(t\), take the majority \(m_t\) of its \(h\) true prefix bits. Put just **one** additional gate above the target sites selected by \(m_t=1\), and let all \(h\) readers query this gate. Its own terminal is next to the single-site reader charts. All selected predecessor gates \(v_t\) of the diamond chain have the same parity, so the one additional gate has the opposite parity. The value read by every reader is \(\sum_t2^t m_t\). The one dense gate page costs \(O(j)\); all \(h\) output pages are local and together cost \(O(h)\). Thus this uses \(O(j+h)\) tetrahedra for every matching and gives \(jh\) simultaneous binary predictions.

Because the prefixes of a permutation are exactly balanced, the achieved fraction of correct digits is *the same for every matching*. If \(h=2s+1\), it is
\[
 \frac12+\frac{\mathbb E|\epsilon_1+\cdots+\epsilon_h|}{2h}
 =\frac12+\frac{\binom{2s}{s}}{2^{2s+1}}
 =\frac12+\frac{1+o(1)}{\sqrt{2\pi h}},
\]
where the signs are independent and uniform. The middle equality also follows by conditioning on the other \(2s\) votes: a specified bit has probability one of agreeing if they tie and probability one half otherwise. The shared gate therefore buys \(\Theta(j\sqrt h)\) correct predictions **above chance** at linear size. It realizes every one of the \(\binom{j}{j/2}\) possible majority masks, since exactly half the source prefixes have majority one and the target positions can be permuted arbitrarily.

For \(g\) blocks of an odd length \(d\) with \(gd\le L\), install one such gate per disjoint block of prefix bits, and let the \(gd\) readers select their corresponding gate. The charge is \(O(jg+gd)\), and the fraction agreeing is \(1/2+\binom{d-1}{(d-1)/2}/2^d\). All \(2^g\) majority words occur with equal frequency. Their assignments to target positions therefore have exactly \(j!/((j/2^g)!)^{2^g}\) possibilities, before unordering the \(g\) majority records. This gives the full finite tradeoff when more tetrahedra are available.

In particular take \(H=\lceil\log^*j\rceil\), an odd \(d=H+O(1)\), and \(g=\lfloor L/d\rfloor\). These markings fit the enlarged allowance \(T=O(j\log j/H)\) for **every original matching**. They read all \(gd=L-O(H)\) covered address positions with agreement \(1/2+\Theta(1/\sqrt H)\). The \(g\) recovered majority masks alone distinguish \(2^{\Theta(j\log j/H)}\) marked records, even after division by \(g!\) for their order. The log multiplicity and the proved tetrahedron charge have the same order. The [finite verifier](verify_knot_prefix_linking_readings.py) checks all prefix fibres on banks of two, four and eight and the majority formula on multiple disjoint blocks.

## How inaccurate the readings can be

Let \(h=\lceil\log^* j\rceil\), taking logs to any one fixed base for the stopping convention. Suppose that on at least an \(e^{-O(j)}\) fraction of the original matchings one can mark an at-most-\(Cj\)-tetrahedron sphere with one probe and \(h\) disjoint edge circles. Read the low \(j\) binary digits of each absolute linking number. The probe and circles may be knots of any type. It suffices that after some permutation of the readings **a fraction at most \(\delta<1/2\) of all \(jh\) digits are wrong**, for a fixed \(\delta\). Errors may be chosen adversarially, on different target sites at every bit, with no erasure tags and no exact partner identified.

Indeed a fixed ordered guess is within that distance of at most
\[
              2^{jh H_2(\delta)}
\]
binary arrays, where \(H_2\) is the base-two binary entropy. Multiply by \(h!\) for the unknown orders. The balanced true arrays have equal fibres over the matching family. An uncoloured \(n\)-tetrahedron sphere has at most \(3^{6n}\) ways to select the probe and reader edge sets, since disjoint reader circles are their own connected components. Taking the marked outputs over all \(n\le Cj\) and then pigeonholing in size gives
\[
 \max_{n\le Cj}\log_2 S_n
       \ \ge\ [1-H_2(\delta)]jh-O(j+h\log h+\log j).
\]
Thus the asserted linear construction would give the iterated-log gain, even if only 51 percent of the bits agree. The [flagged word and padding argument](marking-budget-for-iterated-log-sphere-growth.md) extends the bound to every large size when the construction is uniform over all large dyadic banks. More generally the same calculation permits increasing size \(T_j\), with a loss \(O(T_j)\) for unmarking. Taking \(h=L\) and \(T_j=O(j\log j/\log^*j)\) permits the very same constant error rate for the entire partner addresses.

There is also a threshold for a shrinking advantage. Write the agreement as \(1/2+\eta_j\), with \(0<\eta_j\le1/2\). Using \(1-H_2(1/2-\eta)\ge 2\eta^2/\ln 2\) in the preceding count, a linear-size construction with \(h\eta_j^2\to\infty\) yields an unbounded log count per tetrahedron on these sizes. It is enough to beat the linear majority gate's advantage by **any factor tending to infinity**, however slowly, for a superexponential lower bound. For a gain comparable to \(\log^*j\) one needs \(h\eta_j^2=\Omega(\log^*j)\) by this estimate, and can choose **longer prefixes**. In particular with \(h=L=\log_2j\) the required advantage is only of order \(\sqrt{\log^*j/\log j}\). The loss for permuting these long registers is still \(O(h\log h)=o(j)\). At that parameter the linear majority construction achieves order \(1/\sqrt{\log j}\); the remaining factor in the advantage is \(\sqrt{\log^*j}\).

## Why this number of one-probe readings matters

For any two disjoint edge knots in a triangulated \(S^3\) with \(n\) tetrahedra,
\[
                        \log_2(1+|\operatorname{lk}|)=O(n)
\]
with a universal constant. Here is a chain proof. Pass to a bounded subdivision giving a genuine simplicial triangulation with \(O(n)\) cells. Keep the first knot as a primal edge cycle \(a\). Push the other knot into the dual 1-skeleton to give a cycle \(b'\) disjoint from \(a\) and homologous to the original knot in its complement. To do this, travel along each of its edges in one incident tetrahedron, and near a vertex pass between incoming and outgoing tetrahedra through a sequence of adjacent triangles in its link. The link is a sphere; its dual graph supplies a simple path. The sum of the sizes of the vertex links visited is \(O(n)\), since the knot is embedded and each tetrahedron has four vertex occurrences. This gives a dual walk of length \(O(n)\), using local push-offs in the open stars of this knot's vertices. Those stars miss \(a\).

Write the oriented face boundary matrix as \(D=\partial_2\). Since \(H_1(S^3)=0\), solve \(Dx=a\) over the rationals by selecting a column basis, then an invertible square minor on independent rows. Every matrix column has Euclidean norm at most \(\sqrt3\), the minor has nonzero integral determinant, and \(\|a\|_2=O(\sqrt n)\). Cramer's rule and Hadamard's inequality give \(\max|x_i|\le O(\sqrt n)3^{O(n)}\). Pair this rational bounding chain with the dual cycle. Its value is the integral linking number, of magnitude at most \(O(n)\max|x_i|\). This argument is independent of any surgery presentation.

Consequently, at volume \(O(j)\) any readout consisting of \(q\) absolute linking numbers with one probe has at most \(2^{O(jq)}\) possible values, even when the readings are ordered. To retain \(\Omega(j\log^*j)\) bits using these numbers alone requires \(q=\Omega(\log^*j)\). The format above reaches that order of *component count*. The purchased page contours still cost \(O(j\log^*j)\) tetrahedra for arbitrary exact prefixes. Achieving constant positive prediction bias on a sufficiently large family at \(O(j)\) total size requires a new simultaneous geometric marking.
