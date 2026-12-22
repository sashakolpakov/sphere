# Cutting the twisted square along cycles of the conjugator

Use the [universal square](universality-of-the-pure-twisted-square-in-the-flag-mother.md)
in the flag mother $\Gamma=A_4*_{C_3}S_3$. Compose rightmost first.
Write $c$ for cycle count, $o$ for joint orbit count and $|p|=n-c(p)$.
For any two permutations $B,Z$ on $n$ sites put
$$
 D=BZ,\qquad Y=DBD^{-1},\qquad W=Y^{-1}Z .
$$
Thus $D^2=YDZ$, and every solution arises uniquely in this way.
Use the coefficient equality and group test
$$
 \begin{split}
 c(Y)+c(Z)+c(W)&=n+2o(B,Z),\\
 G(B,Z)&=\langle x_i\mid x_i x_{Di}=x_{Zi}\rangle=1.       \tag{1}
 \end{split}
$$
The transitive case is the square test, and we allow disjoint unions.
For the counts, **only $Y,Z$ are given**.

Make a directed graph on the nonsingleton cycles of $B$. For each
moved site $i$ with $Zi$ also moved draw an arrow
$[i]_B\to [Zi]_B$. Let $L$ range over the unions of sites in its
strongly connected components, with $s_L=|L|$. Single vertices
of the graph count even without loops.

**Cut theorem.** Suppose the original coefficients satisfy the cycle
equality in (1). Then the original group is trivial if and only if
both tests in (1) hold separately with $B$ replaced by its cycles
in $L$, fixing everything else, for every $L$. One can test this
smaller action on
$L\cup ZL$ alone, shortening $Z$ by first return. On a pass the coefficient
pair there is transitive. The same theorem holds using nonsingularity
of the square matrix over a field instead of triviality of $G$.

For $s\ge2$ let $M_s$ be the maximum number of passes on one
fixed transitive coefficient pair, now requiring exactly $s$ moved
sites of $B$, **one** strong component and no sites outside
$\operatorname{supp}(B)\cup Z\operatorname{supp}(B)$. Fix the
moved set too when taking this maximum. There are at most $2s$ sites.
At any given multiset of component sizes the number of original
passes on fixed coefficients is at most
$$
                          8^n \prod_L M_{s_L}.                 \tag{2}
$$
The component memberships, their order and even the local coefficients
need no extra factorial. Consequently
$$
 \sup_N \frac{\log(1+S_N)}N=\infty
 \quad\Longleftrightarrow\quad
 \sup_s \frac{\log(1+M_s)}s=\infty.                             \tag{3}
$$
In (3) one may simultaneously require $B$ involutive and all $Z$ cycles
of length at most three in the definition of $M_s$. For example
the contribution from $\sum_L s_L\log s_L=O(n)$ is exponential,
even with arbitrarily many arrows between different components.

## The arrows and their inverse

Change variables to $a_i=x_{Z^{-1}i}$. The group equations become
$$
                    a_i=a_{Zi}a_{ZBi}^{-1}.                     \tag{4}
$$
In particular $a_i=1$ on fixed sites of $B$. After eliminating these
letters the exponent matrix is block triangular in dependency order.
Its diagonal blocks are exactly the matrices on the moved sites of
the individual components. This proves the matrix assertion for the
rank condition alone.

Full rank also gives
$$
                \operatorname{Orb}(Y,Z)=\operatorname{Orb}(B,Z).
                                                                    \tag{5}
$$
In fact $x_i=h_{Di}-h_i$ solves the additive equations whenever
$h$ is constant on $Y,Z$ orbits, by $D^2=YDZ$. Thus $h$ is
constant under $D$ too. The other inclusion follows from the formulas.

We will need to reverse **all** the arrows of the dependency graph.
The transformation $(B,Z)\mapsto(B^{-1},Z^{-1})$ preserves the rank,
the cycle equality and, under both these hypotheses, the group up
to isomorphism. Indeed after a common conjugation this transformation
is $(D,Z)\mapsto(D^{-1},Z^{-1})$. The new additive matrix is the
transpose of the original one in the latter numbering. For the rest
work in the free mother on letters $d,z$ acting by $D,Z$, and set
$y=d^2 z^{-1} d^{-1}$. The three return words are
$$
                        z,\quad y,\quad y^{-1}z .
$$
The substitution $d\mapsto d^{-1},z\mapsto z^{-1}$ takes each to a
conjugate of its inverse. For the second and third the substituted
words are $d^{-2} z d$ and $d^{-1} z^{-1}d^2 z^{-1}$.
Thus the cycle sums agree. The first returns, including access
paths from one base site per orbit, generate the very same normal
subgroups under the substitution.

For clarity, this return quotient on each orbit is exactly the
corresponding factor of $G$. Add $y$ as generator with
$d^2=ydz$. The $Y,Z$ coefficient arrows can be made bare uniquely
after pinning one site per orbit. This is the
[three-return tree calculation](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md#one-unknown-permutation)
using (5) and the cycle equality. The defining relation then gives
$x_i x_{Di}=x_{Zi}$ with the $d$ arrows as the only remaining
labels. This also proves the inversion assertion for the free product
of the orbit groups.

## Erasing a closed set of cycles

Write $B=bq$ as a product on disjoint supports with
$$
              Z\operatorname{supp}(b)\cap\operatorname{supp}(q)
                          =\varnothing .                         \tag{6}
$$
The cycles of $b$ are a union of strong components with no arrows
to the rest. Suppose the original additive matrix is invertible.
This holds separately for $b$ and $q$ by (4). Killing the $a_i$
on the support of $b$ gives exactly $G(q,Z)$ as a quotient of
$G(B,Z)$, since all the equations on the erased sites become
identities by (6).

Here is the essential point for using this quotient in both
directions. **The cycle equality survives erasure**, including
any change in the number of joint orbits. Use primes for the
data of $q,Z$. Put $\tau=Z b Z^{-1}$. It commutes with $q$
by (6), so
$$
 Y=bY'\tau b^{-1},\qquad
 b^{-1}W b=W' s,\qquad s=b^{-1}Z^{-1}b^{-1}Zb .                 \tag{7}
$$
For the second identity use
$\tau^{-1} b^{-1} Z b=\tau^{-1} b^{-1}\tau Z=Zs$.
We have $|s|=|b|$ and $c(Y')=c(Y)+|b|$.

The joint orbits of $s,Z$ are exactly those of $b,Z$. Indeed $s$
is the coefficient $Y$ for $b^{-1},Z^{-1}$, to which (5) applies
by the transpose calculation. In particular if $o'=o(q,Z)$ and
$o=o(B,Z)$, adjoining $s$ to $q,Z$ merges $o'-o$ parts. Take
a shortest transposition decomposition of $s$ within its cycles.
At least $o'-o$ transpositions join previously distinct parts of
the growing orbit partition. Each must then join distinct cycles
of the growing product starting at $W'$, which is a word in $q,Z$.
All other steps increase the cycle count by at most one. Therefore
$$
                c(W)\le c(W')+|b|-2(o'-o).
$$
It follows that
$$
 c(Y')+c(Z)+c(W')\ \ge\ c(Y)+c(Z)+c(W)+2(o'-o)=n+2o'.
$$
The reverse inequality is the permutation Euler inequality on the
$o'$ orbits, using (5) for $q$. Hence equality holds throughout.
In fact in (7) every step other than the required joins must split
a cycle. This last test matters if one starts with small actions
and tries to assemble a large one.

Now invert the original pair. The $q^{-1}$ cycles have no arrows
to the $b^{-1}$ cycles. Erasing $q^{-1}$ and inverting back gives
the cycle equality for $b,Z$, and $G(b,Z)$ is isomorphic to a
quotient of the original group as well. Thus cutting once preserves
both requirements in each factor. Cutting off sinks successively
gives the forward direction of the theorem. Conversely, if the
individual groups are trivial, solve (4) starting at the sinks.
All external terms in the current block have become one, so its
letters are trivial in the original group too. This proves the
group implication. The original coefficient equality is an input
to the theorem. It cannot simply be dropped when assembling factors.

For example on sites $0,\ldots,5$ take
$$
 b=(3\,5),\quad q=(1\,2),\quad Z=(0\,1\,3\,4\,2\,5).
$$
Both single-pair groups are trivial by (4), and both coefficient
sums equal eight. The combined sum is six. This illustrates exactly
where the extra joins in (7) can cost a pass.

## Shortening a single factor

Take just the cycles of $B$ in $L$, denoting this permutation by
$b$. In the action on all sites the orbit meeting $L$ under $b,Z$
contains all of $L$, by strong connectivity.
Keep $T=L\cup ZL$ and replace $Z$ by its first return on $T$.
This leaves $Zi$ unchanged for $i\in L$, so (4) is unchanged
after deleting the fixed letters. The moving cycles of the
coefficient $Y_b$ have support $bZL\subseteq T$, and they too
are unchanged, since $bZ$ transports each $b$ cycle to them.
In the retained orbit every deleted site is a singleton of $Y_b$.
Deleting it by first return lowers $c(Y_b)$ by one and leaves the
other two cycle counts unchanged. Indeed its $Z$ cycle meets $T$,
and $Y_b^{-1}Z$ agrees with $Z$ until entering $T$, except that the
arrival site is acted on by $Y_b^{-1}$. Thus the coefficient pair
on $T$ is transitive at equality. The same rule for $Z$ preserves
any upper bound on its cycle lengths.

## Recovering the blocks at fixed $Y,Z$

Here is a direct version of the
[local pairing argument](localizing-the-ternary-bound-in-the-flag-mother.md#locating-a-block-using-marks-only).
It finds the actual numerical coefficient pairs for the smaller
square tests. Record three subsets of the $n$ names by bitmaps
$$
 S=\operatorname{supp}(B),\qquad
 I=\bigcup_L\{i\in L:Zi\in L\},\qquad O=BZI .
$$
The decoder initially knows $B$ outside $S$. Write $K$ for the
sites on which $B$ is known, always a union of entire blocks and
the fixed sites.

First consider the graph the decoder will discover one part of
at a time. On $L$ join $i$ to $Zi$ if $i\in I$. To use the $Y$
arrows, define the following map on $DL$ with values in $L$:
$$
             r(Di)=
             \begin{cases}
                Di & (i\in I),\\
                i  & (i\notin I).
             \end{cases}
$$
Join $r(y)$ to $r(Yy)$ for every $y\in DL$. This is legitimate
since $YD=DB$. Distinct occurrences can give the same vertex.

This graph on $L$ is connected. Give the components arbitrary
scalar values $h$ and put $a_i=h_i-h_{Bi}$ within $L$, using zero
elsewhere. In the additive diagonal equations on $L$ the term at
$Zi$ is $h_i-h_{r(Di)}$. Indeed on an internal edge $h_i=h_{Zi}$,
and on an external one both expressions vanish. Subtracting the
same formula at $Bi$ gives $a_i$ because
$r(Di),r(YDi)$ are joined. Invertibility forces $a_i=0$.
Thus each $B$ cycle lies in a component, and the internal $Z$
edges connect those cycles.

Now construct the visible part on the unsolved sites.

* All internal $Z$ joins are known from $I$.
* On $O$ the map $r$ is the identity. At a site $i\in S\setminus I$
  still unsolved, if $Zi\in K$ we can install $r(BZi)=i$.
  Otherwise mark $i$ pending. Use the installed and identity
  entries whose values are unsolved.
* Follow both adjacent $Y$ steps from each such entry. If the
  other entry is available, join their values. Otherwise put a
  pending mark at the available value.

Every missing argument of $r$ over an unsolved block
thus has a pending value, and each missing join has pending marks
at both ends. No join crosses blocks. Consequently a connected
part without pending marks is an entire block. There is always
one, since a sink among unsolved blocks has all external images
in $K$. Take the first eligible part in numerical order.

For this $L$ the decoder knows $T$ and the shortened $Z$. It
also knows $DL$ from the entries with $r$ value in $L$. Rename
$Di$ as $Zi$ at the installed external entries and keep the
internal target names. This maps $DL$ bijectively to $bZL$.
Transport $Y$ there and fix the other sites of $T$. The result
is precisely the local coefficient $Y_b$ since the map sends
$Di$ to $bZi$ for every $i\in L$. Hence the decoder can use
the ordinal of the chosen local solution among at most $M_{s_L}$
possibilities. Its $D$ determines $b$ on $L$. Enlarge $K$ and
repeat.

This proves (2), for example by induction on the number of
unsolved blocks with given remaining size multiset. The next
size is determined before choosing its solution. The multiset
itself has at most $2^n$ choices by compositions. This proves
one implication of (3) by the universal upper comparison. For
the other, $M_s\le 96s\max_{s\le j\le2s} S_{6j}$ by the fixed
coefficient comparison. The
[universal involution restriction](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
survives every step if imposed on $B$ and the upper lengths of
$Z$. No restriction on lengths of the shortened $D$ is needed.

[Checks of inversion, the two erasures, first returns and reconstruction](verify_square_cycle_cuts.py)
