# Calibrating individual tube flows at spatial prefixes

After a rank-only correction, measuring all private tubes with weight one reads just the number of ranks below \(j\). Measuring the individual tubes instead would read **which red labels** occur below \(j\). A shared rear pole can separate the two halves of each tube as well as the two halves of each probe. The contribution of an unknown upper continuation must then be included in the counting argument.

Use time labels \(i,k\in[1,m]\) and spatial ranks \(j,\ell\in[1,m]\). Suppose a finite-palette reading gives the four matrices \(A_{ik},B_{i\ell},C_{jk},D_{j\ell}\) over a field. For every input represented by the reading suppose there is a permutation \(\pi\) such that
\[
  A_{ik}+C_{jk}+B_{i\ell}+D_{j\ell}=U_{j\ell}=[\ell<j],
  \qquad j=\pi(i),\quad \ell=\pi(k).                                  \tag{1}
\]
Rows represent probe halves and columns represent measuring halves. For example, close both types on fixed reference paths. Bilinearity of linking then supplies the four terms when the reference terms are allocated consistently and the reference paths cancel in the matched sums. Interpreting the resulting sum as the primitive spatial prefix on the right is an additional geometric requirement. Circulations with a common reference can all be evaluated on one marked mesh; there is no requirement to store a list of \(m^2\) integers as marks. The two measured graphs must have disjoint representatives, and their ordered half-lists and the reference paths must be recoverable at the claimed marking cost. If (1) holds integrally, it can also be used modulo two.

### A low-dimensional family of green corrections

Choose known coefficients \(h_j,g_j\) and put
\[
 W_{ij,\ell}=B_{i\ell}+D_{j\ell}-h_j U_{j\ell}-g_j[j=\ell].
\]
The choices must be recoverable from the reading or separately charged. Pick a fixed set \(J\) of spatial checkpoint ranks with \(h_j\ne1\). On an input let \(r\) bound the dimension over the field of the span of the \(|J|\) rows \(W_{\pi^{-1}(j),j,*}\) for \(j\in J\). A sufficient computable bound is the joint row rank of \(B\) and the checkpoint rows of \(D-\operatorname{diag}(h)U-\operatorname{diag}(g)\). The smaller rank on the matched rows is also valid if it holds uniformly on the source being counted.

Guess a basis consisting of \(s\le r\) matched checkpoint rows. There are at most \(m^{2s}\) choices for their pairs \((i_a,j_a)\), including their order. Guess, for each other red label \(k\), the interval of the sorted basis ranks containing \(\pi(k)\). There are at most \((s+1)^m\) choices. Equality to a basis rank is already known from its matched red label. This determines every \([\pi(k)<j_a]\). Hence (1) gives the basis rows in **red column order**:
\[
 W_{i_a j_a,\pi(k)}
   =(1-h_{j_a})[\pi(k)<j_a]-g_{j_a}[i_a=k]-A_{i_a k}-C_{j_a k}.
\]
The same basis rows in spatial column order were in the original reading. Every candidate row in their spatial span can now be evaluated in red order by its basis coefficients. Candidates outside that span may be rejected at checkpoints under this guess.

For a candidate \(i\) at a checkpoint \(j\), the value of
\[
 (A_{ik}+C_{jk}+W_{ij,\pi(k)}+g_j[i=k])/(1-h_j)
\]
is now known for every \(k\). For a true candidate it is the zero-one membership vector of the set of red labels at ranks below \(j\). Thus there are at most \(m\) possible prefix sets at each checkpoint. This recovers set information even though the matching was needed to define the original measuring cycles.

Add the two known prefix lengths \(0,m\) to the checkpoint lengths \(j-1\), sort them, and let \(b_1,\ldots,b_t\) be the positive successive differences. Once the prefix sets are specified, the assignments within these intervals have at most \(\prod_u b_u!\) orders. An upper bound for the number of compatible input permutations on one reading is therefore
\[
   (r+1)m^{2r}(r+1)^m\; m^{|J|}\prod_{u=1}^t b_u!.                  \tag{2}
\]
In particular take checkpoints about \(\lceil\log m\rceil\) ranks apart, all with \(h_j\ne1\). If all ranges then have length \(O(\log m)\), the log ambiguity is at most
\[
   m\log(r+1)+2r\log m+m\log\log m+O(m).
\]
At bounded rank this retains \((1-o(1))m\log m\) of the log of the factorial stock. Even \(r=o(m/\log m)\) gives a superlinear saving: after division by \(m\), the saving is at least \(\log(m/((r+1)\log m))-O(1)-2r\log m/m\). The field rank is all that the calibration uses, so high rational rank can coexist with a useful parity certificate.

### Primitive readings with sparse errors

There is a separate sufficient condition requiring no bound on matrix rank. Suppose the final reading gives, for every candidate \((i,j)\), a computable vector \(v_{ij}(k)\) of proposed bits. For the true pairing assume at most \(E_m=o(m^2)\) of all \(m^2\) bits \(v_{\pi^{-1}(j),j}(k)\) disagree with \([\pi(k)<j]\). For example, after correcting known diagonal terms, this holds if setting the unknown upper contributions to zero gives the wrong residue on only \(E_m\) entries of (1). Sparsity of the two observable green correction matrices is a sufficient condition when their supports have that total size.

Partition the spatial ranks into \(q\) consecutive bins of sizes \(\lfloor m/q\rfloor,\lceil m/q\rceil\). One checkpoint can be chosen in each bin with at most \(E_m/\lfloor m/q\rfloor\) erroneous bits across all the selected rows, by taking a row of minimum error in each bin. The decoder guesses the checkpoint ranks and their red labels in at most \(m^{2q}\) ways. At most \(e=\min(m,\lfloor E_m/\lfloor m/q\rfloor\rfloor)\) red labels have any erroneous comparisons at these checkpoints. Guess their set in at most \(2^m\) ways. The comparisons for every other label locate its rank between two consecutive thresholds, with the first and last intervals included. Each such interval has at most \(2\lceil m/q\rceil\) ranks. Consequently the number of permutations per reading is at most
\[
 m^{2q}2^m m^e(2\lceil m/q\rceil)^{m-e}.
\]
Choose \(q\to\infty\) slowly enough that \(q\log m=o(m)\) and \(q E_m/m^2\to0\). Dividing \(m!\) by this bound retains at least \((m-e)\log q-O(m)\) in the logarithm. This suffices at size \(O(m)\) with only exponentially many marked readings per mesh. For \(E_m=O(m^{2-\varepsilon})\), a power of \(m\) for \(q\) gives a positive fraction of \(m\log m\).

The rank and error hypotheses have geometric content. For example \(D=U\) with all other blocks zero satisfies (1) for **every** permutation on the same reading. Taking \(h_j=1\) makes the correction space vanish in this example but leaves no nondegenerate checkpoints. A symmetric green block gives a different criterion using both orientations of each pair, while a directly recoverable single weighted cycle needs less geometric structure. [Symmetric green block](a-symmetric-green-linking-block-bounds-the-unknown-pairings.md) · [Chronologically weighted scalar prefixes](chronologically-weighted-prefixes-with-unpaired-probes.md) · [Actual red and green sector signs](exterior-red-meridian-closures-and-the-green-surrogate.md)
