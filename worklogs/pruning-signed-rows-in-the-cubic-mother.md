# Pruning signed rows in the cubic mother

Fix $Y,Z$ on $n$ names with $Y^2=1$ and compose rightmost first.
A numerical extension satisfies $K^2=YKZ$. Set
$$
         A=Z^{-1}K,\qquad L=Z^{-1}YZ,\qquad t=|\operatorname{supp}Y|/2.
$$
Then $A$ is an involution with $t$ pairs and $AZA=LAZ$.
Indeed $Y=(KZ)A(KZ)^{-1}$. The native relations
$x_i x_{ZAi}=x_{Zi}$ kill the fixed letters of $A$ and give
$x_{Ai}=x_i^{-1}$ on every pair. Write $e_{Ai}=-e_i$, with $e_i=0$
at a fixed site. The abelian relation columns are
$$
              r_i=e_i+e_{ZAi}-e_{Zi},\qquad r_{Ai}=-r_i .
$$
Use one row and one column per pair. Over $\mathbb F_2$ this is a
$t\times t$ matrix of row and column degrees at most three. Let
$s$ be its nullity.

## Bound

Supply $s$ rows and omit $s$ columns to leave an invertible minor.
A row is supplied by giving its two paired sites. Use any sequence
of the following operations. Keep the individual occurrences in
each active column, including even multiplicities.

* If a column has just one nonzero entry over $\mathbb F_2$, remove
  the column and its row by a **forward** step.
* At a row with one remaining occurrence, remove its column and
  the row by a **reverse** step.
* At a row with two remaining occurrences, merge their columns by
  addition and remove the row by a **splice**. The columns are
  distinct since the active matrix is nonsingular.

An occurrence at a removed row ceases to count. At a splice
retain all other occurrences, even when they cancel in the sum.
Every operation preserves nonsingularity by expansion or column
addition. Let $d$ be an upper bound on the remaining order,
allowing the choices of minor and operations to depend on the
extension.

**Theorem.** Uniformly for $0\le d\le t-s$, the log count of these
named extensions is at most
$$
        \log(s!)+\tfrac d5\log(1+d)
                   +O\big(n+d\log\log(3+d)\big).                 \tag{1}
$$
In particular for transitive coefficients and zero binary nullity
the estimate is exponential if $d=O(n/\log(2+n))$. With $s=0$, the choice $d=t$ yields
$(m/10)\log(1+m)+O(n+m\log\log(3+m))$ for $m=2t$ names moved
by $Y$.

One simple choice for $d$ is the number of rows of degree three
after binary cancellation in the initial minor. First do forward
steps until there are no singleton columns. Each surviving column
then contains at least two nonzero entries and at most three
occurrences, so no active row repeats in it. Rows of degree at most
two now admit reverse steps or splices, and no operation increases
the number of remaining occurrences at another row. For example,
if $\lambda$ moved sites $i$ of $A$ have $Z^{-1}i$ fixed by $A$,
then at least $\lceil\lambda/2\rceil$ rows of the full matrix
lack a possible occurrence. One can use
$d\le\min(t-s,t-\lceil\lambda/2\rceil)$.

## Three coefficient edges per column

Replace $e_i$ by the boundary $\delta_{Ai}-\delta_i$ on the names.
The boundary of $r_i$ is
$$
  (\delta_{Zi}-\delta_i)+(\delta_{L AZi}-\delta_{AZi})
                                 +(\delta_{Ai}-\delta_{ZAi}).
$$
More explicitly the column is the alternating circuit
$$
   i\xrightarrow{Z} Zi\xrightarrow{A} AZi\xrightarrow{L}
   AZAi\xrightarrow{A} ZAi\xrightarrow{Z^{-1}} Ai
                                             \xrightarrow{A} i .
$$
Each pair occurrence is a crossing between the two sites of its
row. A crossing at a fixed site simply joins two ends there.
Different columns use disjoint coefficient edges. Count each
$Z$ arrow separately, including both ends at a loop, and use
each nontrivial $L$ edge once without orientation. Indeed
$L(AZi)=AZAi$ and $AZ$ is a permutation. Each site has at most
three available ends. Record which edges occur in the minor,
and the fixed sites of $A$, in $O(n)$ bits. Marking the supplied
sites and then matching them costs $O(n)+\log(s!)$ nats since
$(2s-1)!!\le 2^s s!$.

It suffices throughout to specify a bounded number of local
instructions per end. An instruction either continues at a
specified end of that site, uses an installed $A$-crossing to
a specified end of its partner, or stops. If a required crossing
is missing, wait. These instructions need no knowledge of the
original grouping of the edges into columns.

## A linear record for every pruning step

In the encoder keep one alternating circuit per active column,
including every occurrence. A splice cuts the selected crossing
in each of two distinct circuits and joins the two free ends
**at each site**. This makes one circuit, with a marked chord
between the two join positions. A reverse step cuts a circuit
at its unique crossing of the chosen row and retires the resulting
path with those two terminal sites. A forward step retires a
whole circuit. A previously removed forward or supplied row still
uses ordinary crossings wherever it occurs in later circuits.
Slots of a row on already retired circuits remain unchanged.

The spliced chords are noncrossing in each final circuit or retired
path. At a join the two previous circuits occupy two intervals
between the new chord ends. This proves the assertion by induction,
allowing interval reversal. Cutting at a single crossing preserves
it. In the final partition into paths and circuits choose a
deterministic traversal of each, for instance by ordered coefficient
ends. Mark the first position of each chord as an opening parenthesis
and the second as a closing one. A stack recovers their mates.

Use two records of local instructions.

1. **Forward paths.** On a forward circuit pair off all crossings
   at each still active row except the single odd occurrence left
   at the target row. For each such pair reconnect the
   corresponding ends locally at both sites. Cut the remaining
   target crossing. This leaves one path between the target sites
   and possibly circuits. Record just the path, including both
   terminals. The other transitions use the existing splices, fixed
   sites, supplied rows and earlier forward crossings. No active
   crossing is needed. These paths are edge-disjoint across forward
   steps since each used circuit retires. Read any complete path
   and install its terminal pair. A complete traversal always gives
   a true pair and the earliest unfinished forward step can be read.
2. **Final paths and circuits.** Record all final transitions with
   the splice marks and parentheses above, using the original
   retired forward circuits before the temporary reconnections.
   On the surviving circuits, every crossing outside the remaining
   rows is already known or locally spliced. From each remaining
   slot, follow these transitions to the next remaining slot.
   This gives known strands for the residual columns, with at most
   three slots per site. Mark remaining sites and these slots.
   The next section installs the remaining pairs. After that, read
   any complete path or circuit, installing the terminal pair on a
   path and the parenthesis pairs in either case.

For completeness of the second procedure consider the surviving
circuits first, then retired objects in reverse retirement order.
At retirement every crossing still on the object and unknown
after the forward stage belongs to a row then active. Its later
splice or reverse removal is on a later object, unless it survives
to the residual matrix. All such crossings are therefore available
in the indicated order. This order need never be transmitted.
Even if some reverse steps preceded some forward steps, no forward
path uses an unknown earlier reverse row, since all of its active
occurrences were then removed. Local marks and the two records
cost $O(n)$ bits in total.

## Installing the residual pairs

The residual order is at most $d$. There are at most $3d$ remaining
crossings over all columns and the matrix is invertible. Each
remaining row has at most three occurrences, including before
binary cancellation. Its two sites have corresponding slots,
with a bounded choice of bijection specified locally. Hence
the [one-fifth elimination](one-fifth-by-propagating-two-entry-returns.md)
applies directly. Here is why the decoding hypotheses hold.

A sum of columns with just one odd row among the missing pairs
has odd boundary at precisely the two sites of that row after
using installed crossings. At every other uninstalled site,
join the incident ends in pairs there. Thus the target sites are connected
using the selected strands, movement among slots at the same site
and installed crossings. The bounded forward witnesses can use
literal instructions. For the reverse witnesses the
[disjoint packages](a-quarter-bound-in-the-flag-mother.md#packing-all-witnesses-into-disjoint-sets-of-circuits)
use disjoint strands, and the sum of the input masses is at most
$3d$. The instruction bound there depends on the number of slots,
not on the lengths of the suppressed paths. Thus at most
$d/5+O(d/\log(3+d))$ further pairs are supplied, and other
instructions cost $O(d\log\log(3+d))$ bits. This proves (1).

## Forgetting names with several coefficient orbits

In the [several-orbit test](counting-cubic-extensions-with-several-coefficient-orbits.md)
assume transitivity of $\langle K,Z\rangle$ and the cycle equality
in each of the $b$ coefficient orbits. If the filled stabilizer
has binary first Betti number $h$, then $s=b-1+h$ by the free
factor formula. Summing (1) up to simultaneous conjugacy as in
that test costs $\exp(O(n))/b!$. In particular $s!/b!\le n^h$.
The log count is at most
$$
            h\log n+\tfrac d5\log(1+d)
                        +O\big(n+d\log\log(3+d)\big).
$$
For a pass the full $b-1$ defect therefore costs only a linear
allowance. The estimate is exponential if repeated pruning leaves
$O(n/\log(2+n))$ rows. It gives no such residual size guarantee
for all passing extensions.

[Checks of the signed relation, pruning and reconstruction](verify_pruning_signed_cubic_rows.py)
