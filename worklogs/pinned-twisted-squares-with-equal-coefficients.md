# Pinning a twisted square with equal coefficients

Use the [two-shore embedding](a-full-masked-successor-already-carries-the-universal-square.md) with common full order $l$, prefixes $Y,Z\le l$, and $D^2=Y D Z$. In the notation there take $g=l$ and $J=gD=lD$, and select all second-shore sites together with the first-shore sites in $M$.

**Theorem.** For $Y=Z$, on $n$ names, there are at most $C^n$ simultaneous classes satisfying the masked numerical tests with finite square group. The number of cycles of the common coefficient and the order of $D$ are unrestricted.

## Which arrows can be pinned

With the original generators $x_j$, for $Dj\notin M$ the equation remains $x_jx_{Dj}=x_{Zj}$. For $Dj\in M$ replace it by $x_{Dj}=1$. The first-shore site corresponding to $Dj$ gives this pin instead of identifying the second-shore letter at $j$ with $x_{Dj}^{-1}$. Every second-shore letter can be eliminated from its unchanged second-shore equation. This gives the stated rows with no extra generators.

Set $W=Yl^{-1}$, $T=DZ^{-1}D^{-1}l^{-1}=D^{-1}W$ and $q=\operatorname{ret}_T(M^c)$ fixing $M$. The general masked return formula specializes to

$$ |DZ^{-1}|+|Dq|=n-|M|+h-1,\qquad h=\#\{T\text{-cycles wholly in }M\}. $$

Indeed the two inner permutations are $X^2$ on the first shore, equal to $T$, and the return $Y_{\rm mask}$ preserving both shores, equal to the identity on the first and to $ZD^{-1}J$ on the second. The first-shore mask is $M$ and the entire second shore is selected. The two distance contributions are $|Dq|$ and $|DZ^{-1}|$, with $n-|M|$ internal cycles from unselected first-shore sites and $h$ more from the other permutation.

Since $Y=D(DZ^{-1})D^{-1}$ is a prefix of $l$, $|DZ^{-1}|+|DT|=n-1$. Also $|Tq^{-1}|=|M|-h$, by calculating on each $T$-cycle. The masked equality is thus equivalent to

$$ H=D Tq^{-1}D^{-1}\le W. $$

In particular $H(Di)=Wi$ for every $i\in M$. In the named $l$ order it costs exponentially many choices to record $Y,Z,M,H$, the last permutation being a prefix on each $W$-cycle. These records determine $D$ on $M$.

## Removing pin values from a modular flow

Write $s=Y=Z$, $b=D$, $a=sb$. Then $a^2=b^3=z$ commutes with $a,b$. On any joint orbit, $z$ has one common fibre size $d$ since every group element intertwines its cycles. The action on its $m$ fibres has $\bar a^2=\bar b^3=1$, $\bar s=\bar a\bar b^{-1}$. We prove the rotation pair $(\bar a,\bar b^{-1})$ must be planar.

On those $m$ names choose rational values $y_i$ summing to zero on every $\bar a$-cycle and every $\bar b$-cycle. Their dimension is $m-c(\bar a)-c(\bar b)+1$: after changing signs on one shore these are the edge flows of the connected bipartite incidence graph. Giving $\bar a$ and $\bar b$ the same step value $y_i$ at source $i$ and leaving $\bar s$ bare respects $\bar a=\bar s\bar b$, $\bar a^2=\bar b^3=1$, and hence $\bar b^2=\bar s\bar b\bar s$. The potential differences $y_i=p_{\bar b i}-p_i$ for $\bar s$-constant $p$ form a subspace of dimension $c(\bar s)-1$ by transitivity. The excess is

$$       m+2-c(\bar a)-c(\bar b)-c(\bar s)=2g. $$

If $g>0$, choose a flow outside this subspace. Pull it back to the fine names on the orbit and use zero on the other orbits. The unmasked equations hold additively because they hold on the quotient. The pullback cannot be a potential difference for a fine $s$-constant potential: averaging that potential over each $z$-fibre would give the excluded coarse potential. Its sum along each fine $b$-cycle is zero because that cycle projects to a repeated coarse one.

Adding a potential difference $p_{bi}-p_i$ with $p$ constant on $s$-cycles preserves the unmasked equations. Such a change can kill every value at $i\in M$. Indeed each arrow $i\to bi$ lies within one $W$-cycle by $H(bi)=Wi$. The incidence graph of $s$-cycles and $W$-cycles is a tree: the product $s^{-1}W=l^{-1}$ is full and $|s|+|W|=n-1$. In particular the sites in one $W$-cycle belong to distinct $s$-cycles. Within a single $W$ vertex the selected arrows of $b$ form disjoint paths and whole $b$-cycles, allowing fixed loops and double edges. The assigned values sum to zero around every circuit. Thus they can be integrated on the adjacent $s$ vertices. Root the incidence tree at an $s$ vertex. At each new $W$ vertex at most one adjacent $s$ vertex already has a potential; choose the constants on its path and circuit components to extend it. The resulting adjusted flow is still nonzero and satisfies every retained row and pin. This contradicts finiteness and proves planarity.

## Counting rooted registrations

Fix the named $l$ order and record $s,M,H$, in at most $4^n 2^n 4^n=32^n$ ways. Using $D i=H^{-1}Wi$ on $M$, form the components of $s$ together with these partial arrows, allowing traversal in either direction. They are exactly the full $(s,D)$ orbits. Otherwise choose an integer potential $p$ constant and distinct on the known components. Its difference $p_{Di}-p_i$ satisfies the original equations because $s$ preserves $p$ and $D^2=sDs$. It vanishes on $M$ and is nonzero on some site, contradicting finiteness.

On a named component of size $N$, there are at most $2^N$ choices of $d$ and thus $m=N/d$. The number of anonymous planar connected rotation pairs on $m$ edges is at most $128^m$. For an explicit overcount choose a rooted plane spanning tree on $t$ edges in at most $4^t$ ways; allocate the residual half-edges into its ordered corners in at most $2^{2m}$ ways and pair them noncrossingly in at most $4^{m-t}$ ways. Summing over $t$ and allowing the original root dart and the bipartition gives at most $4m^2 16^m\le128^m$. This records the coarse pair $(\bar a,\bar b^{-1})$.

Identify each fibre with $\mathbb Z/d$ using its central action and any starting sheet. Commutation with $z$ means the two lifts $a,b$ take each fibre to its prescribed target by a translation. The $2m$ translations cost $d^{2m}\le4^N$ and determine the anonymous fine pair, allowing redundant choices. Record its subset corresponding to $M$ in at most $2^N$ ways and choose the preimage of the least named site in at most $N\le2^N$ ways. Following the known $s$ and partial $D$ arrows in both directions identifies the whole component uniquely.

Multiplying over components gives at most $4096^n$ choices beyond $s,M,H$. Thus $2^{17n}$ bounds the total number of named $(s,D,M)$ records at fixed $l$, and also bounds the simultaneous classes with varying full $l$. If the outer rotation $\alpha$ of the embedding is retained, finiteness and its genus equality require it to maximize the [two first-return cycle sums](masked-successor-returns-in-the-double-matching-mother.md#exact-remaining-distance). A maximizing permutation on the $2n$ inner names is specified by a shortest-product factor, costing at most $4^{2n}$. The corresponding bound is $2^{21n}$.

[Verification of zero- and one-cost pins and rational flow survival on a nontrivial central lift](verify_pinned_modular_squares.py)
