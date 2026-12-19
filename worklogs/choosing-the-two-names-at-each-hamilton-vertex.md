# Choosing the two names at each Hamilton vertex

Fix the ordered edge list $(p_i,q_i)$ in the
[two Hamilton cycle test](two-hamilton-cycles-in-the-four-return-mother.md#numerical-form).
Assume the square rows have binary rank $m-1$ before pinning.
There is a direct test of whether any of the $2^m$ numerical
permutations $A$ attains the required cycle sum. It consists
of parity equations with two variables per equation. A successful
list gives exactly $2^h$ such permutations for a computable $h$.
The nonabelian presentation depends only on the ordered list.

Take an arbitrary initial assignment $A_0$ of the two occurrences
of each index to its sites. With
$X=\prod_i(u_i\,v_i)$ and $Y=\prod_i(v_i\,u_{i+1})$, write $X_S$
for the product on $S$ alone. Every assignment is uniquely
$A=X_S A_0$. Write $e_i$ for the indicator of $S$.
Do the following once with $U=A_0$ and once with $U=A_0Y$.

* Join the $U$ cycles by a spanning tree of $X$ edges, with
  index set $J$. Both graphs are connected by the binary
  transitivity argument in the Hamilton test.
* In the full cycle $P=X_J U$, place a chord $i$ between
  $u_i,v_i$. For each alternating pair of chords $i,j$ require
  $$
                e_i+e_j=1+\mathbf1_{i\in J}+\mathbf1_{j\in J}
                                \pmod 2 .                         \tag{1}
  $$

Use the same bits for both systems. If a contradiction arises
during propagation there is no assignment. Otherwise $h$ is the
number of connected components of the union of the two crossing
graphs, including isolated vertices. Choosing one bit on each
component recovers all the others. This takes $O(m^2)$ operations
including testing the crossings.

Indeed the two terms contributed by $U$ to the cycle sum are
$$
               c(X_{S\triangle J}P)+c(X_{\overline{S\triangle J}}P),
$$
since $UX$ and $XU$ are conjugate. Each transposition increases
the cycle count by at most one, giving at most $m+2$ in total.
Equality requires each of the two chord sets to be noncrossing.
To see necessity apply two crossing chords first. The first splits
the cycle, then the second joins. Conversely an innermost chord
can be split off without separating any remaining pair, and this
continues to the end. Thus equality for $U$ is precisely (1).
The target $2m+4$ requires equality for both systems.

In particular, in a construction one can fix the two ordered
Hamilton lists, choose either deterministic initial assignment,
and test the consistency of (1) before any enumeration of
Schreier actions. If $b_i$ is the number of consistent lists with
trivial square group and $h=i$ at fixed $m$, then
$$
           \frac1{2m}\sum_i 2^i b_i \ \le L_m\le\ \sum_i 2^i b_i.
$$
The factor $2m$ allows the origin and direction of the first
alternating polygon. This includes every numerical choice that
survives the simultaneous equations.

[Parity propagation against the full cycle sum](verify_hamilton_site_names.py)
