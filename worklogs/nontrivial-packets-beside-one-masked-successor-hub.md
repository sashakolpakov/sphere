# Nontrivial packets beside one masked successor hub

In the [double-matching mother inverse](recovering-the-masked-successor-from-two-restrictions.md), take $f$ to have one distinguished cycle on $L$ and to fix all sites $V$ outside $L$. Take $S\supseteq V$ and let $U$ be its complement. Set $K=\lambda f^{-1}$ for the full numerical cycle $\lambda$, and let $t$ be the number of cycles of $K$ of length greater than one. For given $n$ and $t$, the number of passing choices of all the data is at most
$$
                              C^n n^{O(t)}.
$$
In particular $t=O(n/\log(2n))$ gives an exponential upper bound even if most hub sites have singleton $K$ cycles. For a lower construction with unbounded normalized logarithm, the number of packets carrying leaves must itself have $t\log(2n)/n$ unbounded along a subsequence.

## Crossings and split permutations

The incidence tree of $f,K$ shows that each $K$ cycle contains exactly one hub site: two would give parallel edges to the $f$-hub and zero would disconnect that packet and its private leaves. Pin $z_L=1$ in the two-potential presentation. Before the last transport it has $c(f)+c(K)-1=n$ variables, and the last transport has $n$ rows. For a leaf $x$ with $\psi x\in L$, its row is $1=d_x$ since $x\in S$. Two such leaves from the same $K$ packet give identical rows and a nonzero binary nullity. Thus on a pass the number $r$ of crossings $V\to L$ under $\psi$ is at most $t$.

Let $\sigma=\operatorname{ret}_\psi(L)$, $\tau=\operatorname{ret}_\psi(V)$, extending by the identity off their respective sets. Then $\sigma^{-1}\le f$ and $\tau^{-1}\le\lambda$: deleting sites from a noncrossing cycle preserves its circular order and the noncrossing partition. Since $\sigma,\tau$ have disjoint supports, in
$$
                        \psi=\sigma\,\omega\,\tau
$$
the transposition length $|\omega|$ is at most $2r$. Indeed $\psi$ and $\sigma\tau$ agree except at the ends of the runs in each mixed cycle. Each of the $r$ crossings in one direction has a crossing in the opposite direction. Also $\tau$ only moves sites in the $t$ nontrivial $K$ packets, so
$$
       j_K=c(K)-\#\operatorname{Orb}\langle K,\tau\rangle\le t.
$$

## Inverse and counting

Use the rooted planar five-factor record to obtain $A,W,K'=vKv^{-1},f$ in anonymous names at exponential cost. Record $\sigma$ as a prefix relative to $f$ and specify $\omega$ by at most $2t$ transpositions in those anonymous names. To describe $\tau'=v\tau v^{-1}$ relative to $K'$, encode the joint charts of $K,\tau$ in their own names. They have Euler equality componentwise since $K,\tau^{-1}\le\lambda$: place their stars on the opposite sides of the numerical circle. The ordered list of corresponding rooted maps has exponential cost. On singleton $K'$ packets $\tau'$ is the identity. Identifying the remaining $K$ cycles in the charts with those of $K'$ costs at most $t!$ assignments and at most $2^n$ total choices of phases. This recovers $\tau'$.

Put $P=v\tau^{-1}$, $S'=vS$ and $E=\sigma\omega$. Mark $S'$ by a bitmap. The split inverse of the linked note reads
$$
 P^{-1}y=
 \begin{cases}
 E^{-1}Ay & y\in S',\\
 E^{-1}A W^{-1}\tau' P y & y\notin S'.
 \end{cases}
$$
It only remains to count the cycles of $P$ disjoint from $S'$. Put independent binary constants $x$ on such cycles and zero elsewhere. The incidence tree solves uniquely for the pinned potentials $z,d$ with $x_i=z_i+d_i$. Impose $z_{\omega i}=z_i$ and $d_{\tau i}=d_i$, requiring at most $|\omega|+j_K$ linear conditions. The first gives $z_{\psi i}=z_{\tau i}$ since $\sigma$ preserves $f$-orbits. The second gives $z_{\tau i}=d_i+x_{\tau i}$. Since $P(\tau i)=vi$, one has $x_{\tau i}=x_{vi}$, zero when $i\in S$. These are exactly the final two-potential equations. The passing binary nullity vanishes, so at most $|\omega|+j_K\le3t$ independent constants were available. Mark one arrow per missed cycle, costing $n^{O(t)}$. Backwards walks now recover $P$, then $v=\tau'P$, $K$ and $\lambda$, by the split inverse. The last coefficient $\alpha$ has at most $4^n$ choices. These costs prove the result.

There is a direct check on hidden cycles in the same group calculation. Set every $d$ to one, so $z$ can remain nontrivial only on $D=\psi(U)\setminus L$. The unmasked rows say $z_y=z_{v\psi^{-1}y}^{-1}$ for $y\in\psi(U)$. Each cycle of $v\psi^{-1}$ wholly inside $D$ contributes a free cyclic generator when even, or a $C_2$ generator when odd. All other $z$ are forced to one along paths reaching a pinned site. This is an exact free product quotient, so even a single such cycle excludes a pass.

[Verification of the crossing rank, the split inverse and the hidden-cycle quotient](verify_single_hub_packet_bound.py)
