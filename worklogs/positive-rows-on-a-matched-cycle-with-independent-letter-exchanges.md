# Positive rows on a matched cycle with independent letter exchanges

Use the [positive presentation and direct finite lift](disjoint-supports-and-a-positive-three-letter-return.md).
Here is a lower-bound test in which the full group is known **before** evaluating any coefficient cycle counts. Both the original matching and the subsequent exchanges are counted. We allow nonlocal exchanges in all three columns, including a different choice of column at each pair.

Number the cells and sites from zero. Fix an even $d\ge2$, let $r$ be the standard cycle on $2d$ cells, and put $n=24d+1$. Choose any perfect matching $M$ of the cells such that $rM$ is full. Distinguish the two cells of each pair as $I,J$ in either order. Write $I_k$ for the numerical site $12I+k$, and similarly for $J$. Site $24d$ is extra. Take the numerical full shift $P$ on the $n$ sites, and on each pair use the transpositions
$$
                 (I_3\,J_9)(I_7\,J_7)(I_{11}\,J_5)
$$
in an involution $\alpha$ fixing all remaining sites. Initially the three columns are the permutations
$$
             L_0=1,\qquad L_1=P^{-1},\qquad L_2=P\alpha .
$$
The word at row $k$ is $x_{L_0 k}x_{L_1 k}x_{L_2 k}=1$.

For example there are at least $(d/2)!$ choices before the exchanges even with $I$ in the first half and $J$ in the second. Pair the consecutive two-cell groups of the first half bijectively with those of the second, preserving order inside each pair of groups. Adding two such matched groups to a shorter list preserves fullness. If they are inserted into different gaps then the two affected $rM$ arrows simply acquire two intermediate sites each, the first of one group then the second of the other. For a common gap the old arrow acquires four intermediate sites. The first two groups give one four-cycle.

## The original coefficients already satisfy the cycle equality

Put $Q=L_2^{-1}$. Then
$$
 A=P^2Q^{-1}=P^3\alpha,\quad C^{-1}=P^2\alpha P\alpha,\quad
 AC=P^2\alpha P^{-2}.
$$
The $P^3$ order visits the cells in order three times, once in each residue class modulo three, with the extra site inserted at one transition. In $A$ the transposition at the single selected site of each visit switches the successor to the continuation of the matched cell. If each of the three lists closed separately we would have three copies of $rM$. The transitions join these full cycles to one.

In $C^{-1}=P^3(P^{-1}\alpha P)\alpha$ there are two selected sites per visit. One comes from $\alpha$ and one from the translate. Their orders in the two matched cells are opposite in each residue class. Thus the first of a visit jumps past the second in the other cell. The intervals after the first up to and including the second form one separate cycle per matched pair per residue class. The remaining visits again have successor $rM$ joined across the three lists. This gives
$$
                  c(A)=1,\quad c(C)=3d+1,\quad c(AC)=n-3d .
$$

## Solving the original words

In any group let $a,b$ be the letters at sites $I_{-1},I_0$ and $c,e$ those at $J_{-1},J_0$, with indices interpreted cyclically. Write
$$
      t=x_{I_4},\qquad A_0=a^{-1}b^{-1},\qquad C_0=c^{-1}e^{-1},
      \qquad B_0=b^{-1}t^{-1},\qquad D_0=t^{-1}c^{-1}.
$$
The two lists of letters from position $-1$ through $12$ are exactly
$$
\begin{array}{c|rrrrrrrrrrrrrr}
 &-1&0&1&2&3&4&5&6&7&8&9&10&11&12\\ \hline
 I&a&b&A_0&a&b&t&B_0&b&t&c&D_0&t&c&e\\
 J&c&e&C_0&c&e&C_0&c&D_0&t&B_0&b&A_0&a&b
\end{array}                                                     \tag{1}
$$

For necessity use these rows successively, with one new unknown each,
$$
 I_{0,1,2},\quad J_{0,1,2,3,4},\quad I_{4,5,6,7},
 \quad J_{9,8,6,7},\quad I_{8,9,10},\quad J_5,\quad I_3,\quad J_{10,11}.
$$
Here a list of subscripts means the individual rows in order. For example $I_7$ supplies $J_8$, and $J_9$ then supplies its own letter. The unused $I_{11}$ row reads $c t D_0=1$. Conversely (1) satisfies every row. This calculation may first be done with separate input and output symbols and then with the actual identifications at the boundaries.

Thus each cell sends the input of its mate to the next cell. The transition at the extra site replaces a pair $(a,b)$ by $(b,a^{-1}b^{-1})$. Following the full cycle $rM$ identifies the inputs at all cells and gives exactly one equation of pairs $(a,b)=(b,a^{-1}b^{-1})$. The common letter $z$ has $z^3=1$. There is no relation on the individual $t$'s. The starting group is therefore $C_3*F_d$.

## Removing the free letters

In each pair select these eight rows as a set $\mathcal R$.
$$
            I_5,I_6,I_8,I_{10},I_{11},J_7,J_8,J_9 .
$$
Each of their letters occurs exactly twice inside the set, at different rows. Any one row follows from the other seven. Indeed pairs of rows $(I_5,I_6),(I_{10},I_{11}),(J_8,J_9)$ respectively give
$$
 x_{I_4}=x_{I_7},\qquad x_{I_9}=x_{J_6},\qquad x_{J_7}=x_{I_4}.
$$
Either member of each pair together with the corresponding equality implies the other. The remaining rows $I_8,J_7$, cyclically rotated, are
$$
 x_{I_8}x_{I_7}x_{I_9}=1,\qquad x_{I_8}x_{J_7}x_{J_6}=1 .
$$
These imply either missing equality given the other two. They are equivalent in the presence of all three.

Allow exchanges of two entries **in the same column**, using each affected row at most once. Take a tree on the $d$ sets $\mathcal R$ and one additional vertex $*$ representing all rows outside them. For every tree edge exchange an entry between its two sets of rows. Different edges may use different columns.

These operations add exactly the equalities of the exchanged letters to the original presentation. Root the tree at $*$ and take a leaf set. Its damaged row follows in the original form from its seven intact companions. Comparing with the new form gives equality of the exchanged letters and therefore restores the other row. Repeat up to the root. Conversely the original presentation together with all these equalities implies the new one.

In (1) every exchanged entry is now one of
$$
          z,\quad t_i,\quad z^{-1}t_i^{-1},\quad t_i^{-1}z^{-1},
$$
where $i$ indexes the pair of cells. Draw a second graph on the $d$ variables $t_i$ and one vertex for $z$, assigning each entry of the last three types to $t_i$. Join the two vertices for each exchange.

**The full group is $C_3$ exactly when this second graph is connected.** Indeed $t_i=z$ gives value $z$ for all three types. Conversely forcing the value of any one type to $z$ gives $t_i=z$. Thus connectivity suffices by propagation. A component away from $z$ gives a nonzero binary character by assigning one to its variables and zero elsewhere.

## The counting inequality

Use both tree tests above. For the resulting columns define
$$
 P'=L_0L_1^{-1},\quad Q'=L_0L_2^{-1},\qquad
 A'=(P')^2(Q')^{-1},\quad C'=(Q')^2(P')^{-1}.
$$
Indeed, renaming each row by its first entry gives exactly the positive words for $P',Q'$. The only test left is
$$
                 c(A')+c(C')+c(A'C')=n+2.                       \tag{2}
$$
Transitivity follows from finiteness by the positive presentation proof. Let $W_d$ count all successful input records, including $M$, the orientations and the unordered set of exchanges. Then for an absolute $K$,
$$
                       W_d\le K^n S_{6n}.                        \tag{3}
$$

Start from an anonymous positive triple system with its columns ordered and its rows named by their first entry. Store the role of each row in the original order ($I$ or $J$ with one of twelve positions, or the extra row). Mark each damaged row with its changed column and whether it is on the child or parent side of the corresponding edge in the first tree. No pair indices are stored.

On the eight rows in one original $\mathcal R$, join the two occurrences of every internal letter. The resulting graph remains connected after deleting any one edge. There is a direct edge from $I_8$ to $J_7$ and two other paths through $I_{10},I_{11}$ and through $I_6,I_5,J_9,J_8$ respectively. The edges within the three pairs used for the equalities are doubled. For every internal occurrence record the column of its original partner. This locates that occurrence uniquely once the letter is known, since every column is a bijection.

Ignore unrestored entries. To follow a known internal occurrence, look for its letter in the prescribed partner column among known entries. A missing partner simply stops this step. All successful steps are correct. Once eight rows are connected with just one unrestored entry, their sole unpaired known occurrence gives its original value. Find the row now carrying the original value in the damaged column and undo the exchange there. This is deterministic, since the column still contains each letter once. A leaf of the remaining tree always supplies such a step. Thus one can use any fixed scan order.

The restored first and second columns give the full shift. The extra row specifies the origin, and the third column now gives $\alpha$, hence $M$. The exchange history has also been recovered. All marks come from fixed alphabets per site. Finally the [direct lift](disjoint-supports-and-a-positive-three-letter-return.md#recovering-the-transports-and-counting-regular-subgroups) has at most $48n$ readings up to simultaneous naming even with variable $A',C'$. In that argument $h=3$ and the choice of the regular subgroup costs at most $n$ per colour and shore reading. Its transport quotient directly recovers the simultaneous class of $P',Q'$ by normalizing the ratios. This proves (3).

## An exactly soluble choice of exchanges

Give each pair one colour $t\in\{0,1,2\}$. Delete the transposition of $\alpha$ in residue $t$, keeping the other two. Equivalently exchange the two third-column entries at its endpoints. Every such choice passes both tree tests. For $t=0,1,2$ the internal rows are respectively $J_9,J_7,I_{11}$. The other rows are respectively $I_3,I_7,J_5$. The equality always sets the pair's $t_i$ to $z$.

In $C'^{-1}$ each pair now supplies one internal cycle, because one residue still has both selected sites and the other two have one each. All three outside visits still cross to the mate. Thus $c(C')=1+d$, and $c(A'C')=n-2d$. To pass (2) we need $c(A')=d+1$. Starting with $A$ full, each deletion right multiplies it by the deleted transposition. All $d$ must split cycles. This happens exactly when no two of the chords alternate in the $A$ order. The first chord separates the two intervals, then the same test applies to each separately. On the sites before deletion the order consists of three copies of the $rM$ order with possibly different origins. Within a residue each pair contributes one chord between its two cells. Therefore (2) holds **if and only if** the chords of each colour are noncrossing in the cyclic order $rM$.

For example, divide the cells into consecutive groups of four and use the crossing matching within each group, orienting each pair from earlier to later. The $rM$ order within each group is $0,3,2,1$ in local positions. Different colours on its two chords give $6^{d/2}$ simultaneous choices. They can even be recovered from the shifted order and the two remaining transpositions per pair.

This colour rule by itself has an exponential upper bound. Name the cells along $rM$. Three noncrossing partial matchings cost at most $3^{6d}$ choices using open, close and unused symbols. They give $M$ in these names, hence $r=(rM)M$. One origin then recovers the numerical order, with at most $2^d$ orientations. The general count (3) allows tree exchanges between different pairs. The [cycle rank calculation](mixed-column-exchange-rank.md) and [two-sheet argument](exponential-recovery-for-mixed-column-exchanges.md) give an exponential ceiling even with all three columns available and exchanges between different pairs.

[Free substitutions, cycle counts and reconstruction checks](verify_matched_cycle_exchanges.py)
