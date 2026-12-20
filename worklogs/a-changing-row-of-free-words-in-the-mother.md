# A changing row of free words in the mother

In the [crossing interval test](crossing-interval-powers-and-a-cyclic-quotient.md)
one can vary the matching itself by sorting the guests at just
one end of the [shared registers](shared-registers-for-the-two-orders-in-the-free-mother.md).
The resulting test charges a **single product of the current entries**
between consecutive visits. It works for an arbitrary word, without
requiring blocks or distinct visits.

## The test

Use any word $t_1,\ldots,t_k$ in $1,\ldots,h$ with $h,k\ge1$.
Start a row of $h$ entries at $D_s=\mu_s$ for $1\le s\le h$.
At visit $i$, replace just the current entry at $t_i$ by $d_i$,
and write $e_i$ for the old entry there. Use the free group on
the $h+k$ independent letters $\mu_s,d_i$, in **any common free
basis**. Define
$$
                R_i=d_i e_i^{-1},\qquad
                Q_i=\prod_{\min(t_i,t_{i+1})\le s<\max(t_i,t_{i+1})} D_s
                     \quad (i<k).
$$
Use increasing $s$, just **after** replacement $i$ and before
replacement $i+1$. The empty product has length zero. Charge
$$
        L=\sum_s|\mu_s|+\sum_i |R_i|+\sum_{i<k}|Q_i|.           \tag{1}
$$
Thus old and new entries may both be long. Only the change is
charged at the replacement. Equivalently $\mu_s,R_i$ form a free
basis and replacement $i$ multiplies the entry on the left by $R_i$.

Let $F$ be the number of different words achievable at these
$h,k$ with $L\le L_0$. Then for an absolute $C$
$$
               F\le\sum_{M\le C L_0}48(2M)(2M-1)S_{4M}.        \tag{2}
$$
It suffices to have $\log F/L_0$ unbounded. A simpler sufficient
price uses $\sum_s |\mu_s|+\sum_i|d_i|$ and charges only products
**strictly between** consecutive positions. Indeed restoring the
lower endpoint of each interval costs at most the new entry on a
rise or the old entry at the next visit on a fall. Each entry is
new at most once and old at most once. This also bounds the
replacement terms. For example the one-permutation version asks
for short products mixing the new values at visited positions
with the old values at the remaining ones.

## Intervals and coordinates

Put $q=h+k$ and use the order
$$
 M_1,\ldots,M_h,\ G_1,\ldots,G_k,\
 m_h,\ldots,m_1,\ g_{\rho_k},\ldots,g_{\rho_1},
$$
where $\rho$ sorts the indices $i$ by $(t_i,i)$ in increasing
order. Match corresponding capital and lower-case marks. Use
power $-1$ throughout. Process each $M_s$ in increasing order,
followed immediately by the $G_i$ with $t_i=s$ in increasing $i$.
The pairing already gives $\rho$. The relative times of crossings
give the entire word, since each $G_i$ follows exactly $t_i$
masters and crosses all masters.

Give the $2q$ positions initial free letters $c_j$ and let $p_j$
be their original prefix product, with $p_0=1$. At the processing
of a pair, write $z$ for the current prefix up to the gap before
its opening and $\nu z$ for the current prefix through its closing.
At a gap count a closing insertion there and exclude an opening
insertion there. The inserted power is $z^{-1}\nu^{-1}z$.
It multiplies each prefix strictly between the gaps by
$\nu^{-1}$ on the left and leaves the two ends unchanged.

For $M_s$ prescribe $\nu=\mu_s$ and $z=Z_s$, with $Z_1=1$.
For $G_i$ prescribe
$$
                      \nu_i=e_i^{-1}d_i,\qquad z_i=e_i^{-1}C_i .
$$
Here the $Z_s$ for $s>1$, the $C_i$ and the middle $p_q$ are
additional independent free letters of length one. This is an
invertible change of free coordinates. Each endpoint gap except
zero and the spare middle gap is met exactly once. The original
prefix at a gap is recovered from its value at that step by
undoing the preceding interior multiplications. Conversely those
values are recovered step by step from the original prefixes.
The substitutions for the guests are triangular in the visits
to each fixed site since $d_i=e_i\nu_i$ and $C_i=e_i z_i$.
There are $2q$ independent coordinates in all.

## Reading the prefixes

Write $D_s^f$ for the final entry and put $Y_s=\mu_s^{-1}D_s^f$.
In a product strictly before a guest use the row just before
its visit in the original word. The original prefixes at the
two gaps of each pair are
$$
\begin{array}{c|cc}
 &\text{opening gap}&\text{closing gap}\\ \hline
 M_s &(\prod_{r<s}\mu_r) Z_s&
      (\prod_{r<s}D_r^f)\mu_s Z_s\\
 G_i,\ t_i=s &(\prod_{r<s}D_r) C_i&
      (\prod_{r<s}Y_r)\mu_s^{-1} R_i C_i.
\end{array}                                                       \tag{3}
$$

Indeed undoing the preceding multiplications prepends the
corresponding $\nu$ factors in processing order. At a master
opening only earlier masters contribute. At its closing all
their guests also contribute, with
$\mu_r\prod_{t_j=r}\nu_j=D_r^f$. At a guest opening all
masters through $s$ contribute. Among previously processed
guests precisely those with $j<i$ contribute. At $r<s$ this
gives the current $D_r$. At $s$ itself the resulting $e_i$
cancels against the first factor of $z_i$. At the guest closing
there are no masters. Every earlier processed guest covers that
gap, by the sorted order of the closing marks. Including the
factor $\nu_i$ of its own closing prefix gives
$(\prod_{r<s}Y_r)\mu_s^{-1}d_i z_i$, as claimed.

## The charge

The inserted powers are $Z_s^{-1}\mu_s^{-1}Z_s$ and
$C_i^{-1}R_i^{-1}C_i$. Their total length is $O(L)$ since
$h+k\le L$. Also
$$
                \sum_s (|D_s^f|+|Y_s|)\le 2L
$$
by the successive left updates. The master lists in (3) therefore
cost $O(L)$ in consecutive differences including distances from
both ends to the identity. At the guest closings read the list
in $\rho$ order. Within a site the entire prefix through
$\mu_s^{-1}$ is common, so this factor need be charged only at
group boundaries. Between successive occupied sites, the intervening
$Y$ letters are charged once. These differences and the terminal
distances also cost $O(L)$.

At the guest openings omit the right factor $C_i$ temporarily.
The prefix strictly before $t_i$ does not use its own replacement
and can be evaluated just after the visit. The next prefix uses
that very same row. Thus the difference between them is $Q_i$
on a rise and $Q_i^{-1}$ on a fall, or one at equality. The
first and last prefixes use the initial and final rows respectively,
so the terminal distances cost $O(L)$ as well. Restoring the
$C_i$ adds at most $2k$. These four lists together with $p_q$
give the entire sequence of original gaps in order, reversing
the two closing lists. Consequently $\sum_j|c_j|=O(L)$.

Finally enforce a full return by the
[private intervals at the openings](shared-registers-for-the-two-orders-in-the-free-mother.md#enforcing-a-full-return).
That argument uses only that all openings precede all closings,
so the changed guest order is allowed. The extra price is
$O(L)$, and the original crossing times are retained. The
[index-two count and kernel recovery](crossing-interval-powers-and-a-cyclic-quotient.md#counting-the-signs-and-the-relative-times-of-crossing-pairs)
now give (2).

[Direct checks of the changing row, both lists and the inserted powers](verify_changing_row_free_words.py)
