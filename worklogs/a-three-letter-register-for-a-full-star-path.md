# A three-letter register for a full star path

Fix $m\ge2$. On $m$ hub names use the numerical full cycle
$P=(b_m,b_1,\ldots,b_{m-1})$. Start a path $V$ at the identity. Its
outward steps right multiply by $(b_m,b_{i-1})$ as $i$ ranges through
an arbitrary permutation of $2,\ldots,m$. Let $D$ be its endpoint.
Close the path by **any** minimum-length transposition factorization
of $D^{-1}$. Every full $D$ occurs once: in the product of these
distinct star transpositions, the cycle starting at $b_m$ lists the
other hub names in reverse order of use.

Write $W(PV)$ for the positive cyclic words of the permutation $PV$.
Keep the complete initial word. Choose any further whole cycle words
from any stages, charging their total literal length $L$, including
the initial word. There is a native six-word permutation action of
size $O(m+L)$ in literal columns with the following two properties.

1. Its full stabilizer quotient has the presentation on the $m$
   hub names with exactly these selected hub relators.
2. Its unmarked triangulation, with an exponential marking allowance
   in the column count, recovers the outward order even if **all**
   other words of $PD$ were omitted. In particular a finite- or
   trivial-group transfer can be studied separately from the register
   under its corresponding hypotheses.

## The physical switches

Use $3m+1$ names with initial word
\[
               B=(z,a_1,y_1,b_1,\ldots,a_m,y_m,b_m).
\]
A step swaps the outgoing targets of two specified names.

* At $B$, make a transposition excursion on $(b_m,z)$ and retain the
  singleton $z$. For every $i$ make an excursion on $(a_i,y_i)$ and
  retain the singleton $y_i$.
* Use $z$ in place of the hub name $b_m$ on the outward and reverse
  paths. Before the first outward step use index $i=1$. At each
  subsequent outward step use the index $i$ for which the outgoing
  targets of $z,b_{i-1}$ have just been swapped.
* At each of these $m$ indices, after the hub step when present, make
  a separate excursion on $(b_m,y_i)$ and retain its cyclic word
  $(z,a_i,y_i)$. The predecessor of $z$ is always $b_m$ outside these
  excursions. Each $b_{i-1}$ is fresh at its outward step, hence
  $z$ has just acquired successor $a_i$, and $a_i$ has successor
  $y_i$. The cut therefore gives the stated three-letter word
  irrespective of all earlier steps.
* Keep the physical $B$ and the ordinary hub cycles corresponding to
  the selected hub words. Finish the chosen reverse hub path.

The two hub arms require $2(m-1)$ switches. The $z$ singleton, the
$m$ separate $y_i$ singletons, and the $m$ triangle excursions add
$2+2m+2m$ switches, giving $6m=2((3m+1)-1)$. The support is connected:
the hub reaches $b_1,\ldots,b_{m-1}$ from $z$, the seam joins $z$ to
$b_m$, each $y_i$ meets $b_m$, and $a_i$ meets $y_i$. The selective
permutation construction applies even when the reverse factorization
and the selected words depend on the input.
[Permutation-to-action construction](realizing-selected-permutation-cycles-in-the-six-word-action.md)

## Exact quotient, cost and inverse

The singleton rows set $z=y_i=1$, and the triangle rows then set all
$a_i=1$. On a state of the ordinary hub walk, starting at $b_j$
for $j<m$ follows the successor of the permuted hub source until
reaching the next $b$; starting at $b_m$ first visits $z$ and then
does the same. Every hub state fixes the physical outgoing map of
$b_m$, whose target is $z$. Thus the first-return permutation on
the $b$ names is exactly $PV$, including at the seam. Every physical
hub cycle meets that set, and between successive $b$ names there
are at most the three names $z,a_i,y_i$. Consequently the total
retained cost is at most $4L+4m+1$ columns. Eliminating $z,a_i,y_i$
gives precisely the asserted group without additional relators.

Read the numbered column action in at most $48$ times its column
count many ways. Mark the initial $B$ row, its $y$ slots, the
three-letter reporter rows, and each reporter's $z$ and $y$ slots.
There are only a fixed number of mark choices per column. Match each
reporter's $y$ slot to the initial word by its variable cycle.
The $y$ slots of $B$ give the numerical order up to an origin.
On the variable rotation of $z$, restrict to the marked reporter
slots: they give the chronological order, up to an origin. The first
report uses $i=1$, so prescribing one common root is enough, and
allowing two independent roots still costs only $O(\log m)$ bits.
These operations use the actual variable cycles and face words on
the numbered action. They do not assume the various inputs share a
common noncrossing order.
[Numbered reading](rewiring-one-bank-of-the-factorial-action.md#reading-the-original-permutation)

For $m$ divisible by four one can in particular ask for $PD$ to be a perfect matching. This divisibility is necessary by sign when $P,D$ are full cycles.
The register continues to read $D$ with no terminal rows. It does
not imply that a sublogarithmic mean length of further selected hub
returns kills the residual group. [Physical checker](verify_three_letter_star_register.py)
