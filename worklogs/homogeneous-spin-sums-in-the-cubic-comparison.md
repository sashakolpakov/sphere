# What homogeneous spin sums see in a cubic comparison

Use rightmost composition. Fix coefficients $Y,Z$ on $n$ names and
two numerical roots $Q,K$ of $D^2=YDZ$. Write
$$
       \pi=Q^{-1}K,\qquad \beta=Q^{-1}\pi Q,\qquad
       \gamma=Z^{-1}\pi Z,\qquad \beta\pi=\gamma .
$$
Write $\mathcal O$ for their joint orbits, $c(\rho)$ for cycle count
and $e=c(\pi)-|\mathcal O|$. The
[comparison tests](orbit-congruences-and-singleton-runs-in-the-cubic-comparison.md)
seek matrices that vanish for $e>0$ and have nonzero diagonal at
exponential rank cost. A full pass requires
$$
                   G_D=\langle x_i\mid x_i x_{Di}=x_{Zi}\rangle=1.
$$

There is an obstruction even for **full passes** in characteristic
two. For every odd prime there is a numerical obstruction with
symmetric coefficients and common arrows. The odd-prime construction
fails binary rank. It also explains why a fixed homogeneous
characteristic-zero formula cannot detect $e=0$ using the numerical
hypotheses alone.

## The spin model and the obstruction

Choose a finite alphabet $\mathcal A$, a finite ordered list
$\mathcal W$ of words in the three permutations and their inverses,
and a table $t$ on $\mathcal A^{\mathcal W}$ over a field. The
homogeneous sum and its one-site value are
$$
 \Phi(Q,K)=\sum_{s:[n]\to\mathcal A}
                \prod_i t\big((s_{w i})_{w\in\mathcal W}\big),
 \qquad
 d=\sum_{a\in\mathcal A} t\big((a)_{w\in\mathcal W}\big).
$$
Thus $\Phi(Q,Q)=d^n$. This includes directed edge tensors, by
storing the outgoing states in the alphabet and reading the incoming
ones at predecessors. A local constraint is a zero in the table.
Products of such sums use the product alphabet.

**Orbit test.** In characteristic $p$, suppose on each joint orbit
$O$ a transitive $p$-group of permutations of $O$ commutes with the
three restrictions. Then $\Phi(Q,K)=d^n$. Indeed the sum factors
over the joint orbits. On $O$ the commuting group acts on the
assignments without changing their weight. Every nontrivial orbit
of assignments has size divisible by $p$. The surviving assignments
are constant by transitivity, contributing $d^{|O|}$ by Frobenius
since $|O|$ is a power of $p$.

The proof even allows the local rule to vary from one joint
orbit to another, provided it stays constant within each orbit
and the same rules are used at the diagonal. It works, in
particular, for a table chosen separately by the reference $Q$.
Equality with the diagonal also survives linear combinations
and arbitrary functions of the resulting values. This test
concerns the relative links alone. It does not preclude using
extra links of the coefficient action, position-dependent rules
that break the commuting symmetry or global weights on entire
arrays of colours.

## Actual passes in characteristic two

Whenever $\pi$ is an involution, $\beta$ and $\gamma$ are
involutions too. The product identity gives commutation and the
joint group is elementary abelian of order at most four. Its
restriction to each orbit supplies the commuting group in the
test. **Every** relative involution is therefore invisible in
this model over characteristic two.

For actual distinct passes use the
[ten-site switches](relative-involutions-over-a-passing-cubic-extension.md#independent-choices-using-both-sorts-of-paths).
They have transitive coefficients with $Y^2=1$ and
$c(Y)+c(Z)+c(YZ)=n+2$. There are $2^m$ passes on $10m$ sites.
For any two of them each differing copy has, in its own numbering,
$$
       \pi=(0\,3)(1\,2)(4\,7)(5\,6),\qquad
       \gamma=(1\,2)(4\,5)(6\,7)(8\,9).
$$
Indeed their changes from the reference are commuting involutions
on disjoint copies. The joint orbits here are
$\{0,3\},\{1,2\},\{4,5,6,7\},\{8,9\}$.
Thus $e$ increases by two per differing copy and the roots still
agree at sites 8 and 9. For a fixed reference one may even decorate
all sites of $m-1$ copies individually. Changing just the remaining
copy still gives the diagonal value if its joint orbits retain the
symmetry. This is an obstruction to a pointwise detector. The
inventory of this example is exponential.

More quantitatively, index the square comparison matrix by
these $2^m$ switches. Suppose that on each row at most $l$
copies carry exceptional rules. On each other copy the rule is
constant on each of the four displayed orbits, possibly
depending on the row. That row is a function of at most $l$
column bits. Indeed the relative permutations on any copy
depend only on its own difference bit, and the contribution
on an undecorated copy never detects that bit. Every such
row has a multilinear representation of degree at most $l$,
by expansion in the indicators of bit patterns. Thus the rank
is at most $\sum_{j=0}^{l}\binom mj$ even if the exceptional
copies vary by row. A diagonal detector requires $l=m$.

## Numerical comparisons at odd primes

Fix an odd prime $p$ and $\ell\ge2$. Use $n=3p+\ell$ sites
$A_i,B_i,C_i$ for $i\bmod p$, and $h_1,\ldots,h_\ell$.
The involution $J$ swaps $A_i,B_{-i}$ and fixes the other sites.
Let $\pi$ increment the index on $A$ and $B$ only. Set
$$
 \begin{aligned}
  Z &: A_i\longmapsto C_{i+1},\quad C_i\longmapsto B_i,\quad
                 B_i\longmapsto A_i,\\
  &\hspace{4mm}\text{with } A_0\to C_1
          \text{ replaced by }A_0\to h_1\to\cdots\to h_\ell\to C_1,\\
  Q&=ZJ,\qquad K=Q\pi,\qquad Y=Q^2 J Q^{-2}.
 \end{aligned}
$$
Now $Q^2=YQZ$ since $Z=QJ$. The permutation $\gamma$ increments
$B,C$ and $\beta=J\gamma J$ decrements $A$ and increments $C$.
Both fix the extra sites. Thus $\beta\pi=\gamma$, which gives
the other square by substitution. Each of $A,B,C$ is a regular
cyclic joint orbit of size $p$ and the extra sites are singleton
orbits. Here $e=p-1$, and $Q,K$ agree at every $C$ and $h$ site.
The orbit test applies in characteristic $p$.

The permutation $Z$ is full. The involution $Y$ swaps
$A_i,B_{i+1}$ except that $A_0$ is paired with $h_2$. This follows
by transporting the pairs of $J$ by $Q^2$. The cycles of $YZ$
include the $p-1$ pairs $(A_i\,C_{i+1})$ for $i\ne0$ and
$(A_0\,h_1)$. The remaining cycle is the $B$ order with the
string $h_2,\ldots,h_\ell,C_1$ inserted after $B_0$. Thus
$$
                 c(Y)+c(Z)+c(YZ)=(2p+\ell)+1+(p+1)=n+2 .
$$

For $\ell=2$ the coefficient group is the full symmetric group.
The same holds for any fixed even $\ell\ge4$ and $p>\ell+2$.
Number the slots in $Z$ order from $A_0=0$. Then
$$
 Y=(0\,2)\prod_{i=1}^{p-1}(3i+\ell\,\,3i+\ell+2),
 \qquad
 D=Y(Z^3 Y Z^{-3})=(\ell+3\,\,\ell+5)(3\,5).
$$
For $\ell=2$ this is a triple. Otherwise the supports of $D$
and its shift by $\ell+2$ meet just at $\ell+5$ and their
commutator is a triple on $\ell+3,\ell+5,\ell+7$. The translates
in either case give the consecutive triples in step-two order,
a full order since $n$ is odd. These generate the alternating
group. For instance start on three sites, use conjugates of the
next triple and their inverses to add the fourth, and then use
two-transitivity of the alternating group at each extension.
The $p$ transpositions of $Y$ give the odd element.

## Why this odd-prime construction does not pass

Write $u_i=\mathbf1_{\pi i\ne i}$ over $\mathbb F_2$. Then
$u_{Qi}=\mathbf1_{\beta i\ne i}$ and
$u_{Zi}=\mathbf1_{\gamma i\ne i}$. On each of the three large
orbits exactly two roles move. Elsewhere none move. Thus
$u_i+u_{Qi}=u_{Zi}$ and the same holds for $K$, by applying
the first equality at $\pi i$ and using commutation with
$\gamma$. This gives a nonzero character on both groups.

Changing the step sizes on the same three sectors cannot repair
this if the moving roles stay the same. More generally, exactly
one moving role at a site is impossible by $\beta\pi=\gamma$.
In the absence of any site with three moving roles, the argument
for $Q$ still applies. For $K$ let $A,B,C$ denote
the three supports in the order $\pi,\beta,\gamma$. If
$i\in A\setminus C$, then $\beta(\pi i)=i$, so
$\pi i\in A\cap B=A\setminus C$. This finite set is therefore
$\pi$-invariant, as is $B$ since $\pi$ fixes everything off $A$.
Thus $u_{Ki}=u_{Q\pi i}=u_{Qi}$, proving the same character
identity for $K$.

In fact $Q\pi^a$ is a numerical root for every integer $a$ in
this example. Commutation gives $\beta^a\pi^a=\gamma^a$.
The same character works throughout since $\pi$ preserves $B$.

Ordinary lifts on any number of sheets cannot help either. If a
surjection of site sets intertwines $\widetilde D,\widetilde Z$
with $D,Z$, sending each lifted letter to the letter of its
projection gives an epimorphism $G_{\widetilde D}\to G_D$.
This also applies to any timing change still projecting to those
two permutations.

These include genuine transitive plane lifts. In the construction
on $3p+\ell$ names, take $s$ sheets, keep $J,\pi$ bare and
advance one sheet modulo $s$ on $h_1\to h_2$ in $Z$ only.
The conjugated $\gamma$ stays bare, so both squares still hold
with $Q,Y$ defined as before. The lifted $Z$ is full. The
only change of sheet in $Y$ is a forward shift on
$A_0\to h_2$ and its inverse on the reverse step, as seen
by transporting the $J$ pairs by $Q^2$. In $YZ$ this cancels
the shift at $h_1$ and leaves the forward shift at $B_0$.
Thus $Y$ has $s(2p+\ell)$ cycles and $YZ$ has $sp+1$,
giving the same plane equality.

## Retiming with additional cyclic orbits

One can insert orbits where all three roles move to break the
binary character. Here is a second obstruction over the odd
prime itself. Let $\pi\ne1$, let $Y^2=1$, and suppose on each
nonsingleton joint orbit the three permutations act as
translations on $\mathbb F_p$ for an odd prime $p$. Assume
$J=Z^{-1}Q$ fixes pointwise the nonsingleton orbits on which
$\pi$ acts trivially. Then **every** numerical root $Q\pi^a$
has a nonzero character over $\mathbb F_p$.

To prove this, choose on each $\pi$-moving orbit an origin and
coordinates making $\pi$ the increment by one. Let $v$ be the
array of coordinate powers $t^{p-2}$ there, zero elsewhere.
Let $H$ consist of arrays given by polynomials of degree at most
$p-3$ separately on each moving orbit, zero elsewhere. Thus
$v\notin H$ by the root bound for polynomials. Write
$$
          (T_a x)_i=x_i+x_{Q\pi^a i}-x_{Zi}.
$$
Then $T_a H\subseteq H$ and $T_a v\in H$. Indeed on a moving
orbit with translations $1,b,c$ for $\pi,\beta,\gamma$ we
have $1+b=c$. For $b\ne0$ the image by $Q$ of this orbit is
a whole $\pi$ cycle, and $Q\pi^a$ is affine of slope $1/b$ in
the chosen coordinates because $Q\beta=\pi Q$. For $b=0$
it maps into the $\pi$-fixed sites instead. The same statements
hold with $Z,c$ in place of $Q\pi^a,b$. Thus degrees do not
increase. Moreover, the coefficient of $t^{p-2}$ in $T_a v$
is exactly
$$
                1+b-c=0,
$$
using $(1/b)^{p-2}=b$ for $b\ne0$ and the corresponding
identity for $c$. At singleton orbits all three terms are
zero. On a nonsingleton $\pi$-fixed orbit the last two terms
cancel because $Q=ZJ$ and $J$ fixes that orbit pointwise.
This proves the inclusions. If $T_a$ were invertible then
$T_a H=H$ by dimension, contradicting $T_a v\in H$.
Its kernel supplies the claimed character.

In particular a potential passing comparison with these orbit
types and $e>0$ needs at least two nonsingleton $\pi$-fixed
orbits. In fact $e>0$ requires at least one. On their union $J$
commutes with $\gamma$ since $\beta=J\gamma J=\gamma$ there.
Here $J^2=1$ by the square equation and $Y^2=1$, and $J$
preserves that union since $J\pi J=\pi^{-1}$ by
$\pi=\beta^{-1}\gamma$. An odd cyclic orbit fixed setwise
by $J$ is fixed pointwise. Thus at least one pair of these
orbits must be exchanged.


For an example with a real change of obstruction, take four
triples $A,B,C,D$ indexed modulo three. Let $\pi$ increment
$A,B,D$, fix $C$, and set
$$
 \begin{aligned}
 J &: A_i\leftrightarrow B_{-i},\qquad
                  D_i\mapsto D_{-i},\qquad C_i\mapsto C_i,\\
 Z &: A_i\mapsto C_{\alpha i},\quad C_i\mapsto A_i,\quad
                  B_i\mapsto D_i,\quad D_i\mapsto B_{2i},
           \qquad \alpha=(0\,1).
 \end{aligned}
$$
Use $Q,Y$ as above. On $A,B,C,D$ respectively, $\gamma$
has steps $0,1,1,2$ and $\beta$ has steps $-1,0,1,1$.
The coefficients are transitive with counts $8,4,2$.
Here $T_0$ has full rank twelve over $\mathbb F_2$, whereas
every $T_a$ loses rank over $\mathbb F_3$.

## Fixed formulas over characteristic zero

No fixed finite linear combination of homogeneous sums over a
characteristic-zero field can vanish at every comparison with
$e>0$ and be nonzero on every diagonal, even for the numerical
symmetric plane coefficients above and a common arrow. Here
the formulas, entries and coefficients are independent of $n$
and of the input. This argument uses numerical roots. It
does not establish this claim under the full group test.

Indeed let the combination be $\sum_r b_r\Phi_r$ with one-site
values $d_r$. Group the nonzero $d_r$ up to sign, with
representatives $d_1',\ldots,d_m'$. Put
$u_j=\sum_{d_r=d_j'} b_r-\sum_{d_r=-d_j'} b_r$.
Some $u_j\ne0$, or all odd-size diagonals would be zero.
Take the finitely generated $\mathbb Z$-subalgebra of the field
generated by all table entries and coefficients, the inverses of
the representatives and of pairwise differences of their squares,
and the inverse of one such nonzero $u_j$.

Reduce this ring modulo any sufficiently large odd prime $p$.
The orbit test uses only counting and Frobenius, so it works
in this quotient ring. Apply it at $\ell=2s$ for
$s=1,\ldots,m$. Supposed vanishing gives
$$
                  \sum_j u_j (d_j')^{3p} ((d_j')^2)^s=0
                   \quad (1\le s\le m).
$$
The Vandermonde determinant and the extra factors are units.
This forces the quotient to be the zero ring.

That is impossible for every large $p$. Choose a maximal
algebraically independent subset $t$ of the ring generators
over $\mathbb Q$. All generators satisfy monic equations over
$\mathbb Z[t,1/h]$ for one nonzero polynomial $h\in\mathbb Z[t]$,
by clearing the finitely many denominators. Hence they generate
an integral extension after adjoining $1/h$. If $1/p$ were in
the original ring it too would be integral over this base.
Multiplying its monic equation through by the corresponding
power of $p$ would give $1\in p\,\mathbb Z[t,1/h]$. Reduction
modulo $p$ rules this out whenever $h$ stays nonzero, which
holds for all sufficiently large $p$.

## A position-dependent test

There is an exact low-rank way to use a prescribed subset
$F=F(Q)$ of sites. In characteristic $p$ count arrays
$s:[n]\to\{\bot\}\cup\mathbb F_p$, writing $m_i$ for
$\mathbf1_{s_i\ne\bot}$, subject to
$$
                   s\pi=s,\qquad m\gamma=m,\qquad
                   s_i=0\quad(i\in F).
$$
This matrix has rank at most $(2(p+1)^2)^n$. The row supplies
$s,sQ^{-1},mZ^{-1}Q^{-1}$ with the last constraint enforced.
The column composes the second array with $K$ and the third
with $KZ$ to compare with $s$ and $m$ respectively.

The value is one exactly when **every $\pi$ cycle in any joint
orbit meeting $F$ itself meets $F$**, and zero otherwise.
Indeed the mask is joint-orbit invariant. On an orbit avoiding
$F$ there are $1+p^{c_\pi(O)}$ choices. On an orbit meeting
$F$ there are $p^j$ choices, with $j$ its number of $\pi$
cycles avoiding $F$. This proves the assertion modulo $p$.
In particular a singleton tests whether its own joint orbit
is a single $\pi$ cycle. The diagonal always has value one.

The budget here requires $F$ known on the row. In particular
choosing a separate seed inside each unknown joint orbit is
not supplied by the factorization.

[Verifier for the comparisons, characters and spin sums](verify_homogeneous_cubic_spins.py)
