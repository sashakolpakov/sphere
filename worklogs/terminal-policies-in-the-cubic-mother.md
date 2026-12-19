# Reusing local joins in the cubic mother

Use the [cubic port model](linear-decoder-for-cubic-parity-pruning.md).
There are $2g$ sites with three named ports each. Links match the
ports and are given. An unknown matching of sites has a bijection
of ports across each pair, giving three **crossings** per pair.
Columns are alternating circuits of links and crossings. Over
$\mathbb F_2$ let $M$ have rows indexed by site pairs, columns by
circuits, and entries counting crossings modulo two. Keep the three
raw occurrences at each pair, including repetitions.

For example the fixed links for $Y,Z$ and a solution of $K^2=YKZ$
give columns $e_i+e_{Ki}+e_{Zi}$ on the $g$ arrows of $K$. This is
the transpose of the [triangle matrix](triangle-completions-in-the-cubic-mother.md).
Triviality of the native presentation requires full binary rank.
All counts here are for fixed links.

## Terminal policies

A policy chooses at each row a **terminal** occurrence and joins
the other two ports locally at each of its two sites. It may also
leave the row blank, blocking all its ports. Send the choices in
site order, without identifying the matched sites. Installing a pair
replaces all its local rules by the true crossings.

For a fixed policy and current set of missing pairs, form a graph on
the original columns. Each nonblank missing pair gives one edge
joining its two bypassed columns and puts one mark on its terminal
column. Forbid all columns at blank missing pairs. Call a union of
components **allowed** if it avoids the forbidden columns. In the
indicator $w$ of such a union, the bypassed bits agree at each
nonblank missing pair, and the terminal bit there equals $(Mw)_i$.
All three bits at a blank missing pair are zero.

A **private terminal** occurs when an allowed component carries
exactly one mark. Its pair can be installed. Indeed the links of
that component are closed under all installed crossings and under
all missing bypasses. Its two free ends are the two terminals of
that pair. Following the fixed link from either terminal and
continuing by the current local rules reaches the other terminal.
This still works after any other true pairs have been installed.
The same union of whole input circuits is allowed, even if the
component has split. No bound on its length is needed.

### A decoder using only changes of terminal partners

Suppose $s$ pairs are supplied as seeds and the remaining pairs
can be installed successively by private terminals using $k$
policies. Write $A$ for the number of nonblank row-policy entries.
The number of matchings with this property, for fixed $g,k,s$ and
an upper bound $A$, is at most
$$
                 s!\, 2^{O(g+\min\{kg,A\log(2+k)\})}.        \tag{1}
$$
One can also send each site's list of choices up to its last
nonblank policy in order, using the sum of these list lengths in
place of the minimum. All logarithms in record costs have base two.

Supply seed sites, their matching and all port bijections in
$\log(s!)+O(g)$ bits, using $(2s-1)!!\le 2^s s!$. Encode policies
by a full table, lists of nonblank indices, or initial segments
including blanks, with an end flag for each list. No circuits,
row order or successful policy numbers need be sent.

At every state the receiver can compute a partial matching on
missing sites for each policy. Start from each terminal, and follow
links and transitions until reaching a terminal or a blocked port.
Keep only terminal-to-terminal paths. For each policy and pair
of sites joined by such a path for the first time, read a bit
saying whether they really are mates. Process these new contacts
in fixed order, remember the answers, and install the first true
pair available. Recompute and repeat. With true answers this
never stalls. The first still missing pair in a witnessing order
has a private-terminal path, by persistence under other installations.

For each policy count appearances of edges in this partial matching
over the entire run, including the initial edges. Every appearance
eventually has a disappearance, since no sites remain at the end.
A blank row on installation can only create edges in that policy.
No previous terminal-to-terminal path could use its blocked ports.
Installation of a nonblank row destroys at most six paths, since
a destroyed path must meet a changed port. Thus at most $6A$
bits of answers are needed, even if one change creates edges under
many policies. This proves (1).

## Two sufficient conditions

**Small average frontier.** Let $M$ be square nonsingular. Order
its rows $1,\ldots,g$. Write
$$
 b_t=t-\#\{\text{columns with all occurrences strictly before }t\}.
$$
For a bound $B$ on $\sum_t b_t$, allowing any such order, the
count is at most $2^{O(g+B)}$.

Start with $M^{-1}e_i$ for target $i$. Expand each word on the
three raw slots per row. In increasing order of $i$, add previously
reduced words to clear its last occupied slot whenever that slot
is already a last slot. Order the slots by row and then arbitrarily
within a row. Each addition decreases the last slot. The syndrome
on rows $i,\ldots,g$ remains a unit at $i$. Let $t_i\ge i$ be the
last occupied row of the reduced word.

At $t$, the intervals $[i,t_i]$ covering $t$ have independent
restrictions of their words to slots in rows $t,\ldots,g$, by
distinct last slots. They belong to the restrictions of the span
of the first $t$ inverse words. Its dimension after restriction is
$b_t$. Indeed the kernel consists exactly of words on columns wholly
before $t$, all of which have syndrome supported before $t$.
Thus the sum of interval lengths is at most $B$.

Colour intervals in decreasing order of length, using the smallest
positive colour absent from already coloured overlapping intervals.
Use one policy per colour. At row $j$ of interval $[i,t_i]$, choose
the single occupied slot as terminal for a singleton, any slot
for three occupied slots, and the unoccupied slot for two. Leave
the rule blank for no occupied slots. Outside its intervals leave
that policy blank. In increasing row order the word for $i$ is
allowed and its only missing terminal mark is at $i$.

At $j$ the maximum colour of intervals covering $j$ is at most
the number of intervals covering $j$ after each is expanded by
its own length on both sides. In fact each smaller colour that
blocked the maximum came from a longer or equally long interval
intersecting the chosen one. Its expansion contains $j$. Summing
these maxima over $j$ costs at most $3B$. Initial-segment records
at both sites now prove the bound, without an order record.

**Dense inverse.** Let $P$ be a cyclic shift of order $g=3q+1$,
$q\ge1$, and $M=I+P+P^{-1}$. For target $i$ take the word with
ones where the forward distance from $i$ is $0$ or $1$ modulo
three, measuring distances in $[0,g-1]$. This gives three ones
at row $i$ and two at every other row. These are the inverse
columns and have weight $2q+1$. Use three policies, for residues
$r$ of $i$. In the linear order $0,\ldots,g-1$, policy $r$ at
row $j$ chooses respectively $j-1,j+1,j$ as terminal column
for $j-r$ congruent to $0,1,2$ modulo three. For $j>i$ this
selects the zero, including at the cyclic wrap. For $j=i$ every
slot is occupied. This gives (1) with three policies and no seeds.

## Combining policies at a step

For each target in an installation order after the seeds, allow
one union $w_p$ per policy $p$, possibly empty, allowed at that
step. Require that $M\sum_p w_p$ restricts on the missing rows
to the unit at the target. Charge the step
$$
 c=\sum_p \#\{\text{marked missing rows in }w_p\},
$$
and write $C$ for a bound on the sum of the charges. The count is
at most
$$
                 s!\, 2^{O(g+kg+C\log(2+k))}.                 \tag{2}
$$
In particular a bounded number of policies with linear total
charge suffices. The charge counts terminal visits, irrespective
of the length of a path between two terminals.

Take the union $H$ of all current partial matchings of terminals,
retaining policy labels. Each selected union of circuits yields
a matching on its selected terminals, by the same path argument.
Together these selected edges number $c$ and have odd degrees
precisely at the two sites of the target. Those sites are therefore
at distance at most $c$ in $H$. Installing additional pairs
preserves the permitted unions, removes marks and keeps this
distance bound for the target.

Send the charge at both sites of each nonseed pair in unary.
In an ideal run take the first missing site whose true mate is
within its charge radius in $H$. There is always such a site by
the preceding paragraph applied to the earliest missing target.
For radius $r\ge1$ put a conflict between two distinct true pairs
of that charge if any of their sites are at distance at most $r$
at any state of this run. Use a proper colour of each pair on
both its sites. The receiver can now take the first missing site
having another site of equal charge and colour within its radius.
This follows the ideal run by induction.

There are $O(kg)$ edge insertions and deletions over all of $H$
by the disappearance argument. A ball of radius $r$ has at most
$(1+k)^r$ sites. A new conflict after a change has a path using
some newly present edge, with both ends within $r$ of that edge.
Thus for $N_r$ pairs of charge $r$ there are at most
$O(kg(1+k)^{2r})$ conflicts, including those at the initial state.
Greedy positive integer colours use at most one plus each vertex
degree. Encoding each integer by its binary length in unary and
its digits, concavity bounds the total colour cost by
$$
 O\left(\sum_{r:N_r>0}N_r
     \left(r\log(2+k)+\log(g/N_r)\right)\right).
$$
The entropy term is $O(g+C)$, since
$x\log(g/x)\le rx+O(g2^{-r})$. This proves (2).

## Why binary rank alone does not supply these certificates

There are transitive charts with nonsingular $M=I+K+Z$ on
arbitrarily many names for which **every** certificate of the
preceding form with $o(g)$ seeds satisfies
$$
                         A(C+g)=\Omega(g^3).                    \tag{3}
$$
Here $C$ counts total terminal visits. For this obstruction even
allow policies to change in the course of the installation order.
Count in $A$ their initial nonblank entries plus all subsequent
changes of individual rules at missing rows. A new policy starts
blank. Installing a row is free. This relaxation is for the lower
bound on certificate costs only. The decoders above use fixed
rules. In particular for private terminals $A=\Omega(g^2)$,
even with adaptive edits and arbitrary sparse lists. This is a limitation of this certificate. The
examples below are binary nonsingular. No claim is made that
their nonabelian presentations are trivial, or that the choices
of $Y,Z$ are common across the examples.

### Two properties of cubic incidence matrices

For a set $U$ of rows put
$$
        V_U=\{w\in\mathbb F_2^g:\operatorname{supp}(Mw)\subseteq U\}.
$$
There are constants $\lambda,\eta>0$, with $\eta<\lambda/4$,
and connected nonsingular cubic incidence matrices for which the
following hold uniformly for $|U|\le\eta g$.

1. The words of $V_U$ of weight less than $\lambda g$ form a
   subspace $L_U$ with
   $\dim L_U\le (19/24)|U|+o(g)$.
2. Two disjointly supported words in $V_U$ cannot both have
   weight at least $\lambda g/2$.

First prove the properties with a random pairing of the $3g$
column slots to the $3g$ row slots, three slots per vertex.
They will persist under the particular $O(\log g)$ switches used
below.

For some small fixed $\alpha>0$, with probability tending to one
every $t\le\alpha g$ columns touch at least $1.9t$ distinct rows
before cancellations. Indeed for $r=\lfloor1.9t\rfloor$ the union
bound at $t$ is at most
$$
 \binom gt\binom gr(r/g)^{3t}\le [D(t/g)^{0.1}]^t
$$
for an absolute $D$. Split the sum at $\sqrt g$ and take $\alpha$
small. Only $o(g)$ rows have repeated neighbours with high
probability, by bounded expected count. Hence the set $N(T)$
of rows with a nonzero binary entry on $T$ has size at least
$1.9|T|-o(g)$ for $|T|\le\alpha g$, also after $O(\log g)$
changes of rows.

Take $\lambda=\alpha/4$ and $\eta$ sufficiently small. For any
union $T$ of supports of words of $V_U$, every row of $N(T)$
outside $U$ has at least two nonzero entries on $T$. Otherwise
a word meeting the unique entry violates the syndrome condition.
Consequently whenever $|T|\le\alpha g$,
$$
       3|T|\ge 2|N(T)|-|U|,\qquad |T|\le (5/4)|U|+o(g).
$$
Add supports of light words (weight below $\lambda g$) one at
a time. The bound keeps their union below $\lambda g$, so the
next addition stays within the expansion range. In particular
all their sums are light. The restriction to columns $T$ and rows
outside $U$ has rank at least $(|N(T)|-|U|)/3$, since a column
basis must cover all nonzero rows. Subtracting this rank from
$|T|$ proves property 1.

For property 2 colour columns by $0,a,b$ in $\mathbb F_2^2$,
with $a,b$ independent, using $a,b$ on the two disjoint words.
Let $p$ be the distribution of the colour of one uniformly
sampled slot. For each empirical distribution $q$ of
ordered triples at rows, the expected number of such colourings
is at most
$$
             (g+1)^{O(1)}2^{g(H(q)-2H(p))}.
$$
Indeed there are at most $2^{gH(p)}$ column colourings of the
type and $2^{gH(q)}$ row strings of the triple type. All strings
with the specified $3g$ slot totals are equiprobable, and their
number is $2^{3gH(p)}$ up to polynomial factors by the multinomial
formula.

If every row triple sums to zero, write $X_1,X_2,X_3$ for its
coordinates under $q$. Any two determine the third. Thus
$$
 H(q)=\tfrac13\sum_{i<j} H(X_i,X_j)
       \le\tfrac23\sum_i H(X_i)\le 2H(p).
$$
Equality requires identical marginals and pairwise independence.
This is impossible when $p_a,p_b\ge\lambda/2$, since an $a,b$
pair would need the unavailable third colour $a+b$. Compactness
and continuity give a uniform negative gap even with a sufficiently
small fraction $2\eta$ of nonzero row sums. There are only
polynomially many types. Thus with high probability the claimed
exclusion holds, allowing $\eta g$ exceptional rows even after
$O(\log g)$ row changes.

### Ensuring a nonsingular transitive chart

The same entropy calculation with the two colours $0,1$ and no
exceptional rows gives $\mathbb E|\ker M|\le(g+1)^{O(1)}$, using
only the weak inequality. Thus with high probability the
nullity is $O(\log g)$. The original bipartite graph is also
connected with high probability. An isolated part with $t$
vertices on either side has union bound
$\binom gt^2/\binom{3g}{3t}\le 1/\binom gt$,
summable to $o(1)$ for $1\le t\le g/2$.

When singular choose nonzero left and right kernel vectors $y,x$.
Neither is constant since both degrees are odd. Among raw edges
$(i,j)$ the labels $(y_i,x_j)$ take both values on each axis, so
two edges differ on both axes. Swap the column ends of such edges
$(i,j),(i',j')$. This adds $uv^T$ with $u=e_i+e_{i'}$ and
$v=e_j+e_{j'}$. As $y^Tu=v^Tx=1$, the new kernel is exactly
$\ker M\cap v^\perp$, reducing nullity by one.

These switches can create only $O(\log g)$ components. In each
component one can find an edge $(i,j)$ with $(M^{-1})_{ji}=1$,
by the diagonal of $MM^{-1}$. Swap two such edges in different
components. This joins the components, because a regular cubic
bipartite multigraph has no bridge (the degree difference of
the two parts on one side of a bridge would be $\pm1$ and a
multiple of three). The update preserves invertibility, since
$v^TM^{-1}u=1+1=0$ over $\mathbb F_2$. All repairs together change
only $O(\log g)$ rows.

Finally a regular bipartite multigraph decomposes into perfect
matchings by Hall's theorem and deletion. Use the first to label
both sides alike, giving $M=I+K+Z$ in column convention.
Connectivity gives transitivity of $\langle K,Z\rangle$. Taking
$Y=K^2Z^{-1}K^{-1}$ realizes the required permutation equation.

### The cost obstruction

Let $S$ be the first $\lfloor\eta g/4\rfloor$ installed rows,
including all seeds first. For each nonseed target $i\in S$
let $z_i=\sum_p w_{ip}$ be its aggregate witness. These words
lie in $V_S$ and are independent, since the syndrome of each
has a unit at its target and zeros on later rows. By property 1
there are $r=\Omega(g)$ of them independent modulo $L_S$.
At least half of this list have charge at most $2C/r$.

Choose
$$
 t=\left\lfloor\min\{r/2,\,\eta g r/(8(C+g))\}\right\rfloor
$$
such cheap targets. Enlarge $S$ to $U$ by including every missing
row marked in any of their selected unions at its step. Thus
$|U|\le\eta g/2$ and every individual word $w_{ip}$ of these
targets lies in $V_U$. Since $L_U\cap V_S=L_S$, their aggregates
are still independent modulo $L_U$.

Split each policy's chronology into runs by starting a new run
after each $\lfloor\eta g/2\rfloor$ individual edits. One can
serialize simultaneous edits, querying only after all are done.
Let $D$ be the rows edited in one run. For two words $u,v$ of
this policy selected in the run, the pointwise product $uv$
lies in $V_{U\cup D}$. At each row outside $U\cup D$, missing
throughout these steps, both slot patterns are zero or the same
bypass pair. Their intersection is even.

Now $uv,u+uv,v+uv$ are disjoint words of $V_{U\cup D}$ and
$|U\cup D|\le\eta g$. At most one has weight at least
$\lambda g/2$ by property 2. If $u,v$ are both nonlight then
$uv$ must be that word, since each of $u,v$ is a sum of two
of the three. So $u+v$ is light and lies in $V_U$, hence belongs
to $L_U$. Each run contributes at most one dimension modulo $L_U$.

At least $t$ runs consequently have a nonlight word. Such a word
occupies at least $\lambda g$ rows, by cubic degrees on both
sides. Outside $S$ every occupied row must have a nonblank
entry in that policy at that time. Each policy contributing
a nonlight word therefore costs at least $\lambda g-|S|$
initial entries and edits combined. Also the total number of
runs beyond the first per policy is at most
$A/\lfloor\eta g/2\rfloor$. It follows that $t=O(A/g)$.
Since $A\ge g-s$ (every target needs a terminal), the floor in
the definition of $t$ gives $g^2/(C+g)=O(t+1)=O(A/g)$.
This proves (3).

[Checks of the decoder, frontier reduction, switches and product argument](verify_cubic_terminal_policies.py)
