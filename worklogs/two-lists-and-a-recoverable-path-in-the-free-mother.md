# Two lists and a recoverable path in the free mother

Use the six returns $t,p,q,pt,qt,qp^{-1}$ of $F(t,p,q)$.
Here is a family with $n!$ inputs, a free choice of word at
every step and only a binary rank test. The
[arbitrary-order equations](short-active-words-and-exact-gap-equations-in-the-mother.md#a-separate-order-on-the-pairs-and-a-shorter-transfer)
turn each input into a matching on $n+1$ pairs that recovers
the input with one marked site. Two extra pairs remove that mark.

## Rule

Start with one list of $n$ sites in fixed numerical order and
one empty list. Attach words $X_1,\ldots,X_n$ in a common free
group to the sites and put $X_0=1$. Choose the sites in **any
permutation**. At a choice write the list containing that site
as $P,z,Q$, where $z$ is the site's current word. Write $B$
for the other list. Choose a word $g$. Remove the site and
replace the lists by
$$
        z^{-1}\operatorname{rev}(P),\quad
        (z^{-1}Q,\ g^{-1}\operatorname{rev}(B)).                 \tag{1}
$$
Multiplication on the left affects every entry and
$\operatorname{rev}$ only reverses the order of entries.
With $z_i,g_i$ in chronological order require
$$
           [z_i]+[g_i]\quad (1\le i\le n)
            \quad\text{independent over }\mathbb F_2.           \tag{2}
$$
For example $X_s=1$ throughout and $g_i$ a new letter at each
step work by triangularity. Another choice starts with distinct
basis letters and takes $g_i=1$. Each $z_i$ then ends in the
chosen site's letter with only earlier sites' letters preceding it.

Set
$$
 b=\sum_{s=1}^n |X_{s-1}^{-1}X_s|+
                  \sum_{i=1}^n(|z_i|+3|g_i|).
$$
If $T(n,b)$ counts the permutations admitting price at most $b$,
then for an absolute $c$,
$$
         T(n,b)\le c^{n+b}\sum_{j=6n+4}^{7n+6+b} S_{4j}.         \tag{3}
$$
Unbounded $\log(1+T(n,b))/(n+b)$ suffices. This requires
control of the price in addition to the $n!$ count.

## Reverse rule

Fix the permutation and choose arbitrary $z_i,g_i$ satisfying
(2). Split the second output of (1) after $|Q|$ entries using
the known site order. Undo the left multiplications, restore
the two reversals and put $z_i$ back. This determines all the
$X_s$. Equivalently, for the site chosen at time $k$,
$$
      X_s= W_1(s)\cdots W_{k-1}(s) z_k,
      \qquad
      W_i(s)=
      \begin{cases}
          z_i & s\text{ is in the chosen list at step }i,\\
          g_i & s\text{ is in the other list}.
      \end{cases}                                              \tag{4}
$$
Neighbouring sites have identical factors through the first
time either is chosen. Indeed until then they are consecutive
within one list, in either order, by (1). Thus in the initial
variation only a suffix from the later visit is charged.

## From the lists to the Schreier matching

Use sites $L_0,R_0,1,\ldots,n$ in this cyclic order starting
at $L_0$. If the permutation is $s_1,\ldots,s_n$, use as pairs
the successive edges of the path
$$
                    L_0,R_0,s_1,\ldots,s_n.
$$
Give each end site one endpoint slot and each internal site
two consecutive slots. Incoming and outgoing refer to the path.
Insert pairs in path order. The slot order within each internal
site will depend only on the site permutation.

For the gap equations assign initial prefix values $1$ at
$L_0,R_0$ and $X_s$ on the numerical sites. At an internal site
use that value at its incoming slot. For its outgoing slot
multiply the value on the right by $g_i$ at step $i$ below.
The gap words are the successive differences of these assigned
values. They cost at most the initial variation plus
$2\sum_i |g_i|$ by the triangle inequality. Start the list at
$L_0$ and omit the final gap.

Read the gap words and the already inserted endpoint words
from the origin. An opening contributes $A^{-1}$ and its close
contributes $A$. A pair can be inserted precisely when the
current prefix values at its two slots coincide, since their
difference is the interval reading. Insertion multiplies
every prefix strictly between the slots on the left by
$y A^{-1} y^{-1}$, where $y$ is the common value. Up to a
common left translation one may equivalently multiply the
complementary arc by $y A y^{-1}$.

Just before step $i$, let $L,R$ be the previous and current
sites of the path, initially $L_0,R_0$. The pair to insert
runs from the outgoing slot of $L$ to the incoming slot of
$R$. Its two values agree at some $y$, initially one. The
two lists are the unvisited sites on the two arcs, both read
from $R$ toward $L$, with the incoming values left multiplied
by $y^{-1}$. They have the specified initial state.

Put the outgoing slot of $R$ on the side of its incoming
slot **away from** the arc containing the chosen site. Its
value is $y g_i$ since no previous pair separates the slots
at $R$. Choose the word of the pair so the chosen arc is
multiplied on the left by
$$
                         y g_i z_i^{-1} y^{-1}
$$
up to common left translation. Use $A=z_i g_i^{-1}$ when
the chosen arc is between the two slots in linear order and
its inverse otherwise. The chosen site's value $y z_i$ thus
becomes $y g_i$. The next pair can be inserted.

Relative to this new common value, the two old arcs were
multiplied by $z_i^{-1}$ and $g_i^{-1}$ respectively. From
the chosen site toward $R$ the two new arcs read the old
prefix backwards and the old suffix followed by the other
arc backwards. This is (1) with $R$ and the chosen site now
serving as $L,R$. All slot orders can be fixed in advance
by running the rule on site names alone.

After the last choice the final pair has equal values. Use
one new letter on it. All interval equations now hold, and
(2) with this last letter gives full binary rank. The total
price for the gap test is at most $b+1$. Mark the last site
of the path among the $n$ numerical sites. This determines
the grouping into sites by the slot counts. Contracting the
slots of each site and following the path from $L_0$ gives
the permutation. Thus at most $n$ permutations give the
same matching. Applying the gap estimate with $m=n+1$ and
$L=b+1$ gives (3).

For a literal injection add two nested pairs in four new slots
immediately after the last site's slot, with empty internal
gaps, fresh letters and placed last in insertion order. The
old gap if present goes after the four slots. Both new readings
are empty. Look for four consecutive slots forming two nested
pairs in the numerical part. Any such window meeting a new
slot must include all four, since the outer pair encloses the
inner pair and the window's pairs are nested. A disjoint
window lies within a succession of two-slot sites, possibly
ending with the terminal singleton. If it starts on a second
slot the middle two are a loop at the same site. If it starts
on a first slot it would pair two complete sites twice. Both
are impossible in the path. Thus the new window identifies
the last site's slot uniquely, giving $n!$ different matchings
at $m=n+3$ with the gap price increased by two.

[Checks of the list rule, path recovery and free-group equations](verify_two_list_pivots.py)
