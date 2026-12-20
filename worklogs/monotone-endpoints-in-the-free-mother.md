# Different word lengths at individual cosets

Take a transitive $F(h,t)$ action on $m$ cosets. Use the
[same-coset equations](two-positive-words-from-the-same-coset.md)
$$
         y_{hi}\cdots y_{h^{a_i}i}=y_{ti}\cdots y_{t^{b_i}i}
                         \qquad(1\le i\le m).                    \tag{1}
$$
Allow arbitrary nonnegative lengths subject to
$$
                  a_{hi}\ge a_i-1,\qquad b_{ti}\ge b_i-1.         \tag{2}
$$
In the periodic list of a generator cycle the successive endpoints
never go backwards. Repetitions and jumps are both allowed.
Write
$$
        U=t^{-1}h,\qquad H_i=h^{a_i}i,\qquad T_i=t^{b_i}i .
$$
A zero length gives the empty word with endpoint $i$.

## A test on four ports per coset on average

Take the graph on the cosets with arrows $i\to Ui$ and links
from $H_i$ to $T_i$, one per row. Use the following cyclic order
at each vertex.
$$
         U_{\rm out},\
         H\text{ ends by increasing }a,\
         T\text{ ends by decreasing }b,\
         U_{\rm in}.                                             \tag{3}
$$
Ties within a list are impossible since the generator acts by a
permutation. Require connectivity and exactly $m+2$ cycles of
edge reversal followed by cyclic successor. When the lengths
are constant on cycles, the circuit counts are
$c(U),c(V),c(UV)$ for $V=HT^{-1}$, by following outgoing
$U$ ports, the $T$ ports and the remaining ports, respectively. No inverse of an
endpoint function is needed in (3).

Let $D(m,w)$ count rooted actions with both length assignments,
up to renaming, passing (3) and presenting the trivial group in
(1), with
$$
            w=\sum_{C\text{ of }h}\min_{i\in C}a_i+
              \sum_{D\text{ of }t}\min_{i\in D}b_i .
$$

**Bound.** For an absolute constant $K$,
$$
                  D(m,w)\le K^{m+w}\sum_{j=1}^{18m+w} S_{4j}.    \tag{4}
$$
Thus each coset can choose a different endpoint at linear total
cost whenever every cycle contains even one length at most its
size. A lower bound for this collection transfers through the
free mother with the six returns $t',p,q,pt',qt',qp^{-1}$.
The use of a separate generator $t'$ avoids confusing this last
action with the two permutation inputs.

## Checking the turns

Prepend the common letter $y_i$ to both sides of (1). Read a
row as the first side followed by the inverse of the second.
At the source of $y_j$ take first the $h$ occurrences in
decreasing order of distance from their start, then the $t$
occurrences in increasing order. Use the reverse order at the
target. Both distances start at zero. For either side the
distances present at a letter are an initial interval of integers.
Indeed if a start reaches this letter, the next start also reaches
it with distance one smaller, by (2).

At the target of $y_j$ all continuing $h$ occurrences form the
initial part of its $h$ list. The ending ones form the rest, since
earlier starts end no later. The continuing ones link to the
source of $y_{hj}$ in opposite order, omitting just its distance
zero occurrence in the corresponding list. The $t$ side has
the reversed convention. Add the
[double links with trivial words](charging-the-two-signed-runs-once-per-cycle.md#completing-missing-neighbours)
where a continuing bundle is empty. At most $2m$ such words of
length four are needed. Remove their adjacent loops for checking
the cycle equality and reduce all parallel bundles to single links.

At each source the two occurrences of distance zero are linked
to each other and adjacent. Delete this loop and suppress the
remaining degree-two vertex. At the source of $y_{hi}$ the
result joins the targets of $y_i$ and $y_{t^{-1}hi}$, giving
the $U$ arrow. The other links join the two terminal occurrences
of each row in precisely (3). The loop and parallel deletions
each remove a link and a circuit. Suppression removes one link
and one vertex. This verifies the original connected rotation
with the required cycle equality.

## Compression with jumps and ties

Use the [ordered pair substitution](charging-the-two-signed-runs-once-per-cycle.md#a-substitution-on-the-ordered-occurrences)
on each positive list separately, reversing the row when working
on its second side. The prepended letter is included. For one
generator cycle of length $l$, index a period by $0,\ldots,l-1$
starting at a minimum $d$ of the lengths. Let $e(i)$ be the
endpoint in the infinite periodic list, so $e(0)=d$,
$e(i+l)=e(i)+l$ and $e$ is nondecreasing.

Start the first block at zero. When a block starts at $x$ end
it at $\min(e(x),l-1)$ and start the next block immediately
afterwards. Repeat these cuts periodically. Every start in a
block reaches the end of that block, by monotonicity. Thus every
visit to a block is a proper suffix, a prefix or the entire block.
Count entire visits as prefixes.

For a block of size $b$ number its letters from zero. At position
$j$ the occurrences belonging to prefixes are exactly those of
distance at least $j$. Build the prefixes of lengths $2,\ldots,b$
in this order. At each step the uses of the previous prefix which
extend are its consecutive uses of **smallest** distances, excluding
the defining occurrence. Indeed the ending uses are those with
oldest starts. The extending uses pair in order with the distances
at least $j$ on the new letter. These are precisely the consecutive
opposite turn orders required for the substitution. The resulting
prefix retains the same order on its uses.

The remaining distances at position $j$ are $0,\ldots,j-1$.
All these uses reach the block end. Build proper suffixes in
order of decreasing start position. To prepend position $j$ use
the occurrences at distances $1,\ldots,j$ on the suffix beginning
at $j+1$ and $0,\ldots,j-1$ on letter $j$. The same consecutive
order check applies. Fewer than $2l$ definitions of three letters
are used on the cycle.

Each window contributes one piece plus one for each cut it crosses
internally. For a block $[x,z]$ within the chosen period the number
crossing after $z$, with multiplicities over the periodic list, is
at most $z-x$ if $e(x)=z$. Starts at or before $x$ cannot cross it.
For the last cut write $d=ql+r$ with $0\le r<l$. Since
$e(-ql)=r<l$, only starts $-ql<i\le l-1$ can cross this cut.
The total for all cuts is therefore at most $2l+d$. This counts
all crossings of one period of starts by translating both cut
and start by the same multiple of $l$. There are at most $3l+d$
pieces.

An empty continuing bundle can occur only at a block end since
the first start of each block reaches its end. For $b\ge2$ at
most $2b-3$ definitions and one four-letter addition are charged
to the block, together using at most $6b$ letters. A singleton
also satisfies this bound. Thus the cycle contributes at most
$9l+d$. Summing over both generators proves the length bound
$18m+w$.

## Inverse in the free mother

Mark the old letters, definitions, added words and main rows,
with directions, side boundaries and defined outputs. This uses
an exponential number of markings in the final length. Expand
the definitions. Each main row starts both lists at the same
letter, so it recovers its own index and both lengths. At every
letter, read each generator's successor from any continuing
occurrence, or from the indicated added word if there is none.
The origin costs at most $m$ choices.

The [single walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
applies because the two end orders are opposite, the turns have
the checked cycle count and the group is trivial. For $j$ final
occurrences this gives at most 48 readings before the marks at
cost $4j$, proving (4).

[Rotation, substitution and inverse checks](verify_monotone_coset_words.py)
