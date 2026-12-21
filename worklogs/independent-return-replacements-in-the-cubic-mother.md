# Independent return replacements in the cubic mother

Use the [numerical twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md) on $m$ names, composing rightmost first. Thus
$$
      K^2=YKZ,\quad
      \langle Y,Z\rangle\ \text{transitive},\quad
      c(Y)+c(Z)+c(Y^{-1}Z)=m+2 .
$$
Take any $H$ on a shortest transposition path from $Z$ to $Y$ and write $P=HK$. Keep the numerical square unchanged. For **any subset** $S$ of the fixed sites of $P$ use the following group instead of the original filled stabilizer:
$$
 \left\langle x_i\ \middle|\
       x_j x_{Kj}=x_{Zj}\quad(Zj\notin S),\qquad x_i=1\quad(i\in S)
 \right\rangle .                                                   \tag{1}
$$
In particular a replacement deletes the old equation at $Z^{-1}i$. It does not just adjoin a relation.

**Theorem.** The number of simultaneous conjugacy classes of $(Y,Z,K,H,S)$ giving trivial (1) is at most
$$
                               C^m \sum_{12m\le j\le15m}S_{4j}.                        \tag{2}
$$
The estimate applies even when the original cubic group has unbounded binary rank. For fixed $Y,Z$ the price for counting named solutions is at most $m$ by transitivity. Thus any superexponential count of repairable numerical roots suffices, even if every original group in the count is nontrivial. The untreated case $S=\varnothing$ already contains the universal test.

## A return on each cycle

More generally, at every $P$ cycle $C$ choose any relatively prime integers $a_C,b_C$. Give site $i$ a further letter $d_i$. Require
$$
 \begin{aligned}
    d_{Zj} x_j x_{Kj} &= x_{Zj},\\
    d_{Pi} &= x_i^{-1}d_i x_i,\\
    d_i^{a_C}\left(x_i x_{Pi}\cdots x_{P^{|C|-1}i}\right)^{b_C}&=1
                           \qquad(i\text{ one site of }C).
 \end{aligned}                                                     \tag{3}
$$
The first two rows apply everywhere. The full cycle of the second equation says that the two elements in the third commute. Write $w=\sum_C (|a_C|+|C||b_C|)$. The count including these choices and requiring triviality of (3) is at most
$$
                             C_0^{m+w} \sum_{12m+w\le j\le14m+w} S_{4j}.                 \tag{4}
$$
For (1) choose $(1,0)$ everywhere except on $S$, where we choose $(0,1)$. At an exceptional singleton the third row kills $x_i$, the second becomes redundant and the first at $Z^{-1}i$ just defines $d_i$. Here $w=c(P)\le m$.

## Three sets of names in the free mother

Use the [commuting extension](two-conjugate-pairs-and-the-orbits-of-a-commuting-extension.md) in $F(t,p,q)$ with first returns of $t,p,q,pt,qt,qp^{-1}$. Put
$$
                R=Z^{-1},\qquad D=KR,\qquad K D K^{-1}=Y .
$$
On $3m$ names $+i,-i,s_i$, take $X$ exchanging the first two copies pointwise and fixing the last. Take $B=R\oplus R\oplus P$. These commute. Use coefficients $A,L$ so that $B=AXL$, as follows:
$$
 \begin{array}{lll}
 L(+i)=+Di,& L(-i)=s_i,&L(s_i)=-i,\\
 A(+i)=s_{Pi}, & A(-i)=+K^{-1}i, & A(s_i)=-Ri.
 \end{array}
$$
To check transitivity, the $L$ edges between the last two copies and the $A$ edges from positive names identify $+i,s_{Pi},-Pi$. On these classes the remaining edges give $D,P^{-1}RP,K^{-1}P$. Relabelling by $K$ gives $Y,H^{-1} R H,H$ and hence transitivity. The cycle counts are
$$
 \begin{aligned}
 c(L)&=m+c(Y),\\
 c(A)&=c(K^{-1}RP)=c(Z^{-1}H),\\
 c(L^{-1}A)&=c(R)+c(D^{-1}K^{-1}P)=c(Z)+c(Y^{-1}H).
 \end{aligned}
$$
For the last line the $s$ names give $R$, while the positive names return via the negative ones. The sum is $3m+2$ by the geodesic condition.

Use the primitive vector $(2,0)$ on every joint orbit of the first two copies. Thus the $X$ labels on $+i,-i$ are $x_i^{-1},x_i$ respectively. On $s_i$ use the label $d_i$. The $B$ labels are the $X$ labels at the $L$ successors. Commutation at $+i$ reads
$$
               x_i^{-1}d_i=x_{Di}^{-1}x_{Ri}^{-1}.
$$
With $j=Ri$ this is exactly the first row of (3). The negative site gives the same equation. At $s_i$ commutation gives the second row. The stabilizer lattice on its orbit is $\mathbb Z\times |C|\mathbb Z$, so $(a_C,|C|b_C)$ is primitive and gives the last row. The total vector cost is $2c(R)+w$.

The commuting extension recovers these permutations and vectors. Mark the three types. The $X,L$ pairs recover the identifications between the copies. Read $R,P,D$ from $B,L$ and then $K=D R^{-1}, Z=R^{-1}, Y=KDK^{-1}, H=PK^{-1}$. The marks cost at most $3^{3m}$. Thus the transfer gives $48m+8c(Z)+4w$ tetrahedra with at most exponential multiplicity. Since $c(Z)\le m$ this proves (4). Summing by size over the allowed $w=c(P)$ gives (2).

The proof also permits disconnected $\langle Y,Z\rangle$ if $\langle Y,Z,H\rangle$ is transitive and
$$
                c(Y)+c(Z)+c(Z^{-1}H)+c(Y^{-1}H)=2m+2 .
$$
These hypotheses replace both the coefficient and geodesic requirements. In that version fixing all three coefficients still costs at most $m$ for the names.

## Exact pin locations at order three

Suppose $K^3=1$. Write $T=ZK$, so $YK=T^{-1}$ and $P$ is on a shortest path between $T$ and $T^{-1}$. Every choice of at most one site in each **odd** cycle of $T$, and no other sites, is available for $S$. Indeed $T^{-1}P$ must be a prefix of $T^{-2}$. Fixing $i$ under $P$ requires the arrow $i\mapsto T^{-1}i$ there. On an even cycle these names are in different cycles of $T^{-2}$. On an odd cycle of length $2l+1>1$ the arrow advances $l+1$ places in the $T^{-2}$ order. Two such chords with distinct ends cross. If consecutive they advance $2l+2$ places altogether, violating the induced cyclic order. Conversely use the transposition of the two names for each chosen nonsingleton cycle and the identity elsewhere. Singletons are automatic.

For the full test (3), one obstruction survives **all** choices. Give each even $T$ cycle its own additive variable changing sign at each step and take zero on odd cycles. Write $x_i$ for these values. Require only
$$
                         x_i+x_{Ki}+x_{K^2 i}=0 .
$$
These assignments solve (3) with $d_i=0$ additively. Indeed the first equations reindex to $x_{Ti}=x_{Ki}+x_{K^2i}$. On an even cycle $T^{-1}P$ preserves parity, so $P$ reverses it and every $P$ product sums to zero. In particular the number of even cycles must be strictly smaller than $c(K)$ on a pass, since over the rationals the rows, one per $K$ cycle, have a dependency by summing with weights $|C|/3$.

## Linear rank repaired at fixed coefficients

Fix $Y=Z$ equal to the full numerical cycle on $3q$ names for $q\ge1$. Take $K$ a product of $q$ triples with $T=ZK$ an involution. These conditions imply the numerical square and force $H=Z$. Make the graph with one vertex per triple and one edge for each transposition of $T$, leaving its fixed sites as loose slots. This graph is connected since $Z=TK^{-1}$. The previous obstruction shows it must be a tree for any pass of (3). Indeed for $e$ edges it gives at least $e-q+1$ independent rational characters.

Conversely, on a tree the original group has binary abelian dimension exactly $q+1$, and the replacements (1) work **exactly when at least $q+1$ of the $q+2$ loose slots are pinned**.

To verify the dimension, the original binary equations say
$$
                    x_i+x_{Ti}=x_i+x_{Ki}+x_{K^2i}.
$$
Both sides are then constant, the left on $T$ cycles and the right on triples, hence globally by connectivity. A loose slot makes the constant zero. There is one letter per edge and loose slot with one sum per vertex. The $q$ sums are independent, since the edges force equal coefficients in a dependence and a loose slot forces coefficient zero. This gives $(q-1)+(q+2)-q=q+1$. Changing one row can remove at most one binary dimension.

For sufficiency first pin all loose slots. At each paired slot the actual group equation
$$
                         x_{Ti}=x_{Ki}x_{K^2i}
$$
propagates trivial values along the tree. More precisely remove the edge at $i$ and induct on the size of the component containing $i$. The other two values are either pinned or known by the same argument from smaller components. This kills all directed edge values. With one loose slot unpinned, propagate toward its vertex first. The equation there kills that last letter by the two arriving values, and propagation finishes as before.

At this fixed $Y,Z$ the number of distinct numerical $K$ admitting the repair is precisely
$$
                    \frac{3q}{q+2}\operatorname{Cat}(q).
$$
To see this, distinguish a loose slot in an abstract tree. The cyclic orders of the triples now give an ordered full binary tree with $q$ internal vertices, by taking the distinguished slot as the parent at the root. Conversely each such ordered tree gives $K,T$ up to renaming. The permutation $TK^{-1}$ is full since the $q-1$ edges successively join separate cycles. The distinguished slot eliminates all automorphisms by propagation. There are $3q$ ways to number by the prescribed cycle. Forgetting the distinguished slot divides the count by $q+2$.

This repairs an unbounded number of independent characters with the same numerical root retained. The tree count grows exponentially. A superexponential application requires a larger family of numerical roots for which (1) or (3) still kills the group.

[Verification of the coset tables, signed equations, pin locations and binary ranks](verify_cubic_return_replacements.py)
