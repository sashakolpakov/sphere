# Counting by simultaneous letter elimination

Use the [mother $C_3*C_3*C_2$](one-bijection-in-the-cubic-involution-mother.md).
At a fixed tree with $n$ edges, fixed lists and prescribed target
set, write the $n$ triple words of a passing bijection $f$ with
the root variable set to one. The binary occurrence matrix on
the $n$ other variables is invertible.

The following bound uses no elimination order supplied as part of
the input. Partitioning the variables and finding their order are
allowed to depend on the unknown bijection.

* Choose a **pivot** in each row. This is a particular occurrence
  of a nonroot variable, using each variable exactly once as pivot.
  Such a choice exists by determinant expansion.
* Set aside $k$ rows and the variables pivoted there. Arrange
  the remaining rows in successive groups $C$. Each row may
  involve the root, set-aside variables, earlier variables and
  variables pivoted within its group. The square occurrence
  matrix within each group must be nonsingular modulo two.
  It suffices to work over any one common field.
* Put $B=\sum_C |C|\log_2 |C|$.

The number of passes admitting such choices with $k\le K$ and
$B\le B_0$ is at most
$$
                      C_0^n\, n^K\, 2^{4 B_0}.                  \tag{1}
$$
In particular the count is exponential for $K=O(n/\log(2n))$
and $B_0=O(n)$. This includes arbitrary triangular substitutions
in which each new variable occurs once in its introducing word.
It also includes arbitrarily many successive systems of bounded
size, even if none of their individual words can introduce a
variable by itself. For $k=0$ one can always use the strongly
connected components of the dependency graph on the pivots, in
dependency-first order. Their matrices are nonsingular since the
whole matrix is then block triangular.

## The two copies of the rows

Use the [marked pair and comparison](tree_collision.md#the-comparison)
on $X,Y_f$ with $Y_f=K_f X K_f^{-1}$. The two lists of triples,
called the first and second shores, are copies of the same $n$
rows via $K_f$. Each role of an edge in the tree ($s$, child,
parent) gives an occurrence in both copies. We mark the pivot
role, whether the row is set aside and, on each of the three
roles, whether its variable is pivoted in the same group as
the row. Do this on both shores. A root occurrence is always
marked external. These are bounded alphabets.

Give each row an integer from 1 through the size of its group,
distinct **only within that group**. Put the same integer on
its two copies. Gamma codes cost at most $4B+2n$ bits for all
these marks. There is no mark for which group a row belongs
to, and no group order in the record. Finally give the matching
of the $k$ set-aside rows between the two shores, using at most
$n^k$ possibilities. The underlying marked pair has exponential
inventory as in the comparison.

## A comparison inside two different elimination orders

If two passes $f,g$ have the same record, let $\alpha,\beta$
be the permutations from rows of $f$ to rows of $g$ on the
first and second shores of the record. Use matrices on columns
and write $E=\alpha-\beta$. All set-aside rows and columns
of $E$ vanish by the recorded matching.

For each role $j$ let $M_{f,j}$ send a row to the row pivoting
its variable at role $j$, with zero column for the root variable.
Define $M_{g,j}$ independently using the pivots of $g$. Then
$$
                 \sum_j M_{g,j} E M_{f,j}^{\mathsf T}=0.          \tag{2}
$$
This is the [integer comparison](tree_collision.md#the-comparison)
with two independent changes of coordinates on the variables.
The original three matrices are $I,A,F_f$ for $f$ and
$I,A,F_g$ for $g$. Relabelling the variable indices by their
pivot rows gives (2).

Suppose $E$ is nonzero. Pick a pair of groups $D,C$ in $g,f$
with $E_{D,C}\ne0$, maximal in the product of the two elimination
orders. Both orderings exist on the inputs, even though they
are unavailable from the record. In the block $D,C$ of (2)
the only possible contribution is
$$
              \sum_j M_{g,j}[D,D] E_{D,C}
                            M_{f,j}[C,C]^{\mathsf T}=0 .           \tag{3}
$$
Indeed the input group of each nonzero map to $D$ is $D$ or
later, and likewise for $C$. A later group in either coordinate
with no earlier group in the other would contradict maximality.


Multiply (3) by the all-ones column on the right. For every
nonzero entry of $E_{D,C}$ the row and column have the same
internal-role flags, since both $\alpha$ and $\beta$ respect
these flags. Thus the indicator from the right-hand factor
can be dropped whenever the left-hand column is nonzero.
We get
$$
                 \left(\sum_j M_{g,j}[D,D]\right)
                    E_{D,C}{\bf 1}=0.
$$
The matrix in parentheses is invertible by the criterion.
But a row of $E_{D,C}$ contains at most one nonzero entry.
For either sign its column has to carry the same local integer
as that row, and there is only one such column in $C$.
Thus the row sums cannot all vanish, even modulo two.
The contradiction proves $E=0$, and the
[recovery](tree_collision.md#recovery-and-an-orbital-constraint)
then gives $f=g$. This proves (1).

## A consequence for lower bounds

For a lower bound through these tree extensions, no choice of
pivots, exception set and elimination groups can give a uniform
linear bound for
$$
                  k\log_2(2n)+\sum_C |C|\log_2 |C|
$$
over the proposed family. This applies even when there are
factorially many formal schedules, as the schedules are absent
from the count. In particular choosing $[f(e)]$ among previously
introduced vertices in a parent-first order makes (3) of the
tree test easy to verify, but after the commutator cycle test
there are at most exponentially many such choices.

[Checks of simultaneous comparisons](verify_simultaneous_elimination.py).
