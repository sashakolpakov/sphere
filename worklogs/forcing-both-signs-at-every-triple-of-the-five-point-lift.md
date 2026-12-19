# Forcing both signs at every triple in the five-point lift

In the [trivalent quotient](an-arbitrary-trivalent-permutation-in-the-five-point-lifts.md) of the flag mother $\Gamma=A_4*_{C_3}S_3$, restrict to the following very special permutations of a fibre of size $6g$.

* $W$ consists of $2g$ triples. The involution $J$ matches them in $g$ pairs, reversing their orders. In particular $JWJ=W^{-1}$.
* The involution $J'$ is fixed-point-free. The pair $W,J'$ is transitive and $c(WJ')=g+2$. There are $g$ alternating circles of $J,J'$.
* Orient each circle, writing its steps $a_i\longrightarrow b_i$ by $J$ and $b_i\longrightarrow a_{i+1}$ by $J'$. In **each** triple of $W$ there are either one or two $a$ sites. Put $\eta(a_i)=a_{i+1}$ and $\eta(b_i)=b_i$, and put $\gamma=J\eta^{-1}J$.

Count simultaneous classes with the chosen directions. The test on these permutations is normal generation in the **actual** positive system of the five-point lift. Equivalently after the two-letter eliminations use the relations
$$
 y_i=y_{i\eta},\qquad
 \prod_{i\text{ around a }\gamma\text{ cycle}}
           y_i^{-1} y_{iJW} y_{iJW^2}=1 .
$$
Let $D_g$ denote the number of passes. Its cycle rank in the trivalent estimate is exactly $\beta=g$.

**Theorem.** For an absolute constant $C$, with $k=N+1$,
$$
 S_N^{(1)} \ \le\ C^k\sum_{k\le g\le3k} D_g,\qquad
 D_g\ \le\ C^g\sum_{30g\le m\le90g+8} S_{4m}.                            \tag{1}
$$
Thus either an exponential upper bound or a superexponential lower bound on these simultaneous permutation classes yields the corresponding unrestricted result by the [one-vertex comparison](../sphere-reduction.md#the-reduction-with-size-control).

## Two word lists

Use one generator per pair of $W$-triples. Call the pole carrying two $a$ sites positive. The first list reads each directed circle by the signs of its $a$ sites. For the second list use one variable per circle. For each generator read the three incident circle variables in the $W$ order at its positive pole, taking a positive sign when that dart is an $a$ and a negative sign otherwise. This reads a relation $s_1s_2=s_3$ up to cyclic shift. One may reverse the sign convention for any generator, since the other pole gives the inverse cyclic relation.

A pass is **equivalent** to triviality of both groups. To see this, use the [mixed-sign elimination](cubic-lists-in-the-trivalent-five-point-test.md). On each paired triple the singleton rows first give the second list and eliminate two further variables. The three segments of the remaining rows read $z,s_1^{-1}zs_1,z^{-1}$ in the respective slots with signs $+,+,-$, where $z$ is private to that generator. Setting all $z$ to one therefore gives the second group as a quotient. Once it is trivial the remaining rows read the reversed first words, which present a group isomorphic to the first by inverting all generators. In particular this equivalence takes no commutative quotient.

## The substitution

Start with a balanced signed word system on $k$ generators each occurring three times. The matched rotations at the two poles of a generator are opposite. The turns from the end of one occurrence to the start of the next form the other matching. Require this rotation with the turns to be connected and plane, and both lists to give the trivial group. Initially one may choose either pole as positive.

If a generator $x$ has only one sign, call it positive. Replace one occurrence of $x$ by a fresh $y$ in its word $Q$ and add two words, with $z$ also fresh,
$$
                     G=x^{-1}y z^{-1}z,\qquad H=y^{-1}z .
$$
Keep the two adjacent occurrences of $z$ distinct in the permutation data. All three generators now have both signs and occur three times each. In the first group $G,H$ simply impose $x=y=z$.

The new negative occurrence at $x$ uses the old port pair. The positive occurrence of $y$ in $Q$ takes over the original two external turns. With superscripts denoting poles, the new internal turns are
$$
 x^+y^+,\quad y^-z^-,\quad z^+z^+,\quad z^-x^-,\quad
 y^+z^+,\quad z^-y^- .
$$
At the positive end this subdivides the old turn by $y^+$ and adds a loop at a neighbour $z^+$. At the negative end it replaces one edge by a path through $y^-,z^-$ with the middle edge doubled. Choose opposite orders of the two parallel edges at their ends in the negative pair, then take the required reversed orders on the positive pair. The loop and the single attachment allow either order. These operations preserve the connected plane rotation even if both ends of a turn are replaced.

In the second group the $z$ triangle reads $G,G^{-1},H$ in some cyclic order, so $H=1$. The $y$ triangle reads $Q,G,H^{-1}$ in some cyclic order, so $G=Q^{-1}$. The $x$ triangle has $G^{-1}$ exactly where $Q$ used to be. This restores the old second presentation, even with repeated variables.

Do this once at every one-sign generator. There are $g\le3k$ generators at the end. For the inverse, mark the new words of each type and the roles of the new letters. Each marked $G$ identifies its own $x,y,z$, and $H$ is incident to that same $z$. Erase the two new words and change the indicated $y$ back to $x$. This costs only a constant number of bits per dart, including any change of orientation.

## Application to the mother group

Take the [signed cyclic words of a one-vertex input](../sphere-whitehead-presentations.md) with $k=N+1$, using any spanning tree of the dual graph. The first list is its normal-generation test after tree contraction. By the [two permutation pairs](one-product-equation-for-each-paired-triple.md#two-pairs-on-the-same-darts) the second group is isomorphic to the first, since the latter is trivial and hence has full binary rank. The isomorphism uses arbitrary signs at this stage. Applying the substitution and then reading the mixed permutations proves the first inequality of (1) by the signed-word inverse.

Conversely the positive lift of a pass has $5d=30g$ sites, $10g$ positive generator cycles and $10g$ word cycles. Its rotation is connected and plane by the [cubic calculation](cubic-lists-in-the-trivalent-five-point-test.md), hence has $10g+2$ faces. By [common full-cycle padding](padding-positive-rotations-to-a-common-full-cycle.md) it gives a passing triple at some size
$$
                     30g\le m\le30g+6(10g+2)-4=90g+8.
$$
Marking the original subset recovers $U,V$ by first returns. Mark the five positions and identify their fibre coordinates by the identity arrows of $U$ from 0 to 2 and around 1,3,4, together with the identity arrow of $F$ from 0 to 4. The $V$ arrow from 1 gives $W$, that from 2 gives $W^{-1}A$, and $A=JW$ gives $J$. The $U$ arrow from 2 gives $W^{-1}\eta W$, hence $J'$ follows. One bit per alternating circle restores the direction. Thus all choices together cost at most $C^g$ per unmarked output by the [opposite-cycle comparison](two-opposite-full-cycles-in-the-four-colour-mother.md). This proves (1).

[Substitution checks](verify_mixed_cubic_substitution.py) · [Mixed-pole word checks](verify_cubic_trivalent_five_point.py)
