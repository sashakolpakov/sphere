# Paired activations in the free mother

Use [the two positive words](two-positive-words-from-the-same-coset.md)
on $m$ sites. Permutations compose rightmost first. Choose $U,t$,
put $h=tU$, and activate any cycles of $h$ and $t$ independently.
Use exponent one on an inactive cycle and one plus the cycle length
on an active one. The two coefficient permutations are then
$$
               U=t^{-1}h,\qquad V=h t^{-1}=tUt^{-1}.
$$
For the transfer require transitivity of $U,V$ and
$c(U)+c(V)+c(UV)=m+2$. Write $n=c(U)$. Call the $U$-cycles rows.
The group has letters $y_i$ and relations
$$
      y_{hi}\cdots y_{h^{a_i}i}=y_{ti}\cdots y_{t^{b_i}i},        \tag{1}
$$
where $a_i,b_i$ are the chosen exponents on $h,t$.
The following test proves triviality over groups. It permits paired
cycles on which neither row nor column elimination by a single
occurrence can start.

## Contact rule

At each site $i$ list a $T$ contact if its $t$-cycle is active, then
an $H$ contact if its $h$-cycle is active. Read the resulting lists
in forward cyclic order on each row. Removal of a cycle erases all
its contacts. Start with exactly $n$ active cycles in total.

* If a row has just one contact, remove its cycle.
* Alternatively choose a batch of disjoint pairs of active cycles,
  disjoint meaning that no cycle is used in two pairs. The two cycles
  within each pair are of opposite types and lengths $l,l+1$.
  Temporarily call the shorter one $E$ and the longer one $F$.
  Start them at $p,q$ and read them forward as $p_0,\ldots,p_{l-1}$
  and $q_0,\ldots,q_l$. For $0\le j<l$ require their two contacts
  at $p_j,q_j$ to be on the same row. The initial row at $j=0$
  contains only those two contacts. Clear that pair of contacts.
  For $1\le j<l$ clear the two contacts at index $j$ when they
  are adjacent in the remaining cyclic list, **$H$ followed by $T$**.
  At the final matched index $l-1$ either order suffices. Use any
  interleaving of the pairs respecting their individual index orders.
  After all these clearings each surplus contact at $q_l$ must be
  alone on its row. Remove all the chosen cycles.

For the batch, test the initial rows before any of its clearings.
Different pairs may use the same row at noninitial indices, and a
surplus row may have contained matched contacts from other pairs.
All indices refer to occurrences, so two types can use the same
site. No ordering of the remaining contacts is changed.

**Claim.** If these operations remove every active cycle then (1)
presents the trivial group.

## Proof over groups

Let $z_i=y_{ti}$. Put $H_i$ equal to one full cyclic product of the
$y$ letters on the $h$-cycle starting at $hi$, or one when inactive.
Define $T_i$ on $t$ starting at $ti$ in the same way. Then
$$
 \begin{aligned}
 z_{Ui}&=H_i^{-1}T_i z_i,\\
 H_{hi}&=z_{Ui}^{-1}H_i z_{Ui},\qquad
 T_{ti}=z_i^{-1}T_i z_i.                                        \tag{2}
 \end{aligned}
$$
The first equation is (1) and the others rotate a product by one
letter. In traversal order the two contacts act on the left by
$T_i$ and then $H_i^{-1}$. Thus one surviving contact around a
row is trivial by closure, and its whole cycle is trivial by
conjugation in (2).

On an initial row, denote the $H,T$ sites by $u,v$ respectively,
regardless of which cycle is longer. Closure gives $H_u=T_v$.
The open interval after $H_u$ and before $T_v$ contains no surviving
contact, so $z_{Uu}=z_v$. These facts give $H_{hu}=T_{tv}$.
Inductively each next matched pair of contacts has equal product
values. Its two left factors cancel when adjacent. The same empty
interval in the prescribed direction gives the equality of the
conjugating letters needed for the next transfer. Such clearings
preserve all products across the cleared intervals, hence also all
later empty interval tests. At the final index no further conjugation
is needed. Closure now kills each surplus contact, and therefore
its whole cycle. The initial equalities kill all partners.

After all removals we have proved all the activated products trivial.
Consequently $z$ is constant along every row $D$, with common value
$x_D$. The resulting presentation is **exactly** one positive word
per originally active cycle, reading the $x$ letters of its rows
in cycle order. Indeed on an $h$-cycle the factors are
$y_{hi}=z_{Ui}=x_{[i]}$ where $[i]$ denotes the row, and on a
$t$-cycle they are $y_{ti}=z_i=x_{[i]}$. Conversely these words
imply (2) under that substitution.

Process the positive presentation in removal order. A singleton row
appears only once in its remaining word and eliminates that letter and
word. In a batch each pair of words agrees up to the final extra
letter, in the chosen readings. The two words are equivalent to that
extra letter being one and the shorter word being one. Do this for
all pairs before eliminating the initial rows. Each initial letter
occurs once in its shorter word and nowhere else in the remaining
system. All surplus rows are distinct, and after this operation
neither they nor the initial rows occur in any later word. Thus each
pair costs exactly two rows and two words. The starting equality of
counts leaves no free letter, proving the claim.

The test also permits multiple batches and arbitrary inactive
occurrences in the gaps. For fixed $m$, the number of passing rooted
actions with the activation choices up to renaming is bounded by
$$
                    C^m \sum_{j\le30m} S_{4j}.
$$
Indeed the total exponent cost from the cited transfer is
$2(c(h)+c(t))$ plus the sum of activated lengths, at most $6m$.
The choices of certificates, including starting sites, partner
associations and removal orders, are not part of this inventory.

## A family with two independent permutations

On $5d$ sites let each index $i$ have sites $p_i,q_i,e_i,d_i,z_i$
(the last two are site names). For permutations $\rho,\sigma$ on
the $d$ indices use
$$
 \begin{aligned}
 U &: (p_i\ q_i),\quad(e_i\ d_i\ z_i),\\
 t &: (q_i\ e_i\ z_{\rho i}),\quad
       d_i\mapsto p_i,\quad p_i\mapsto d_{\sigma i}.
 \end{aligned}
$$
Activate precisely the $h$ pairs $(p_i\ e_i)$ and the displayed
$t$ triples. The batch starts at $p_i,q_i$ and its last matched
contacts are the two at $e_i$. These are in $T,H$ order and
cancel. The surplus contacts are the $z_{\rho i}$, one per
remaining row. This verifies the full group independently of
$\rho,\sigma$. No row starts with just one contact.

Here $V$ has cycles $(d_{\sigma i}\ e_i)$ and
$(z_{\rho i}\ p_i\ q_{\rho^{-1}i})$. Hence the $U,V$ orbits are
exactly the joint $\rho,\sigma$ orbits with all five roles attached.
For $UV$ the $p$ sites follow $\rho^{-1}$, the $d$ sites follow
$\sigma^{-1}$, and the $q$ sites return in three steps via $e,z$
with permutation $\rho^{-1}\sigma\rho^2$. Thus the coefficient
test is precisely transitivity and
$c(\rho)+c(\sigma)+c(\rho\sigma)=d+2$. The group test alone in
this family allows arbitrary partner associations. The coefficient
test still limits them to plane pairs.

## Recovering unnamed partners

For this criterion even arbitrary batches have at most $C_0^m$
passing rooted actions, for an absolute constant $C_0$. The point
is to recover the registration $t$ without printing partner indices
or an elimination order.

Store the rooted plane pair $U,V$ up to renaming. This costs $O(m)$
bits by the [rooted tree and stub code](one-sided-turns-in-the-signed-power-family.md#recovering-the-registrations)
applied to their bipartite rotation graph. At each row mark one
of the following roles and the indicated typed contacts.

* For a singleton removal mark its contact.
* For the initial row of each pair mark its two starting contacts,
  identifying which belongs to the shorter cycle.
* For a surplus row mark its surplus contact.

These roles exhaust all rows exactly once by the proof above.
Mark the sites and types of all active contacts as well. For each
singleton or shorter cycle mark the successor of its indicated
contact along that cycle, again retaining the type. Each of these
marks costs a bounded number of bits per site.

Send every $H$ contact at $i$ to the output flag of type $H$ at
$hi=tUi$, and every $T$ contact to the output flag of type $T$
at $ti$. On each $V$-cycle order the flags at a common site as
$H,T$. This is a cyclic order isomorphism from the contact lists
on the corresponding $U$-cycle. Indeed the two successive slots
$H$ at $i$, $T$ at $Ui$ become $H,T$ at $tUi$ since $Vt=tU$.
The statement also holds after restricting the lists to arbitrary
subsets.

On the output flags mark the images of the **last** matched pair
of contacts from each paired removal. They are precisely the two
flags at $p_0,q_l$ of their respective types. On each $V$-cycle
these chosen pairs are noncrossing, even across batches. For two
crossing pairs the first one cleared would still be separated in
both directions by the other, contradicting adjacency. For $l=1$
the initial row itself gives adjacency. The order isomorphism just
proved transfers this argument to the output flags. A parenthesis
string from any specified cut of each $V$-cycle therefore stores
the entire pairing in linear length.

Now a marked surplus $q_l$ finds its paired $p_0$ by this string,
and the row at $p_0$ gives $q_0$. Hence the registration of the
whole surplus row is known. Its one specified arrow is
$tq_l=q_0$ if $F$ has type $T$, or $tUq_l=q_0$ if it has type
$H$. One arrow determines all others on the row by $Vt=tU$.

It remains to register the singleton and initial rows. Starting
at their indicated singleton or shorter contact, follow the
corresponding cycle backwards as far as possible using installed
inverses. The steps are $t^{-1}$ or $U^{-1}t^{-1}$. Stop as soon
as the successor mark of the indicated type occurs, including
at the starting site itself. It is the correct mark since each
such cycle has exactly one. The forward arrow from the indicated
contact to this successor again registers its whole row. Defer a
row on meeting a missing inverse before its mark.

This process cannot stall on valid input. In reverse removal order
every other site of the relevant cycle lies on a row already
registered. Indeed its own row contains that type only once when
removed. No earlier removed row can carry a contact still active
at this step. No other initial row of its batch can contain such a
contact either, and all surplus rows are installed. Thus the entire
reverse path up to the mark is available when needed. The existence
of this order suffices since each successful installation uses the
true registration. This proves the bound. In particular independent
choices of partner names inside repeated copies of the construction
do not give a factorial factor in the rooted count.

## Integral check for arbitrary activations

Let $M$ have one row per $U$-cycle and one column per active cycle,
with entry the size of their intersection. Fewer than $n$ columns
force singularity. For exactly $n$ columns the absolute determinant
of the exponent matrix of (1) is
$$
                             |\det M|^2.                         \tag{3}
$$
Indeed use additive $z$ variables and adjoin one variable per active
cycle defined as its cyclic sum. This changes the determinant only
by sign. In the $z$ equations of (2), sum the rows on each $U$-cycle
and keep all but one original equation there. The sums have zero
$z$ coefficients and block $M$ up to column signs on the new
variables. In the complementary minor the retained differences
eliminate all but one $z$ per row by unit pivots. The defining sums
on these constant values give $M^T$, proving (3). In the one-index
example the two-by-two matrix is $((1,1),(1,2))$, so a unique
perfect matching of its support is unnecessary.

[Direct checks of the words, batches, orbit tests and determinants](verify_paired_activations.py)

## Arbitrary extra lengths give an exact square presentation

There is also a simultaneous reduction when the longer cycles
have different, unrestricted surplus lengths. It leaves a group
test on the surplus contacts alone. Take one batch containing
all the active cycles. Keep the same initial and ordered clearing
conditions, but require $H$ then $T$ **even at the last matched
index**. Allow $F$ in each pair to have length $l+k$ for arbitrary
$k\ge1$, without a singleton condition on the $k$ extra contacts.
Here the starting count of active cycles need not equal $n$.

On the surviving contacts use two permutations. Let $R$ read
the remaining cyclic lists on the rows. Let $P$ read
$q_l,\ldots,q_{l+k-1}$ cyclically in each longer cycle, with a
type $H$ or $T$ on each such $P$-cycle. These are permutations of
contacts, even when two contacts occupy the same original site.
The presentation is exactly one letter $x_c$ per such contact,
with
$$
 \begin{aligned}
           x_c x_{RPc} &= x_{Rc} x_{Pc} &&\text{for each contact }c,\\
        \prod_{c\in J}^{P}x_c &=1 &&\text{for each type }T
                                \text{ cycle }J,\\
        \prod_{c\in J}^{P}x_{Rc} &=1 &&\text{for each type }H
                                \text{ cycle }J.                   \tag{4}
 \end{aligned}
$$
Add a free letter for each noninitial row with no surviving
contact. Thus solving (4) over groups, with no such empty row,
suffices for a pass. The exponential decoding argument for a single
surplus contact used its direct successor $q_0$. For (4) there
can be arbitrarily many steps before that successor.

**Forward substitution.** Use (2) and put a value in each gap
between consecutive contacts, including the gap inside a site with
both types. This is just the running value, initially $z_i$ on
entry to site $i$. When a matched pair clears, its outside values
agree. For matched index $j$ let $A_j$ be the common product
$H_u=T_v$. The letter on both sides at that step is
$w_j=z_{Uu}=z_v$, the value inside the pair in the order from $H$
to $T$. Thus $A_{j+1}=w_j^{-1} A_j w_j$ for successive indices.
The two initial products agree and have the identical first $l$
letters $w_0,\ldots,w_{l-1}$. This forces the product of the
surplus letters to be one. At $q_l$ the product of the whole
longer cycle, in this reading, is
$$
              A_l=w_0\cdots w_{l-1}=A_0.
$$
The same conjugation formula holds through the step $j=l-1$.

Write $x_c$ for the value just before a surviving contact, and
$W_c=x_{Rc}x_c^{-1}$. Its full product is $W_c$ at a $T$ contact,
$W_c^{-1}$ at an $H$ contact. Its first letter is $x_c$ at $T$
and $x_{Rc}$ at $H$. These give the two cycle equations of (4).
Rotation to the next surviving contact of the longer cycle gives
$$
                    W_{Pc}=x_c^{-1} W_c x_c.
$$
Conjugation by $x_{Rc}=W_c x_c$ has the same effect. The wrap
from the last survivor to the first uses the identity $A_0=A_l$.
This conjugation equation is exactly the square in (4).

**Inverse substitution.** Start with (4). Use $x_c$ as the gap
before $c$, and put an arbitrary value on each noninitial empty
row. Read $A_l$ off the first surplus contact from $W$ with the
specified sign. All the surviving full products are determined
by conjugation. Restore the cleared pairs in reverse clearing
order, leaving the initial rows for last. For $j\ge1$ the gap
where the pair is to be inserted has a known value $v$. In the
restored list it must satisfy
$$
                v=A_j w_j=w_j A_{j+1}.
$$
Hence insert the inside value $w_j=v A_{j+1}^{-1}$ and set
$A_j=w_j A_{j+1}w_j^{-1}$. This works also for nested pairs on
the same row. For the initial pair set
$w_0=A_l(w_1\cdots w_{l-1})^{-1}$, put $A_0=A_l$, and give the
outside of the pair value $A_0 w_0$. These choices satisfy the
remaining conjugation identity, since conjugating $A_l$ by its
own word $w_0\cdots w_{l-1}$ fixes it. The initial rows are
distinct and each contains only this pair.

The product on each shorter cycle now reads $A_0$, and so does
its partner by the surplus equation. The rotations just restored
therefore give the actual products of the letters everywhere.
Fill the gaps without contacts by unchanged values to obtain all
$z_i$, including at sites whose two contacts were restored at
different times. This is inverse to the forward substitution and
proves the stated presentation.

## Realizing arbitrary mixed square systems

Conversely, start directly with permutations $R,P$ on $d>0$
contacts and colour each $P$-cycle $H$ or $T$. Require the connected
plane test
$$
      R,\quad P R P^{-1}\quad\text{transitive together},\qquad
      2c(R)+c(R P R P^{-1})=d+2.                                 \tag{5}
$$
If (4) presents the trivial group this input occurs in a passing
paired activation on at most $5d$ sites. In particular for the
number $D(d)$ of such rooted inputs up to renaming we have
$$
                 D(d)\le C^d\sum_{j\le150d}S_{4j}.               \tag{6}
$$
There is no choice of a common type required across the cycles.

First, for each $P$-cycle insert one new contact $q$ just before a
chosen contact of that cycle. Add a fixed contact $p$ of the
opposite type. On the two new contacts use the transposition
$(p\ q)$ as a new row of $R$. Call the enlarged permutations
$P_0,R_0$. In the bipartite rotation graph of (5), use one edge
from the second copy of the row containing $i$ to the first copy of
the row containing $Pi$, for each $i$. Orders on the second copies
are read at the tails in $R$ order, and those on the first copies
at the heads in $R$ order. Thus the induced rotations on the heads
are $P R P^{-1}$ and $R$. The insertion replaces one edge by a
three-edge path through the new row and its second copy. Connectivity
and the plane equality persist.

For each type $H$ contact $i$, insert a spare site $d_i$ immediately
after $i$ in its $R_0$ row. This gives $U$. Use the permutation
$$
 \begin{array}{ll}
        ti=P_0 i                         & (i\text{ of type }T),\\
        ti=d_{P_0 i},\quad t d_i=P_0 i   & (i\text{ of type }H).
 \end{array}
$$
Thus $h=tU$ agrees with $P_0$ on type $H$ and $t$ agrees with it
on type $T$. Activate just these cycles. The rotation graph of
$U,tUt^{-1}$ doubles each edge of type $H$ in parallel. Indeed the
first copy sees $P_0 i,d_{P_0 i}$ and the second sees them in
reverse order. The operation adds one two-step circuit per new
edge and leaves the pair connected. The two initial contacts in
each new row clear as a pair of matched length one. The reduction
to (4) gives exactly the chosen system.

There are $d+2c(P)$ contacts and at most $d+c(P)$ spares. Mark
old contacts with their types and mark the new and spare roles.
First return of $U$ on old contacts recovers $R$. For $P$, read
the first return of $h$ on old $H$ contacts and of $t$ on old
$T$ contacts. Root at an old contact. The cost bound for (1) and
these finite marks prove (6).

## What information can survive a longer surplus

For the single batch giving (4), unbounded log count per original
site is equivalent to unbounded $\log D(d)/d$. Here are the
details that allow an arbitrary number of components after clearing.

In the original connected plane graph use one edge per active
contact, indexed by its output flag. First drop unused edges and
split any doubly used edge into parallel copies. The first side
sees $T,H$ and the second $H,T$ at a common site, so this keeps the
plane rotations. On the second side the edges read their source
contacts in row order by the order isomorphism above. Delete the
images of all matched contacts except the last pair of each matched
run. At each second vertex bypass the two edges of each last pair,
in clearing order. They are adjacent at that step by the contact
rule. An adjacent bypass preserves plane rotations componentwise,
since its two ends can be joined in their common corner. Discard
empty vertices.

At the other side of a bypass the two ends are $p_0$ on the
initial row and $q_l$ on the longer cycle. The initial row now
has valence two. Suppress it to continue the incoming edge at
$q_0$ directly to $q_l$. Thus at the last survivor of every longer
cycle the edge now reads the wrap to the first survivor. Every
other survivor already had its correct head. The result is exactly
the bipartite graph used for (5), with $R$ and $P$ as in (4).
In particular each connected component is plane.

The row and its second copy must be in the same component on a
pass. Give an arbitrary integer to each component, and let
$x_c$ be the number on the first copy of the row containing $c$
minus the number on its second copy. These additive labels satisfy
the squares since they are constant on rows. They sum to zero
around each $P$-cycle since the second copy for $c$ and the first
for $Pc$ share an edge. They satisfy both types in (4). Triviality
forces all the differences to vanish, proving the assertion. So
each component is invariant under $R,P$ and itself passes (4),
by setting all other components to one.

Finally the rooted plane graph before clearing and finite marks
per site specify the entire bypass graph in the original site
names. Mark the output flags used, the initial contacts, the
survivors, and the successor on each shorter cycle of its initial
contact. Use the same parentheses as before for the last pairs of
output flags. At each initial row these identify $q_l$ via $p_0$.
No cyclic order of names or partner table is needed.

Visit the components in order of first discovery from any fixed
enumeration of the original rooted chart. Supply one rooted input
of (5) per component, rooting it at the head of the first edge
there. A connected rotation graph with an indicated edge and
specified sides admits at most one alignment preserving the
rotations and that edge. This installs the permutation $P$ in the
actual surviving contact names. It determines the true next
contact of every survivor, replacing each incoming step to $q_l$
by a step to the corresponding $q_0$. Hence it registers every
noninitial row, since none can be empty on a pass. The inverse
walk to the marked successor on each shorter cycle registers the
remaining rows as in the single-surplus decoder.

The component sizes sum to at most $2m$. Their ordered lists of
sizes cost $O(m)$ bits, and a uniform exponential bound on $D$
therefore gives an exponential bound on this whole extension.
The reverse implication is the construction for (6).

The [checker](verify_paired_activations.py) also compares literal
solutions with (4) over the symmetric group on three letters,
including longer runs with noncommuting labels.
