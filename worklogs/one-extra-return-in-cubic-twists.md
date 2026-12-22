# Full rank from translates and one extra return in cubic twists

Use right actions on $3m$ sites as in the
[three-by-six mother](triples-in-the-three-by-six-mother.md).
Fix two permutations $J,K$ consisting entirely of triples.
Call $R$ a twist when
$$
                         K R=R J .
$$
Thus any two choices differ on the right by a permutation
centralizing $J$. Let $M$ count intersections of $R$ cycles
(rows) with $J$ cycles (columns). The positive group $W(R;J)$
uses the columns as letters and the rows as words in actual
$R$ order. Triviality implies that $M$ has column rank $m$ over
every field.

There are two different extremal conditions for this counting
problem. For connected plane $J,K$ the full rank forces three
colours of sites and at least $m+2$ cycles of $R$. In arbitrary
genus $m+1$ is the minimum. Even at this minimum, an exponential
bound for the number of twists at **fixed numerical** $J,K$
with full positive test and bounded cycle lengths would give the
unrestricted exponential sphere bound. We give that reduction
below. It is a one-way comparison for the minimum case.

## The translate test

More generally let $J$ have $m$ cycles all of length $r=p^a$ for
a prime $p$, with $a\ge1$. Write $V$ for the span of the $R$
cycle indicators in $\mathbb F_p^{rm}$, and $L$ for transport
of vectors by $J$ (send the indicator of $S$ to that of $SJ$).
Then
$$
          \operatorname{rank}_{\mathbb F_p} M=m
          \quad\Longleftrightarrow\quad
                 \sum_{i=0}^{r-1} L^i V=\mathbb F_p^{rm}.          \tag{1}
$$
Indeed the operator $N=1+L+\cdots+L^{r-1}=(L-I)^{r-1}$ sends
each indicator to its coordinate sums on $J$ cycles, repeated
on those cycles. It has rank $m$. Applying $N$ to the right
side of (1) gives the rank condition. Conversely pick $m$
vectors of $V$ whose $N$ images are independent. Their images
under all powers $(L-I)^i$ for $0\le i<r$ are independent. In
any relation take the least exponent $j$ with nonzero coefficients
and apply $(L-I)^{r-1-j}$. Only that exponent survives, since
$(L-I)^r=0$. This would give a relation between the $N$ images.
Counting dimensions proves sufficiency.

## What happens for triples

Take $r=3$, $h=c(R)=m+\delta$ and assume full column rank
over $\mathbb F_3$. Necessarily $\delta\ge1$ because the
sum of all rows is zero. Work with $\langle J,R\rangle$
transitive. Then $\langle J,K\rangle$ is already transitive.
Indeed if a function $f$ is constant on $J,K$ orbits, the
functions $f(i)$ and $f(iR^{-1})$ are $J$ invariant and have
the same sum on each $R$ cycle. Full rank gives equality and
hence constancy. In particular both orbit decompositions agree
even before assuming transitivity, by applying this to every
joint orbit indicator.

Write $R_i=J^{-i} R J^i$ with indices modulo three, and use
$o$ for the number of orbits of any two different $R_i$ together.
This does not depend on the pair. Use $t$ for the number of
joint orbits of all three. Then
$$
              t\in\{1,3\},\qquad 3o-t\le3\delta.                 \tag{2}
$$
The first assertion follows since $J$ acts transitively on the
joint orbits and has order three. For the second, each of the
three spaces $L^iV$ has dimension $h$, each pairwise intersection
has dimension $o$ and their common intersection has dimension
$t$. On adding the third space to the sum of the first two the
intersection has dimension at least $2o-t$. Apply (1) to get
$3m\le3h-3o+t$.

Define the genus $g$ by the permutation equality
$$
                    c(J^{-1}K)=m+2-2g .
$$
The product $R_1 R^{-1}=J^{-1}K$ is fixed. Applying the permutation
cycle inequality to $R_1,R^{-1}$ gives
$$
               2(m+\delta)+m+2-2g\le 3m+2o ,
 \qquad\quad   \delta+1-g\le o\le\delta+t/3 .                   \tag{3}
$$
If $g=0$ these force $t=3$, $o=\delta+1$, and plane equality
separately on each orbit of each pair. The three joint orbits
give a colouring by $\mathbb Z/3$ with $R$ preserving colours
and $J,K$ advancing them by one. The colouring is determined
up to translation by fixed $J,K$, by transitivity. Each colour
meets each triple in exactly one site. Its $R$ rows sum to the
all-ones row, so $\delta\ge2$. Thus this symmetry is forced
before the nonabelian test.

In particular at $\delta=1$ the three pairs of translates are
transitive, $t=o=1$, and $g\ge1$. The pair $J,K$ cannot be
plane in this case. The genus of $R_1,R^{-1}$ is precisely $g-1$.


## Minimal surplus suffices for an upper bound test

Let $E_m$ be the maximum over fixed numerical transitive $J,K$
of the number of twists passing
$$
            c(R)=m+1,\qquad \ell(R)\subseteq\{2,3,6\},\qquad
                          W(R;J)=1 .                            \tag{4}
$$
Here $\ell$ is the set of cycle lengths. The mother is still
$C_3*C_6$. There are absolute constants $C,L$ such that
$$
                       S_N\le C^N\max_{m\le LN}E_m .             \tag{5}
$$
This uses the positive presentation in (4). We make no claim
that the torsion and commutator returns suffice for this new
nonplane pair.

Use the [six copies](triples-in-the-three-by-six-mother.md#six-copies-of-the-original-names)
of a Nielsen input on $n=9j$ names, $j\ge1$. In the notation
there, $P,T$ have $q=4j$ cycles each, of lengths two and three.
Use $J_0,K_0,R_0$ for the resulting permutations on the six
copies. They have $18j$ letters and $26j$ words. There is a
distinguished family of $8j$ words which can all be dropped
at once without changing the positive group.

* Drop all $4j$ words on the $z$ copy.
* Drop one word containing a $v_i$ per $P$ cycle, retaining
  all words containing $u_i$. Indeed the latter say
  $Y_l X_{lT}=1$, and the remaining $v$ words make the $X$
  letters constant on each $P$ cycle by all but one of the
  cyclic adjacency comparisons. The $o$ words then kill the
  remaining letters.

Among the dropped words $7j$ are doublets and $j$ are triples.
Choose one site per dropped word, the $v_i$ itself in the
second family. Call these designated sites. We will insert
extra occurrences only there.

### Adding occurrences with no unknown identifications

Think of each original site as a link with a $J_0$ end and
a $K_0$ end. To insert $d$ letters there, replace the site $x$
by $x_0,\ldots,x_d$ in sequence. Keep the original $J_0$
end at $x_0$ and the original $K_0$ end at $x_d$. The new
permutation $R$ sends $x_l$ to $x_{l+1}$ for $l<d$ and $x_d$
to $(xR_0)_0$. For a fresh letter occurring three times among
all insertions, take the three corresponding sites $x_l$ for
$1\le l\le d$ as its $J$ triple. Use the corresponding
predecessors $x_{l-1}$ in the same order for a $K$ triple.
These triples are disjoint in each list. They give $KR=RJ$
on their sites, and the remaining equations follow from
$K_0 R_0=R_0 J_0$. One can also add a new cyclic word made
entirely of fresh letters by the same rule with indices cyclic.
Thus all new data in $J,K$ depend only on the two original
lists, the designated sites, and the order of insertions there.
The new positive words are exactly the prescribed ones.

### Filling the degree and length quotas

Write $k=8j$. Use fresh letters $Z_1,\ldots,Z_{k-1}$ and
choose $s\in\{0,1,2\}$ making $14j-3+s$ divisible by three.
Use $s$ further independent pairs $a,b$ of fresh letters
with new words $ab,aab$ per pair. These kill both letters
in every group, using all three occurrences of $a$ and leaving
one occurrence of $b$ to insert elsewhere.

On
$$
                         (14j-3+s)/3
$$
of the designated doublets insert four occurrences each.
On each other designated doublet insert one, and on each
designated triple insert three. The displayed number is between
one and $7j$. All resulting lengths are three or six, and the
sum of the insertion counts is $3(k-1)+s$.

Order the designated sites by increasing insertion count
$d_i\in\{1,3,4\}$. Break ties by a fixed ordering of the sites.
Put one occurrence of $Z_i$ at site $i$ for each $i<k$.
Fill the other $d_i-1$ places from the two spare copies of
each earlier $Z$ letter. There are always enough. When $d_i\le3$
all previous counts equal one or three and at least one initial
count is one. For $d_i=4$ the spare supply after each such
row decreases by one, ending with $4-s\ge2$ copies after row
$k-1$ by the total count. Use these at the last site together
with the $s$ remaining $b$ occurrences. All choices of copies
and local orders can be made deterministically.

The unchanged words kill the old letters, and the new short
words kill their pairs $a,b$. The designated words in the
chosen order then kill each $Z_i$ since it occurs just once
at its first appearance. Hence the full positive group is
trivial. The original action is reached by first returns on
the original $J_0$ ends under $R$ together with $J$ there.
All inserted sites on old words are reached by $R$. Each
new pair of short words is connected by its shared letters
to a spare $b$ on an old word. This proves transitivity.
The counts are now
$$
                   m=26j-1+2s,\qquad c(R)=26j+2s.
$$
By the orbit argument above $J,K$ are transitive together.
The word lengths satisfy (4).

### Counting the fixed pairs used

The original $J_0,K_0$ are connected plane pairs and have
exponential inventory up to simultaneous renaming, as shown
in the three-by-six comparison. Fix a representative of each.
Use finite site marks to specify the designated sites and
distinguish their two word lengths. These data suffice to
make all of the above insertions in a fixed order, hence to
specify the new numerical pair $J,K$. For these fixed data
every numerical $R_0$ is recovered from the numerical $R$
by first returns. Thus the possible twists at each new pair
are bounded by $E_m$, with only an exponential factor for
the initial pairs and marks. The earlier comparison with the
unrestricted count gives (5).

[Checks for the translate argument, substitutions and positive
words](verify_one_extra_return.py).
