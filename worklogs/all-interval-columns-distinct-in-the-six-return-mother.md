# All interval columns distinct in the six-return mother

The case with **every orbit a singleton and every position
moving** in the [interval swap test](interval-swaps-and-the-involution-on-unanchored-orbits.md)
captures the full growth question for the arbitrary-order gap
equations. The two recorded rotations can both be fixed to the
identity. The unknown on their orbits is now a fixed-point-free
involution. The construction preserves the matching up to an
exponential mark cost. It uses the same free mother $F(t,p,q)$
with returns $t,p,q,pt,qt,qp^{-1}$.

Let $J(b)$ count matchings on ordered positions having no fixed
positions, admitting the swap test with budget at most $b$ in
which **all** token columns are nonzero and pairwise distinct.
The budget counts positions plus total word length. Let $C(m,L)$
be the [gap count](short-active-words-and-exact-gap-equations-in-the-mother.md#a-separate-order-on-the-pairs-and-a-shorter-transfer).
For an absolute $c$,
$$
 \begin{split}
 C(m,L)&\le 2^{4m} J(500(m+L)),\\
 J(b)&\le\sum_{1\le m\le b/2} C(m,2b)
                  \le c^b\sum_{1\le j\le 6b} S_{4j}.             \tag{1}
 \end{split}
$$
The second line follows from the swap transfer. We prove the
first. The construction in particular shows that exponential
counts for the systems with no undetermined orbits cannot by
themselves bound all gap solutions.

## Connecting the incidence graph

Use the swap presentation with one moving position per old
endpoint, carrying $v_t$. Leave a word $U_t$ in the gap from
$t$ to $t+1$, fixed throughout. Initially take on each gap
pair $y=A,x=1$, with a fixed $A^{-1}$ just before the left
position as in the reverse swap transfer. The step reads
$(l,r]$. Exterior fixed words may be omitted. The sum $T$ of
the moving and fixed lengths is at most $2L$.

Make a bipartite graph with vertices $R_i,L_i$ per pair.
Write $i(t)$ for the pair containing position $t$. From
$R_{i(t)}$ to $L_{i(t+1)}$ draw an edge for the gap, including
the cyclic last gap. This two-regular multigraph has at most
$m$ components. We will make it connected.

Whenever consecutive gap edges are on different circuits one
can join them at their shared **array position** $t$. Replace
that occurrence of pair $i$ by three positions of types
$D,i,D$ for a new pair $D$. The old edges
$$
                  R_a L_i,\quad R_i L_b
$$
are replaced by two paths
$$
           R_a L_D R_i,\qquad L_i R_D L_b .
$$
This joins the two circuits. Select the positions in advance
by taking a spanning tree on the original circuits with one
possible connection for each change of circuit along the
cyclic gap list. In executing these choices, each original
gap still has an edge at the boundary between the corresponding
sites, even if its other end was changed. The tree choices
therefore always join different current circuits.

For a selected position with word $v$, the three initial
moving words are $v^{-1},v,z$ with a fresh letter $z$.
Use fixed $z^{-1}$ before the triple and fixed $v$ after it.
Perform the new swaps first, each reading $[l,r)$ with product
$v^{-1}v$. Afterwards the fixed and extra words cancel on each
side of the original position separately. Later readings are
unchanged, even at their ends. The fresh column for each new
pair preserves binary independence. This adds $2|v|+2$ per
selected position. With $a$ pairs now and $d=2a$ moving positions,
$$
                    m\le a\le 2m-1,\qquad T\le 4L+2m .
$$
Concatenate fixed words within each gap and omit exterior ones.
Deleting the cyclic last edge from the connected graph gives a
tree on $2a$ vertices.

## A local substitution

The following nine positions are numbered from zero. Prescribe
arbitrary words $P,V,S$ and take two new letters $u,w$. In
order put
$$
\begin{array}{c|l}
0&P w u^{-1} V^{-1}\\
1&V\\
2&w^{-1} V u w^{-1} P^{-1}\\
3&w^{-1} V S\\
4&S^{-1} V^{-1} w u^{-1}\\
5&u\\
6&P\\
7&w\\
8&u^{-1} V^{-1} w u w^{-1} V S .
\end{array}
$$
Make four swaps in the order
$$
              (2,5],\qquad(3,8],\qquad[0,6),\qquad(4,7].
$$
Each displayed reading is one. To check by substitution the
initial token indices in the four readings are respectively
$$
          345,\quad 42678,\quad 015842,\quad 207 .
$$
The resulting token order is $6,1,5,8,7,2,0,4,3$. Its prefix
before position 1 reads $P$, position 1 still reads $V$,
and its suffix reads $S$. The four binary pair sums in the
formal letters are
$$
              P+V,\quad w+V,\quad w+u+V,\quad S+V+u.
$$
Thus by invertible row operations they become
$P+V,S+V,u,w+V$. With the first test in the low bit, the
nine token columns restricted to these four steps are
$$
                        12,4,14,1,7,5,2,10,6 .
$$
All are nonzero and distinct.

## Fitting all blocks at once

Use a separate nine-position block for each moving position
$t$, with private $u_t,w_t$. Use fresh $\alpha_i,\beta_i$ per
pair and $W_0,\ldots,W_d$ for the gaps and two ends. Set
$U_0=1$. For $i=i(t)$ prescribe
$$
  P_t=W_{t-1}^{-1}U_{t-1}\alpha_i^{-1},\qquad
  V_t=\alpha_i v_t\beta_i,\qquad S_t=\beta_i^{-1}W_t .
$$
Use **no fixed positions**. First perform the four local
swaps in every block. Then perform the $a$ prescribed swaps
between position 1 of the corresponding blocks. The blocks
now read $P_t,V_t,S_t$ with only the middle token moving.
As the two end letters of $V_t$ are shared by its pair, this
description remains true with $v_t$ replaced by the current
word after every exchange.

Indeed $S_t P_{t+1}=\beta_{i(t)}^{-1} U_t
\alpha_{i(t+1)}^{-1}$. A reading $[l,r)$ therefore gives
the old reading conjugated by $\alpha_i$, and $(l,r]$ gives
it conjugated by $\beta_i^{-1}$. Both are one. The local
columns distinguish all tokens even across different blocks,
since their nonzero local bits use disjoint sets of steps.

It remains to check full rank. The original pairs at position
1 retain exactly their old binary sums. In the four local rows
per block, two rows have private pivots $u_t,w_t$ and can be
set aside. Project the two other rows $P_t+V_t,S_t+V_t$ onto
the new $W,\alpha,\beta$ coordinates. The results are
$$
                W_{t-1}+\beta_{i(t)},\qquad W_t+\alpha_{i(t)} .
$$
The exterior $W_0,W_d$ each have one occurrence. At each
interior $W_t$ the two coefficients in a dependence must
coincide, so the remaining test is independence of
$$
                 \alpha_{i(t)}+\beta_{i(t+1)}
                          \qquad (1\le t<d).
$$
These are the binary edge vectors of the tree above, with
$\alpha$ on the $R$ side. Deleting leaves proves independence.
The projection kills all old rows, which were already
independent. Thus all $9a$ pair sums are independent.

Each block has 27 formal letters, each replaced by a word of
length at most $3+|v_t|+|U_{t-1}|$. Counting the positions
gives budget at most $90d+27T\le500(m+L)$. Reading position
1 in every consecutive block recovers the $a$ pairs. Marking
the original positions among these $d\le4m$ positions recovers
the input matching. This proves (1).

[Formal words, graph connections, all readings and rank checks](verify_all_interval_columns.py)
