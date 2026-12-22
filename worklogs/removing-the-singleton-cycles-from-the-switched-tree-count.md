# Removing the singleton cycles from the switched tree count

Use the [cycle-power criterion](cycle-powers-and-a-switched-tree-in-the-free-mother.md).
Write $m_j$ for the number of $j$-cycles of $p=q'^{-1}q$.
For a fixed pair of endpoints $q,q'\le S$ the number of passing
$r$ is at most
$$
                       4^{m_1}\prod_{j\ge2} j^{m_j}m_j! .         \tag{1}
$$
In particular an unbounded logarithmic rate per name requires
$\sum_{j\ge2}\log(m_j!)$ to have unbounded rate. This estimate
includes all cycle powers on the same endpoints, with $r$
counted once. The choices of the two endpoints at a fixed full
$S$ and of the allowed signs cost at most exponentially many.
Masks and move choices have at most exponential cost in the total
packet length.

Here is the more precise assertion. Since $r$ commutes with $p$,
write $r=a s$ with $a$ supported on nonsingleton cycles of $p$
and $s$ supported on fixed sites of $p$. For any pass,
$$
 \begin{split}
        K_0 &= t^{-1} a^{-1}q a,\qquad t=S^{-1}q,\\
        c(t^{-1}r^{-1}qr)&=c(K_0)+2|s|,\\
        s^{-1}&\le K_0.                                          \tag{2}
 \end{split}
$$
The same proof needs just full binary rank of the window and
return equations. In particular $K_0$ may have many cycles.

## Reversing one switch

Let the current permutation $r$ induce $\sigma$ on the cycles
of $p$, with $u=r^{-1}qr$. Keep the switched graph $H$ and
the forward and backward edge traversals of the criterion.
The invariants needed are

* $H$ has $1+|\sigma|$ components.
* The projected return rows span the binary cycle space of $H$.

They hold initially by the rank calculation. Use a transposition
$\tau=(i\,j)$ splitting a cycle of $s$ and change $r$ to $r\tau$.
The two corresponding edges $e,f$ are singletons of $p$. This
exchanges just their second endpoints in $H$ and replaces $u$
by $\tau u\tau$. The new number of components is exactly one
less. Indeed the universal upper bound $1+|\sigma|$ drops by
one and a single switch changes that count by at most one.
Consequently $e,f$ were in distinct components and at least
one was a nonbridge. Switching two bridges in different
components would leave two components.

On two copies of the sites read the return permutation as
$$
                   F_x\to B_{ux},\qquad B_y\to F_{t^{-1}y}.
$$
Its cycles are precisely the walks in the criterion, and their
number is $c(t^{-1}u)$. A singleton edge $e$ occurs at $F_i,B_i$
and nowhere else. If $e$ is a nonbridge, the two occurrences
are on different walks. Otherwise its coordinate in all rows
would be zero, impossible since the rows span and some cycle
uses $e$.

The two switches on the doubled list exchange the successors
of $F_i,F_j$ and then the predecessors of $B_i,B_j$.
The first exchange merges walks of distinct components.
The second merges once more. On a nonbridge side the walk
containing the backward occurrence did not participate in the
first merge, so it is still distinct from the other backward
walk. The new rows are obtained by adding the old rows on each
merged walk.

## Preservation of rank

On the common edge coordinates the new cycle space is exactly
the old cycle space subject to $x_e=x_f$. Indeed summing incidence
over one of the two old components in the new graph gives this
equality, since these are the only two edges crossing that cut.
On the subspace of equality, the old and new incidence operators
agree.

Represent any vector in this subspace by coefficients on the old
walks. Its $e$ coordinate is the sum of the coefficients at $F_i$
and $B_i$, and similarly for $f$. We may add one to **all** the
coefficients in the old component of $e$ without changing the
vector, since every edge is traversed evenly many times there.
Hence we may arrange that the coefficients at $F_i,F_j$ agree.
Equality of coordinates now makes the coefficients at $B_i,B_j$
agree as well. These coefficients therefore descend to the merged
walks. This proves the second invariant after the switch.

## The count

Repeat for $|s|$ steps until only $a$ remains. Each step decreases
the walk count by exactly two, proving the middle equality of (2).
Writing $A=a^{-1}qa$, the initial return permutation was
$K_0(A^{-1}s^{-1}A)s$. Move the middle factor past $s$ by
conjugation. The triangle inequality gives
$$
                 |K_0s|\le |K_0|-2|s|+|s|=|K_0|-|s|.
$$
Again the reverse inequality is automatic, so
$|s^{-1}|+|sK_0|=|K_0|$. Its restriction to the $m_1$ fixed
sites is therefore a noncrossing prefix on each cycle of the
first return of $K_0$ there. The product of the Catalan counts
is at most $4^{m_1}$. To choose $a$ use the centralizer of $p$
on the other sites, giving the remaining factors of (1).

[Rank and return checks](verify_singleton_unswitching.py)
