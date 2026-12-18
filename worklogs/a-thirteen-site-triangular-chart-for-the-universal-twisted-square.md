# A thirteen-site triangular chart contains the universal twisted square

Fix permutations $P,H$ of $n$ named indices. There are fixed permutations $s,B$ on $13n$ sites such that every solution
$$
 D^2=H^{-1}DP
$$
gives a different $U$ with $sUs=U^{-1}$ and $U^3=B^3=(U^{-1}B)^3=1$. The group of relative labels has the exact presentation
$$
                \langle x_i\ (1\le i\le n)\mid x_i x_{Di}=x_{Pi}\rangle .
$$
The two involutions $s$ and $B^{-1}sB$ form $n$ disjoint thirteen-vertex paths. In particular the input meets the shortest-product condition for $r=s B^{-1}s B s$ in the [second cubic transport](two-cubic-transports-over-the-same-split-coefficients.md). The fixed pure action $\langle s,B\rangle$ is transitive exactly when $\langle P,H\rangle$ is transitive.

Taking $H=Y^{-1}$ and $P=Z$ embeds the [universal pure twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md) into this relative subsystem. The embedding retains its unrestricted counting difficulty even though every triangular orbit has thirteen sites and every moved triple is exchanged with another triple. The additional clock, unrestricted labels, and final return of the seven-residue specialization are separate tests.

## Fixed arrows and the four triples

Use right actions on the thirteen residues. On copy indices, expressions such as $QP i$ mean $Q(P(i))$, with ordinary function composition. On $\mathbb F_{13}$ the two functions $b(t)=3t$ and $u(t)=9t+1$ have cycles
$$
\begin{aligned}
 b&=(0)(1\,3\,9)(2\,6\,5)(4\,12\,10)(7\,8\,11),\\
 u&=(0\,1\,10)(2\,6\,3)(4\,11\,9)(5\,7\,12)(8).
\end{aligned}
$$
Name the five $b$-cycles $0,1,2,3,4$ in displayed order, and the four $u$-triples $T_1,T_2,T_3,T_4$ in displayed order. Their $b$-cycle names, in order, are $(0,1,3),(2,2,1),(3,4,1),(2,4,3)$. The right product $u^{-1}b$ has formula $9t-9$ and one fixed site. The $\langle u,b\rangle$-action is transitive since their triples connect the five $b$-cycles. Thus every such triangular component has fixed counts $(1,1,1)$.

On the physical sites $(t,j)$ the permutation $B$ follows $b$ with the copy index unchanged. In the indicated directions the pairs of $s$ are
$$
  0\to4,\quad 1\to9,\quad 10\to11,\quad
  2\to5,\quad 6\to12,\quad 3\to7 .
$$
Use the transport $P$ on $1\to9$, $H$ on $2\to5$, and identity on the others. Each reverse arrow uses its inverse transport, and $s$ fixes every site of type $8$. On the residues the alternating path for $s,B^{-1}sB$ is
$$
                 8,\ 9,\ 1,\ 3,\ 7,\ 4,\ 0,\ 12,\ 6,\ 2,\ 5,\ 10,\ 11 .
$$
Each lifted vertex has the same neighbors by residue; starting at any lift of $8$ gives a directed reading of the entire path. Thus every component is such a path. Conjugating $r,s$ simultaneously by $s$ gives $B^{-1}sB,s$. Their transpositions consequently form a forest, hence concatenate to a shortest expression for $rs$. The condition $B X B^{-1}=s$ for $X=s^{-1}rs$ follows from the definition. With right action $A=srB=B^{-1}(sBs)B$ one has $B=rsA$ and $A^3=1$.

The four unit-transport pairs of $s$ connect the five $b$-cycles in a tree. The remaining two pairs are within types $1$ and $2$ and read $P$ and $H$. The unit tree lets one access both transports from every type, proving the transitivity assertion.

## Registering the copies

Set $Q=PD^{-1}$, so $D=Q^{-1}P$. For each of the five $b$-cycles let $E_a$ send a chart index to its physical index on that cycle. Use
$$
 E_1=1,\qquad E_4=Q^{-1},\qquad E_3=Q^{-1}P,\qquad
 E_2=Q^{-1}P Q,\qquad E_0=Q^{-1}P^2 .
$$
Give chart $i$ the sites $(t,E_a i)$ with $t$ in cycle $a$, and let $U$ act by $u$ on each chart. Hence the two cubing conditions on $U$ and $U^{-1}B$ hold. For $s$ to send $T_1$ in chart $i$ to the reversed $T_3$ in chart $P i$, its three arrow conditions are
$$
 E_0=E_3 P,\qquad P E_1=E_1 P,\qquad E_3=E_4 P .
$$
For $T_2$ in chart $i$ to go to the reversed $T_4$ in chart $Q i$, they are
$$
 H E_2=E_2 Q,\qquad E_2=E_3 Q,\qquad E_1=E_4 Q .
$$
The five equations other than $H E_2=E_2 Q$ are immediate. The last condition reads
$$
 H=Q^{-1}P Q P^{-1}Q=D Q D^{-1}=D P D^{-2},
$$
equivalent to the asserted square. This proves reflection on all sites. Conversely these correspondences with normalization $E_1=1$ force the five registrations and the square.

The map from $D$ to the physically named $U$ is injective. Starting at any type-$1$ $b$-cycle, its $\langle U,B\rangle$-orbit specifies the associated type-$4$ cycle, reading $E_4=Q^{-1}$ relative to $E_1=1$. Thus the index of each type-$4$ vertex is recoverable. In the transitive case, forgetting all physical labels on the triple $(s,B,U)$ loses at most $13n$ such readings for fixed $s,B$, by the centralizer bound for a transitive action.

## Ordered group equations

Let $v_{a,i}$ be the potential on $b$-cycle $a$ in chart $i$. Normalize $v_{2,i}=1$. The [triangular label lemma](triangular-orbits-of-the-second-cubic-transport.md#recovering-exact-labels-from-potentials) gives a bijection between labels in any group and normalized potentials for which $v_{ts}v_t^{-1}$ is constant on each $U$-triple. Indeed each chart has type $(1,1,1)$ and its $U$ singleton at residue $8$ is fixed by $s$. The potential of a $U$-arrow starting at $t$ is read as the label $v_t^{-1}v_{tU}$.

On $T_2$ in chart $i$ the three increments are
$$
       1,\quad v_{3,Qi},\quad v_{4,Qi}v_{1,i}^{-1}.
$$
Consequently $v_{3,i}=1$ and $v_{1,i}=v_{4,Qi}$. On $T_1$ in chart $i$ the increments now become
$$
     v_{0,i}^{-1},\quad v_{1,Pi}v_{1,i}^{-1},\quad v_{4,Pi}.
$$
The inverse pair of triples adds only their inverses. Writing $y_i=v_{4,i}$ eliminates $v_{0,i}=y_{Pi}^{-1}$, $v_{1,i}=y_{Qi}$, leaving exactly
$$
                     y_{Pi}\,y_{Qi}=y_{QP i}.
$$
Taking inverses and setting $x_i=y_{Qi}^{-1}$ gives $x_i x_{Di}=x_{Pi}$ since $QD=P$. Every substitution is invertible in the indicated presentation. In particular this identification is valid for noncommuting labels.

The [direct permutation and label check](verify_thirteen_site_cubic_transport.py) verifies the forest, paired triples, copy recovery and ordered substitutions against the physical actions.
