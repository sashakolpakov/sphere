# Alternating coefficient returns in the twisted cube

Use the [three-letter reduction](three-letter-square-root.md) for
$\Gamma=A_4*_{C_3}S_3$. Fix transitive $Y,Z$ on $m=bf$ names
with $cY+cZ+c(Y^{-1}Z)=m+2$ and a system of $b$ blocks of size $f$.
Count solutions
$$
 h^3=YhZ,\qquad |\det(I+P_h+P_h^2-P_Z)|=2,\qquad
 (P_g x)_i=x_{gi}
$$
preserving the system and inducing an **involution** on blocks
(allowing the identity). The determinant condition is necessary
for $G_h=C_2$. There is no order condition on the fibre permutations.

**Bound.** The [block calculation](a-tree-of-coefficient-returns-for-imprimitive-twisted-cubes.md)
determines $\bar h$, the unique fixed block, and a tree on the
cycles of $\bar Z$. Root it at the cycle containing the fixed block.
For each vertex $v$ there is a cycle of $\bar Z$ and a corresponding
cycle of $\bar Y=\bar h\bar Z^{-1}\bar h$. Write $l_v,r_v$ for
the transposition lengths $f-c(\pi)$ of their respective first returns.
Let $E,O$ be the vertices of even and odd depth. Put
$$
 k=\min\left\{\sum_E l_v+\sum_O r_v,\ \sum_E r_v+\sum_O l_v\right\}.
$$
There are at most
$$
             f\prod_v \binom f{k_v} f^{k_v}
             \le f\binom{bf}{k} f^k,                              \tag{1}
$$
solutions for this system, where $k_v$ is the summand at $v$ in an
orientation attaining $k$. For $k=0$ the count sharpens to **one
or zero**. Always $k\le f-1$. The count is exponential in $m$ whenever
$k\log(2f)=O(m)$, in particular for $b\gtrsim\log(2f)$,
regardless of the depth. Summing over systems only costs $2^m$,
since one block determines its translates under the fixed coefficients.

## Coordinates and equations

The block calculation gives $c\bar Y+c\bar Z=b+1$, with both
$b,f$ odd. On the $b$ blocks use all the arrows of $\bar Y,\bar Z$
except one per cycle. Their undirected graph is connected by
transitivity and has $b-1$ edges. Choose fibre coordinates by
transport along this tree. All retained arrows have identity
transport and each omitted one carries a conjugate of a first
return. The sum of the transposition lengths on the omitted arrows
is $f(b+1)-cY-cZ\le 2(f-1)$, giving the bound on $k$.

On block indices put $t=\bar h,\ z=\bar Z$. For fibre transports
only, write products in **traversal order**, $uAB=(uA)B$.
Write $X_i$ for the unknown transport of $h$ on block $i$,
$L_i$ for that of $Z$ there, $R_i$ for that of $Y$ on block
$tzi$. The equations are
$$
 X_i X_{ti} X_i=L_i X_{zi} R_i.                                  \tag{2}
$$
The group presentation uses the very same indices. With $x_i(u)$
the letter of block $i$ and coordinate $u$, its rows are
$$
 x_{zi}(uL_i)=x_i(u)x_{ti}(uX_i)x_i(uX_i X_{ti}).                  \tag{3}
$$
Charge one side, $L$ or $R$, at each vertex according to a
minimizer defining $k$. Adjacent vertices charge opposite sides.

## One leaf

Remove leaves up to the root. At a leaf let $a$ be its only block,
$b'=ta$ the other end of its transposition. Write $A=X_a,\ B=X_{b'}$,
$L=L_a,\ R=R_a$. We have $z a=a$ and $ABA=LAR$.

* Charging $L$, specify $A^{-1}LA$ and compute $U=BA=A^{-1}LA R$.
  The left word of (2) at $b'$ is $U B$. In (3) at $a$, replace
  the rows by $x_a(vB)=x_{b'}(v)^{-1}$ for all $v=uA$. This
  changes at most $|\operatorname{supp} L|$ rows, since cancellation
  already gives this equation at every $uL=u$. The right word of
  (3) at $b'$ now reads $x_{b'}(vU)$ at coordinate $v$.
* Charging $R$, specify $ARA^{-1}$ and compute $T=AB=LARA^{-1}$.
  The left word at $b'$ is $B T$. Replace the leaf rows by
  $x_a(u)=x_{b'}(uA)^{-1}$. This changes at most
  $|\operatorname{supp} R|$ rows, since $uAB=uL$ except on that
  many inputs. The right word at $b'$ now reads $x_{b'}(v)$.

The specified conjugate has length $k_v$. Any permutation of that
length can be given in at most $\binom f{k_v}f^{k_v}$ ways.
Insert points in order of increasing name into the restricted
permutation, either starting a new cycle or naming a predecessor.
Exactly $k_v$ points use a predecessor.

In either case put the unneeded one of $U,T$ equal to 1, so the
left word at $b'$ is $U B T$. At its predecessor $j=z^{-1}b'$
bypass $b'$ by replacing
$$
 zj\gets zb',\qquad L_j\gets L_j U^{-1} L_{b'},\qquad
 R_j\gets R_{b'}T^{-1}R_j .                                      \tag{4}
$$
Indeed $B=U^{-1}L_{b'}X_{zb'} R_{b'}T^{-1}$. Relation (3) at
$b'$ gives $x_{b'}(v)=x_{zb'}(vU^{-1}L_{b'})$, so exactly
the same bypass works on the remaining words. The parent has
another block, from its own parent edge or the pin, so $j\ne b'$.
Delete $a,b'$. All substitutions are reversible given the recorded
conjugate and remaining solution of (2), since $B$ determines $A$
using the actual $BA$ or $AB$.

Each child changes only its charged side in (4) beyond concatenating
the two original coefficients. That side is **uncharged at the
parent**. Thus the charged permutation when a vertex becomes a
leaf is a product of just its original coefficients on that side.
Its length is the prescribed $l_v$ or $r_v$, since at most
one of those coefficients was nonidentity.

## The conjugates determine a transitive subgroup

At the root only one block remains. Equation (2) gives
$X^3=LXR$. Record the charged conjugate as before. It determines
$Q=X^2=X^{-1}LX R=LXRX^{-1}$ using the appropriate expression.
The same replacement as at a leaf with $A=B=X$ leaves
$x(u)x(uX)=1$ up to reindexing. Its binary nullity is $cX$.

For each replacement, including the pin, put
$$
 C_a=\begin{cases}L&\text{charging }L,\\
 ARA^{-1}&\text{charging }R.\end{cases}
$$
Both $C_a$ and $A^{-1}C_a A$ are known. In binary letters
the discrepancy between original and replaced rows is exactly
the difference of two values of $x_a$ along $C_a$. For the first
choice these are at $u,uL$. For the second they are at
$uL,uAB=uLARA^{-1}$. The rank of this discrepancy is $k_v$,
since the kernel on that block consists of functions constant on
the cycles of $C_a$. In particular $|cX-1|\le k$, since exact
substitutions preserve nullity and the determinant gives initial
binary nullity one.

We can do better than bounding the number of cycles. In reverse
order of deletion, write
$$
                   X_i=F_i X^{\epsilon_i} G_i,
                   \qquad \epsilon_i\in\{1,-1\}.
$$
Here $F_i,G_i,\epsilon_i$ are known without $X$. Start at the pin
with $F=G=1,\epsilon=1$. At a reversed step put $n=zb'$ using the
indices just before deletion. By (4) and $A=T B^{-1}U$ we have
$$
 \begin{array}{lll}
 F_{b'}=U^{-1}L_{b'}F_n,&G_{b'}=G_n R_{b'}T^{-1},
     &\epsilon_{b'}=\epsilon_n,\\
 F_a=T G_{b'}^{-1},&G_a=F_{b'}^{-1}U,
     &\epsilon_a=-\epsilon_{b'} .
 \end{array}
$$
Take any binary function $p$ invariant under $X$. Pulling it
back by the replaced equations gives exactly $x_i(u)=p(uF_i)$.
For $b'$ this follows from the bypass. For $a$ the argument of
$x_{b'}$ is $u B^{-1}$ when charging $L$ and $u A$ when charging
$R$. In either case the argument of $p$ is
$uT G_{b'}^{-1} X^{-\epsilon_{b'}}$, giving the claim.

Let $\Delta_a=F_a^{-1}C_a F_a$. If $p$ is invariant under all
$\Delta_a$ as well, the discrepancies vanish as each deletion is
undone. Thus $p$ supplies an original binary solution, injectively
by its values at the pin. Consequently $J=\langle X,\Delta_a:
\text{all }a\rangle$ is transitive. Otherwise its orbit indicators
would contradict binary nullity one.

We know the conjugates $\Delta_a^X=X^{-1}\Delta_a X$, since
$$
 G_a(A^{-1}C_a A)G_a^{-1}
                   =X^{-\epsilon_a}\Delta_a X^{\epsilon_a}
$$
and $Q$ converts the negative orientation to the positive one.
The known subgroup
$$
              H=\langle Q,\Delta_a,\Delta_a^X:\text{all }a\rangle
$$
is normal of index at most two in $J$, since conjugating twice
uses $Q$. Its orbits have equal sizes and number at most two,
so odd $f$ forces transitivity. Conjugation by $X$ on each
displayed generator is known, including
$(\Delta_a^X)^X=Q^{-1}\Delta_a Q$. Hence one image under $X$
determines all its images by following Schreier edges. This
proves (1).

For $k=0$ all $\Delta_a$ are trivial. Then $Q$ is a full odd
cycle with the unique possible root $Q^{(f+1)/2}$. Moreover all
the replacements were exact over the original noncommuting
letters. Before imposing the determinant test, the resulting
group for such a tree is the free product of one $C_2$ per odd
cycle of $X$ and one infinite cyclic group per even cycle.
Thus a single odd cycle at the pin is the exact group test
in this case.

[Checks of both orientations, binary ranks and Schreier decoding](verify_alternating_cube_returns.py)
