# A signed permutation and one relator per position in the mother group

For $k\ge1$ take the signed permutations $s$ of $1,\ldots,k$.
On the residues mod $d=2k+1$, in order from zero, set
$$
 X(j)=-j,\qquad T(j)=j+1,\qquad
 P=[s_1,\ldots,s_k,0,-s_k,\ldots,-s_1].
$$
Compose rightmost first and count all cycles, including fixed points.
Let $R_k$ count the lists passing just these two tests.
$$
 \begin{aligned}
   c(PX)+c(PT)&=k+2,\\
   G(s)=\langle a_1,\ldots,a_k\mid
         a_{i-1}a_{s_i}a_i=1\ (1\le i\le k)\rangle&=1,
          \qquad a_0=1,\quad a_{-i}=a_i^{-1}.
 \end{aligned}                                                    \tag{1}
$$
There is no transitivity or order test to add. For absolute $C$
and $k_N=O(N)$ one has
$$
                 R_k\le 48 S_{12k+6},\qquad S_N\le C^N R_{k_N}.      \tag{2}
$$
In particular the unrestricted exponential bound is equivalent to
$R_k\le C_1^k$. For the superexponential lower bound one can work
with any subsequence of lists for which the logarithm of the count
divided by $k$ is unbounded.

## From the mother group to the list

Use the rank-two block stabilizer of the
[cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md#one-unknown-permutation).
Its three transports are $Y,Z^{-1},K$ with $K^2=YKZ$.
Write $X=KZ^{-1}$, so $Y=KXK^{-1}$. Take $X,Y$ involutions
with one fixed point each and $\langle X,Y\rangle$ transitive.
Their alternating graph is a single path. In particular $XY$ is
a full cycle, running out along alternate sites and returning along
the rest. Number from the fixed point of $X$ by this cycle, so
$XY=T$ and $XTX=T^{-1}$ forces $X(j)=-j$. Thus $Y(j)=-1-j$.

The inverse $P=K^{-1}$ satisfies $PY=XP$. The fixed point $k$
of $Y$ goes to zero, and the other $Y$ pairs go to the opposite
pairs. Exactly the displayed lists occur. Conversely every such
list yields $K=P^{-1}$ and $Z=XK$ with $K^2=YKZ$.
Since $Z^{-1}=PX$ and $(YZ)^{-1}=PT$, the first line of (1)
is precisely $c(Y)+c(Z)+c(YZ)=d+2$.

The square presentation on the $K$ arrows has equations
$u_j u_{Kj}=u_{Zj}$. Put $a_i=u_{Z^{-1}i}$. At $j=Z^{-1}l$
the equation reads
$$
                       a_l a_{ZXl}=a_{Zl}.
$$
At zero this forces $a_0=1$. The two rows at $l,-l$ force
$a_{-l}=a_l^{-1}$ and one row suffices after this substitution.
For $l=s_i$ we have $Kl=i-1$ and $KXl=-i$.
Thus $a_{s_i}a_i=a_{-(i-1)}$, as in (1). This uses the full
group, including the order of the letters.

Triviality forces $\langle Y,Z\rangle$ transitive. Indeed take
any binary function $f$ constant on its orbits. The labels
$u_j=f(j)+f(Kj)$ solve the square rows since $K^2=YKZ$.
If the group is trivial, $f$ is also invariant under $K$, hence
under $X$ and the full cycle $T$. Consequently $f$ is constant.

## Counting without a naming factor

The two tests now allow the
[three-block reading](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md#the-image-is-known-before-choosing-the-extension)
on $6d$ tetrahedra. In detail, use a common full cycle above
$Y,Z$ as in that reading. The
[inverse](reading-the-twisted-square-error-around-its-cycles.md#forgetting-the-names)
recovers the triple up to simultaneous renaming from each of at
most 48 colour and shore choices. Even if the coefficient pair varies,
the recovered $X,Y$ force the numerical origin and successor, hence
the whole list. This proves the first inequality.

Conversely take the
[eighteen-block theorem](eighteen-fixed-blocks-and-one-symmetric-fibre-in-the-modular-mother.md#the-single-active-pair-in-the-fibre)
at $d_N=2k_N+1$. All its $E_{d_N}$ lifts at the prescribed pair
yield lists passing (1). Equal lists would give a simultaneous
renaming preserving the prescribed $Y,Z$. Their common centralizer
is trivial, so the lifts would coincide. Thus $E_{d_N}\le R_{k_N}$.
Here one can even restrict to $P$ a full cycle and $PX$ having
one five-cycle and all other cycles of length at most three.

## A necessary binary test

Let $p(i)=|s_i|$. For $U\subseteq[1,k]$ put
$\partial U=\{i\in[1,k]\mid 1_U(i-1)\ne1_U(i)\}$ with $1_U(0)=0$.
There must be no nonempty $U$ satisfying $p^{-1}U=\partial U$.
Indeed these are exactly the nonzero maps to the additive group
of order two, independent of the signs. Over the integers the
exponent matrix is the sum of the identity, the lower shift and
the signed permutation matrix with row $i$ supported at $p(i)$.
Its determinant must be $\pm1$.

[Permutation, free word and binary checks](verify_signed_mother_path.py)
