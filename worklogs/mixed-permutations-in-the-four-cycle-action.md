# Mixed permutations in the four-cycle action

In the [four-cycle tables](two-four-cycle-rotations-in-the-cubic-mother.md) of $\Lambda=S_3*_{C_2}S_3$ use $C_i=a_{\tau^{-1}i},D_i=b_{\tau^{-1}i}$ so that $U$ cycles through $A_i,B_i,C_i,D_i$. Take five permutations on $n$ indices, $\phi,\psi,\rho,\eta,\tau$. Set
$$
 X:\quad A_i\mapsto C_{\phi i},\quad C_i\mapsto A_{\psi i},
 \quad B_i\mapsto B_{\rho i},\quad D_i\mapsto D_{\eta i},
 \qquad V=XU^{-1}.
$$
All products act rightmost first. Put $v=\tau^{-1}\eta\tau$, $u=\tau^{-1}\rho\tau$. The complete four-cycle test uses only the following permutations on $n$ sites and one word per site.

| Permutation | Cycle count |
|---|---|
| $X$ | $c(\psi\phi)+c(\rho)+c(\eta)$ |
| $V$ | $c(\psi\eta)+c(\phi\rho)$ |
| $Z=V\nu=XK$ | $c(\psi v)+c(\phi u)$ |
| $Y=VW=XJ$ | $c(\psi\tau)+c(\phi\tau^{-1})+c(\rho v)$ |

Require $c(X)+c(V)=3n+2$, $c(Z)=c(V)$ and $c(Y)=c(X)$. Require transitivity of each list
$$
 (\phi,\psi,\rho,\eta),\qquad(\phi,\psi,u,v),\qquad
 (\psi\tau,\phi\tau^{-1},\tau^{-1}\eta,\tau\rho).
$$
With $t_i$ letters on the indices and one normalized to the identity, require triviality of the group with relations
$$
 t_i^{-1} t_{\psi v i} t_{v i}^{-1} t_{\psi\eta\tau i}
 t_{\psi\tau i}^{-1}t_{\rho\tau i}t_{\tau i}^{-1}t_{\phi i}=1 .   \tag{1}
$$

Indeed the counts are first returns on the indicated types. For connectivity collapse the $U$ cycles in $(X,U)$, the $K$ cycles in $(X,K)$, and the $W$ cycles in $(V,W)$ respectively, indexing each by its $A$ mark. The last cycle is $(A_i,D_{\tau i},C_i,B_{\tau^{-1}i})$. These are the two original transitivity tests and the necessary additional one from the [dual presentation](the-dual-words-and-the-fixed-involution-of-the-four-cycle-action.md). In its equations (4), $H_i=t_{\psi i}$, and $h_{Xb_i}=y_{v i}=t_{\psi v i}t_{v i}^{-1}t_{\psi\eta\tau i}$. Substitution gives (1) in the displayed order. These tests are necessary and sufficient.

## A cyclic quotient independent of the registration

Let $d$ be the gcd of all cycle lengths of $\rho$ and $\eta$. If $d>1$ then (1) maps onto $\mathbb Z/d$, for every $\tau$ meeting the numerical tests. To see this, write $P=\psi\eta$, $Q=\phi\rho$. The transitive factorization
$$
                  P^{-1}\cdot\psi\phi\cdot\rho\cdot Q^{-1}\cdot\eta=1
$$
has total transposition length $2n-2$ by the first cycle equality. Its factors generate the four original permutations because $P,Q,\rho,\eta$ suffice.

There is a function $t$ on the indices with increments $0,0,1,0,-1$ modulo $d$ under these five factors, respectively. Here is a direct argument. Draw the bipartite rotation system with one white vertex per index and one other vertex per factor cycle. Join each index to each of its five cycles. Rotate at the latter vertices by the factors and at white vertices in descending factor order. The product identity gives $n$ face cycles and the length equality gives Euler characteristic two. On edges at each factor vertex choose values increasing by its prescribed increment around that cycle. This is consistent by divisibility. Read each value from the factor vertex to the white vertex and its negative in reverse. The face sums vanish since each face takes one step through each factor and the five increments sum to zero. Integration on the connected plane pair gives vertex potentials, as in the [rotation-system lemma](two-plane-charts-for-unrestricted-dihedral-returns.md#recovery-of-potentials-on-a-rotation-system). The white potentials give $t$.

Thus $\psi,\rho$ increase $t$ by one, and $\phi,\eta$ decrease it by one. The four differences in (1), grouped as the $\phi$ term, the $\psi$ term at $v i$, the $\psi\eta$ versus $\psi$ term at $\tau i$, and the $\rho$ term at $\tau i$, sum to $-1+1-1+1=0$. Translation normalizes $t$ at any root. Its differences generate the cyclic group.

## Counting by the registration length

Write $|\pi|=n-c(\pi)$ and
$$
 2e=|\rho|+|v|-|\rho v|=|\psi\tau|+|\phi\tau^{-1}|-|\psi\phi|.
$$
This follows from $c(Y)=c(X)$. For fixed $e$ the inventory is at most
$$
                                C^n(2e)! .                         \tag{2}
$$
In particular $e=O(n/\log(2n))$ permits only exponential growth.

Indeed record the connected plane pair $(X,U^{-1})$ and the mark types, at exponential cost. This gives $\phi,\psi,\rho,\eta$ in common coordinates. Put $R=\psi\tau$, $S=\tau^{-1}\phi$, so $RS=\psi\phi$ is fixed. If $b$ counts orbits of $R,S$ and $2g$ is their total Euler deficit, then
$$
                       e=c(RS)-b+g .
$$
An ordered list of the abstract pairs on these orbits costs $C_0^n (2g)!$ by the [ordered graph estimate](six-occurrences-in-the-index-six-cubic-subgroup.md#using-the-cyclic-orders-at-the-joint-vertices), including compositions of sizes and deficits. To restore the labels, choose one distinguished product cycle per orbit, record the subset of their $b$ images among the fixed cycles of $\psi\phi$, and order the orbit list by those images. Register the remaining product cycles in at most $(e-g)!$ ways. The choice of an origin on each cycle costs at most $2^n$ in total. This recovers $R$ and hence $\tau$. Finally $(2g)!(e-g)!\le(2e)!$.

[Checks of the mixed formulas](verify_mixed_four_cycle_action.py) · [Repeated blocks and arbitrary transports](repeated-blocks-in-the-four-cycle-rotation.md)
