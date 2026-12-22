# Comparing two cyclic orders in the eight-layer prism

Use the [matching layers](matching-layers-in-the-prism.md) of the
[positive prism](prism-windows-in-the-positive-mother.md). Products
act rightmost first. It suffices here to require the binary test.
There are $2k$ layers and $2n$ names. The alphabet of layers alternates
between perfect matchings $M_i$ and full permutations $A_i$.

**Length cutoff.** For $n>1$ there are at most eight layers.
Indeed the two product equalities give
$$
              (k-4)(n-1)\le 4-2a
$$
where $a\ge r=j+1\ge2$ counts joint orbits of $U_i=M_i A_i$.
When $k=4$ both products are the identity, and $a=r=2$, $j=1$.
Thus the matchings have connected bipartite union and the two
common orbits are its two shores. The same statements hold
after a cyclic shift by two layers.

Write $x_i,y_i$ for the restrictions of $U_i$ to the two shores,
and $|p|=n-c(p)$ for length within one shore. Set
$$
               \Delta=\sum_{i=0}^3\min(|x_i|,|y_i|).
$$
The number of eight-layer passes up to simultaneous conjugacy with
$\Delta\le d$ is at most
$$
                        C^n n^{O(d)}.                              \tag{1}
$$
Thus arbitrary changes on a total of $O(n/\log(2n))$ sites of the
less active shores still allow only exponential growth. This
includes arbitrary choices of the two long orders in the case
where the $U_i$ move only one shore each.

## Four lists on $n$ names

Name the two shores using $M_0$ to identify them. Write $m_i$ for
the bijection from the first shore to the second given by $M_i$,
so $m_0=1$. Let $X_i=x_0\cdots x_{i-1}$ and $Y_i=y_0\cdots y_{i-1}$.
We have $X_4=Y_4=1$, and both families generate transitively on
their own shore. Writing the second product of the tree partition
on the same names gives
$$
 \begin{aligned}
 |x_i|+|y_i|&=n-1,\\
 |m_i x_i m_{i+1}^{-1}|+|m_i^{-1}y_i m_{i+1}|&=n-1 .                \tag{2}
 \end{aligned}
$$
The product of either restricted family of four factors has
length zero, so the sum of their lengths is at least $2(n-1)$
by transitivity. The totals on each of the first two shores are
therefore exactly $2(n-1)$.

Use four binary arrays $f_i$ on the first shore, pulled to the
second by $m_i^{-1}$. The binary test is that the following
equations for all $j$ have only the three-dimensional space of
constant solutions with total zero.
$$
 \sum_i f_i(j)=\sum_i f_i(m_i^{-1}j)=
 \sum_i f_i(X_i^{-1}j)=\sum_i f_i(m_i^{-1}Y_i^{-1}j)=0 .            \tag{3}
$$
These are exactly the two lists on the two shores since $\phi=1$.

## Replacing the short factors

For $\Delta\ge n-1$ the raw count gives (1). Otherwise choose the
longer of $x_i,y_i$ at each step, breaking ties arbitrarily. If $x$
wins $l$ steps, then $|(l-2)(n-1)|\le\Delta$ by the length totals.
Thus $l=2$. Rotate so that $x$ wins at $0,1$ or $0,2$.

Put $A,A^{-1}$ in the winning positions of $x$ and identities
elsewhere, obtaining $x^*$. Use $B,B^{-1}$ likewise for $y^*$.
We can take $A,B$ full cycles so that, in transposition distance,
$$
 e_i=d(x_i,x_i^*)+d(y_i,y_i^*),\qquad E=\sum_i e_i\le4\Delta.
$$
Indeed join the cycles at the first winning position to get a full
cycle, at cost the length of the other factor there by (2).
Deleting the two short factors of the same list and changing its
first long factor controls the distance of the second long factor
to the required inverse by the sum of these changes. This uses
bi-invariance of distance and the identity product in each list.

Keep the $m_i$ unchanged. With the new prefixes the nullity of
(3) is at most $3+3E$. The first two rows of arrays are unchanged.
In the last two the sum of ranks of block differences is bounded
by the sum of the prefix distances, at most $3E$. The rank of
the difference of two permutation matrices is their transposition
distance, by counting invariant functions.

## A common permutation

In the adjacent and alternating cases respectively define
$$
          C=m_2,\qquad C=m_3^{-1}m_2m_1^{-1}.
$$
In both cases
$$
                        cC\le 1+3E.                              \tag{4}
$$
For any binary function $z$ fixed by $C$, the replacement system
has the following solutions.

* Adjacent. The prefixes are $(1,A,1,1)$ and $(1,1,1,B)$.
  Use $(f_0,f_1,f_2,f_3)=(z,0,z,0)$.
* Alternating. The prefixes are $(1,A,A,1)$ and $(1,1,B,B)$.
  Use $(z,z\circ m_1,z\circ m_1,z)$. At the second shore the last
  two contributions agree because $m_1m_2^{-1}m_3=C^{-1}$.

In either case the space obtained meets the constant solutions
in dimension one. This gives (4).

At $\Delta=0$ the condition $cC=1$ is also **sufficient in every
group** for the word test, assuming the local conditions. Read (3)
as products in increasing order. Vertex changes allow $f_i$ at one
common first-shore name to be set to one, since their product there
is one. In the adjacent case comparison of the two first-shore
lists makes $f_1$ constant, and comparison on the second shore
makes $f_3$ constant. Hence $f_2=f_0^{-1}$ and $f_0$ is fixed by $C$.

In the alternating case the same comparisons make $f_1 f_2$ and
$j\mapsto f_2(m_2^{-1}j)f_3(m_3^{-1}j)$ constant. The first constant
is one, so $f_3=f_0^{-1}$. Calling the second constant $H$, we have
$$
 f_0(j)=H^{-1}f_1(m_1^{-1}j)^{-1},\qquad
 f_0(m_3^{-1}j)=H^{-1}f_1(m_2^{-1}j)^{-1}=f_0(m_1m_2^{-1}j).
$$
Again $C$ fixes $f_0$. Transitivity makes all four functions constant.
If $cC>1$, the binary solutions above already disprove the test.

## Counting after simultaneous conjugacy

For the first winning step of $x$ set $p=m_i^{-1}m_{i+1}$,
and at the second set $r=m_{i+1}^{-1}m_i$. For $y$ use
$q=m_i m_{i+1}^{-1}$, then $s=m_{i+1}m_i^{-1}$. By the second
line of (2) we have
$$
                 |p|+|p^{-1}A|\le n-1+e_i
$$
at its step, and the analogous estimates for $r,A$ and $q,s,B$.
Indeed the two lengths at an $x$ step with the ideal factors are
the distance to the long factor and the distance to the identity
of $m_i^{-1}m_{i+1}$. At a $y$ step use $m_i m_{i+1}^{-1}$ instead.
Inversion preserves distance at the second step.

Thus each of $(A,p,r)$ and $(B,q,s)$ up to renaming costs at most
$C_0^n n^{O(E)}$ choices. To see this fix a canonical full cycle
$A$. Concatenate shortest transposition words for $p$ and $p^{-1}A$.
Their edges connect all names. Retain a spanning tree in the same
order, deleting at most $e_i$ letters. The new product $A'$ is
full since each retained transposition joins components. The
retained first part $p'$ is a shortest-path prefix of $A'$.
There are at most $4^n$ such prefixes for any full cycle. Indeed
the cycles of $p'$ and $p'^{-1}A'$ form the vertices of a bipartite
tree, with one edge per name. Their cyclic orders and a root edge
determine the names by following $A'$. Rooted ordered trees have
the binary contour code of length $2n$. Both $A'$ and $p$ cost
at most $e_i$ transposition edits from $A$ and $p'$ respectively.

The two anonymous triples determine $C$ in their respective namings.
The exact identities are
$$
\begin{array}{c|cccc|cc}
 & p&r&q&s& C\text{ from }A&C\text{ from }B\\ \hline
 0,1 & m_1&m_2^{-1}m_1&m_2m_3^{-1}&m_3^{-1}&pr^{-1}&qs^{-1}\\
 0,2 & m_1&m_3^{-1}m_2&m_1m_2^{-1}&m_3^{-1}&rp^{-1}&sq^{-1}.
\end{array}
$$
The number of identifications is at most the centralizer size of
$C$, bounded by $n^{cC}$ by recording one image per cycle. Apply
(4). Once identified, the table recovers all $m_i$, and at most
$E$ transpositions recover the original $x_i,y_i$. The matchings
and $A_i=M_i U_i$ are now determined. This proves (1).

[Checks of the equations, changes of rank and recovery](verify_eight_prism_orders.py).
