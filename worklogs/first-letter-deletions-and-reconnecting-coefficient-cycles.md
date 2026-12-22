# Deleting first letters and reconnecting coefficient cycles

Use the [twisted square in the mother group](a-twisted-square-in-the-three-block-mother-action.md)
with rightmost-first products. Put $D=Y^{-1}=t Z t^{-2}$ on $n$
names. The old coefficient pair is not required to pass any cycle
test. Choose a set $P$ of $r$ rows and use
$$
       G=\langle x_i\mid x_i^{[i\notin P]} x_{ti}=x_{Zi}\rangle .
$$
This time the deleted letter is the first one. Write $S=t(P)$.

**Substitution.** Add $a_i,b_i$ for every $i\in P$. Replace arrows by
$$
           t'\colon i\to a_i\to b_i\to ti,\qquad
           Z'\colon i\to b_i\to Zi,\qquad Z'a_i=a_i .
$$
Use $D'=t' Z' (t')^{-2}$. Then the ordinary group for $t',Z'$ is
exactly $G$. The coefficient test for a lower bound is
$$
 o(Z',D')=1,\qquad
 c(Z')+c(D')+c(Z'D')=n+2r+2 .                                  \tag{1}
$$
Here $o$ counts joint orbits and $c$ counts cycles.
Among the simultaneous classes of $(t,Z,P)$ with trivial $G$ and
(1) the number is at most
$$
                 \binom{n+2r}{n}\,144(n+2r)S_{6(n+2r)}
$$
when $n+2r\ge3$. Thus superexponential growth of this count suffices.
The old subset recovers $t,Z$ by first return and $P$ by the
changed $Z$ arrows, so the comparison follows by the
[same marking argument](restoring-deleted-targets-by-a-prefix-in-the-mother.md#counting-and-the-disconnected-case).

In fact at a deletion the three rows are
$$
        x_i x_{a_i}=x_{b_i},\qquad x_{a_i}x_{b_i}=x_{a_i},
                  \qquad x_{b_i}x_{ti}=x_{Zi}.
$$
The middle one kills $x_{b_i}$ and the first gives $x_{a_i}=x_i^{-1}$.
The last one gives exactly the desired equation. These changes apply
even when two successive sources on a cycle are selected.

## Reading the coefficients directly

Start from the old $D$ cycles. Replace each occurrence of $ti$ for
$i\in P$ by $a_i$, and add the pairs $(ti\ b_i)$. This is $D'$.
Indeed $D$ is $Zt^{-1}$ conjugated by $t$. In $Z'(t')^{-1}$ the
old arrows $ti\mapsto Zi$ persist and the new arrows are just
$(a_i\ b_i)$. Conjugation by $t'$ gives the asserted lists, including
the extra pair $(b_i\ ti)$.

Consequently (1) depends on $t$ only through $t|_P$ once $D,Z$ are
given. Both cycle counts increase by $r$ and the required product
count is $n+2-c(Z)-c(D)$. This can allow an old pair with positive
deficit to give an ordinary pass. For example take $t=(0\ 1\ 2\ 3)$
and $Z=(0\ 1\ 3\ 2)$, deleting the first letter at 2. The deficit
falls from two to zero by multiplication and both pairs are transitive.
Rows 0 and 2 give $x_0=x_3=1$, then rows 3 and 1 kill $x_2,x_1$.

## Counting the possible restrictions

Fix the **named** $Z,D,P,S$. Take $D_0$ to be first return off $S$,
fixing the points of $S$ individually, and put $k=o(Z,D_0)$. Write
$m_C$ for the sizes of these $k$ orbits. The number of bijections
$t|_P:P\to S$ passing (1) is at most
$$
                 K^n\, k! \prod_C m_C                          \tag{2}
$$
for an absolute $K$. One may replace $k!$ by the product of
multiplicity factorials of isomorphic components of
$(Z,D_0,P,S)$, with the last two subsets marked. The estimate
needs no word hypothesis and the rest of $t$ need not be given.

Indeed a transitive pair at equality in (1) has an exponential
number of simultaneous classes by the rooted plane rotation count.
One can record a rooted ordered spanning tree, unused ends in its
corners and a noncrossing pairing of these ends. Mark the old
subset, its two distinguished subsets and the types of fresh names
in $O(n)$ bits. First returns of $Z',D'$ to old names give $Z,D_0$.
In the second list each new pair leaves a singleton at $ti$ and
all the replacements in the old cycles are skipped. The old
marked components can therefore be identified with the given ones
up to permutations of isomorphic components and one image per
component, since each acts transitively on its sites. These data
read off $ti=D'Z'i$ at every $i\in P$. This proves (2).

In particular the entire restriction costs only $O(n)$ bits if
$k=O(n/\log(2n))$ or the component multiplicities are bounded.
The same bound holds after allowing the subsets to vary. One can
also prescribe a system of
[right-side deletions](two-new-names-per-deleted-target.md)
in addition. Perform the first-letter substitution first, using
the last of the three displayed equations for any further deletion
on the same row. If the final pair passes, first returns recover
the intermediate coefficients and the final pair has exponential
inventory up to naming. Marking both stages costs $O(n)$ bits.
Thus (2) with a changed absolute constant still holds. The return
group is the one with both sets of deletions, by successive
elimination.

## Arbitrary first-letter deletions on the nine blocks

On the [nine-block action](repairing-a-free-group-of-linear-rank-on-nine-blocks.md),
the number of named solutions admitting **any** first-letter
deletions with trivial $G$ and (1) is at most $K_1^m$. The proof
bounds all choices of masks together and needs only binary rank.

Let $e_{j,i}$ be 0 when the first letter at $j_i$ is deleted and
1 otherwise. Work additively over the binary field. A zero row
or column is impossible, since the matrix is square and invertible.
Thus all rows 3 and 5 retain their first letter, or the row is zero.
They kill all letters on blocks 3 and 5. Rows 1 and 2 also retain
their first letter, since the corresponding columns have no other
noncancelling occurrence. They eliminate $x_{1,i}$ and $x_{2,i}$
in terms of block 0.

Now row 6 reduces to $e_{6,i}x_{6,i}=0$, so $e_{6,i}=1$ throughout
and block 6 vanishes. Row 4 becomes
$(1-e_{4,i})x_{4,i}=0$ and therefore $e_{4,i}=0$ throughout.
Row 0 becomes $e_{0,i}x_{0,i}=x_{7,i}$. No other surviving row
contains $x_{0,i}$, so $e_{0,i}=1$. All these deductions use
eliminations with a unit pivot, which keep the remaining system
square and invertible.

It follows that $P$ consists of all of block 4 and possibly some
sites of blocks 7 and 8. Thus $S$ contains block 6 and is contained
in blocks 6, 8 and 7. The long cycle of $D$ after restriction
still connects every site of block 3. From $3_i$ use $Z$ to reach
$2_i$, then the unchanged $D$ cycle to reach $1_i,4_i$.
The $Z$ cycle through $1_i$ also gives $0_i,7_i,6_i,5_i$.
Only deleted sites of block 8 can form separate components.
For a site $8_i\in S$ the corresponding source is necessarily
$7_i$, as $t$ sends block 7 to block 8 without changing the index.
In (2) there is no need to permute these isolated components.
Their names are forced by $D'Z'(7_i)$ once the large component
is named. Hence the number of restrictions is exponential in $m$.
The restriction on block 4 alone gives $\pi$ from
$t(4_i)=6_{\pi i}$. This proves the assertion.

[Checks of the substitution, restrictions and mask deductions](verify_first_letter_deletions.py).
