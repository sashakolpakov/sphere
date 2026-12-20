# Monotone intervals on one matching in the free mother

Take $m>0$ even, $P=(0\,1\,\ldots\,m-1)$ and a perfect matching
$R$ on the $m$ sites. Require $PR$ full. The sites are the signed
ends of $m/2$ independent letters, so $y_{Ri}=y_i^{-1}$.
Choose integers $s_i$ on the lifted order such that
$$
               s_{i+m}=s_i+m,\qquad s_i\le i,\qquad s_i\le s_{i+1}.
$$
Write $Q_i=y_{s_i}\cdots y_{i-1}$ with subscripts of letters
reduced modulo $m$. Empty intervals are allowed.

Use the following two tests.

1. Traverse the gaps $j$ in cyclic order $RP^{-1}$, where gap
   $j$ is immediately before $y_j$. For each $0\le j<m$ list
   all integers $i$ with $s_i=j$ in **decreasing order**, then
   reduce those $i$ modulo $m$. In the resulting marker order,
   the matching $R$ must be noncrossing.
2. Impose
   $$
                          Q_i y_i=Q_{R i}.                   \tag{1}
   $$
   Require the trivial group. Use just one equation on each
   pair, since the other is equivalent by inversion of $y_i$.

For example, $R=(0\,2)(1\,3)$ and $(s_0,s_1,s_2,s_3)=(0,0,2,3)$
give marker order $(1,0,2,3)$ and relations $y_0=1,\ y_0y_1=1$.

Let $D(m,d)$ count the passing named inputs with
$d=\min_i(i-s_i)$. For some absolute $K$,
$$
                    D(m,d)\le K^{m+d}
                       \sum_{j=1}^{14m+d}S_{4j}.              \tag{2}
$$
Thus this test permits starts to jump or coincide. The length
charge uses just one minimum, independent of the total expanded
length. The construction is in the free mother with the six
returns $t,p,q,pt,qt,qp^{-1}$.

## Turns at a signed end

Use the [single-vertex word construction](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
with one word $Q_i y_i Q_{Ri}^{-1}$ per pair. Call the middle
letter the connector. Read a $Q$ occurrence in its own forward
direction even if its containing row must be inverted for this.
The ends of each letter are the two signed sites. At end $i$
take the cyclic order
$$
         \text{connector},\quad O_i,\quad
                                \operatorname{reverse}(O_{Ri}),
$$
where $O_i$ lists the occurrences of $y_i$ in the $Q$ intervals
by increasing lifted endpoint $h$ satisfying $s_h\le i<h$.
This rule does not depend on the lift of $i$. It gives opposite
cyclic orders at the two ends of every letter.

Consider $u=RP^{-1}i$, the arriving end after $y_{i-1}$.
There is a parallel bundle of links between $u$ and $i$
indexed by $h\ge i$ with $s_h<i$. For $h=i$ the link enters
the connector. For $h>i$ it joins successive letters of $Q_h$.
The bundle is in opposite orders at its ends. At $u$ it uses
the whole reversed $O_{i-1}$ list. At $i$ it uses the initial
segment consisting of the connector and the occurrences in
$O_i$ with $s_h<i$, provided $s_i<i$. If $s_i=i$ the bundle
is empty since $s$ is nondecreasing. The connector then counts
as the first starting occurrence at this gap.

The remaining links connect the starts indexed by $h,Rh$,
one link per row. Indeed the transition between the beginning
of $Q_h$ and that of $Q_{Rh}$ gives this link, with the
corresponding end of the connector used for an empty interval.
At each gap the starting occurrences are in increasing lifted
endpoint order between the bundle to $RP^{-1}i$ and the bundle
to its predecessor. This includes a possible empty interval.

Complete a missing bundle from $u$ to $i$ by the word
$y_u y_u^{-1} y_i y_i^{-1}$, inserting a double link with
opposite orders as in the
[missing-neighbour rule](charging-the-two-signed-runs-once-per-cycle.md#completing-missing-neighbours).
At either of these ends the missing bundle belongs in the gap
before the connector. At $u$ the reversed $O_{i-1}$ is empty.
At $i$ the connector itself is a start. If two bundles are
missing at the same end use the bundle to its predecessor
first and then the bundle to its successor in $RP^{-1}$ order.
The reversed insertions at opposite ends give adjacent loops
which can be removed first in checking the rotations. These
insertions do not split any $O$ list.

Suppress those loops and reduce each bundle to one link.
Both operations remove one link and one rotation circuit per
deletion. The base cycle $RP^{-1}$ is full, giving connectivity.
All the remaining marker links use a single circuit of this
cycle, which traverses the gaps in inverse base order with
increasing lists of starts. Reading that circuit backwards gives
precisely test 1. A noncrossing pairing splits one circuit at
each insertion, by inserting innermost pairs first. Thus the
connected rotation has the plane cycle equality. Conversely
any alternating pair would preclude equality by inserting those
two first. This verifies the exact test of the turns.

## Compressing the intervals

Use the
[ordered occurrence substitution](charging-the-two-signed-runs-once-per-cycle.md#a-substitution-on-the-ordered-occurrences)
only inside the $Q$ intervals, leaving connectors unchanged.
All paired positions are distinct generators. For two original
neighbours this follows because $R i=P i$ would give a fixed
point of $RP^{-1}$. Its fullness excludes this. After the
initial pair, each next extension in a sweep uses a fresh
generator and an original one.

For the schedule, index each interval backwards, starting at
$y_{i-1}$ and ending at $y_{s_i}$. A consecutive pair on this
reversed list is substituted in **forward word order**.
In the reversed coordinates each start $a=1-i$ occurs once,
with endpoint $e(a)=-s_i$, and
$$
       e(a)\ge a-1,\qquad e(a+1)\ge e(a),\qquad
                                      e(a+m)=e(a)+m .
$$
At a given letter the list $O$ is in increasing distance from
the reversed start, with distances an initial segment of the
nonnegative integers or the empty set. This follows directly
from $s_h\le i<h$ in the definition of $O_i$.

Use a period beginning at minimum length, translating coordinates
so $e(0)=d-1$. At each new block start $x$ end the block at
$z=\min(e(x),m-1)$, continuing at $z+1$. If $e(x)=x-1$ take
the singleton $[x,x]$ instead. In this case no interval visits
$x$, since earlier starts have endpoints at most $x-1$.
Repeat the cuts periodically. In any other block every start
in the block reaches $z$. Every visit is therefore a prefix,
proper suffix or whole block. Count whole visits as prefixes.

Here are the two sweeps of the
[monotone interval argument](monotone-endpoints-in-the-free-mother.md#compression-with-jumps-and-ties).
In a block of size $b$ index positions from zero. At position
$j$ the visits in prefixes have distances at least $j$.
Build the prefixes in increasing length. To append position $j$
on the reversed list use precisely these consecutive occurrences.
On the prefix through $j-1$ the extending occurrences are its
initial segment in increasing distance from the reversed start.
Indeed the earlier starts end no later, and the distances at the
new position are those on the old prefix plus one. The remaining
visits at position $j$ have distances $0,\ldots,j-1$ and reach
the end. Build the proper suffixes in order of decreasing start
position, using these visits paired with distances $1,\ldots,j$
on the suffix starting at $j+1$. The corresponding linear orders
agree on source lists and hence are opposite on the paired
turns. Each new generator retains the same linear order on
uses, apart from the defining occurrence. The two lists of a
letter used with opposite signs are disjoint, so applying a
substitution to one leaves the other consecutive.

There are fewer than $2m$ definitions of length three. At a
nonfinal block at most $z-x$ intervals cross the cut internally,
since starts at or before $x$ cannot do so. At the final cut put
$l=\lfloor d/m\rfloor$. As $e(-lm)=d-1-lm<m$, only starts
$-lm<a<m$ can cross this cut. Translating visits by periods
counts all crossings, including repeated visits in long words.
There are at most $2m+d$ crossings and hence at most $3m+d$
printed interval pieces. The $m/2$ connectors and at most $m$
added words of length four give total length at most $14m+d$.

## Recovery

For printed length $j$ the single-vertex transfer gives at most
48 readings of the words before marks and cost $4j$ tetrahedra.
Mark old letters, the three types of words, their directions and
starting places, the connector in each main word and the defined
output of each definition. These markings cost exponentially in
$j$, since the product of the word lengths is at most $2^j$.
Expand definitions recursively. The signed old letters identify
the sites with $R$ given by inversion. The connector identifies
the two interval owners. If $Q_i$ is nonempty its last letter
identifies $P^{-1}i$. Otherwise the marked added word gives
$y_{RP^{-1}i}$ and $y_i$, again determining $P^{-1}i$.
Choose one origin in the recovered full order. The interval
lengths recover the lifted $s_i$ exactly, proving (2).

## Suppressing fixed sites in the commuting registers

Start with a nonempty partial matching $R_0$ on an $n$-cycle
$C$, in the [matching version of the commuting registers](matching-expansion-of-the-commuting-registers.md).
List the active positions as $a_i$ in $C$ order, periodically
extended by $a_{i+m}=a_i+n$. Use its induced matching $R$
on these indices and set
$$
                      s_i=\min\{j:a_j\ge a_i-k\}.
$$
Suppressing fixed letters gives (1) exactly, including repeated
windings. The first-return test $C^{-1}R_0$ full becomes $PR$
full by skipping fixed sites and inverting or conjugating the
result. For the other test conjugate $\Delta$ by $\sigma^{-1}$
on the left to get
$$
                       C^{-1} R_0 (\sigma^{-1} R_0 \sigma).
$$
On the $C$ order keep original sites and place a second slot
**after** each, using the second matching on those slots.
The predecessor after the joint matching alternates between
layers and has the displayed permutation as first return on
the second slots. Without the second matching this is a full
cycle by the first test. The marked second slot for endpoint
$i$ is just after $a_i-k-1$, hence before active position
$a_{s_i}$. The full cycle visits these slots in the order of
test 1. Indeed scanning backwards from just before $a_j$ gives
the marks in reverse order, reaching $a_{j-1}$ and then jumping
to just before $a_{R(j-1)}$. Thus the second matching increases
the cycle count by $m/2$ exactly for test 1. This proves the
reduction to the interval rule. The discarded spacings are
not claimed recoverable at a cost independent of $n$.

[Raw turns, signed substitutions, recovery and restriction checks](verify_monotone_matching_intervals.py)
