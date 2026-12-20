# Cutting either child at arbitrary time steps in the crossing test

Use the [permutation crossing test](free-products-at-the-crossings-of-a-permutation-and-its-inverse.md)
for the six returns of the free mother. Two permutations on disjoint
consecutive intervals of values may be interleaved in **any** way
that preserves each child's time order. Cuts can be descending,
can have nonconsecutive values at their ends, and can split a step
created by an earlier interleaving. Either child can come first or
last.

There is a free change of coordinates with the following property.
For the price on vertical triples, **every uncut step keeps its
three words**. At the new joins the price uses two endpoint
gauges per site, the time words of the removed steps and one
new generator. The
formulas give a sufficient price on permutations. They do not
bound the lengths of the endpoint gauges after many interleavings.

## Orientations

For a permutation $t$ on an interval, orient the edge between
neighbours in time from its smaller to its larger **value**.
Write $x$ for its word in this orientation. The free basis used
in the crossing test is
$$
              z_i=x_{\{t_i,t_{i+1}\}}^{\operatorname{sign}(t_{i+1}-t_i)} .
$$
For the value edge from $k$ to $k+1$, start at the position of
$k$ and walk through time to the position of $k+1$. On each step
straddling the threshold $k$ multiply the word of the step on
the **left**, using $x$ going up in value and $x^{-1}$ going down.
All other steps contribute one. Denote the result by $y_k$.
Thus $y_k$ is $q_k$ of (1) there if $k$ occurs first and $q_k^{-1}$
otherwise. A singleton has empty lists of both kinds of edges.

Index the two gauges $\alpha,\beta$ by value. We use the equations
$$
     \beta_k=\alpha_{k+1}y_k,\qquad
     \alpha_{t_1}=\beta_{t_1}=1.                                  \tag{1}
$$
At a time edge with smaller value $u$ and larger value $v$, write
the vertical triple in the orientation $u\to v$ as
$$
       \big(\alpha_v\alpha_u^{-1},\,
                    \alpha_v x\beta_u^{-1},\,
                    \beta_v\beta_u^{-1}\big).                    \tag{2}
$$
For a descending step in time invert each entry separately. This
is (6) of the crossing test with its two outside gauges denoted
by $\alpha,\beta$. The sum of the three reduced lengths over all
steps is $T$.

## One basis for the interleaving

Call the lower and higher children $L,H$, with combined size $m$.
Both are nonempty. Split
the prescribed interleaving into maximal runs of the same child.
An interior run separates two sites that were consecutive in the
other child. Their old time edge is called the cut of this run.
Each removed edge occurs in this way exactly once.

Give each run $R$ a multiplier $g_R$.

* At the first run set $g_R=1$, and at the last take one fresh
  generator.
* At an interior $H$ run use the oriented $x$ of its cut in $L$.
* At an interior $L$ run use the inverse of the oriented $x$ of
  its cut in $H$.

Write $A(u)=g_R$ for $u$ in a low run and $B(v)=g_R$ for $v$
in a high run. In the formulas below $u<v$ are the ends of the
edge in question. Use the following rule for time edges.
$$
\begin{array}{c|c}
  \text{ends} & x' \\\hline
  u,v\in L & x A(u)^{-1}\\
  u,v\in H & B(v)x\\
  u\in L,\ v\in H & B(v) A(u)^{-1}
\end{array}                                                       \tag{3}
$$
Only uncut time edges use the first two lines. The two endpoints
there lie in the same run.

These new time words form a free basis if the two child time
bases together with the fresh generator form one. Indeed, read
the switch words in time order, inverting the oriented word on
a descent. Each is $g_{\rm next}g_{\rm previous}^{-1}$. Starting
at one recovers all multipliers, hence the removed child edges
and the fresh generator. The first two lines then recover every
uncut child edge. This is a two-sided inverse on free words.

**The same three lines hold for the value words** $y'$ in place
of $x'$, using $y$ in place of $x$. Here endpoints of a value
edge within a child may be in different runs. Only the lower
endpoint matters in $L$ and only the higher endpoint in $H$.

For the proof take a threshold $k$ in $L$ below its maximum.
Give each low site $a$ a multiplier $M_a=A(a)$ if $a\le k$
and $M_a=1$ otherwise. For a step $a\to b$ of $L$ let $w$
be its old contribution to this threshold, including the
possibility $w=1$. In the parent, the contribution of the
corresponding whole stretch is
$$
                           M_b w M_a^{-1}.                       \tag{4}
$$
For an uncut step this follows from (3). For a cut, let $B$ be
the multiplier of the intervening high run. All steps strictly
inside that run contribute one. The first switch contributes
$B A(a)^{-1}$ if $a\le k$, and the last contributes
$A(b) B^{-1}$ if $b\le k$. An omitted switch contributes one.
When both contribute the product is $A(b)A(a)^{-1}$. When just
one contributes, $B$ is exactly the old oriented cut label,
giving (4) for either direction.

At a threshold in $H$ take $M_a=B(a)$ above the threshold
and one otherwise. Through an intervening low run with
multiplier $A$, the first switch contributes $A B(a)^{-1}$
if the starting site is above the threshold, and the last
contributes $B(b)A^{-1}$ if the ending site is above it.
Now the old oriented cut has label $A^{-1}$. This proves (4)
again. Reversing a stretch inverts its product, so the calculation
also holds when walking backwards in time. The intermediate
multipliers telescope from $k$ to $k+1$. Finally at the threshold
between the children all and only the switches contribute.
Telescoping gives $B(\min H) A(\max L)^{-1}$ in either time order.

For the direct price $B_{\rm dir}=\sum|x|+\sum|y|$, with all lengths
in a common basis, this proves
$$
 B_{\rm dir}(t)\le
 B_{\rm dir}(L)+B_{\rm dir}(H)+2\sum_R \#R\, |g_R|.              \tag{5}
$$
Indeed the multiplier of a run of size $a$ appears on $a-1$
uncut time edges and on $a$ value edges counting the middle one.
An exterior run contributes on one switch. An interior run
contributes on two, but its cut of length $|g_R|$ has been
removed.

## Charging just the new joins

Use child gauges satisfying (1) with
$\beta_{\max L}=\alpha_{\min H}=1$. These entries are unused by
the child value equations. One may pin both external entries
$\alpha_{\min},\beta_{\max}$ in every child and keep them pinned
under recursion. This is a choice of witnesses and need not be
optimal. Put
$$
 \begin{array}{c|cc}
      &\alpha'_i&\beta'_i\\\hline
   i\in L &\alpha_i&\beta_i A(i)^{-1}\\
   i\in H &\alpha_i B(i)^{-1}&\beta_i
 \end{array} .                                                    \tag{6}
$$
The value version of (3) proves (1) at each internal threshold.
At the middle threshold the two pins give (1) as well. The
first time site stays pinned because the first multiplier is
one.

Inserting (6) in (2) cancels every multiplier at an uncut step,
also on a descent. At a join between $\ell\in L$ and $h\in H$
the oriented triple is
$$
 \left(
    \alpha_h B(h)^{-1}\alpha_\ell^{-1},\,
    \alpha_h\beta_\ell^{-1},\,
    \beta_h A(\ell)\beta_\ell^{-1}
 \right).                                                        \tag{7}
$$
Thus the exact price of this witness is the sum of the two
child prices, less the prices of all cut time edges, plus the
three lengths in (7) for each join. There is no run size in
this calculation. The child gauges and the fresh generator
can all be measured in one common basis, including after
changing that basis. Starting with singleton children and
merging recursively gives valid witnesses in rank $m-1$ for
any binary splitting of the value interval.

At a fixed binary splitting the final permutation recovers
each interleaving by restriction to the corresponding interval.
Hence unbounded logarithmic count per unit of $m+T$ under this
rule would suffice by the [rank reduction](free-products-at-the-crossings-of-a-permutation-and-its-inverse.md#only-the-crossing-generators-need-be-independent).
The additive rule by itself does not supply such a count.

## Comparison with the single-use pairs

For the [sparse shuffles](ancestor-products-for-sparse-shuffles-in-the-free-mother.md)
write the runs $L_0,H_0,\ldots,L_k,H_k$. Set
$A|_{L_j}=W_j$, $B|_{H_j}=V_jP$ with $W_0=V_0=1$.
These high multipliers and the noninitial low multipliers are
independent in the local alphabet, by reading $P=B|_{H_0}$
first. The two switch types in (3) are precisely
$V_j P W_j^{-1}$ and $V_j P W_{j+1}^{-1}$.

To see the remaining formulas with the same normalization,
assign the temporary low cut words $V_j P$ and the temporary
high cut words $P W_{j+1}^{-1}$. Before applying (3), left
multiply **every** oriented high time word by $P^{-1}$.
This also left multiplies every oriented high value word
by $P^{-1}$. Indeed a threshold walk from the lower value
to the higher has alternating crossing signs beginning and
ending positive, so the internal factors cancel. This change
leaves the required high cut words $W_{j+1}^{-1}$ and makes
the multiplier on uncut high words in (3) simply $V_j$
when expressed in the original labels. Since the temporary
edges there connect consecutive values at consecutive times,
their labels affect just their own value words. The two cut
value words become $V_j P W_j^{-1}$ and
$V_{j+1} P W_{j+1}^{-1}$, as in the sparse construction.
No normalization by $P$ is needed for the general rule.

[Checks of arbitrary shuffles, inverse substitutions, successive cuts and the sparse normalization](verify_arbitrary_cut_shuffles.py)
