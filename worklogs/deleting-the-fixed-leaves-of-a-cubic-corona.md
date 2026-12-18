# First returns after deleting the fixed leaves of a cubic corona

Use the [cubic mother with two perfect matchings](perfect-matchings-and-the-cubic-commutator-mother.md). Its native words are the positive cycle systems of $T,UT,VT,UVT$. The incidence graph of the cycles of $U,V$ is obtained from a bipartite tree with $m$ edges by appending a leaf at each vertex. Write $r,s$ for the two old vertex counts, $p=2m+1$ and $r+s=m+1$. Let $A=\{a_v:1\le v\le s\}$ be the $U$-fixed leaves, one at each old $V$-vertex, and $H$ the other sites. Each old $V$-vertex has rotation

$$ (a_v,h_{v,1},\ldots,h_{v,e_v}),\qquad e_v\ge1. $$

The other $V$-cycles are singleton sites in $H$. The white corona condition gives exactly one element $q_v$ of $T(A)$ in each displayed star. Put $h_{v,0}=a_v$, $q_v=h_{v,k_v}$ and $T(a_v)=q_{\beta v}$. Write $F,G$ for the first returns of $T,VT$ to $H$ and $D=GF^{-1}$. The following statements need only the displayed star and image conditions, except where the tree or planarity is explicitly used.

**Component preservation.** Quotient the native group by the letters indexed by $A$. Removing those letters from every cycle gives the first returns, with a cycle inside $A$ contributing the empty word. Since $U$ fixes $A$ pointwise, the resulting positive cycle systems are exactly $F,UF,G,UG$, with $U$ now restricted to $H$. Let $b(i)$ be the orbit of $i$ under $\langle U,D\rangle$. For independent free generators $z_b$, the assignment

$$ y_i\longmapsto z_{b(i)}^{-1}z_{b(Fi)} $$

respects all four systems. Each successor of $i$ in these systems belongs to $b(Fi)$, so all four products telescope. If the native group has finite abelianization, applying the same formula with free abelian potentials gives $b(Fi)=b(i)$ for every $i$. Both $F$ and $G$ preserve each orbit. Under this condition the quotient group splits as the free product of its four-word presentations restricted to the respective orbits.

**The explicit permutation $D$.** Split each list $h_{v,1},\ldots,h_{v,e_v}$ into an initial interval of length $k_v$ and a final interval of length $e_v-k_v$. For each $\beta$-cycle, concatenate its nonempty initial intervals in reverse $\beta$ order into one $D$-cycle, and its nonempty final intervals in forward $\beta$ order into another. Keep the order within each interval and omit an entirely empty cycle. Each singleton $V$-site in $H$ stays fixed.

Indeed $w=T(h)$ ranges once over all sites outside $\{q_v\}$. From $w$ continue along the known arrows out of $A$ to the first $H$-site. Call the result $\phi(w)=Fh$. From $Vw$ continue using the arrows $a_v\mapsto Vq_{\beta v}$ up to $H$, giving $\psi(w)=Gh$. Thus $D=\psi\phi^{-1}$. At an interior step in either interval $D$ advances to the next site. At an initial interval end $q_v$, its $\phi$ preimage is $a_j$ for the preceding positive-$k$ index $j$ in the $\beta$-cycle. Its $\psi$ image is $h_{j,1}$. At a final interval end $h_{v,e_v}$ the $\phi$ preimage is that site, and its $\psi$ image is the first site of the next nonempty final interval. This proves that $F$, the $q_v$ and $\beta$ determine $T$, since $T(h)=\phi^{-1}(Fh)$.

**Mixed cycles.** Call a vertex interior when $0<k_v<e_v$. A $\beta$-cycle without an interior vertex that contains both $k_v=0$ and $k_v=e_v$ gives a character onto $\mathbb Z$ of the original group. On this cycle write $p_v=1$ for $k_v=e_v$ and $p_v=0$ for $k_v=0$. Set $y_{a_v}\mapsto p_{\beta v}-p_v$ and set all other letters to zero. For $T$ or $UT$ a segment on $A$ begins at a positive-$k$ index and ends just before the next such index. Its sum is zero. For $VT$ or $UVT$ use $k_v<e_v$ in place of $k_v>0$. An entire $A$-cycle would telescope as well. Some increment is one, and different mixed cycles have disjoint supports. Their number therefore bounds the free abelian rank from below.

In the finite-abelianization case the slot choices and $D$ consequently determine $\beta$ up to $2^s$ choices. The initial-arm cycles read the restriction of each cyclic order to indices with $k_v>0$ in reverse. The final-arm cycles read its restriction to indices with $k_v<e_v$ forwards. An order visible on both lists has an interior index in their intersection by the character above, so the two lists are paired uniquely. Between common indices the only choice is to interleave two already ordered strings. This costs at most one bit per exclusive index. A cycle visible on only one list is recovered directly.

**A component-sensitive counting bound.** Fix the black corona, the slots and $\beta$. Let $r_C$ count the $U|_H$-stars in each component of $\langle U|_H,D\rangle$. Then the number of successful registrations with those data is at most

$$ C_0^p\prod_C r_C! $$

for an absolute $C_0$. Indeed $(U,T)$ is a planar marginal of the native four-matchings table. Deleting each $U$-fixed site removes a pendant edge from its planar incidence map and gives the planar permutation pair $(U|_H,F)$, with the inherited rotation conventions. By component preservation it suffices to specify such a pair on each $C$. The rooted planar maps of total size $|C|$ and their marked components cost exponentially many possibilities. Matching their vertices of the $U$ class to the named $U$-stars costs at most $r_C!$, and matching origins costs at most the product of their degrees, which is at most $2^{|C|}$. This recovers all slots and thus $F$ on the named stars. The explicit inverse then recovers $T$.

Write $t$ for the number of interior slots and $b=s-c(\beta)$ for the transposition length. At $\beta=1$ the graph is a forest with $1+t$ components, obtained by splitting each of the $t$ old $V$-stars between its two nonempty intervals. Each joining transposition used to form $\beta$ identifies at most two pairs of interval vertices, so in general there are at least $1+t-2b$ components. There are at most $2^s s^b$ choices of $\beta$ of transposition length $b$ by increasing-site insertion into cycles, and at most $2^m$ choices of slots. Summing the component bound shows that for these $b,t$ the total on a fixed template is at most

$$ C_1^p\,s^b\, r^{\max(0,r-1-t+2b)}. $$

Here $\prod_C r_C!\le r^{r-\#C}$ since every component contains a $U$-star. In particular this sector has exponential inventory if $b=O(p/\log p)$ and $r-t=O(p/\log p)$. The canonical extensions of arbitrary previous tree actions fix every appended leaf and have $t=b=0$, so this sector does not include all canonical inputs when $r$ is linear.

The [permutation checker](verify_cubic_corona_first_returns.py) compares both first returns and their $D$-cycles, checks the deleted four rows, and tests the integral characters and component constraint directly against the original cycle rows.
