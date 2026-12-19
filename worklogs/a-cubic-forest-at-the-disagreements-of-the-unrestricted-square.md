# A cubic forest at the disagreements of the unrestricted square

Use left permutations in the [unrestricted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md). Let $D^2=YDZ$ act on $n$ names and put $s=|\operatorname{supp}(Y^{-1}Z)|$. Among the actions with finite abelianization of the filled stabilizer, the number of simultaneous conjugacy classes at a given $n,s$ is at most
$$
                      C^n(1+s)^{O(s)}.                              \tag{1}
$$
In particular the whole range $s=O(n/\log n)$ is exponential. Long cycles in the action are allowed. For this upper bound one may even omit the planarity and transitivity tests on the coefficients.

## A periodic quotient and its graph

Write $R=D$, $T=DZ$ and $Q=R^3$. The group $G=\langle x_i\mid x_i x_{Ri}=x_{Zi}\rangle$ surjects onto
$$
       \langle y_i\mid y_{Ti}=y_i^{-1},\quad y_i y_{Ri} y_{R^2i}=1\rangle .             \tag{2}
$$
Indeed $x_i=y_{Ri}$ converts its row to $y_{Ri} y_{R^2i}=y_{Ti}$. Consecutive triple rows identify $y_{Qi}=y_i$. Also $Y=R^2T^{-1}$, $Z=R^{-1}T$, hence $T^{-1}(Y^{-1}Z)T=Q^{-1}T^2$. The set $E=\{i:T^2i\ne Qi\}$ therefore has size $s$.

Mark the $Q$-cycles meeting $E\cup T^{-1}E$. On every unmarked cycle $F$, the map $T$ commutes with the successor: $TQ i=T^3i=QT i$. Its image is a whole $Q$-cycle, is disjoint from $E$, and is disjoint from $T^{-1}E$ since $T^2F=QF=F$. Thus $T$ permutes the unmarked cycles in singletons and pairs. On all the $Q$-cycles, $R$ induces a permutation $r$ of order dividing three. Let $t$ act as $T$ on the unmarked cycles and fix the marked cycles, so $t$ is an involution.

Take a graph with one vertex per $r$-cycle and one edge per transposition of $t$, attached at its two sites. Retain $t$-fixed sites as unused positions in the vertex rotation. **The cycle rank of this graph is a lower bound on the rational first Betti number of $G$.** Give an ordinary oriented flow to its edges. Put its two opposite values at the ends of the edge and zero at every unused position. Pull these values back along the $Q$-cycles to the rational additive $y$-letters. The $T$ equations hold also on the marked region, where both values vanish. At an $r$-triple the remaining equation is conservation; at a fixed $r$-site it is three times the same conservation equation. Conversely distinct flows give distinct characters since each $y_i$ is the image of a native letter. In particular the graph is a forest when the native abelianization is finite.

## Counting and reconstructing the permutations

The forest, the cyclic orders at vertices and the unused sites have an $O(n)$-bit code. For example, order and root its plane trees, and record at vertices of valence at most three the positions of the unused sites; include isolated vertices with their one or three sites. This names all $Q$-cycles up to simultaneous relabelling and specifies the coarse pair $(r,t)$. Record the marked subset by a bitmap and the positive lengths of the cycles with sum $n$, costing $O(n)$ bits. Give each cycle its own origin. As $R$ commutes with $Q$, its arrow between any two $Q$-cycles is given by one phase shift. The same holds for $T$ on the unmarked cycles. One shift per source for each permutation costs at most $2\sum_F\log_2 |F|\le 2n$ bits.

On the marked region cut the $Q$ arrow out of every site in $E\cup T^{-1}E$. Inside each resulting consecutive interval $T$ preserves the successor. There are at most $2s$ intervals in total: every marked cycle has at least one cut. Their images are disjoint intervals filling the marked region. Send the two sets of interval starts (source and target) by bitmaps, and send the bijection of the starts at cost at most $(2s)!$ possibilities. This also specifies the phase of any interval covering a whole target cycle. The decoder now has $T,R$, and recovers $Z=R^{-1}T$ and $Y=R^2T^{-1}$. This proves (1).

## Arbitrary cycle lengths in the seven-block return

In the [seven-block construction](seven-block-lifts-of-the-twisted-square.md) put $w=k=K=hP$ with $K$ a full cycle and $P\le K$. Take the second unknown $H$ in that construction and set $R=KH$, $T=RK$, $C=HKH^{-1}$ and $\rho=H^{-1}hH$. Write $e=|\operatorname{supp} h|$. With finite native abelianization, the number of simultaneous conjugacy classes is at most $C^n(1+e)^{O(e)}$, without requiring $P$ to be an involution.

The exact numerical equation gives $T(HKH)^{-1}=h C h C^{-1}$. Since $R^3=T(HKH)$, the permutation $T^2 R^{-3}$ is conjugate to the displayed defect and has support at most $2e$. The native rows are
$$
                 x_i x_{Hi} x_{\rho Hi}^{-1}x_{K\rho Hi}=x_{Ki}.
$$
Adjoin $x_i x_{KHi}=x_{Ki}$ to obtain a quotient. The old rows now require $w_{\rho j}=w_j$ where $w_j=x_j^{-1}x_{Kj}$. Substituting $x_i=y_{Ri}$ and imposing (2) with these $R,T$ solves the new rows; indeed $w_j=y_{R^2 j}$ by the triple relation. Thus the only extra equations on the flow space are $y_{R^2\rho j}=y_{R^2 j}$. These cost at most $|h|=n-c(h)$ independent rows. The coarse graph constructed above must have cycle rank at most $|h|$. Encoding a spanning forest and marking and pairing the remaining at most $2|h|$ edge ends costs $C^n(1+e)^{O(e)}$. The marked-interval decoding uses $|E|\le2e$. Finally recover $K=R^{-1}T$, $H=K^{-1}R$ and send $h$ by a bitmap and a permutation of its support, so $P=h^{-1}K$. This is the asserted bound.

[Verification of the quotient, the successive intervals and both cycle-rank bounds](verify_cubic_disagreement_forest.py).
