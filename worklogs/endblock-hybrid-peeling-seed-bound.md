# End-block hybrid peeling and bipolar reversal improve the bundle-seed coefficient to 25/84

Use the complete meridian diagram, spot patches, split-patch bundle graph $G$, planar lifted turn graphs, and unchanged triangle-closure decoder of [patch-potentials-and-external-bundles.md](patch-potentials-and-external-bundles.md). Let $g$ be the diagram genus, $b$ the number of bad blue circuits, $W = |V(G)| \le 2b$ the number of split patch vertices, and $e = |E(G)|$ the number of external bundles. Write $\widetilde{H}$ for the disjoint union over all patches of the selected planar spot graphs (one good three-patch blue circuit chosen per occupied unordered three-patch triple, retaining every external spot even if isolated), with $U = |V(\widetilde{H})| \le 2g$ raw vertices and $L = |E(\widetilde{H})| \ge 3(e - b)$ raw edges.

This note resolves the reordered-class witness problem left open in [first-class-witness-optimization-for-planar-lifts.md](first-class-witness-optimization-for-planar-lifts.md) and lowers the unconditional seed coefficient from $10/33 \approx 0.303030$ (and $34/111 \approx 0.306306$) to $25/84 \approx 0.297619$, without transmitting any auxiliary order or modifying the decoder. It also constructs an explicit three-patch triangle family showing that the planar-quotient uniform-order expectation model cannot be pushed below $2/7 = 24/84 \approx 0.285714$ without either partner-multiplicity symmetry across bundle ends or a non-uniform vertex order on $G$.

## Quotient structure and arbitrary local class orders

If $e = 0$, no external bundles exist and $s = 0 \le (25g + 59b)/84$ holds trivially. Assume $e \ge 1$.

Each external bundle corresponds to a unique occupied unordered pair $\{P, Q\}$ of distinct original patches ($P \neq Q$) and defines one nonempty local spot class $c(P, Q)$ in $P$ and one nonempty local spot class $c(Q, P)$ in $Q$. Retaining isolated classes when splitting each patch into connected local-class components $H_1, \dots, H_W$ (and omitting only patches with no external class, which have no external spots) makes $G$ loopless and simple: the two ends of any bundle lie in distinct original patches, and distinct classes $c(P, Q_1) \neq c(P, Q_2)$ in $H_z$ at patch $P$ have distinct partner patches $Q_1 \neq Q_2$, hence distinct neighbour split vertices in $V(G)$. Put $H := \bigsqcup_{z=1}^W H_z$, so $|V(H)| = 2e$.

Sending each external red spot in $V(\widetilde{H})$ to its local bundle class defines a surjection $\phi : V(\widetilde{H}) \twoheadrightarrow V(H)$. Writing $\Delta_x := |\phi^{-1}(x)| - 1 \ge 0$ for each $x \in V(H)$, we have $U \ge 2e$ and

$$\Delta := \sum_{x \in V(H)} \Delta_x = U - 2e \ge 0.$$

Every edge of $\widetilde{H}$ in a patch $P$ comes from the single chosen good three-patch triangle on some triple $\{P, Q, R\}$ and joins spots in distinct classes $c(P, Q) \neq c(P, R)$. Because the unordered pair $\{c(P, Q), c(P, R)\}$ at $P$ uniquely recovers $\{P, Q, R\}$ and its unique turn at $P$, $\phi$ injects $E(\widetilde{H})$ into $E(H)$; conversely, every adjacency $\{c(P, Q), c(P, R)\} \in E(H)$ witnesses an occupied good triple $\{P, Q, R\}$, whose chosen representative supplies a raw edge in $\widetilde{H}$. Thus $\phi$ induces a bijection $E(\widetilde{H}) \xrightarrow{\sim} E(H)$ and $|E(H)| = L \ge 3(e - b)$.

For a uniform random vertex order $\pi$ on $V(G)$, let $A_z(\pi) := \{x \in V(H_z) : w_z(x) <_\pi z\}$ be the active local classes at $z$, where $w_z(x) \in N_G(z)$ is the neighbour of $z$ across bundle $x$, and let $s(\pi) := \sum_{z=1}^W \#\pi_0(H_z[A_z(\pi)])$.

**Lemma 1 (Arbitrary local class orders).** *For any deterministic tuple of total orders $\prec = (\prec_1, \dots, \prec_W)$, where $\prec_z$ is a total order on $V(H_z)$ (not required to be connected), define $R_{\prec_z}(x) := |\{y \in N_{H_z}(x) : y \prec_z x\}|$ and $p(R) := \frac{1}{(R+1)(R+2)}$. Then*

$$\mathbb{E}_\pi[s(\pi)] \le \sum_{z=1}^W \sum_{x \in V(H_z)} p\bigl(R_{\prec_z}(x)\bigr).$$

*Proof.* Every connected component $K$ of $H_z[A_z(\pi)]$ is finite and nonempty, so it has a unique $\prec_z$-minimum vertex $x^* = \min_{\prec_z} V(K)$. Necessarily $x^* \in A_z(\pi)$, whereas every $y \in N_{H_z}(x^*)$ with $y \prec_z x^*$ satisfies $y \notin A_z(\pi)$ (otherwise $\{x^*, y\} \in E(H_z[A_z(\pi)])$ puts $y \in V(K)$, contradicting minimality of $x^*$). Because $G$ is simple and loopless, $z$, $w_z(x^*)$, and $\{w_z(y) : y \in N_{H_z}(x^*),\, y \prec_z x^*\}$ are $R_{\prec_z}(x^*) + 2$ pairwise distinct vertices of $G$. Under uniform $\pi$, the event that $w_z(x^*)$ precedes $z$ and $z$ precedes all $R_{\prec_z}(x^*)$ remaining vertices has probability $R_{\prec_z}(x^*)! / (R_{\prec_z}(x^*) + 2)! = p(R_{\prec_z}(x^*))$. Linearity of expectation yields the claim. $\square$

## Bipolar reversal on two-connected high-degree blocks

**Lemma 2 (Bipolar reversal).** *Let $B$ be a $2$-connected simple graph on $|V(B)| = k + 1 \ge 3$ vertices with a specified root $c_B \in V(B)$ such that $\deg_B(u) \ge 6$ for every $u \in I_B := V(B) \setminus \{c_B\}$. Then there exists a total order $\prec_B$ on $V(B)$ with minimum element $c_B$ such that*

$$\sum_{u \in I_B} p\bigl(R_{\prec_B}(u)\bigr) \le \frac{2}{21} |I_B|.$$

*Proof.* Because $B$ is $2$-connected and $|V(B)| \ge 3$, $c_B$ has at least one neighbour $t_B \in N_B(c_B) \subseteq I_B$ (and since $I_B \neq \emptyset$ has minimum degree $\ge 6$ in $B$, $|V(B)| \ge 7$).

We first construct an $s$-$t$ numbering $c_B = v_0 \prec_1 v_1 \prec_1 \dots \prec_1 v_k = t_B$ in which every $v_i$ ($1 \le i \le k - 1$) has at least one $\prec_1$-earlier neighbour and at least one $\prec_1$-later neighbour in $B$. Let $S \subseteq V(B)$ be a maximum-size subset containing $\{c_B, t_B\}$ that admits a total order with minimum $c_B$, maximum $t_B$, and at least one earlier and one later neighbour *in $S$* for every $w \in S \setminus \{c_B, t_B\}$; the two-element set $S = \{c_B, t_B\}$ is valid because $\{c_B, t_B\} \in E(B)$. If $S \subsetneq V(B)$, let $K$ be a connected component of $B \setminus S$. Since $B$ is $2$-connected and $|S| \ge 2$, $K$ cannot attach to $S$ through a single vertex of $S$; let $x$ and $y$ ($x \prec_1 y$) be two distinct vertices of $S$ having neighbours $u_x, u_y \in V(K)$ (possibly $u_x = u_y$), and let $u_x = q_1 - q_2 - \dots - q_r = u_y$ ($r \ge 1$) be a shortest path in $K$. Inserting $q_1 \prec_1 \dots \prec_1 q_r$ immediately after $x$ preserves $c_B$ as minimum, $t_B$ as maximum, and gives every internal vertex of $S \cup \{q_1, \dots, q_r\}$ both an earlier and a later neighbour in $S \cup \{q_1, \dots, q_r\}$ ($q_1$ has earlier neighbour $x$, $q_r$ has later neighbour $y$, and consecutive path vertices orient $q_1 \to \dots \to q_r$), contradicting maximality of $|S|$. Thus $S = V(B)$.

Define a second order $\prec_2$ on $V(B)$ by keeping $c_B$ minimum and reversing $I_B$:

$$c_B \prec_2 v_k \prec_2 v_{k-1} \prec_2 \dots \prec_2 v_1.$$

For each $u \in I_B$, write $d_u := \deg_B(u) \ge 6$, $\delta_u := \mathbf{1}_{\{c_B, u\} \in E(B)} \in \{0, 1\}$, and $a_u := |\{w \in N_B(u) \cap I_B : w \prec_1 u\}|$. Because $c_B$ precedes $u$ in both orders while every $I_B$-neighbour of $u$ precedes $u$ in exactly one of $\prec_1, \prec_2$, we have $R_1(u) := R_{\prec_1}(u) = a_u + \delta_u$ and $R_2(u) := R_{\prec_2}(u) = (d_u - \delta_u - a_u) + \delta_u = d_u - a_u$, whence

$$R_1(u) + R_2(u) = d_u + \delta_u \ge 6.$$

Moreover, $R_1(u) \ge 1$ and $R_2(u) \ge 1$ hold for every $u \in I_B$:
- If $u \in I_B \setminus \{t_B\}$, the $s$-$t$ property supplies an $\prec_1$-earlier neighbour ($R_1(u) \ge 1$) and an $\prec_1$-later neighbour in $V(B)$, which cannot be the $\prec_1$-minimum $c_B$ and therefore lies in $I_B$, giving $d_u - \delta_u - a_u \ge 1$ and $R_2(u) \ge 1 + \delta_u \ge 1$.
- If $u = t_B = v_k$, then $\delta_{t_B} = 1$ (since $t_B \in N_B(c_B)$) and $a_{t_B} = d_{t_B} - 1$, so $R_1(t_B) = d_{t_B} \ge 6 \ge 1$ and $R_2(t_B) = 1 \ge 1$.

Since $p(R) - p(R+1) = \frac{2}{(R+1)(R+2)(R+3)}$ is positive and strictly decreasing on $\mathbb{Z}_{\ge 0}$, $p$ is strictly decreasing and strictly convex on $\mathbb{Z}_{\ge 0}$. For integers $R_1, R_2 \ge 1$ with $R_1 + R_2 = s \ge 6$, convexity gives $p(R_1) + p(R_2) \le p(1) + p(s - 1) \le p(1) + p(5) = \frac{1}{6} + \frac{1}{42} = \frac{4}{21}$. Choosing $\prec_B \in \{\prec_1, \prec_2\}$ to minimize $\sum_{u \in I_B} p(R_{\prec_B}(u))$ proves the lemma. $\square$

## End-block hybrid peeling and the global block-forest planar bound

For each connected component $H_z$ ($1 \le z \le W$), fix an arbitrary root $r_z \in V(H_z)$, initialize $F \leftarrow H_z$, and build $\prec_z$ from right to left by placing each removed vertex set immediately before the already-removed suffix (so vertices remaining in $F$ always precede already-removed vertices):

- **Case A (low-degree noncut peeling).** While $|V(F)| > 1$ and there exists $v \in V(F) \setminus \{r_z\}$ with $\deg_F(v) \le 5$ such that $F \setminus \{v\}$ is connected, place $v$ immediately before the removed suffix and replace $F \leftarrow F \setminus \{v\}$. Since $F$ is connected and $|V(F)| \ge 2$, $1 \le R_{\prec_z}(v) = \deg_F(v) \le 5$, and deleting $v$ removes precisely $R_{\prec_z}(v)$ edges from $F$.
- **Case B (two-connected end-block removal).** When $|V(F)| > 1$ and Case A does not apply, every noncut vertex in $V(F) \setminus \{r_z\}$ has degree $\ge 6$ in $F$ (so $|V(F)| \ge 7$). If $F$ has no cut vertices, set $(B, c_B) := (F, r_z)$. Otherwise, the block–cut tree $\mathcal{T}(F)$ has at least two leaf blocks; choose a leaf block $B$ of $\mathcal{T}(F)$ whose interior $I_B := V(B) \setminus \{c_B\}$ avoids $r_z$, where $c_B \in V(B)$ is the unique cut vertex of $F$ incident to $B$ in $\mathcal{T}(F)$ (if $r_z$ is a cut vertex of $F$, every leaf block satisfies $r_z \notin I_B$; if $r_z$ is not a cut vertex, it lies in a single block and any other leaf block satisfies $r_z \notin I_B$). Every $u \in I_B$ satisfies $u \neq r_z$, is not a cut vertex of $F$, and has $N_F(u) \subseteq V(B)$, so $\deg_B(u) = \deg_F(u) \ge 6$; hence $|V(B)| \ge 7 \ge 3$ and $B$ is $2$-connected. Place $I_B$ immediately before the removed suffix in the order $\prec_B \setminus \{c_B\}$ of Lemma 2, and replace $F \leftarrow F \setminus I_B$, which remains connected and contains $r_z$ (as $c_B \in V(F \setminus I_B)$). Because $c_B$ remains in $F$ (preceding $I_B$), no vertex of $F \setminus V(B)$ is adjacent to $I_B$, and previously removed vertices succeed $I_B$, we have $R_{\prec_z}(u) = R_{\prec_B}(u)$ for every $u \in I_B$; moreover, since $B$ has no self-loop at $c_B$, deleting $I_B$ removes precisely the edge set $E(B)$ from $F$.
- When $V(F) = \{r_z\}$, place $r_z$ first ($R_{\prec_z}(r_z) = 0$).

Across all $W$ components $H_1, \dots, H_W$, let $P_{\mathrm{peel}}$ be the set of all Case-A vertices, and let $(B_1, c_1), \dots, (B_m, c_m)$ ($m \ge 0$) be all Case-B end-blocks listed in chronological order of removal, with interiors $I_j := V(B_j) \setminus \{c_j\}$. Then $I_1, \dots, I_m$ are pairwise disjoint in $V(H)$, $E(B_1), \dots, E(B_m)$ are pairwise disjoint in $E(H)$, and

$$|P_{\mathrm{peel}}| + \sum_{j=1}^m |I_j| = 2e - W, \qquad \sum_{v \in P_{\mathrm{peel}}} R_\prec(v) + \sum_{j=1}^m |E(B_j)| = |E(H)| = L.$$

**Lemma 3 (Global block-forest planar inequality).** *For every $m \ge 0$,*

$$\sum_{j=1}^m \bigl(|E(B_j)| - 3|I_j|\bigr) \le 3(U - 2e).$$

*Proof.* When $m = 0$, the left-hand side is $0 \le 3(U - 2e)$. Assume $m \ge 1$ and define the surviving anchor set

$$C := \{c_1, \dots, c_m\} \setminus \bigsqcup_{j=1}^m I_j.$$

Because $c_j$ is still present in $F$ when $I_j$ is removed, $c_j \notin \bigsqcup_{i=1}^j I_i$; thus either $c_j \in C$ or $c_j \in I_{p(j)}$ for a unique later index $p(j) \in \{j + 1, \dots, m\}$. Iterating $j \mapsto p(j)$ strictly increases the index and therefore terminates at a unique anchor $\rho(j) \in C$ (in particular $C \neq \emptyset$). For each $c \in C$, put $J_c := \rho^{-1}(c)$,

$$V^{(c)} := \{c\} \sqcup \bigsqcup_{j \in J_c} I_j \subseteq V(H), \qquad E^{(c)} := \bigsqcup_{j \in J_c} E(B_j) \subseteq E(H).$$

Every $c \in C$ equals $c_{j_0}$ for some $j_0 \in \{1, \dots, m\}$, and since $c_{j_0} \notin \bigsqcup_{l=1}^m I_l$ we have $\rho(j_0) = c$, so $J_c$ is nonempty and $|V^{(c)}| \ge 1 + |I_{j_0}| \ge 7$. For every $j \in J_c$, $I_j \subseteq V^{(c)}$ and either $c_j = c \in V^{(c)}$ or $c_j \in I_{p(j)}$ with $\rho(p(j)) = \rho(j) = c$ (so $p(j) \in J_c$ and $c_j \in V^{(c)}$); hence both endpoints of every edge in $E^{(c)}$ lie in $V^{(c)}$.

Via the edge bijection $\phi : E(\widetilde{H}) \xrightarrow{\sim} E(H)$, each pair $(\phi^{-1}(V^{(c)}), \phi^{-1}(E^{(c)}))$ is a simple planar subgraph of $\widetilde{H}$ on $N_c := |\phi^{-1}(V^{(c)})| = |V^{(c)}| + \sum_{x \in V^{(c)}} \Delta_x \ge 7 \ge 3$ vertices with $|E^{(c)}|$ edges. Any simple planar graph on $N_c \ge 3$ vertices—even if disconnected—has at most $3N_c - 6$ edges (joining its $q$ connected components by $q - 1$ outer-face edges gives a connected simple planar graph on $N_c \ge 3$ vertices). Consequently

$$|E^{(c)}| \le 3\left(1 + \sum_{j \in J_c} |I_j| + \sum_{x \in V^{(c)}} \Delta_x\right) - 6 = 3 \sum_{j \in J_c} |I_j| + 3 \sum_{x \in V^{(c)}} \Delta_x - 3.$$

Because the sets $\{V^{(c)}\}_{c \in C}$ are pairwise disjoint in $V(H)$ and $\Delta_x \ge 0$ for all $x \in V(H)$, summing over $c \in C$ yields

$$\sum_{j=1}^m \bigl(|E(B_j)| - 3|I_j|\bigr) \le 3 \sum_{c \in C} \sum_{x \in V^{(c)}} \Delta_x - 3|C| \le 3\Delta = 3(U - 2e).\qquad \square$$

## The 25/84 bundle-seed bound and tetrahedron-scale consequences

**Theorem 1.** *For every patched complete meridian diagram satisfying the hypotheses of [patch-potentials-and-external-bundles.md](patch-potentials-and-external-bundles.md), a uniform random vertex order $\pi$ on $G$ satisfies*

$$\mathbb{E}_\pi[s(\pi)] \le \frac{25}{168} U + \frac{25}{84} W + \frac{3}{28} b \le \frac{25}{84} g + \frac{59}{84} b.$$

*Proof.* Convexity of $p$ on $1 \le R \le 5$ gives the $(1, 5)$-secant bound $p(R) \le \frac{17}{84} - \frac{1}{28} R$ on $P_{\mathrm{peel}}$. On each Case-B interior $I_j$, Lemma 2 gives $\sum_{u \in I_j} p(R_\prec(u)) \le \frac{2}{21} |I_j| = \left(\frac{17}{84} - \frac{3}{28}\right)|I_j|$. Combining Lemma 1 with the vertex/edge partitions and Lemma 3,

$$\begin{aligned}
\mathbb{E}_\pi[s(\pi)]
&\le \frac{W}{2} + \frac{17}{84} |P_{\mathrm{peel}}| - \frac{1}{28} \sum_{v \in P_{\mathrm{peel}}} R_\prec(v) + \sum_{j=1}^m \left(\frac{17}{84} |I_j| - \frac{1}{28} |E(B_j)| + \frac{1}{28}\bigl(|E(B_j)| - 3|I_j|\bigr)\right) \\
&\le \frac{W}{2} + \frac{17}{84}(2e - W) - \frac{1}{28} L + \frac{3}{28}(U - 2e) \\
&= \frac{3}{28} U + \frac{4}{21} e - \frac{1}{28} L + \frac{25}{84} W.
\end{aligned}$$

Using $L \ge 3(e - b)$ gives $\frac{4}{21} e - \frac{1}{28} L \le \frac{1}{12} e + \frac{3}{28} b$. Since the coefficient $+\frac{1}{12}$ of $e$ is positive and $2e \le U$ holds unconditionally, substituting $e \le \frac{1}{2} U$ (without needing the separate spanning-tree bound $\mathbb{E} s \le (e + W)/3$) gives $\frac{3}{28} U + \frac{1}{24} U = \frac{25}{168} U$, and applying $U \le 2g$, $W \le 2b$ completes the estimate. $\square$

Some deterministic order $\pi^*$ on $V(G)$ therefore requires at most $\lfloor (25g + 59b)/84 \rfloor$ seed bundle registrations. The triangle-closure decoder, bounded-degree meridian normalization, balanced planar separator hierarchy ($D \asymp \log(2 + N)$, $B \asymp (\log(2 + N))^8$, giving $g = N + o(N)$, $b = o(N)$, and $o(N \log N)$ metadata bits), and stacked-ball reconstruction in [patch-potentials-and-external-bundles.md](patch-potentials-and-external-bundles.md) apply verbatim without storing $\pi^*$ or $\prec_z$. For the number $H_N$ of unlabelled generalized rational homology three-sphere triangulations of size $N$ (and $S_N \le H_N$),

$$\limsup_{N \to \infty} \frac{\log H_N}{N \log N} \le \frac{25}{84} \approx 0.2976190476.$$

Substituting this exponent into the uniform Euler-matching ensemble of [euler-tour-sphere-probability-and-automorphism-weights.md](euler-tour-sphere-probability-and-automorphism-weights.md) improves the asymptotic decay bound for the sphere-matching support probability $q_N$ (and coherent face-map probability $p_N \le q_N$) from $-23/33$ to

$$\limsup_{N \to \infty} \frac{\log q_N}{N \log N} \le -\frac{59}{84} \approx -0.7023809524.$$

As before, this bound leaves open whether $S_N$ grows exponentially or superexponentially.

## A 2/7 = 24/84 planar-quotient barrier for uniform-order expectation bounds

The coefficient $25/84$ lies within $1/84$ of $2/7 = 24/84$. An explicit three-patch triangle hypergraph shows that $2/7$ is an exact lower barrier for any upper bound on $\mathbb{E}_\pi[s(\pi)]$ (under uniform random $\pi$) that uses only the planar-lift quotient properties above.

**Proposition 1 (One-hub Waleicki double-fan triangle family).** *For every integer $r \ge 2$, there exist a simple loopless graph $G$ on $W = 4r + 1$ vertices with $e = 6r^2 + 4r$ edges, a collection $\mathcal{F}_r \subseteq \binom{V(G)}{3}$ of $6r^2$ three-vertex triangles whose induced link graphs $\{H_z\}_{z \in V(G)}$ are connected and cover $E(G)$, and simple planar lifts $\{\widetilde{H}_z\}_{z \in V(G)}$ projecting vertex-surjectively and edge-bijectively onto $\{H_z\}_{z \in V(G)}$, such that with $b := 4r$ and $g := 7r^2 + 3r$,*

$$W \le 2b, \qquad U = \sum_{z \in V(G)} |V(\widetilde{H}_z)| = 14r^2 + 6r = 2g, \qquad L = \sum_{z \in V(G)} |E(\widetilde{H}_z)| = 18r^2 = 3(e - b),$$

*while under a uniform random total order $\pi$ on $V(G)$ (with $b/g = \frac{4}{7r + 3} \to 0$ as $r \to \infty$),*

$$\frac{\mathbb{E}_\pi[s(\pi)]}{g} > \frac{2r + 2}{7r + 3} \xrightarrow{r \to \infty} \frac{2}{7} = \frac{24}{84}.$$

*Proof.* Put $V(G) := \{a_0\} \sqcup V_1$, where $V_1 := \{0, 1, \dots, 2r - 1\} \sqcup Q$ and $Q := \mathbb{Z}_{2r}$ ($|V_1| = 4r$). For each $s \in \{0, \dots, r - 1\}$, let $P_s$ be Waleicki's zigzag subgraph on $Q$ consisting of all unordered pairs $\{x, y\} \subseteq \mathbb{Z}_{2r}$ ($x \neq y$) with $(x + y) \bmod 2r \in \{2s, 2s + 1\}$. Listing $Q$ as $v_{2t} = (s - t) \bmod 2r$ and $v_{2t+1} = (s + 1 + t) \bmod 2r$ for $t = 0, \dots, r - 1$ traverses every residue once, uses all $r$ odd-sum pairs $(x + y) \equiv 2s + 1$ ($2x \equiv 2s + 1 \pmod{2r}$ has no solution) and all $r - 1$ non-diagonal even-sum pairs $(x + y) \equiv 2s$ ($2x \equiv 2s \pmod{2r}$ fixes only $v_0 = s$ and $v_{2r-1} = (s + r) \bmod 2r$). Hence $P_0, \dots, P_{r-1}$ partition $E(K_{2r})$ into $r$ edge-disjoint Hamiltonian paths of length $2r - 1$.

For each $s \in \{0, \dots, r - 1\}$, form a simple maximal planar double-fan triangulation $J_s$ on $2r + 2$ vertices $\{2s, 2s + 1\} \sqcup Q$ by drawing $P_s$ horizontally, connecting pole $2s$ above $P_s$ to all of $Q$, connecting pole $2s + 1$ below $P_s$ to all of $Q$, and adding the outer edge $\{2s, 2s + 1\}$ ($|E(J_s)| = (2r - 1) + 2r + 2r + 1 = 6r$). Because the pole pairs $\{2s, 2s + 1\}$ are disjoint and the paths $P_s$ are edge-disjoint, $J_0, \dots, J_{r-1}$ are pairwise edge-disjoint on $V_1$. Define

$$\mathcal{F}_r := \Bigl\{\{a_0, u, v\} : \{u, v\} \in \bigsqcup_{s=0}^{r-1} E(J_s)\Bigr\}.$$

At the hub $a_0$, the link $H_{a_0} = (V_1, \bigsqcup_{s=0}^{r-1} E(J_s))$ is connected and simple on $4r$ vertices with $6r^2$ edges, lifting edge-bijectively to the simple planar graph $\widetilde{H}_{a_0} := \bigsqcup_{s=0}^{r-1} J_s$ ($U_{a_0} = r(2r + 2) = 2r^2 + 2r$, $L_{a_0} = 6r^2$). At each $u \in V_1$, every triangle of $\mathcal{F}_r$ containing $u$ has the form $\{a_0, u, v\}$ for one of the $d_u := \deg_{H_{a_0}}(u) \ge 2r + 1$ neighbours $v$ of $u$ in $H_{a_0}$, so $H_u$ is a single star $K_{1, d_u}$ centered at $a_0$ ($\sum_{u \in V_1} d_u = 2|E(H_{a_0})| = 12r^2$). Taking $\widetilde{H}_u := H_u$ gives $U = (2r^2 + 2r) + \sum_{u \in V_1}(d_u + 1) = 14r^2 + 6r = 2g$, $e = |V_1| + |E(H_{a_0})| = 6r^2 + 4r$, and $L = 6r^2 + 12r^2 = 18r^2 = 3(e - b)$.

Under uniform random $\pi$ on $V(G)$, at each star $H_u$ ($u \in V_1$), if $a_0 <_\pi u$ (probability $1/2$) then $H_u[A_u(\pi)]$ is a connected star ($1$ component), whereas if $u <_\pi a_0$ then $H_u[A_u(\pi)]$ consists of isolated active leaves, each occurring when $v <_\pi u <_\pi a_0$ (probability $1/6$). Thus $\mathbb{E}_\pi[\#\pi_0(H_u[A_u(\pi)])] = \frac{1}{2} + \frac{d_u}{6}$ exactly, and summing over $u \in V_1$ (plus $> 0$ from $H_{a_0}$) gives $\mathbb{E}_\pi[s(\pi)] > 2r + 2r^2$, so $\mathbb{E}_\pi[s(\pi)] / g > (2r + 2)/(7r + 3) \to 2/7$. $\square$

### Scope of the 2/7 construction and two remaining levers

Proposition 1 is a combinatorial barrier for the uniform-$\pi$ planar-quotient model, not a construction of a geometric meridian diagram of $S^3$. In particular, it isolates two structural features not used by Theorem 1:

1. **Non-uniform vertex orders on $G$.** On $\mathcal{F}_r$, $\mathbb{E}_\pi[s(\pi)] / g \to 2/7$ under a *uniform* random permutation $\pi$, whereas any deterministic order placing the high-degree hub $a_0$ first activates every star center and achieves $\min_\pi s(\pi) = 4r = O(\sqrt{g})$.
2. **Partner-multiplicity symmetry across bundles.** In a genuine meridian diagram, each external red curve contributes one spot at each end of its bundle, so $\Delta_{c(P, Q)} = \Delta_{c(Q, P)}$ for every bundle $\{P, Q\} \in E(G)$. Theorem 1 uses only the aggregate sum $\sum_{x \in V(H)} \Delta_x = U - 2e$. In $\mathcal{F}_r$, the $2r$ equatorial hub bundles $\{a_0, q\}$ ($q \in Q$) have $|\phi^{-1}(c(a_0, q))| = r$ at $a_0$ versus $|\phi^{-1}(c(q, a_0))| = 1$ at $q$; appending $r - 1$ raw occurrences at $q$ to enforce partner symmetry increases $U$ to $16r^2 + 4r$ ($g_{\mathrm{sym}} = 8r^2 + 2r$) and lowers $\mathbb{E}_\pi[s(\pi)] / g_{\mathrm{sym}}$ to $1/4 = 21/84$.

[Exact rational, block-forest, and exhaustive $9!$ permutation verifier](verify_endblock_hybrid_seed_bound.py)
