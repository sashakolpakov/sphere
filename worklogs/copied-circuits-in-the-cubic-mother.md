# Copied circuits in the cubic mother

Use the [linear decoder for parity pruning](linear-decoder-for-cubic-parity-pruning.md).
There are $2g$ sites, each with at most $b$ labelled ports, where $b$
is fixed. A known matching of ports gives the links. A hidden matching
of sites together with bijections of corresponding port sets gives
the crossings. The alternating circuits have lengths $\ell_i$ counted
in links. Over $\mathbb F_2$ let $M$ have one row per site pair and
one column per circuit, counting the crossings of that pair on that
circuit modulo two.

Allow an **arbitrary binary matrix** $L$ with one row per circuit.
Use any number of columns, and put
$$
                 W(L)=\sum_i \ell_i\,|\operatorname{supp} L_{i,*}|.
$$
Neither $L$ nor the circuits are part of the known data. Apply these
operations to $ML$, with restriction to the surviving rows at each step.

* Discard a column at any time, or supply a row as a seed and delete it.
* In a forward step delete a column with just one nonzero entry, and
  its row.
* In a reverse step at a row with just one nonzero entry, delete that
  row and its nonzero column. At a row with two nonzero entries, delete
  the row and replace its two incident columns by their sum.

**Theorem.** Fix the links. The number of matchings admitting any $L$
with $W(L)\le w$ and any such deletion of all rows using at most $s$
seeds is at most
$$
                             C_b^{g+w}\,s!.                       \tag{1}
$$
This gives an exponential bound at linear weighted mass with no maximum
multiplicity restriction. In particular every original column can
participate in a bounded number of simultaneous sums, each of arbitrary
size. Four-term sums, changes of basis with overlap and rectangular
generating lists are all permitted. The histories of the new columns
can then merge for arbitrarily many rounds.

## The copied ports

The encoder chooses a successful deduction. Regard an initial column
of $ML$ as one copy of each circuit in its support in $L$. Discard
empty initial columns. For the moment give these initial columns
distinct names. Keep the disjoint histories of their names under
merges, ending a history when its column disappears. The total number
of copied links is $W=W(L)$. History mass counts all these links with
multiplicity, including those at deleted rows.

Use a single order of the initial names making every history an
interval. Concatenate the orders of the two children at every merge
and concatenate the final, discarded and terminated lists at the end.
The order serves only the encoder.

At each port of an original circuit $i$, give its copies ranks in the
induced order of the names containing $i$. Thus a copied link joins
equal ranks, and so does a copied crossing whenever installed.
At each site send a word over its original port names listing all
copies in initial-name order, breaking ties by port. The receiver
numbers occurrences of each port in this word consecutively. The
word lengths total $2W$ and can be sent in unary with one terminator
per site. These words cost $O_b(g+W)$ bits. They give the receiver
the copied links and the rule for installed crossings. Each history
occupies a contiguous subword at every site. Sending the identities
of the names at any site is unnecessary.

At a site pair the parity of occurrences in any history is its entry
in the sum of the original $ML$ columns, even at a previously deleted
row. At a reverse deletion every continuing history has even parity
there, a property preserved by all later merges. In an installed pair,
the copied crossings always preserve each whole history, since they
preserve every copied circuit.

Send the original port bijection as a local permutation at each site
in $O_b(g)$ bits, available for use once the mate is installed. Mark
the seed sites and supply their matching. For $s_0\le s$ actual seeds,
$(2s_0-1)!!\le 2^{s_0}s_0!$ gives the cost in (1).

## Forward steps

For a forward row use the history of the deleted column as its witness.
Assuming the seeds and chronologically earlier forward pairs installed,
the only missing pair of odd parity in this history is the target.
At the target keep the two ends of one copied crossing as terminals.
At each missing site pair all remaining selected ends locally within
that site. Use copied crossings at installed sites. The selected links
with these transitions contain a path joining the two terminals, of
length at most the witness mass.

Send the path **on the original ports** at a marked source site.
A step names a starting port, a local outgoing port at an arrival,
a crossing, or a stop. Projection may repeat a link or immediately
return along it. It still gives the same destination site and costs
$O_b(1)$ bits per step. This avoids an address of unbounded size at
a heavily copied port. Forward witnesses are disjoint in the copied
links, so their total cost is $O_b(g+W)$. Repeatedly try unfinished
instructions, waiting at any requested crossing still missing. Local
moves are still used as written if their site has since been installed.
An available instruction gives its true target, and the earliest
unfinished forward row always has one.

## Reverse transitions

At a reverse deletion take the discarded history as witness. At a
reverse merge take a smaller child by mass. Choose a crossing of its
odd row in the witness and designate its two copied ends as source
and destination, one at each site. At each of those sites set up a
partial matching as follows.

* At a deletion leave the designated end free and pair the other ends
  of that history consecutively after skipping it.
* At a merge also pick an end in the other child. Pair it to the
  designated end. Pair the remainder of each child consecutively
  within that child.
* In either case, in every other then active history pair the ends
  consecutively within the history. Block already inactive ends.

Every list to be paired this way has even length. All the consecutive
pairings at a site can be sent by one flag per position in its local
word. In order, pair the first flagged position with the second,
the third with the fourth and so on. This works because the active
histories are disjoint intervals and each contributes an even number
of flagged positions. Use additional flags for the two ends of a
merge join at the site, and for the source or destination.
These instructions have total length $O(g+W)$.
When a pair is installed replace all its local transitions by the
copied crossings.

Give both sites of each reverse row the scale $m$, the greatest
power of two at most its witness mass. From each still missing
source start along its copied link and follow the current partial
transitions for at most $2m$ links. Inspect each arrival before any
transition. Every marked still missing destination of scale $m$
encountered is a candidate. Stop at a blocked port or the length
limit.

For progress take the chronologically last missing reverse row.
On its witness, at every earlier missing reverse site the selected
ends form a union of whole continuing histories from that earlier
step. They are paired within them by the recorded transitions.
Every installed crossing preserves this witness as well. At the
target temporarily free its two designated ends. At a merge this
breaks joins only to the other child outside the witness. The rest
of the witness at those sites stays paired inside. Thus a path of
at most its mass in links joins the two designated ends. Following
the actual transitions from the source sees the destination before
having to use any broken join. This holds under arbitrary prior
installations of correct pairs.

## Finding the correct candidate

Simulate the ideal run installing the first available source in
site order for which the true destination occurs among the candidates.
At scale $m$ put an edge between two different true pairs if a source
of one ever sees the destination of the other in this run. Give the
two sites of every pair its colour in a proper colouring of this
graph. With scales and colours the receiver can replay the run, taking
the first source seeing a candidate of its own colour. Induction gives
the same installations, so no other states need be considered.

For the numbers $N_m,E_m$ of vertices and edges in this graph,
$$
                       N_m=O(W/m),\qquad E_m=O(Wm^2).
$$
Indeed the deleted histories are disjoint, and the selected smaller
children in $[m,2m)$ are disjoint since each parent has mass at least
$2m$. For the second estimate an arrival on a copied port has at most
one predecessor along a route. Changing the transition there can
therefore affect at most $O(m)$ starts within the length limit. Each
affected start can see at most $2m$ new destinations. Across the
entire run each copied port changes transition at most once, upon
installation of its pair. Losing a destination mark can only remove
a candidate. The initial routes also satisfy the claimed bound.

Greedy least-positive-integer colours are at most one plus the
respective degrees. Use integer codes of length $O(1+\log(1+x))$
for $x$, for example by giving the bit length in unary and then the
bits. By concavity, the scale and colour cost at a nonempty scale is
at most a constant times
$$
      N_m\big(1+\log m+\log(1+2E_m/N_m)\big)
                       =O\big((W/m)\log(2m)\big).
$$
Here $u\log(1+a/u)$ increases with $u>0$ for $a\ge 0$. Summing over
powers of two gives $O(W)$, proving (1).

## Consequences for an invertible matrix

For an invertible binary $M$ include zero among the columns of $M^{-1}$.
Give two vectors their Hamming distance weighted by the $\ell_i$.
If these points have a spanning tree of weight $w$, let $D$ be its
binary edge incidence matrix with the zero vertex row deleted.
Set $L=M^{-1}D$. Then $W(L)=w$, and $ML=D$ prunes by successively
taking a leaf row away from the zero vertex. Thus (1) applies without
seeds. In particular a dense inverse can still work.

More generally suppose $MU$ is upper triangular with diagonal ones
after ordering rows and columns. If the rows of $U$ in this column
order have $h_i$ runs of ones, use $L$ whose first column is that of
$U$ and whose subsequent columns are successive differences. Then
$ML$ remains upper triangular and prunes by forward steps, with
$W(L)\le2\sum_i\ell_i h_i$.

In the [cubic extension](transposing-binary-deductions-in-the-cubic-mother.md)
one can apply the theorem to either the occurrence matrix with rows
$(i,Ki,Zi)$ or its transpose on a binary pass. Every circuit then has
three links. The direct reading and the inverted-generator reading
therefore both admit an arbitrary initial change of columns having
only linearly many nonzero entries. The argument counts an extension
when one such change gives a complete reduction. It does not prove
that all binary passes admit one.

[Checks with overlapping sums, multiple visits, arbitrary installation
order and an unbounded copy count](verify_copied_circuits.py).
