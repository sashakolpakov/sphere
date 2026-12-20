# Two positive words from the same coset

Consider the free mother $F(h,t)$ on $m$ cosets, with permutations
composed rightmost first. Take nonnegative integers $a,b$ specified
once per cycle of $h,t$ respectively. Thus $h^a$ means $i\mapsto
h^{a_i}i$. Form the two permutations
$$
          U=t^{-1}h,\qquad V=h^a t^{-b}.
$$
Require a transitive pair $U,V$ with
$$
                 c(U)+c(V)+c(UV)=m+2.                            \tag{1}
$$
Use one letter $y_i$ per coset and the following presentation, with
products read in increasing order and empty products allowed.
$$
 \boxed{\displaystyle
     \prod_{j=1}^{a_i}y_{h^j i}=\prod_{j=1}^{b_i}y_{t^j i}
                 \quad (i=1,\ldots,m).}                          \tag{2}
$$

For constant exponents (2) presents the point stabilizer modulo
all based first returns of the three words
$$
               t^{-(b+1)}h^{a+1},\qquad h^{-a}t^b,\qquad ht^{-1}.
$$
For exponents varying by cycle use the corresponding paths as in
[the three-return calculation](three-first-returns-for-the-relative-power-words.md).
In particular there is **no abelianization** in test (2).

**Proof.** Set $k=t^{-1}$, $s=a+1$, $r=b+1$ there, writing
$$
 P=B=t^{-(b+1)}h^{a+1},\qquad Q=N^{-1}=t^{-b}h^a .
$$
Conjugation by $t^b$ takes $P,Q,Q^{-1}P$ to
$UV,V,V^{-1}UV$ respectively. This gives exactly (1) and the
transitivity condition.

Give $h,t$ arrows at $i$ labels $u_i,z_i$ multiplying in traversal
order. Require all $P,Q$ labels to be one, as permitted by (1).
The identity $P=t^{-1}Qh$ holds on labelled paths even with the
given cycle assignments. After the $Q$ equations are imposed, the
$P$ equations therefore read $u_i=z_{Pi}$. Rename
$$
            u_i=y_{h^{a+1}i},\qquad z_i=y_{t^{b+1}i}.
$$
The first assignment is a permutation of the remaining letters,
the second follows from $u_i=z_{Pi}$. Now take $l=h^a i$.
The $Q$ equation compares the forward $h$ path from $i$ to $l$
with the forward $t$ path from $Qi$ to $l$. Substitution gives
precisely (2) at $l$. Every elimination is reversible over groups.

## Counting with fixed coefficients

Fix a rooted pair $U,V$ as in (1), up to simultaneous renaming.
Vary just $h$ and the lengths, using $t=hU^{-1}$. Let
$$
 w=\sum_{C\text{ of }h}(1+a_C)+\sum_{D\text{ of }t}(1+b_D).
$$
Write $K(m,w)$ for the maximum over such rooted pairs of the
number of choices giving this $w$, the prescribed $V$, and the
trivial group in (2). A transitive rooted pair has trivial
centralizer fixing the root. The [linear transfer](three-first-returns-for-the-relative-power-words.md)
therefore gives
$$
                K(m,w)\le C^{m+w}\sum_{j\le24m+w} S_{4j}.         \tag{3}
$$
The converse uses only $a=2,b=1$. Take the
[universal twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md)
$D^2=YDZ$ and set $h=D,t=DZ$. Then $U=Z^{-1}$ and
$V=D^2 Z^{-1}D^{-1}=Y$. The connected prefixes $Y,Z$ give
(1) since the cycle inequality is tight for a connected pair
of prefixes. Indeed their two noncrossing partitions in the common
cyclic order admit a connected rotation with the two orders
opposed, as in the twisted square calculation. With $x_i=y_{hi}$
equation (2) becomes $x_i x_{Di}=x_{Zi}$. Choose the same root
for every solution. Here $w\le5m$, so the cited theorem gives
$$
            S_N\le C_1^N\max_{\substack{360N\le m<420N\\1\le w\le5m}}
                        K(m,w).
$$
The extra factor from maximizing over $w$ is absorbed in $C_1$.
Thus a superexponential lower bound is equivalent to unboundedness
of $\log K(m,w)/(m+w)$ on nonempty inventories. One can use
arbitrarily long positive words provided the cost is charged
only once on each cycle.

[Check of the labelled substitutions](verify_same_coset_words.py)
