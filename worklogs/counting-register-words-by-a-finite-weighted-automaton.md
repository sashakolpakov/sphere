# Counting the recursive register cost with a finite weighted automaton

Fix an ordered binary tree $T$ on $g$ block positions. There is an effectively constructible nonnegative polynomial matrix $M_T(z)$ with the following property. For this single fixed alphabet, the radius $r_T$ of the generating function for recoverable words by their recursive cost is given by the smallest positive solution of
$$
                         \rho(M_T(r_T))=1 .
$$
In this statement the cost is one per genuine visit plus the numbers of child switches and strict records on the recursively augmented streams, with no time-slab cuts. The [native compilation](subdividing-record-hit-rows-into-virtual-register-visits.md) uses time cuts. The difference costs a finite constant for fixed $T$, independent of the word length. With absolute constants $c>0,C$ this yields
$$
            \limsup_{N\to\infty}\frac{\log S_N}{N}
                \ \ge\ c\,\sup_T \log(1/r_T)-C .
$$
Thus $r_T\to0$ along any sequence of trees would prove the sphere lower bound. The construction below gives an exact test at each finite alphabet size. The asymptotic fall of the radii requires a separate estimate. The [exact word-cost counter](verify_uncut_register_record_cost.py) computes the statistic on any supplied tree both by run decomposition and by independent left and right scans.

## Forgetting the time cuts

At each internal node of $T$, project to its two children and insert the previous record in a hit gap exactly as in the native compilation, including its convention on empty bookends. Count its child switches. In each bracketed run count the strict changes for a prefix or suffix scan when that bookend has a nonempty numerical open interval. Count every change on such a scan, including those for which the individual record chunk is empty. Recurse on these two entire augmented lists. Denote the resulting total by $K_0(w)$. The native implementation may skip an entire empty bookend. Its endpoint scraps are already charged to its exchange. We use the same convention for the native and the uncut charge below. This sharper convention gives the same physical-size inequality.

Here are uniform perturbation estimates at a single node with at most $g$ keys. Inserting or deleting a letter, or separating a list into two consecutive lists, changes the number of switches by a constant. Only a bounded number of its monochromatic runs can be split, merged, or change their bracket status. All other runs give exactly the old marker placements at the same neighbouring occurrences. A changed run of *any* length has fewer than $2g$ strict prefix and suffix record changes and inserts at most that many markers. Delete the old markers of the affected runs and insert the new ones. The two child outputs before and after the change now differ by $O(g)$ edits in total, plus at most one split in each projected list in the case of a separation. The difference in the local charge is also $O(g)$. This argument permits deleting the one visit at a native time cut even when that visit was virtual.

Induction on the remaining height proves that a single edit or split has total downstream cost difference at most a constant depending on $T$. In the native recursion a cut produces at most four child-and-slab calls, and the height is at most $H=\operatorname{height}(T)$. Thus at most $O(4^H)$ additional cuts are introduced. Apply the perturbation bound to each such split in turn, or induct on each node-and-slab call. This gives $|K_{\rm native}(w)-K_0(w)|\le D_T$ for some finite $D_T$. A larger $D_T$ covers the initial distinguished visit, the terminal register and the $O(g4^H)$ setup. In particular the column count is at most $C_0(|w|+K_0(w))+D_T$ with $C_0$ absolute. This comparison is independent of the alphabet size only in its leading constant.

One can also certify a rate from finite block counts. Put $E=J=0$ at a leaf. At an internal node with $s$ leaves write $e=\max(E_L,E_R)$ and take
$$
       E=(3+12s)(1+e),\qquad J=1+4s(1+e)+J_L+J_R.
$$
Here $E$ bounds the cost change under insertion or deletion. At most three old and three new runs are affected, with fewer than $2s$ markers per run; the ordinary edit contributes one more letter in the projections. For a join, only the two formerly unbracketed end runs can produce new markers. If they merge into one run, it also has fewer than $2s$ markers. Other runs and their markers persist. Consequently at most $4s$ markers are added to the child lists, and at most one switch at the seam. Applying the edit bound in the children and then splitting their lists proves $|K_0(uv)-K_0(u)-K_0(v)|\le J$. For any $0<z<1$, the finite witness
$$
                 z^{J}\sum_{|w|=m}z^{m+K_0(w)}>1
$$
implies $r_T\le z$: concatenate independent choices of length-$m$ blocks and use the join bound at every seam. An initial naming pass contributes only a fixed cost. These constants are deliberately loose.

## Constructing the finite matrix

Use two deterministic scans of the input to a single node, one from each end. At a gap, the left scan knows the preceding visit, its current child, the first leaf and running extremum of its current run, and whether an opposite child precedes that run. The right scan gives the reflected data to the right of the gap. Both state sets are finite. These data identify the two endpoints of the gap, any child switch, whether a same-child run is bracketed, and any new strict forward or backward record at the gap. The full extremum is obtained by combining the two running extrema. Hence the test for a nonempty numerical bookend and the value of a marker, when one is required, are determined. Forward and backward hits have opposite numerical directions. At most one marker is inserted at one gap. All other contributions and ordinary projected letters can be output at the original positions, using the beginning and end of the word as scan boundaries.

There is a direct one-way finite graph realization of these two scans. Track the ordinary left state. Guess the right state at the start and its next value at each step, check the backwards transition locally, and demand the prescribed empty-suffix state at the end. Every input has exactly **one accepting state history** because backward determinism and the final condition fix every right state. At each step output the respective child strings, with the optional marker just before the arrival it precedes, and the integer local charge. The first gap uses its special empty-prefix state. One input transition emits strings of bounded length on each child tape.

Compile the children by induction and maintain one state of each child machine. For every parent step, advance the child machines along exactly their emitted strings and add their charges. An empty string is an identity step. The graph of these choices is finite because both the number of levels and the output lengths of each local step are bounded for the fixed tree. The parent determines both child streams uniquely on any accepted path. The accepting child paths then follow uniquely by induction. This is why counting paths of the resulting machine counts words exactly, even when many different words have the same two projections. Each genuine input step additionally pays one. If distinct transitions have the same ends and weight, keep their multiplicity; each includes its input letter and the internal finite transitions it represents.

If all labels are required to occur, include the seen-label subset in the state and accept only at the full subset. Trim the graph to states on paths from an initial to an accepting state. For an edge of total integer weight $d\ge1$, add $z^d$ to its matrix entry. For initial and final indicator vectors $u,v$, the exact generating series is
$$
                    \sum_w z^{\,|w|+K_0(w)}
                        =u^{\mathsf T}(I-M_T(z))^{-1}v .
$$
At positive real $z$ the sum of the matrix powers converges exactly when every accessible and coaccessible cyclic component has spectral radius less than one. Each nonzero cyclic component has strictly increasing spectral radius because all its edges have positive weight. A first crossing exists since there are arbitrarily long accepted words and each edge is a positive monomial at $z>0$. Trimming and nonnegativity prevent cancellation at this first crossing. This proves the radius formula.

The [matrix builder](register_word_transfer_matrix.py) constructs and trims this graph and sums its polynomial transitions at any specified input length. It omits the seen-label mask by default. Prepending one fixed naming pass and applying the join bound shows that this has the same radius. Its path checks include inputs that create virtual visits, and compare both uniqueness and cost against direct run decomposition. For the balanced eight-leaf tree the implemented graph has 197,893 trimmed states. A finite matrix witness for $r_T<z$ at rational $z>0$ is a diagonal entry $(M_T(z)^m)_{ii}>1$. Such a witness always exists if $\rho(M_T(z))>1$, by restricting to a maximal irreducible component and taking powers divisible by its period.

## Passing the rate to unmarked spheres

For fixed $T$, different named words can give the same anonymous visit partition in at most $g!$ ways. All words of cost at most $t$ give native arrays with at most $C_0t+D_T$ columns. At any one size, the marked inverse has at most exponentially many readings per unmarked sphere, with absolute exponential base. Summing over the possible sizes costs a further polynomial in $C_0t+D_T$. On the other hand the limsup of the logarithm of the cumulative accepted count, divided by $t$, is $\log(1/r_T)$ by the radius formula (including the case $r_T=1$). Taking $t$ to infinity *before varying $T$* absorbs both $g!$ and $D_T$. Translating columns into ten tetrahedra each and absorbing the marking loss gives the displayed inequality. No uniform bound on the dimension of the finite matrix or the size of the setup is required.

## A source with known information per visit

Take a complete tree of height $h$ and initialize an independent, uniformly chosen preferred child at every internal node. Generate each next leaf from the root by retaining or flipping the preference at each visited node, independently flipping with probability $p$. Follow the updated child. Conditional on the initial preferences, the $h$ decisions per visit are recovered uniquely from the emitted leaves. For $n$ visits the entropy is exactly $nhH(p)$, with $H(p)=-p\log p-(1-p)\log(1-p)$. The expected number of flips is $nhp$. Comparing this to the original child-switch count $A$ changes at most one switch per internal node at initialization. All original projected visits occur in order in the uncut augmented streams, so $K_0\ge A$.

For $h\ge2$, take $p=1/h$ and define
$$
       D_h=\limsup_{n\to\infty}\frac{\mathbb E[K_0(w_n)-A(w_n)]}{n}.
$$
Then
$$
              \log(1/r_{T_h})\ \ge\ \frac{hH(1/h)}{2+D_h}.
$$
Indeed at $z=e^{-a}$ the logarithm of the cost-weighted sum over length-$n$ words is at least $H(w_n)-a\,\mathbb E[n+K_0(w_n)]$ by Jensen's inequality. Whenever $a$ is below the displayed ratio, these sums grow exponentially in $n$. If all labels are required, prepend one fixed naming pass. The single-split estimate above bounds the extra cost independently of $n$, and the original word is recoverable. In particular, $D_h=o(\log h)$ along a subsequence would suffice: the numerator is $\log h+1+O(1/h)$. This condition concerns a specified probability law and the charge for the auxiliary visits and records. It needs no estimate of anonymous-word multiplicities beyond the fixed naming pass.

The prescribed initial distribution is stationary: the updated root preference is fair, and, conditional on the chosen side, updating just that child preserves the independent fair state of both subtrees by induction. Conditional on the initial bits the same entropy calculation applies, giving at least $nhH(p)$ unconditionally. Let $a_m=\mathbb E K_0(w_m)$. Stationarity and the join bound give $|a_{m+n}-a_m-a_n|\le J$. Applying subadditivity to $a_n+J$ and superadditivity to $a_n-J$ gives a common limit $\lambda=\lim a_n/n$, with $|\lambda-a_m/m|\le J/m$. Since $\mathbb E A(w_n)/n\to hp$, we have $D_h=\lambda-hp$. At rational $p$ each $a_m$ is a finite rational sum over the initial bits and the flip choices; the error estimate does not rely on a fitted distribution.

In fact $D_h$ itself is rational at $p=1/h$. Retain the input letter on each machine transition before collecting parallel edges. Run the preferred bits alongside this machine and weight the finite set of initial preference assignments uniformly. On a transition reading one genuine leaf, use its source probability conditional on those bits, times $s\,u^d$, where $d$ is the increment in $K_0$ alone. Update the preferred bits at the genuine leaf only. Use all words, with no seen-label filter. The resolvent now gives a rational function
$$
              G_h(s,u)=\sum_{n\ge0}s^n\,\mathbb E[u^{K_0(w_n)}].
$$
Consequently
$$
              D_h=\lim_{s\uparrow1}(1-s)^2
                      \frac{\partial G_h}{\partial u}(s,1)-hp .
$$
Indeed the derivative has coefficients $a_n=\lambda n+O(J)$, and $(1-s)^2\sum n s^n\to1$. All finite transition probabilities are rational. After cancellation the limit of this rational function at $s=1$ is a rational number. This gives an exact fixed-height target even when the full transition system is too large for practical symbolic elimination.

As exact checks at heights one and two, every possible bookend has an empty numerical open interval. Then $K_0=A$. With initialized preferences the sum of outgoing weights from each state is $z(1+z)^h$, since every stay/flip vector specifies one leaf. Thus at these heights $r_{T_h}$ is exactly the positive root of $z(1+z)^h=1$. Initializing first runs changes only a bounded cost. For larger heights actual record changes enter the calculation.

The [geometric-window calculation](preferred-child-flips-and-the-register-record-cost.md) gives an exact recursion for expected records in the original projected lists. With $p=1/h$, their total grows at least as $\sqrt h$ per genuine visit. Inserts and splits alter the comparisons in the augmented lists priced by $K_0$, so this raw estimate cannot be used as a lower bound for $D_h$.
