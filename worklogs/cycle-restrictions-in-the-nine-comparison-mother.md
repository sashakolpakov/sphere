# Two independent restrictions of a permutation in the nine-comparison mother

Fix a cyclic permutation \(s\) on \(d\) sheets. Take an arbitrary permutation
\(p\) and two arbitrary subsets \(I,J\) of its cycles. Write \(p_I\) for
the permutation that copies the selected cycles and fixes the other sheets.
Use the five rows \(1,s^{-1},p,p_I,p_J\) in the [nine-comparison
quotient of the mother group](nine-permutation-comparisons-in-the-quaternion-mother.md).
The omitted comparison is the one between \(p_I\) and \(p_J\).
The subsets may overlap. All products below are written in traversal order.

There is an exact criterion for the nine families of first returns to
normally generate the point stabilizer. It also decides whether its
quotient by those returns is finite. The number of successful actions
is at most \(C^d\) for an absolute \(C\), even if the origin of the
clock is distinguished. The proof uses transpositions, cyclic
orders, and abelianization.

For a permutation \(v\), let \(c(v)\) include its fixed points and set
\[
           \delta_s(v)=d+1-c(v)-c(vs).
\]
The entire test on the original sheets is
\[
    \delta_s(p_I)=\delta_s(p_J)=0,\qquad
    \delta_s(p_{I\cup J})=\delta_s(p).
\]
Failure gives a quotient onto \(\mathbb Z\). Passing gives the trivial
group. All three equalities can be checked in linear time.

## Reducing the actual words to a chord matching

After the first return of the full clock has been imposed, set its
successive arrow weights equal to one (a spanning path and its closing
relation). The arrows of \(p\) have independent weights on each cycle
subject to their cyclic product being one. On each selected cycle the
singleton returns of \(p p_I^{-1}\) identify the corresponding arrows
of \(p_I\) and \(p\). On each unselected cycle the singleton returns
of \(p_I\) kill its arrows. All the remaining returns of these words
reduce to the already imposed \(p\)-cycle relation. Apply the same
argument to \(J\). The only rows left are the cycles for traversing
\(p,p_I,p_J\), respectively, each followed by one forward clock step.

Use a common transposition expansion for these three rows. For each
cycle \((i_0,i_1,\ldots,i_{l-1})\) of \(p\) of length \(l\ge2\),
replace its first slot \(i_0\) in the clock by \(l-1\) consecutive
slots \(b_1,\ldots,b_{l-1}\), and pair \(b_j\) with \(i_j\).
Choose \(i_0\) by the rooted clock order. Keep each fixed point as
one unused slot. Write \(M\) for the resulting matching, \(I',J'\)
for the corresponding sets of chords. There are at most \(2d\) slots.

Give the arrow \(b_j\to i_j\) weight \(y_j\) and its reverse the
inverse weight. In a selected cycle, entry at the first pivot slot
emerges immediately after \(i_1\) with weight \(y_1\).
Entry at \(i_j\), for \(1\le j<l-1\), emerges immediately after
\(i_{j+1}\) with weight \(y_j^{-1}y_{j+1}\), and entry at the last
site emerges after the pivot with weight \(y_{l-1}^{-1}\). Here an
emergence means the next original slot in clock order. In an unselected
cycle one simply follows the clock with unit weight. These expressions
freely parametrize the original cycle weights with product one, using
partial products as inverse coordinates. Thus the expanded system
has exactly one generator per chord and three families of relators.
For each \(R=M,I',J'\), start at a slot, cross its chord if in \(R\)
(recording the signed generator), and advance one slot on the clock.
Read the resulting cycle words \(W_R\). This is an isomorphism on
the full return quotient.

## An exact rank test

For a set \(R\) of chords, let \(A_R\) be its skew interlacement
matrix over \(\mathbb Q\). Orient each chord from its first end to
its second. In row \(i\) enter the signed number of ends of chord
\(j\) strictly between the ends of \(i\), counting first ends
positively. Its entries away from the diagonal are zero unless the
ends alternate. Put \(A=A_M\) and \(D=I'\cup J'\). The test is
\[
            A_{I'}=A_{J'}=0,\qquad
            \operatorname{rank}A_D=\operatorname{rank}A .
\]

The vectors of exponent sums of \(W_R\) span \(\ker A_R\) in the
coordinate space on \(R\). Given chord coordinates \(t_j\), take a clock
potential whose increment across a slot is \(+t_j\) or \(-t_j\) at the
two ends and zero elsewhere. This potential exists and is unique up to a
constant. It is invariant under the matching step followed by the clock
step if and only if \(A_Rt=0\), by summing those increments on the interval
between matched ends. Invariant potentials are arbitrary constants
on the cycles of that successor. The coordinate vector recovered from
a single cycle indicator has entries equal, up to overall sign, to
the exponent sums of its signed cycle word. In particular, for a
nonempty clock,
\[
          \operatorname{rank}A_R=|R|+1-c_R,
\]
where \(c_R\) is the number of successor cycles, including cycles
with empty words. Reversing a generator only reverses its coordinate. For a
whole-cycle subset \(B\), the expansion has \(d-c(p_B)\) active chords,
and its successor suppresses to \(p_Bs\) without losing any cycles.
Thus the matrix rank equals \(\delta_s(p_B)\), proving the stated
form of the test directly in permutation language.

Take the symplectic vector space \(V=\mathbb Q^M/\ker A\) with the
induced alternating form. Let \(V_I,V_J\) be the images of the two
coordinate subspaces in \(V\). The relation vectors from \(W_{I'}\)
span \(\operatorname{rad}(V_I)\) there, since the restriction of the
form is the principal submatrix. The same holds for \(J'\). If the
return quotient is finite, its rational abelianization vanishes.
Consequently these two radicals span \(V\). Each is isotropic and has
dimension at most half the dimension of \(V\), so both are Lagrangians.
Then \(V_I\) is orthogonal to its own Lagrangian radical and must equal
it. The same holds for \(V_J\). This proves the two zero conditions.
Their sum spans \(V\), and hence \(A_D\) has full ambient rank.

For sufficiency, each of \(I',J'\) is a noncrossing matching on the
clock. Its cycle words kill all its generators: an innermost chord
bounds a successor cycle containing just its one letter, after
suppressing unmarked slots. Remove it and repeat. Thus all letters
in \(D\) die. Starting at \(D\), add the remaining chords in any
order. Multiplying the current successor by one new transposition
splits a cycle if its ends lie in the same cycle and joins two cycles
otherwise. By the rank formula a split preserves rank and a join
increases rank by two. The equality of ranks forces every step to
split. Read this in reverse to eliminate the remaining generators.
At the insertion of the last chord, the old cycle split into two.
The two new cycle words have one occurrence each of the new generator,
with opposite exponents. Eliminating it from those two relators
recovers exactly the old cycle word, up to cyclic order. Delete the
chords in reverse in this way. The full rows introduce no generators
that survive after killing \(D\). This proves triviality in the group.

## Counting once modulo simultaneous relabelling

Root the expanded clock. Mark the ends belonging to each of the
two selected subsets with a constant number of bits per slot. On
either selected subset the matching is noncrossing and has at most
Catalan-many choices, exponential in the number of ends. Together
these describe the matching on \(D\), including any shared chords.
Its successor cycles give a cyclic order on every remaining unused
slot. The remaining pairs lie inside individual cycles and form
noncrossing matchings in these orders: an interlaced pair of chords
would make the second one join the two cycles split by the first.
Mark their endpoints and encode one noncrossing matching per cycle.
The product of these counts is exponential in the total number of
slots. Mark the pivot intervals and original slot boundaries with
a further constant number of bits per slot. They reconstruct the
original permutation cycles from their ordered pivot partners. If
membership of singleton cycles is retained as data, it costs two
bits per fixed point. Rooted clocks already fix the simultaneous
relabelling, and forgetting the root can only decrease the count.

The estimate is exponential in the original degree with no restriction
on the number, lengths, or interleaving of the cycles of \(p\). For
example, at even degree every noncrossing perfect matching succeeds
for every choice of the two subsets. The upper estimate uses the
requirement that each extra row restricts the same permutation to
whole cycles.

The [independent arithmetic check](verify_cycle_restriction_returns.py)
constructs the abelianized relation matrix from the nine comparison
words on the original sheets. The selected cases distinguish a failure
in either test from a passing example, and include overlapping selections,
fixed points and non-involutive cycles.
