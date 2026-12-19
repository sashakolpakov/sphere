# First contacts of short cycles in the flag mother

Use the [short-cycle selection and recording argument](rechecking-short-cycles-in-the-flag-mother.md)
for the [flag mother](a-quarter-bound-in-the-flag-mother.md#the-return-matrix).
Let $b$ be the binary defect of the filled stabilizer, $g=N+1$
and $F=g-b$. Set
$$
            \rho=\frac{347}{2405},\qquad A=\frac{833}{2405}.
$$
If the remaining rank calculation uses at most $\theta$ seeds
per independent row with linear record overhead, then
$$
  \log\#\{[H]:b\le h\}
    \le \big(\theta(1-\rho)N+(1-\theta+\theta A)h\big)
                                              \log(N+1)+O(N).    \tag{1}
$$
For $\theta=51/256$ from the [low-column estimate](growth-of-two-entry-columns-in-the-flag-mother.md)
the coefficients on $N,h$ are $52479/307840$ and
$133877/153920$, respectively. In particular
$$
              \log S_N\le \frac{52479}{307840}N\log(N+1)+O(N).
$$

## Choose one simple cycle per independent circuit

Take $F$ independent return circulations on the four-regular
graph of factor orbits, with its bivalent side suppressed.
Decompose each odd edge support into simple cycles. Choose a
nonzero minor on the original circulations. Multilinearity of
its determinant gives a choice of **one** simple cycle per
circulation with the same independence. The edge-use bound of
three is preserved.

Let the selected lengths be $q$ and put $T=6N-\sum q$.
At a vertex, a turn is an unordered pair of its four ports.
Every turn occurred only once in the original return circuits.
Across the selected simple cycles the sum of all turn multiplicities
in excess of one is at most $T$. Indeed, realize each selected
edge by a single occurrence in its own original circuit. At
a changed turn the two retained ends originally turned to two
omitted ends, since a simple cycle uses just two ends at that
vertex. These omitted ends are distinct across all changes, by
the original turn pairing. There are at most $2T$ omitted ends.
This is the reason for choosing a transversal of the decompositions.

## Acceptance and immediate additions

Use phases $1$ through $10$, rechecking all eligible cycles up to
the phase length. The graph $G$ consists of the accepted cycles.
A component is large when it has more than $L$ vertices. Allow
a cycle whenever in each large component the vertices it meets
are pairwise within distance ten along known edges. This includes
all the previous connected intersections. A cycle already
contained in $G$ is accepted automatically when considered.

In phases five and six add the following rule. Whenever a cycle
$C$ with all edges new is accepted, immediately accept all
unaccepted selected cycles of length at most six sharing an
edge of $C$ and vertex-disjoint from $G$ as it stood just before
$C$. Process this list in any order. Every such addition is
eligible. Its old contacts lie on $C$ or on a preceding cycle
of the list. Any two are at distance at most nine via $C$,
since all these cycles have length at most six and each meets
$C$. Members of the list already share a known edge at their
acceptance, so the list rule does not recurse.

Let $P$ count length-six cycles accepted early in phase five.
Count these in $k_6$, and every other acceptance in $k_j$ for
its actual phase $j$. Let $k=\sum_{j=1}^{10} k_j$. Write $k_0$
separately for the number already contained in $G$ when accepted.
Let $s$ count acceptances in phases five and six with at least
one edge already known at acceptance, including all $P$ early
additions. Let $c_s$ count small components at the end of phase six.

## Two bounds on the unaccepted cycles

Write $M_l$ for the number of selected cycles of length at most
$l$. Set $w_j=\max(2,3j/2-2)$. Phase sums start at one.

**Exposed ports.** The argument of the
[rechecking bound](rechecking-short-cycles-in-the-flag-mother.md#counting-exposed-ports)
still applies. A rejected short cycle has at least two runs
at a large component. A single run has length at most ten and
could not violate the new distance rule. We get
$$
\begin{aligned}
 M_l\le {}&\sum_{j\le l}w_j k_j+3N/L
    +\tfrac92 P\mathbf1_{l=5}
    -\tfrac32 s\mathbf1_{l\ge6}\\
   &-c_s\mathbf1_{l=6}
    -k_0\mathbf1_{l=10}.                                    \tag{2}
\end{aligned}
$$
In detail, a counted acceptance in a large component contributes
at most $1+3e/2-3$, with $e$ its actual number of new edges.
A small-component acceptance contributes one. In phase five a
promoted cycle does not belong to $M_5$, so its contribution is
at most $3\cdot5/2-3=9/2$ in a large component and zero otherwise.
In every prefix from six onwards, each acceptance counted by $s$
saves at least $3/2$ on $w_j$, as it brought at most $j-1$ edges.
This remains true if its component is small at that prefix,
since $j$ is five or six and its contribution is only one.
At phase six there is still slack of at least one per small component, since
$w_j\ge2$ and the $3/2$ saving is used only at $j=5,6$. At
phase ten an automatic acceptance saves at least one even if it
was promoted, since it had $e=0$.

**Weighting the prefixes.** Set
$$
 \delta=\frac{24}{2261},\qquad\beta=\frac{81}{2261}.
$$
Use $a_j=1/w_j$ through ten and $a_j=0$ thereafter, except that
$$
 a_3=\frac{1-3\delta}{w_3},\qquad
 a_4=\frac{1-6\delta}{w_4},\qquad a_5=a_6+\beta .
$$
These weights are nonincreasing and $w_j a_j\le1$. Giving up
some weight at three and four pays directly for the early acceptances
that can receive edge charges below. Summing (2) with multipliers
$a_l-a_{l+1}$ gives
$$
 k\ge\sum_q a_q+\delta(3k_3+6k_4+5s)+(a_6-a_7)c_s
                                    + k_0/13-O(N/L).              \tag{3}
$$
Indeed each $k_j$ on the right of (2) now costs $w_j a_j$.
The net saving per promoted cycle is
$3a_6/2-9(a_5-a_6)/2=5\delta$. Every other acceptance in $s$ saves
$3a_6/2\ge5\delta$.

**First contact.** Put $B_+=F-M_6$. Then
$$
        F\le 6k+3k_3+6k_4+B_++5s+c_s+T+N/L .                    \tag{4}
$$
Consider a cycle counted by $M_6$ and still unaccepted at the
end of phase six. Look just before its first edge was added to
$G$, or at the end of phase six if none was added.

* If it then meets a vertex of $G$, charge it to such a vertex.
  At that moment it uses two free ports there. The known graph
  is a union of cycles, so its degree at the vertex is exactly
  two. The other two ports are uniquely determined throughout
  the period of degree two, since the known graph only grows.
  Thus all charges to that vertex use the same turn. If $V$
  counts vertices of $G$ at phase six, there are at most $V+T$
  charges by the turn bound.
* Otherwise its first edge was added by some acceptance, since
  at phase end every unaccepted short cycle meets $G$. In phases
  $j\le4$ there are at most $2j$ such charges per acceptance by
  the edge-use bound. In phases five and six a cycle with all
  edges new cannot receive a charge. The immediate list would
  have included the unaccepted cycle. Every other acceptance
  has an old edge, so at most three of its edges have both
  endpoints outside the old graph. Indeed the old edge and
  its two neighbouring edges are unavailable on a simple cycle
  of length three to six. Loops and digons allow no such edge.
  There are at most six charges per acceptance counted by $s$.

At the end of phase six let $k'=\sum_{j\le6}k_j$. There are
at most $\sum_{j\le6} j k_j-s$ known edges, rank at least $k'$,
and at most $c_s+N/L$ components. Hence
$$
 M_6 \le k'+V+T+\sum_{j\le4}2j k_j+6s
     \le 6k'+\sum_{j\le4}(3j-6)k_j+5s+c_s+T+N/L .
$$
Since $k'\le k$ and the coefficients of $k_1,k_2$ in the
correction sum are nonpositive, adding $B_+$ proves (4).

## Constants and cost

For every positive integer $q$ the weights satisfy
$$
               a_q\ge 1/7+(6-q)\beta+\delta\mathbf1_{q\ge7}.
$$
The check through eleven suffices because the right side decreases
thereafter. Equality holds at five, six and seven. Also
$a_6-a_7\ge\delta$ and $\beta\ge\delta$. Since $\sum q=6N-T$,
$$
        \sum_q a_q\ge F/7+6\beta(F-N)+\beta T+\delta B_+ .
$$
Insert this in (3) and use (4) to obtain
$$
 k\ge N/7-(1/7+6\beta)b+\delta(F-6k)+k_0/13-O(N/L).
$$
Dividing by $1+6\delta$ gives
$$
               k\ge\rho N-Ab+\frac{k_0}{13(1+6\delta)}-O(N/L).
$$

Use the [forest record](rechecking-short-cycles-in-the-flag-mother.md#reading-the-extra-pairs).
An old large component connects its at most ten visits by a
bounded number of paths of length at most ten. Disconnected
intersections with small components still cost $O(L)$ and
still raise the rank by at least two. Thus the final rank
$R=k+D_0$ pays for all these instructions at
$L=\max(1,\lfloor\varepsilon\log(N+1)\rfloor)$ for sufficiently
small fixed $\varepsilon>0$, using the credits on $D_0$ and
$k_0$. At most $b+\theta(g-R-b)$ further seeds are needed,
as the remaining matrix has defect at most $b$. This gives (1).

[Exact constants and checks of the acceptance and charge rules](verify_first_contacts_flag_cycles.py)


## Signed returns over other fields

Take $b=\dim_{\mathbb K}((H/R_H)_{\rm ab}\otimes\mathbb K)$ over a fixed field.
For this paragraph replace the binary decomposition by the following
one. Orient each original return circuit and split its directed
edge occurrences into simple directed cycles. This also allows
a two-step reversal on separate copies of the same edge, whose
circulation is zero. Such a cycle cannot be selected by a
nonzero determinant. The selected cycles use distinct underlying
edges within each cycle and have actual occurrence representatives
in the original returns. Thus the turn argument and both counts
apply unchanged. With the [field-independent elimination](one-fifth-by-propagating-two-entry-returns.md)
use $\theta=1/5$ and its $O(N\log\log(N+3))$ remainder. This gives
$$
   \log\#\{[H]:b\le h\}
    \le \frac{2058N+10453h}{12025}\log(N+1)+O(N\log\log(N+3)).
$$
In particular this bounds the rational homology sphere count at $h=0$.
