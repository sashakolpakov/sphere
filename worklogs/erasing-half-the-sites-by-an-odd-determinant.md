# Erasing half the sites by determinant parity

Use the [flag mother reduction](two-involutions-and-their-conjugator-in-the-flag-mother.md).
On $m=2r$ sites let $N,N'$ be matchings, $DND^{-1}=N'$,
$o=o(K,N,N')$, $c(K)=r+o$. Assume that with one $K$ cycle
pinned per joint orbit the presentation
$$
     a_i=a_{Ki},\qquad
     a_i^{-1}a_{Di}=a_{Ni}^{-1}a_{DNi}                       \tag{1}
$$
gives $C_2$. We use its abelianization. The pins can be specified
before the following choices. In particular there is no transitivity
assumption on $K,N,N'$.

Pick one site of every unpinned $K$ cycle and let $X$ be the set
of these $r$ sites. Take first return $D_0$ to the complementary
$r$ sites $I$, extend it by fixed points on $X$ to $J$, and put
$$
                 C=J^{-1}D,\qquad B=J^{-1}N'J=CNC^{-1}.
$$
Let $H$ have $C$ cycles as vertices and $N$ pairs as edges.

**An odd number of the choices of $X$ have both of these properties.**

* Every cycle of $D$ meets $I$.
* $H$ is connected with a single cycle of odd length, allowing
  length one.

For each such choice $N,B$ form one alternating circuit. Thus every
pass can be recovered from the fixed $K,N,N'$, the choice $X$,
a permutation $D_0$ of just $r$ sites for which
$\langle N,J^{-1}N'J\rangle$ is transitive, and $O(m)$ bits.
The erasure applies to arbitrary cycle lengths. It also applies
when the number of joint orbits is unbounded.

## Multilinearity in the cycle columns

Choose one orientation per $N$ pair and write
$\epsilon_i=1,\epsilon_{Ni}=-1$ at the two ends. Let $e_i=e_{Ni}$
be the corresponding coordinate vector in $\mathbb Z^r$. Before
requiring $K$ invariance, the exponent column at site $i$ is,
up to reversing all rows,
$$
         w_i=\epsilon_i e_i-\epsilon_{D^{-1}i} e_{D^{-1}i}.
$$
The pinned matrix sums these columns over each unpinned $K$ cycle.
Its determinant has absolute value two because the abelianization
has order two. By multilinearity it is the signed sum of the
determinants with columns $w_i$ for $i\in X$, ordered by the
cycles they represent.

An entirely hidden $D$ cycle gives a zero column sum, so its term
vanishes. Otherwise every $C$ cycle has one visible site and $H$
has $r$ vertices and $r$ edges. The absolute determinant of the
chosen columns equals that of the unsigned incidence matrix of
$H$ with loops counted twice. Indeed set all visible values equal
to zero and keep an independent variable at each hidden site.
Introduce pair variables $b_i=b_{Ni}$ with the $2r$ equations
$$
                       b_i=a_i-a_{Di}.
$$
Eliminating each $b$ using one occurrence recovers the chosen
matrix. Alternatively eliminate the hidden $a$'s successively
from the visible start of each path. The remaining equation for
each path is that the sum of the $b$ values on it vanishes.
These are the incidence rows, and all eliminations have unit pivots.

A nonzero determinant requires equal numbers of edges and vertices
on each component, hence one cycle on each. Delete leaf rows and
their incident columns with unit pivots. An even cycle has zero
determinant, and an odd cycle has absolute determinant two by its
two cyclic choices, including the double entry for a loop. Thus
exactly the choices in the assertion contribute two modulo four.
Since the full determinant is two modulo four, their number is odd.

The [odd-cycle recognition and tree code](erasing-sites-from-the-two-involution-test.md#an-incidence-graph-that-uses-the-first-return)
give the single alternating circuit and the exponential cost of
reconstructing $C$ from $N,B$. Then $D=JC$.

## A tree version with one extra visible site

Suppose the binary solution of (1) after pinning has dimension one.
Choose any unpinned cycle on which it takes the value one, and omit
that cycle as well when selecting $X$. Now $|X|=r-1$. An odd number
of the choices meet every $D$ cycle on the visible side and give
a **tree** $H$.

To prove this, delete the indicated column in the pinned binary
matrix. The remaining $r-1$ columns are independent. Their left
kernel consists of constants because each $w_i$ has coordinate
sum zero modulo two. Delete any one row to get determinant one.
For each term of the multilinear expansion, the selected columns
again sum to zero down each column, so the reduced minor is a unit
exactly when the unreduced columns are independent. An entirely
hidden $D$ cycle still precludes this. Otherwise the same two
eliminations identify their nullity with the binary cycle rank of
$H$, now on $r+1$ vertices and $r$ edges. This gives precisely the
tree assertion. In this version at most $4^r$ choices of $C$ are
needed over $D_0$.

[Checks](verify_half_erasure.py) compare individual determinant
terms and both parity identities in the two cycle coordinates.

## Maximizing the cycle count before erasure

The tree version allows arbitrary changes of two kinds at the same
time. Let $T$ preserve each $K$ cycle as a set, and let $W$ flip any
subset of the pairs of $N$. Replace
$$
                   D\longmapsto D^*=TDW,\qquad
                   N'\longmapsto T N' T^{-1}.
$$
This preserves the joint orbits since the projected edges on $K$
cycles are unchanged. The binary system is identical, as each row
uses the same four cycle names with multiplicity. No cycle equality
for $D^*$ is needed in the determinant argument.

In particular **every** such $D^*$ has $c(D^*)\le r+1$. Indeed
its tree choice leaves $r+1$ visible sites meeting all its cycles.
For any prescribed list of $T$ with at most $\exp(O(m))$ members
at fixed $K,N,N'$, the count of passing $D$ admitting
$c(D^*)\ge r+1-b$ is at most
$$
                          \exp(O(m))\,m^b .                      \tag{2}
$$
Send the choices of $T,W$ and the hidden sites by indices and
bitmaps. The first return on $r+1$ sites has exactly $c(D^*)$
cycles. The number of permutations on $s$ names of length at most
$b$ is at most $2^s s^b$. Indeed in increasing name order each
new point either starts its own cycle or is inserted after an
earlier point, the latter occurring at most $b$ times. Use the
tree decoder with the new target matching, then invert the changes.

For example the list may contain **all** prefixes of $K$ in
transposition length, or all permutations preserving the cycle
sets if their sizes $l$ satisfy $\sum l\log l=O(m)$. The bound
applies to simultaneous classes as well since the [fixed triples](two-involutions-and-their-conjugator-in-the-flag-mother.md#the-two-involutions)
have an exponential count up to names. In particular the range
$b=O(m/\log m)$ gives an exponential estimate, even with independent
flips at every source pair.
