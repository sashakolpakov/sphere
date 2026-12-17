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

## Two independently refining clocks on the same heights

There is a second version with $3m+2$ names. Put an extra name $q$ after $b_m$ in the initial cycle. Pin $q$ by an excursion on $(b_m,q)$ and pin $z$ by an excursion on $(q,z)$. Keep the $m$ singleton excursions on $(a_i,y_i)$.

Now leave each reporting cut switched on the outward path. At the first report swap $(q,y_1)$. At a later report, if the previous index was $j$, perform the star step $(z,b_{i-1})$ and then swap $(y_j,y_i)$. Inductively $y_j$ was the predecessor of $z$ immediately before the new cut; the fresh star step has made $z\to a_i\to y_i$. The new physical cycle is $(z,a_i,y_i)$, and $y_i$ becomes the predecessor for the next report. Keep each triangle at its creation. The inverse in the preceding section still applies, reading only the actual triangles and the initial numerical layer.

Put $T=(1,\tau_2,\ldots,\tau_m)$ on the $m$ positive index sites, where $1,\tau_2,\ldots,\tau_m$ is the order of the reports. Let $P=(1,\ldots,m)$. After the outward path and one seam switch, choose **any two** paths from $T$ down to the identity in the transposition metric, each of length $m-1$, interleaved arbitrarily. Write $U,V$ for their current states. The available word permutations on the surviving $m$ height letters are exactly
\[
                             U V^{-1}P
\]
at these chosen stages. With the initial full $P$ word and any selection of subsequent cycle words from these states, the native group has precisely the resulting presentation. No further hub relations are required by the register. Thus two independently refining noncrossing partitions of the *same* hidden full order act on the same surviving letters, and the cost still grows linearly with $m$ plus total retained hub-word length.

Here is the permutation computation. Set $X_0=z$, $Y_0=q$, $X_i=b_i$, $Y_i=y_i$ for $i>0$. On first return past the $a$ sites the initial permutation sends $X_j$ to $Y_{Cj}$ and $Y_j$ to $X_j$, with $C=(0,1,\ldots,m)$. The outward switches are a permutation $A$ on the $X$ sites fixing $m$, and a permutation $W$ on the $Y$ sites. The first return to $X$ is therefore $W C A$. At the outward endpoint, the star product gives $C A C^{-1}=T^{-1}$ on the positive sites and fixes zero. The path of reporting cuts gives $W=(0\ 1)T$. The seam switch on $Y_0,Y_{\tau_m}$ changes $W$ to $T$ fixing zero. On the remaining paths take $W=U$ and $C A C^{-1}=V^{-1}$, both now fixing zero. Either elementary move of $V$ induces a transposition on its inverse, so both geodesics lift to actual switches on the indicated disjoint site sets. First return past $X_0$ gives $UV^{-1}P$: when a step starts at $m$ it visits zero before continuing from $C(0)=1$, and all other steps already have the displayed successor. The triangle and singleton equations set $z,q,a_i,y_i$ to one, leaving exactly the $X_i$ for $i>0$.

The total number of switches is $4+2m+2(m-1)+2m=2(3m+1)$: four seam-excursion switches, $2m$ private singleton switches, $2(m-1)$ switches on $X$, and $2m$ switches on $Y$ including the reverse seam. The star support contains $z,b_1,\ldots,b_{m-1}$, the outward reporting path contains $q,y_1,\ldots,y_m$, and the two seam excursions and private singleton excursions connect all remaining sites. Between successive $X$ sites a physical row uses at most two other names, and at most one $X_0$ per cycle needs deletion. This gives the asserted constant-factor cost. For either version, the initial layer must be included in that cost even when all other hub words are omitted.

The two-clock construction also works with **two-letter reports**.
Remove each $a_i$ from the initial cycle and omit the $m$ excursions
that pinned $y_i$. The moving report now cuts $(z,y_i)$. With $z=1$
these actual bigons pin all $y_i$, and their $z$ slots and their initial
$y$ slots give exactly the previous inverse. The action now starts on
$2m+2$ names, using $4+2(m-1)+2m=4m+2$ switches, and its switch graph
remains connected. The computation of $W C A$ now holds on the literal
alternating initial cycle before any names are suppressed. Each positive
core cycle of length $k$ lifts to a cycle of length $2k$, or $2(k+1)$
if it visits the extra $X_0$. There can also be a separate cycle with
only $X_0$ on that bank; it need not be retained. These estimates charge
the positive core cycles before any further algebraic rewriting.

Finally, sweeping one of the two refining clocks completely and then
the other implements two independently selected shortest hub paths
between the identity and $T^{-1}$, after conjugating the numerical
circle if necessary. The complementary-geodesic theorem therefore gives
a trivial presentation on every registered $T$ at quadratic raw cost.
The separate two-letter archive means the inverse does not require either
arm to retain its terminal hub words.
[Complementary-geodesic proof](two-adaptive-geodesics-certify-every-permutation.md)

## A factorial signed matching test on the abstract heights

This example distinguishes the size of a reduced height presentation
from the size of its physical lift. Use $2d$ positive positions with
$T=(A_1,B_1,A_2,B_2,\ldots,A_d,B_d)$ in the hidden order, and put
$M=\prod_i(A_i\ B_i)$. Write $C:i\mapsto i+1$ cyclically. For any
$\pi\in S_d$, take
\[
             P(A_i)=B_{\pi i},\qquad P(B_{\pi i})=A_{Ci}.
\]
This is simply a relabelling of the fixed numerical cycle in the
construction. The two marked cycles $P,T$ recover $\pi$ up to the
choice of a common origin and which shore starts.

First refine $U$ from $T$ to $M$ with $V=T$. Since $MT^{-1}$ fixes
the $B$ sites and shifts $A_i$ to $A_{C^{-1}i}$, the effective
permutation $M T^{-1}P$ consists of the private bigons
$(A_i,B_{\pi i})$. Then bring $V$ down to $M$. Split the pairs of
$M$ one after another in any order. At index $i$ first split in $U$
and then in $V$. The effective state between these two switches is
$(A_i\ B_i)P$, and between pulses it is $P$.

The two daughter words at pulse $i$ result from cutting the numerical
circle immediately before $A_i$ and $B_i$. The arc from $A_i$ until
just before $B_i$ consists of complete private pairs followed by the
single letter $A_{\pi^{-1}i}$. The opposite arc consists of
$B_i$ and complete private pairs. The complete-pair assertion remains
true if $\pi i=i$. The private bigons and the first daughter at every
pulse give the trivial abstract group. Every individual private pair
is separated at only one pulse. Thus in the **abstract** occurrence
array its template can erase its complete copies from both directions,
if none of those copies is required as a positional register. This
last qualification matters: without the numerical layer, a list of
private bigons and singletons need not remember their matching at all.

The chronological two-letter archive does retain the two orders, but
the physical lifts of the effective letters in a pulse are generally
longer than one letter. Apart from the seam, the occurrence of $X_s$
is immediately preceded by $Y_{U^{-1}s}$. Splitting the pair $i$ thus
changes the marker on both $X_{A_i}$ and $X_{B_i}$. The actual frozen
template is a four-letter word, and equality of the two abstract
$X$ words does not give literal alignment on the alternating physical
array. The example proves triviality for all the registered
permutations at the raw cost. It gives no linear-size estimate for
the registered arrays after erasure.

## An arbitrary numerical permutation

In the two-letter construction the numerical $P$ can be any permutation
of the $m$ positive names. The marked $T$ is still full. Adjoin a site
$0$ and define $C$ by replacing the arrow $P^{-1}(1)\to1$ with
$P^{-1}(1)\to0\to1$. Put the initial arrows $X_s\to Y_{Cs}$
and $Y_s\to X_s$ as before, taking all initial cycles. At the two base
excursions the predecessors of $X_0$ and $Y_0$ are $Y_0$ and
$X_{C^{-1}(0)}$, respectively. On the outward star path the fresh
source whose target is $Y_i$ is $X_{C^{-1}i}$. The $X$ star excludes
$C^{-1}(0)$, and the two seam excursions connect this last site to the
rest. The same calculation gives $W C A$ and after the seam gives
$U V^{-1}P$ on first return to the positive names. Every arrow and
every switch here is defined even when the chosen base arrow was a
singleton.

The inverse uses the reporters to enumerate the $Y$ slots in $T$ order.
In the marked initial rows, each $X_s$ immediately follows $Y_s$ and
immediately precedes $Y_{Cs}$. The two seam labels can be marked at
constant cost. Thus the initial rows read $P$ on the registered
positive names regardless of their number of cycles. Equivalently the
input is a pair $(T,P)$ up to simultaneous conjugacy and at most a
choice of $T$ origin.

## A matched edge against a circle of pinned reference sites

A different choice of $P$ gives a sparse algebraic test with only
reference letters in the long intervals. Take a hidden order
\[
 T=(h_1,a_1,h_2,a_2,\ldots,h_d,a_d),\qquad M=\prod_i(h_i\ a_i).
\]
On the $h$ sites let $P$ be the full numerical successor $H$. On the
$a$ sites let it be any fixed-point-free involution $\pi$. Distinct
matchings are read from $(T,P)$ up to at most $2d$ choices of root.
At $U=M,V=T$, the effective $M T^{-1}$ acts by $H^{-1}$ on the $h$
sites and fixes all $a$ sites. Consequently each $h_i$ is an effective
singleton at this stage, and the $a$ pairs are unchanged.

Bring $V$ to $M$. For each matched pair $\{i,j\}$, remove the two
corresponding transpositions first in $U$ and then in $V$. Between
these removals the effective permutation is
$(h_i\ a_i)(h_j\ a_j)P$. Its two cycles meeting that matched pair
are complementary numerical $h$ intervals, one with the sole data
letter $a_i$, the other with the sole data letter $a_j$. This follows
by starting at $a_i$: its next site is $h_j$; numerical $h$ steps
continue until the step whose old target was $h_i$, which now returns
to $a_i$. All other data edges are separate two-cycles. Thus the
initial matching words, the reference singleton words and one of the
two daughters per edge present the trivial group for every matching.

One can always choose the shorter daughter. The total raw physical
cost is $O(d+\sum_{\{i,j\}}\operatorname{dist}_H(i,j))$ with
universal constants, using the two-letter lift. Choosing a different
root on $T$ changes only the seam terms. At the reference stage the
literal word for $h_i$ is $(Y_{a_i},X_{h_i})$, apart from the
distinguished seam. In later intervals the same shoulder precedes
$X_{h_i}$ until $i$ is processed, after which $Y_{h_i}$ precedes it.
An effective singleton therefore cannot automatically be erased from
every subsequent physical comparison row.
