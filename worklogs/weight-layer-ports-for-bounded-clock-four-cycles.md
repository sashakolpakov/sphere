# Linear weight grading and the two-register clock source

The two-token [bounded-clock source](bounded-clock-flows-on-a-fixed-ribbon-surface.md#two-tokens-per-colour-and-independent-commuting-squares) can be normalized to optional four-cycles in two fixed registers. Every four-cycle preserves Hamming weight. One middle weight already has factorial-order multiplicity. Moreover, grouping all binary addresses by weight, with their exact numerical order retained within each weight, has a prepared permutation port of **linear size**. Thus passing between the full source and its independent weight layers introduces no logarithmic sorting factor.

This does not price the variable permutations within a layer. No subentropy sphere host or superexponential sphere count is inferred.

## Fixed coordinates for the two registers

Use the source convention $H=2^{d+1}$, with the least significant bit named $x_0$. Before the three-stage block starting at $j=1,4,7,\ldots$, the zero-correction flow has two types of movable slot on a wire with $x_0=0$:

* Its parked slot has baseline original colour $P_x=x$.
* If $x_j=1$, its front traveller slot has baseline original colour
  \[
  T_j(x)=2(x\bmod 2^j)+1+
       \bigl(x-(x\bmod 2^{j+1})\bigr).
  \tag{1}
  \]

The second formula inverts the cyclic transport of the initial leading one through the first $j$ bits. The parked register consists of even original addresses. These traveller slots have original addresses congruent to one modulo four; the other odd addresses are unaffected by all optional squares.

Let $o$ have zeros in positions $j,j+1,j+2,j+3$, with $o_0=0$, and fix all its other bits. The optional square gives the following normalized four slots:

\[
 a=o+5\,2^j,\quad
 b=T_j(o+3\,2^j),\quad
 c=T_j(o+9\,2^j),\quad
 e=o+10\,2^j.                         \tag{2}
\]

In terms of the current occupants $G$ of these fixed slots, the update is

\[
 (G(a),G(b),G(c),G(e))
       \longmapsto (G(b),G(c),G(e),G(a)).          \tag{3}
\]

Start with $G=\mathrm{id}$, perform these updates in increasing block order, and omit an update when its square bit is zero. Supports within one block are disjoint. If $\sigma$ is the output list of the entire zero-correction flow, then the actual output list is exactly $G\circ\sigma$. This follows by conjugating each block's four-entry table by the preceding baseline transport. It applies to arbitrary earlier corrections: $P,T$ label fixed baseline slots, not the actual colours currently occupying them.

There is a short digit description. Write $p=x/2$ for the parked register and $t=(T-1)/4$ for the traveller register. At position $j-1$, the two parked addresses have four-bit patterns $5,10$, and the two traveller addresses have three-bit patterns $1,4$. Their lower and upper outside strings agree, after deleting the carry position. The starts $j-1$ are multiples of three. This is a fixed two-register network; no variable reindexing has been introduced.

All four colours in (2) have the same Hamming weight. In the reduced coordinates this is the equality $|p|=|t|+1$. Put

\[
 N_w=\binom{d+1}{w},\qquad
 S_w=\left\lfloor\frac{d-1}{3}\right\rfloor
          \binom{d-4}{w-2},                       \tag{4}
\]

where an out-of-range binomial is zero. There are exactly $S_w$ independent square bits in weight $w$. Indeed, the four local bits have weight two, bit zero is fixed at zero, and the remaining $d-4$ bits are free. The full inverse proves that all $2^{S_w}$ resulting permutations on these $N_w$ slots are distinct, even with every other weight fixed to its baseline.

For a middle weight, $w=\lfloor(d+1)/2\rfloor$,

\[
 \frac{\binom{d-4}{w-2}}{\binom{d+1}{w}}
       =\frac1{32}+O(1/d),\qquad
 S_w=\left(\frac d{96}+O(1)\right)N_w.
\]

Since $\log_2 N_w=d-O(\log d)$, this is factorial-order multiplicity on a single weight layer. It is a count of distinct permutations, without an estimate for their individual material ports.

### Layers near either end

The exact density of independent bits is

\[
 \frac{S_w}{N_w}
 =\left\lfloor\frac{d-1}{3}\right\rfloor
   \frac{(w)_2(d+1-w)_3}{(d+1)_5},                \tag{7}
\]

where $(x)_a=x(x-1)\cdots(x-a+1)$. For $w=o(d)$ this is
$(1+o(1))w(w-1)/(3d)$. Hence this source needs $w\gg\sqrt d$ for an unbounded bit count per terminal at that end. For $u=d+1-w=o(d)$ the corresponding expression is
$(1+o(1))u(u-1)(u-2)/(3d^2)$: the present orientation needs $u\gg d^{2/3}$ at the other end. Complementing every bit gives the reflected source and exchanges these two estimates.

The full fixed adjacent-swap graph in weight $w$ has exactly

\[
 E_w=d\binom{d-1}{w-1}
     =N_w\,\frac{w(d+1-w)}{d+1}
\]

edges. This records a possible scaffold size, not a supplied registered port: its terminal order must still be realized. Neither this edge count nor (7) provides a new cheaper port near an end. In particular, the fixed small-weight layers do not retain the requested growing entropy per terminal.

## A linear prepared port for stable weight grading

Let $P_r$ send the $2^r$ binary words from numerical order to the order

\[
                 (\text{Hamming weight},\text{numerical value}).
\]

There are prepared ports for $P_r$ of size $O(2^r)$. Use the [relative transpose and direct-sum shells](rectangular-permutation-products-in-sphere-tangles.md#the-relative-construction) and [whole-port variable-width cabling](prepared-strands-for-composition-and-cabling.md). Both input and output diameters remain specified. A reflected port supplies the inverse at the same cost.

Split the word into a high part of length $a=\lfloor r/2\rfloor$ and a low part of length $b=r-a$. Write $L_i=\binom ai$ and $R_j=\binom bj$.

1. Apply $P_a$ to the high-word packets, and apply $P_b$ independently within every low-word row by repeated whole-port cabling. This costs $T_a+T_b+O(2^r)$, where $T_r$ denotes the prepared cost.
2. For each high weight $i$, transpose the array of its $L_i$ high words against the $b+1$ low-weight groups. The cell at low weight $j$ is cabled by $R_j$. The aggregate coarse count is $2^a(b+1)\le2^r$, and the total fine width is $2^r$. The list now consists of packets $(i,j)$, each internally ordered by numerical high word and then numerical low word.
3. Reorder the $(a+1)(b+1)$ packets by $(i+j,i)$. A generic port on these polynomially many coarse sites, cabled by $L_iR_j$, costs $O(2^r+r^2\log(r+2))$.
4. Within every total weight $w$, apply the inverse high-word grading port $P_a^{-1}$. Its packet at high word $x$ has width $R_{w-|x|}$. The same width accompanies this same labelled high word at both ends. Zero widths may be omitted. After this inverse, high words are numerical, and the low words in every surviving packet were already numerical. Thus the order inside total weight $w$ is exactly the requested numerical order.

The last step costs $(r+1)T_a+O(2^r+(r+1)2^a)$. The additional coarse empty slots are included here; they are not assumed free. Consequently

\[
 T_r\le (r+2)T_{\lfloor r/2\rfloor}
              +T_{\lceil r/2\rceil}+C2^r.         \tag{5}
\]

The polynomial terms are absorbed into the absolute constant $C$. For all sufficiently large $r$, $(r+3)2^{\lceil r/2\rceil}\le 2^{r-1}$. Strong induction, increasing the constant for the finitely many smaller widths, proves $T_r=O(2^r)$. The proof prices the repeated large rows by cabling completed ports, rather than copying a port for every row.

Routing independently checked the relative packet registration: the final inverse-grading widths are attached to the same high-word labels at both ends, so no additional permutation between packets is being supplied for free.

## Consequence for actual port costs

Write $\widehat t_m$ for prepared size in the fixed two-bank chart. For any weight-preserving permutation $G$ of $H=2^{d+1}$ addresses, let $G_w$ denote its restriction, numbered in increasing numerical order within that weight. The grading port, disjoint supplied prepared ports for the $G_w$, and the inverse grading port give

\[
              \widehat t_H(G)\le C H+\sum_w \widehat t_{N_w}(G_w).   \tag{6}
\]

Prepared composition gives coefficient one on the supplied port sizes. Composing with the clock's fixed linear-size baseline port gives the same bound for its original terminal permutation. All three operations have actual relative end charts.

Equation (6) removes a potential weight-sorting cost. It does not reduce the cost of independent choices *within* a weight layer. A cheaper realization of a sufficiently large part of the family (4) remains the positive target.

The [independent verifier](verify_clock_weight_normalization.py) compares (2)–(3) to the literal stack flow, checks (4), and checks the exact stable grading orders. It tests combinatorial identities, not tetrahedral meshes.
