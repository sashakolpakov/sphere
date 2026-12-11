# One write per window and occasional coarsening

For unbounded window sizes (n) there is a stock of (\exp(\Theta(n\log\log n))) recoverable orders obtained by inserting a single adjacent maximal-rank pair per window at each epoch. Each write distinguishes just two new membership coordinates. The number of epochs for a final window is (\Theta(n/\log^2 n)). This gives a polynomial-size window for studying the [intermittent cut transfer](prepaying-intermittent-donor-cuts-by-subtree-copies.md) and the [two kinds of skyline terminals](sparse-near-skew-merges-with-a-dense-skyline.md).

Start at one prescribed decreasing two-point order. At epoch (j\ge1), let (B_j=\max(4,\lceil j\log^2(j+1)\rceil)) and (s_{j-1}) be the preceding window size. Choose the smallest power of two (a_j\ge1) with (a_js_{j-1}\ge B_j). Take (a_j) independently chosen preceding windows as a skew sum, so that blocks earlier in time have greater ranks. Call its size (m_j=a_js_{j-1}). After any of its (m_j) entries insert two consecutive entries of ranks (m_j+1,m_j+2), in that order. The new size is (s_j=m_j+2).

The output ranks locate the newest pair and give its chosen gap. After deleting it, the deterministic equal-length time blocks and their known rank offsets recover the children. Thus, writing (A_j) for the number of orders, the exact recurrences are

\[
 A_j=m_j A_{j-1}^{a_j},\qquad
 \frac{\log A_j}{s_j}=
 \left(1-\frac{2}{s_j}\right)\frac{\log A_{j-1}}{s_{j-1}}+
 \frac{\log m_j}{s_j}.
\]

Here (s_j=\Theta(B_j)). If (a_j>1) then (m_j<2B_j). If (a_j=1), the window grows by two, and for all sufficiently large (j) the target (B_j) grows by at least two. A larger constant covers the finitely many earlier epochs. Since (\sum_j 2/s_j<\infty), the products of the positive retention factors are bounded below by an absolute positive constant. Consequently

\[
 \frac{\log A_d}{s_d}=\Theta\!\left(\sum_{j=2}^d\frac{\log B_j}{B_j}\right)
 =\Theta(\log\log d)=\Theta(\log\log s_d).
\]

Within an old window each later pair contributes either both new coordinates to an old inclusive upper set or neither, according to the chosen temporal cut. Skew coarsening alone contributes no cross-window coordinates. At birth the first new terminal has the pair as its inclusive upper set and the second has its own singleton. Thus the price of changing the state of a single epoch at a checkpoint is at most two. The one-pair bridge formula also applies. The inter-epoch connectors must still be charged to turn this input count into a sphere bound. For the [square-root construction](annular-sector-compression-for-donor-cut-trees.md) the sufficient target on a substock of the indicated rate is (M=o(s_d(\log\log s_d)^2)).

The [decoder](verify_one_write_windows.py) reads 2,048 full orders over small threshold schedules, including epochs with one, two and four input windows. It checks the exact count recurrence and every earlier graft position.
