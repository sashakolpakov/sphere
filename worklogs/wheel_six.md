# Both off-hub orders cycles

In the [paired edge heads](paired-edge-heads-and-cubic-words-in-the-free-mother.md)
test take both off-hub graphs to be single cycles. In particular
each of the \(m\) nonhub vertices has exactly one spoke before
and after switching. At most exponentially many systems pass. In fact the proof
requires only full binary rank. We first assume **every** pair
consists of one spoke and one rim edge, and show at the end that
this hypothesis is forced. In that first case rational rank also
suffices. We use rightmost-first products. Cases \(m\le2\) cost a constant.

## Two charts with a marked corner in every cycle except one

Write \(g\) for the rotation, \(\alpha,\beta\) for the old and new
edge involutions and \(F=g\alpha\), \(\tau=\alpha\beta\). On a
quartet \(\tau\) exchanges the two tails and the two heads. It is
an involution commuting with \(\alpha\). The new face order is
\(F'=F\tau\). The paired-head rank argument makes \(F,F'\)
jointly transitive, over the binary field. The same conclusion
follows over the rationals. Indeed if \(c\) is constant on every joint
orbit, the signed value at a slot \(i\) given by
\(c_i-c_{\alpha i}=c_i-c_{g i}\) inverts across both \(\alpha\) and
\(\beta\), so sums to zero at every vertex. Full rank forces zero,
giving constant \(c\) by connectivity.

Thus \(F,\tau\) form a connected plane rotation system,
\(c(F)+c(\tau)+c(F')=4m+2\). It can be provided up to renaming
at exponential cost. Mark the hub slots \(i\) by a subset. In each
of \(F,F'\) precisely one cycle is unmarked, and each other
cycle has exactly one hub slot. This assertion even holds for a
connected unicyclic off-hub graph. Removing all spokes leaves a
connected graph with one more edge than a spanning tree. Its two
rotation circuits can be seen by contracting a spanning tree to
a single loop. Every unmarked circuit of the original graph is
one of these circuits. At least one of these circuits touches
a corner where a spoke was cut, so at most one circuit stays
unmarked. Since \(m\) hub slots meet \(m+1\) circuits the assertion
follows. In the wheel case the unmarked circuit goes around the
rim using one slot at every nonhub vertex.

## The unknown full cycle

Let \(U\) denote the hub order on the marked slots. From the
supplied rotation alone name three disjoint sets of trivalent slots
\[
          D_i=F^{-1}i,\qquad D'_i=\tau D_i,\qquad D''_i=\tau i .
\]
Indeed \(D_{Ui}=\alpha i\), \(D'_{Ui}=\beta i\). Each quartet has
exactly one hub slot, so these slots exhaust all trivalent slots.
The rotation acts by
\[
     g D_{Ui}=F i,\quad g D'_{Ui}=F D''_i,\quad
     g D''_i=F D'_{Ui}.                                         \tag{1}
\]
The last two statements use \(\alpha\tau=\tau\alpha\).
Consequently \(U\) alone restores \(g,\alpha,\beta\). For a named
fixed input a single flag image restores the naming by transitivity
of \(g,\alpha\), and the switches recover the matching.

Each trivalent vertex has one slot of each kind. Every old rim edge
has one \(D'\) and one \(D''\) end. Orienting them from \(D'\)
to \(D''\) directs the whole rim consistently. The unmarked rim
circuit therefore forces all cyclic orders to be identical in
these three roles. Exchange the two charts if necessary, swapping
\(D,D'\) and retaining \(D''\), for the order \(D,D',D''\).
The exchange costs one bit and preserves the group reading.

Consequently there are known permutations \(p,q,r\) with
\[
             F i=D'_{p i},\quad F D''_i=D''_{q i},\quad
             F D'_i=D_{r i}.
\]
The unmarked circuit consists of the \(D''\) slots, so \(q\) is
full. First return on the hub slots in \(F,F'\) is respectively
\(rp,pq\). Both are the identity. Hence \(p=q^{-1}, r=q\), and
\(g^3=1\) on \(D''\) in (1) yields
\[
                q U^{-1} q^{-1} U^{-1}q U=1,
        \quad\text{equivalently}\quad U q U=q U q .               \tag{2}
\]

## Rank and count

Give hub slot \(i\) its signed value \(x_i\). In the same quartet
\(D''_i\) reads \(x_i\), while \(D_{Ui},D'_{Ui}\) both read
\(x_i^{-1}\). Starting a triple at \(D''_i\), the next two slots
are \(D_{q U i}\) and \(D'_{q^{-1}U^{-1}q U i}\). Equation (2)
gives \(U^{-1}qU=qUq^{-1}\), so the trivalent word is exactly
\[
                   x_i x_{q U q^{-1} i}^{-1} x_{q^{-1} i}^{-1}.
\]
Taking the transpose of the exponent matrix, with permutations acting
by \(a e_i=e_{a i}\), and conjugating by \(q^{-1}\), gives
\(I-U-q^{-1}\). Left multiplication by \(-q\) gives
\(I-q+q U\). Conjugating by \(U q U\), which interchanges the
two generators, gives \(I-U+U q\). Thus the
[braid count](the-braid-equation-for-cyclic-triple-returns.md#a-general-count-for-the-two-braid-generators)
applies with prescribed full \(q\), yielding at most \(16^m\)
choices of \(U\). Binary full rank implies rational full rank since the
integer determinant is then odd. Together with the chart and readback costs this
proves the exponential assertion.

## Allowing unmixed pairs

Here is a restriction valid for all pairs in the two-wheel case.
A wheel is read by naming the trivalent vertices in the hub order
\(C\), via the old spokes. Give each triple the order
\((A_i,B_i,D_i)\), with \(A_i\) the spoke. Write \(S=C^{-1}\).
Then the old rim edges are \((B_i,D_{Si})\). Indeed the unmarked
rim circuit forces the rim order from \(B\) to \(D\) to be consistent,
and starting on hub slot \(i\) the next visits are \(B_i\), the
spoke at this next rim neighbour and then \(i\) again.

Let \(M\) consist of vertices whose spoke is paired to a rim edge.
Write \(T\) for the remaining vertices. The spokes at \(T\) pair among
themselves and induce a fixed-point-free involution \(t\) of \(T\).
There is still one switched spoke at each \(M\) vertex, incident at
one of its old rim slots. Write \(\varepsilon_i=1\) if this new spoke
is at \(B_i\), and \(-1\) if at \(D_i\), and put
\[
                     b(i)=S^{\varepsilon_i}i.
\]
Each \(i\in M\) thus selects the old rim edge from \(i\) to
\(b(i)\), and no edge is selected twice. Let \(\pi\) be the
permutation of \(M\) matching the spoke at \(i\) to the edge selected
by \(\pi i\). Then \(L=\pi\oplus t\) sends each hub index to its
new spoke vertex.

Write \(E=\{i\in M:b(i)\in T\}\) for the terminals. At any
\(i\in M\) the old spoke slot now joins \(i\) to \(b(\pi i)\).
With the switched spokes placed first in their triples this slot is
a backward slot if \(\varepsilon_i=1\), and forward otherwise.
The switched rim order is \(L S L^{-1}\), so
\[
 L S^{-\varepsilon_i} L^{-1}i=b(\pi i),\qquad
 \varepsilon_{\pi i}=
 \begin{cases}
  -\varepsilon_i&\pi i\in E,\\
   \varepsilon_i&\pi i\notin E.
 \end{cases}                                                       \tag{3}
\]
For the signs, at the other end of the selected edge the old rim slot
changes from backward to forward, or vice versa, exactly when this
end is in \(M\). If so it cannot itself be the new spoke because that
would select the same edge twice. Paired slots of a rim edge must be
of opposite types.

Assume now \(M,T\) are both nonempty. No two consecutive positions
of a \(\pi\)-cycle can both lie in \(E\) at a binary pass. Indeed if
\(i,\pi i\in E\), then
\(-\varepsilon_i=\varepsilon_{\pi^{-1}i}\), and (3) gives
\[
                       b(\pi i)=L b(\pi^{-1}i).
\]
So the predecessor belongs to \(E\) as well, making the entire cycle
terminal. That cycle would give a nonzero binary solution. Assign
one to all its mixed pair letters and zero to the other mixed letters
and to all pairs of rim edges. At a vertex of the cycle the spoke and
the selected rim give two ones. No such rim reaches another mixed
vertex. At \(j\in T\) prescribe the spoke bit as the parity of
selected edges from this cycle ending there. This is constant on
\(t\)-pairs by the displayed identity, so all words have zero sum.
The same argument excludes a one-cycle of terminal positions.

Now if \(\pi j\in E\), neither \(j\) nor \(\pi^2 j\) is in
\(E\). Use (3) at \(i=\pi j\). Since
\(-\varepsilon_{\pi j}=\varepsilon_j\), it gives
\[
                         \pi b(j)=b(\pi^2 j).
\]
Whenever \(b(k)\in M\), its sign is \(\varepsilon_k\), since the
opposite sign would select the same edge twice. Thus
\[
 \varepsilon_{\pi b(j)}
   =\varepsilon_{b(\pi^2 j)}=\varepsilon_{\pi^2 j}
   =-\varepsilon_j=-\varepsilon_{b(j)} .
\]
By (3) again, \(\pi b(j)\in E\). Inductively this forces the
successive \(b\)-steps from \(j\) to remain in \(M\), with constant
sign, for ever. This is impossible since \(S\) is full and \(T\) is
nonempty. Hence \(E\) is empty. But from any mixed vertex a sequence
of \(b\)-steps must hit \(T\) by the same constant-sign argument.

If \(M\) is empty, assigning one to every rim pair and zero to every
spoke pair gives a nonzero binary solution. Thus all passing pairs
are mixed, as required.

[Checks](verify_wheel_six.py)
