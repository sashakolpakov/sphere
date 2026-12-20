# Independent lattice words on the two commuting pairs

Use the [two commuting pairs](independent-centralizers-on-two-banks-of-the-mother.md)
in $\Gamma=\langle a,A,b,B\mid [a,A]=[b,B]=1\rangle$.
Only the **whole action** on $n$ sites needs to be transitive.
In particular the two permutations $a,b$ may have many joint orbits.
Keep all first returns of $Ba,bA,bBaA$ with all access paths.

On each orbit $O$ of $\langle a,A\rangle$, take the lattice
$$
       L_O=\{(u,v)\in\mathbb Z^2 : a^u A^v\text{ fixes a site of }O\}.
$$
This is independent of the site by commutation. Choose any one
primitive element of this lattice, meaning a nonzero element not
divisible by any integer greater than one **in the lattice**.
Use $a^u A^v$ on this orbit with all access paths. Make an independent
choice for each orbit of $\langle b,B\rangle$ in the same way.
Write $s$ for the sum of $|u|+|v|$ over the two sets of orbits.

Let $H$ be a point stabilizer and quotient it by the normal closure
of the indicated loops based by the access paths. The number of
simultaneous conjugacy classes of actions for which some such choice
at cost $s$ gives the trivial quotient is at most
$$
                      48\cdot8^{4n}\,S_{64n+4s}.                  \tag{1}
$$
This counts the original permutations once. To use the earlier
returns $a,b$, take the shortest positive horizontal vectors on
the respective orbits. Their total cost is at most $2n$. Thus
even allowing disconnected $\langle a,b\rangle$ the cost is linear.
The [two-letter equations per site](signed-permutations-of-three-consecutive-letters-in-the-mother.md#the-change-of-presentation-on-arbitrary-sites)
continue to work. Simply replace the pure products by the selected
words evaluated in the arrow labels there. The change of presentation
uses only commutation, the three mixed returns and transitivity of
the whole action.

## The local permutations

Use one directed edge for every generator arrow. In path order the
five lists are
$$
  (a,A,a^{-1},A^{-1}),\ (b,B,b^{-1},B^{-1}),\
         (a,B),\ (A,b),\ (A,a,B,b).
$$
Read the first two at each site and the others around their cycles.
This uses $16n$ steps. Each occurrence of each generator visits
every arrow of that generator once. At each outgoing end use the
cyclic order $0,1,3,2$ of its occurrences, numbered separately
by generator from zero, counting inverse steps too. Use the reverse
at the incoming end.

Number the 16 steps from zero and give step $i$ initial and final
slots $2i,2i+1$. Turn from each final slot to the next initial slot
cyclically in its list. Let $J$ exchange the two ends of each turn
and $R$ rotate the slots at each arrow end. At each site $RJ$ has
cycles
$$
\begin{gathered}
 (0,24,12,19),\ (1,7,5,3),\ (2,17,10,23),\ (4,21,8,28),\
 (6,26),\\
 (9,15,13,11),\ (14,30),\ (16,29,22,25),\ (18,27),\ (20,31).
\end{gathered}
$$
The local graph is connected and $8-16+10=2$.
The second cycle has end types $a^-,A^+,a^+,A^-$ and the sixth
has $b^-,B^+,b^+,B^-$. At each of these ends use the gap just
before the numbered slot. At the other end of the same arrow
this is the reversed gap, as both lie between occurrences 0 and 1.

## A word for any primitive vector

Within one commuting pair invert and exchange the two generators
as needed to write the chosen word in nonnegative powers of
$p,q$. Choose their order so the four gaps read
$p^-,q^+,p^+,q^-$ cyclically. This is possible because opposite
ends of each letter are opposite in the cycle. Write $(u,v)$ in
these new coordinates, $u,v\ge0$.

Start at any site of the orbit with counters $x=y=0$.
Keep the integer $\lambda=vx-uy$ in the range $0\le\lambda<u+v$.
For $u+v$ steps use $p$ and increase $x$ when $\lambda<u$.
Otherwise use $q$ and increase $y$. The update adds $v$ modulo
$u+v$, so the final counters are $(u,v)$ and the walk closes.
All visits at one site before the final return have distinct
levels $\lambda$. Otherwise the displacement between two would be
a nonzero lattice element parallel to $(u,v)$ with smaller sum
of coordinates, contradicting primitivity.

List the visits in increasing level at incoming gaps and decreasing
level at outgoing gaps of these directed letters. The two lists
on an arrow are opposite since following that letter adds a
constant to the level. The turns at any one site are noncrossing.
In fact the incoming letter is $p$ for $\lambda\ge v$ and $q$
otherwise, and the outgoing one is $p$ for $\lambda<u$ and $q$
otherwise. Thus the outer ranges $\lambda<\min(u,v)$ and
$\lambda\ge\max(u,v)$ use the adjacent pairs $q^-,p^+$ and
$p^-,q^+$ respectively, taking the nearest positions on both
sides of the corresponding corner. All intermediate levels
use one pair of opposite gaps in reverse orders. This includes
the cases when a coordinate is zero.

Each inserted turn therefore splits one circuit in the local
rotation count, keeping the plane equality. The word read by the
walk is the chosen lattice element by commutation. Starting at
one site suffices, since a change of starting site in the same
orbit can be made along commuting generators, and access paths
are arbitrary. Pinning a spanning tree now gives precisely the
based presentation of the quotient.

Apply the [signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles).
Among its 48 readings, naming and orienting each of the $4n$ arrows
costs at most $8^{4n}$. This recovers all permutations, giving (1).


[Local rotation and lattice word checks](verify_independent_lattice_words.py)
