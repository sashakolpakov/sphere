# Compressing arbitrary free-product actions to four ports per active endpoint

Use the [matching mother](fifteen-roles-for-all-free-product-matching-returns.md)
$$
       \langle u,j\mid j^2=1\rangle,\qquad
       u,\ j,\ q=[juj,u]
$$
where the three displayed words are filled at their based first returns. Write $R$ for the resulting point-stabilizer quotient of a transitive action $U,J$. The permutation $UJ$ may have any cycle type.

On the cycles of $U$ form the connected graph with one edge per transposition of $J$, incident to the cycles of its two ends. Choose **any** spanning tree $T$, using the same letter for its matching. Let $F$ be the matching of the remaining
$$
                   r=|J|+1-\kappa(U)
$$
edges, with $\kappa$ denoting cycle count. The circular order $E=UT$ is full since each tree edge joins distinct cycles. In this order $T$ is noncrossing, since multiplying $E$ by the same edges in any order has to split on every step. Mark the $2r$ ends of $F$ in the $E$ order and number them from one of these marks.

**Compression theorem.** For $r>0$ there is another action on at most $54r-13$ sites with the same ordered active ends, the same matching $F$ and the same group $R$. In fact the same replacement works simultaneously for *all* matchings on those active sites, with equality of the reduced words up to cyclic start, inversion, repetition and empty words. No bound on the original degree is needed.

In particular, let $L_r$ count the distinct numerical matchings on $2r$ positions obtained by this prescription from **any degree** with $R=1$. Then
$$
                   L_r\le 2r\cdot360\sum_{2r\le n\le54r-13}
                                    2^{\lfloor n/2\rfloor} S_{15n}.       \tag{1}
$$

Indeed mark the subset $T$ of $J$ and the first active end in the compressed action. This recovers $E=UT$ and hence the numerical active matching. Use the bound $360 S_{15n}$ for unrooted passing actions at degree $n$. The proof keeps the order on active ends. It makes no claim to recover the discarded tree decorations.

Conversely a marked action of degree $n$ is given up to simultaneous conjugacy by a bitmap of its active ends, a noncrossing partial matching on the other sites in $E$ order, and the active matching. At $r=0$ the noncrossing matching alone suffices. The first two data cost $C^n$ possibilities in total. By the [nine-role inverse from the flag mother](fifteen-roles-for-all-free-product-matching-returns.md), this proves
$$
   \limsup_N \frac{\log S_N}{N}=\infty
       \quad\Longleftrightarrow\quad
   \limsup_r \frac{\log(1+L_r)}r=\infty .
$$
The same equivalence holds for the *maximum* count at a single fixed choice of static data for each $r$. After compression there are only exponentially many such choices in $r$.

## Reading the full group

Use the $E$ order. Conversely, any noncrossing partial matching $T$ avoiding the active sites and any perfect matching $F$ on them give
$$
             U=ET,\qquad J=TF,\qquad D=UJ=EF .
$$
The $T$ edges join all $U$ cycles, since $UT=E$ is full, and form a tree by noncrossing. Set their labels to one. The $u,j$ returns allow us to set all $U$ arrows to one as well. Indeed retaining all but one arrow per $U$ cycle together with one arrow per tree edge gives a spanning tree of the Schreier graph. The letters left are $x_i$ on the active $J$ steps out of $i$, with $x_{Fi}=x_i^{-1}$.

In labelled permutations
$$
               Q=J D^2 J D^{-2}=J\, (E F E) J (E F E)^{-1}.
$$
Here $E$ is unlabelled, $F$ has the active letters and $F$ commutes with $J$ even with these labels. The two involutions on the right have inverse labels on opposite steps and trivial fixed-site labels. An alternating circuit gives one return word up to inversion and cyclic start. An alternating path gives only a backtracking word.

Use four ports per site in cyclic order $A,D',B,C$. Pair $D'_i$ to $A_{Ei}$ and $B_i$ to $C_{Ei}$ with unlabelled wires. At each inactive site join $C_i$ to $D'_i$. For each transposition of $T$ join its two $A$ ports and its two $B$ ports. Leave these ports open at every inactive site fixed by $T$.

At an active site $i$ put the four directed steps
$$
            A_i\to A_{Fi},\quad B_i\to B_{Fi},\quad
            C_i\to D'_{Fi},\quad D'_i\to C_{Fi},
$$
each with label $x_i$. Their reverses are the steps at $Fi$. These are exactly the expanded alternating walks. The $A$ edge is the first $J$, the $B$ edge the central $J$, and the two wires and intervening step from $B_i$ to $A_{EFEi}$ implement $EFE$. Reverse traversal uses the inverse of $x_{Fi}$. Thus suppressing every unlabelled wire path to its endpoints, dropping paths with only one active end as open there and ignoring paths with no active end, leaves a partial matching $M$ of the $8r$ active ports. The relators are the words on its alternating circuits with the four directed steps above.

For example, make a graph on active sites using only $M$, ignoring the four port types. Triviality of $R$ forces $F$ to preserve its components. To see this, take an integer potential $w$ constant on each component and set $x_i=w_i-w_{Fi}$. Every circuit sum telescopes. A pair crossing components would give a map onto $\mathbb Z$.

## A finite list of interval operations

Cut the $E$ circle between sites and parse the linear noncrossing partial matching $T$. An interval has four external ports, numbered $0,1,2,3$ in clockwise order from upper left. Its state retains just the partial matching of external ports and active terminals reached by wire paths. Use the following operations.

* An empty interval pairs $0,1$ and $2,3$. A single inactive fixed site pairs $3,1$ only. A single active site connects the four external ports in order to its terminals $A,D',B,C$.
* Concatenation connects ports $1,2$ of the first interval to $0,3$ of the second respectively. The output keeps ports $0$ of the first, $1,2$ of the second, and $3$ of the first, in that order.
* Wrapping an interval in a $T$ pair rotates its boundary, with new ports $0,1,2,3$ connected to old ports $1,2,3,0$ respectively. This follows by tracing the $A,A$ and $B,B$ wires of the pair and the two $C,D'$ wires. It costs two new sites.

Suppress internal paths after each operation. These rules suffice because the first site is either unpaired in $T$ or belongs to a pair enclosing a subinterval and followed by a suffix. Finally join the two sides of the interval by $0,1$ and $2,3$. This gives $M$.

## The size bound

A subexpression with no active site has just four external ports. A subexpression with one placeholder, with no active sites outside the placeholder, has eight ports when the four terminals of the placeholder are included. In either case the partial matching is a complete state for substitution. Two expressions with the same state connect any surrounding or inserted wires in exactly the same way. The only discarded closed walks have no letters.

There are nine attainable states with no active site, each of cost at most four. There are 589 attainable states with one placeholder, each of cost at most thirteen excluding the placeholder. Here is a finite recurrence for these bounds, implemented in the [checker](verify_four_port_matching_grammar.py).

1. Initialize the first table with the empty interval and the inactive singleton at costs zero and one. Close under rotation and concatenation, using cost plus two and sum of costs respectively, taking the minimum at each state until unchanged.
2. Initialize the second table with the placeholder at zero. Close under rotation and concatenation on either side by any first-table entry. The numbers of states at minimum costs zero through thirteen are
$$
                    1,2,6,14,29,58,87,108,108,90,47,28,9,2 .
$$

Every update constructs an expression. Conversely at termination induction on any expression bounds its table cost by its actual cost. Finiteness follows from the finite state sets and strictly decreasing nonnegative integer costs upon improvement.

In the original expression with $2r$ active leaves, retain only the leaves and the binary branch points having two active descendants in distinct children. There are $4r-1$ retained nodes. On the way up from each node to its next branch point, or to the root, all remaining operations form a one-placeholder expression. Replace it by a minimum-cost representative. This preserves the order of the active leaves and all port connections. The new number of sites is at most
$$
                      2r+13(4r-1)=54r-13,
$$
as asserted. The checker additionally compares the formal noncommuting return words in the original and reduced descriptions on 5,543 marked matchings.
