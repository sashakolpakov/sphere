# Recovering a permutation from first returns to the moving sites

Use the [two-block reduction](interval-differences-for-a-conjugated-matching.md) in the flag mother. On $n$ sites fix $L$ a full cycle and $\alpha\le L$ in the absolute order. Put $X=\alpha^{-1}L$. Thus $c(X)+c(\alpha)=n+1$ and their cycle incidence graph is a tree. Write $r=c(\alpha)$.

The variable is $Y$. Require
$$
    \gamma=Y^{-1}\alpha Y\le L,\qquad
    \langle X,Y\rangle\text{ transitive},\qquad
    c(X)+c(Y)+c(XY^{-1})=n+2 .
$$
The group test is
$$
                    d_i=u_{Yi}d_{Yi}.
$$
Here $d$ is indexed by $X$ cycles, one pinned, and $u$ by $\alpha$ cycles. Triviality is the exact test. The [three-copy construction](two-opposite-matchings-and-a-triple-return-in-the-flag-mother.md) shows why it matters to bound or construct these permutations.

## A factorial bound with two different parameters

Take $R$ to be the sites on nonsingleton cycles of $X$. If this set is empty, use a single site instead. Let $q$ be the number of $X$ cycles on $R$. Each $\alpha$ cycle meets $R$ by the incidence tree, and
$$
                        |R|=r+q-1 .
$$
The first returns of $Y$ to $R$ partition its arrows into paths. Every $Y$ cycle meets $R$ by transitivity. Count
$$
       b=\#\{\alpha\text{ cycles of size at least three}\},
       \qquad
       l=\#\{\text{paths with at least three arrows}\}.
$$

**Theorem.** Even summing over all $\alpha\le L$, the number of choices with these parameters and vanishing binary abelianization is at most
$$
                    K^n q!\,\big(\min(b,l)+q-1\big)! .            \tag{1}
$$
An absolute exponential bound therefore holds whenever $q+\min(b,l)=O(n/\log(n+1))$.

When $q=1$ there is one positive word per $\alpha$ cycle. Name it by the cycle containing the path end. Its letters are the $\alpha$ names of the successive arrivals on that path, including the endpoint. When $b=0$ or $l=0$, vanishing binary abelianization is equivalent to a directed forest test and suffices for triviality of the entire group.

## The first-return words

Let $\delta$ be the permutation induced by $Y$ on $R$. Its pair with $X|_R$ is transitive and still satisfies the cycle equality on $R$. Deleting a fixed site of $X$ splices it out of a nonsingleton $Y$ cycle and out of the corresponding product cycle, without changing either count. The number of possibilities for $\delta$ is at most $K^n q!$. For example name both permutations by a common full cycle above the pair, as in the [common-prefix lemma](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions). Both permutations are noncrossing in those names. Restoring $X|_R$ to its prescribed names then costs at most $q!$ times the product of its cycle lengths. For $q=1$ this simply says $\delta\le X|_R$.

Substitute along each $Y$ path from $i$ to $\delta i$. Every strictly intermediate $d$ occurs at its own singleton and eliminates. The result is
$$
                  d_i=u_{Yi}u_{Y^2i}\cdots u_{\delta i}\,d_{\delta i}.
$$
There are $r+q-1$ rows on $r$ letters $u$ and $q-1$ unpinned letters $d$.

Select one endpoint in $R$ per $\alpha$ cycle, for instance its least such site, and retain the $r$ rows ending there. Draw an arrow $j\to k$ for every strictly intermediate site of $\alpha$ name $k$ in the retained path ending at name $j$. Loops and multiplicities count. The binary matrix of the retained $u$ terms is $I+D$, for $D$ the adjacency matrix. Its nullity is at most $q-1$, since the full square matrix is invertible and we deleted $q-1$ rows and columns.

Any directed cycle whose vertices all have indegree one gives a right kernel vector of $I+D$, the indicator of its vertices. This includes singleton loops. All such simple cycles are vertex-disjoint. Thus there are at most $q-1$ of them. Mark one vertex per such cycle, and all vertices of indegree at least two. This meets every directed cycle, and uses at most $b+q-1$ marks since a name with two internal positions also occurs at a selected terminal. The transpose argument with outdegrees uses at most $l+q-1$ marks. Take the smaller option.

When $q=1$ and one of $b,l$ vanishes, the graph has indegree or outdegree bounded by one, so every cycle gives a kernel vector on the corresponding side. If acyclic, solve the positive words from sinks, killing every letter. This proves the stated equivalence.

## Recovering the registrations

Keep $\alpha,\gamma,\delta$. The first two take at most $4^{2n}$ choices. Mark the subset $E=Y^{-1}R$ and the names chosen in the previous paragraph by bitmaps. Supply the registrations of just those chosen $\alpha$ cycles, meaning the $\gamma$ cycle mapping to each one and the cyclic phase. If there are $h$ marks, the source subset, bijection and phases cost at most $K^n h!$.

For any outstanding name $j$ the endpoint $z$ and start $\delta^{-1}z$ of its selected path are known. From the start follow installed arrows until reaching a site in $E$ or until a necessary arrow is unavailable. In the first case the arrow at the reached site must land at $z$. This installs the entire registration of $j$ since $Y\gamma=\alpha Y$.

This rule needs no schedule in the record. Each installation agrees with the original. If any name remains, take a sink in the acyclic graph on the remaining names. Every arrow arriving at a strictly internal position on this path is already installed. Therefore at least one installation is available. Once all registrations are known, so is $Y$. This proves (1).

## A sharper count when the registrations are small

The marks can be exchanged for *any* directed feedback vertex set. Furthermore, if $h_d$ marks have $\alpha$ size $d$, the factorial in the decoding argument can be replaced by $\prod_d h_d!$ since every registration respects size. Both estimates hold even when the row lengths are unbounded and the installed paths have arbitrary depth. An exponential bound on all registrations would require an additional argument in the presence of many independent directed cycles with several internal arrivals and departures.

[Checks of the first returns, binary bound and recovery with hidden arrows](verify_moving_site_return_decoder.py)
