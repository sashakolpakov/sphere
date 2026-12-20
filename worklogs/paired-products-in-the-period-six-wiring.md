# Paired products in the period-six wiring

The [signed period-six table](signed-wiring-of-period-six-returns.md)
allows its two banks to feed each other. Here is a reduction to two
letters per pair, including a test with three variable permutations
and a determinant formula. Compose permutations rightmost first,
write words in traversal order and let $c$ denote cycle count.

## Exchanging the two banks

Take $2r>0$ indices. Let $I,H$ be perfect matchings and $\pi$ any
permutation. Name the $R$ bank by $f_i,\alpha_i,\beta_i$. At one
end of each $I$ pair these are positions $0,1,5$ in its six-site
packet and at the other end $3,4,2$. Name the $S$ bank by
$l_i,m_i,n_i$. At one end of each $H$ pair these are positions
$1,5,0$ and at the other $4,2,3$. Thus
$$
\begin{array}{c|cc}
 &R&S\\ \hline
 Q&\alpha_i\leftrightarrow\beta_i & l_i\leftrightarrow n_i,\ m_i\leftrightarrow m_{Hi}\\
 P& f_i\leftrightarrow\beta_i,\ \alpha_i\leftrightarrow\alpha_{Ii}
        &l_i\leftrightarrow m_i\\
 K& f_i\leftrightarrow\beta_{Ii}
        &l_i\leftrightarrow m_{Hi},\ n_i\leftrightarrow n_{Hi}
\end{array}
$$
Unlisted sites are fixed. Use the following map $s:R\to S$ and
any bijection $t:S\to R$ satisfying $t K_S=P_R t$.
$$
  s f_i=l_i,\qquad s\beta_{Ii}=m_i,\qquad s\alpha_{\pi i}=n_i .
$$
The numerical tests are
$$
 \begin{gathered}
  B=ts,\qquad C=Q_R t Q_S s,\qquad
  c(B)+c(C)=5r+2,\\
  \langle B,Q_R,s^{-1} Q_S s\rangle
             \text{ transitive on the }R\text{ bank}.              \tag{1}
 \end{gathered}
$$
Give the $2r$ indices letters $z_i$. Assign words $X$ at the
following $R$ sites, defining the value at each $P_R$ mate
by inversion.
$$
                X_{t l_i}=z_i,\qquad
                X_{t n_i}=z_i z_{Hi}^{-1}.
$$
Use the group
$$
             G=\langle z_i \mid z_i=X_{f_i} X_{\alpha_i}\rangle.    \tag{2}
$$
In particular one can exchange **any** product assignment with
any single-letter assignment, switching their mates as well. The
cycle counts and transitivity must be checked after the exchange.

Indeed $s$ intertwines $K_R,P_S$ and $\sigma=(s,t)$ alternates
banks. Its cycles and those of $Q\sigma$ return to $R$ by $B,C$.
The joint components are given by the indicated three permutations
by identifying each site of $R$ with its $s$ image. The $S$ inputs
at $l_i,m_i$ are $z_i,z_i^{-1}$. At $l_i,n_i$ the output words
are exactly $z_i,z_i z_{Hi}^{-1}$. Thus the $t$ wires solve
for all $R$ inputs. Its output at $f_i$ is $X_{f_i}X_{\alpha_i}$,
giving (2) on the $s$ wires. This proves group isomorphism.

Up to simultaneous renaming of indices, systems satisfying (1)
and $|G|=d<\infty$ number at most
$$
                   C_0^r (144rd)^d S_{288rd}                     \tag{3}
$$
for an absolute $C_0$. Indeed there are $12r$ names in the
period-six table. Marking roles recovers all indices up to a
common renaming by using $f_i$ as the index, $P_R,Q_R$ for its
$\beta_i,\alpha_i$, then $s$ for $l_i$ and $P_S,Q_S$ for $m_i,n_i$.
These recover $I,H,\pi,t$. Role marks cost at most exponentially
many choices.

For the finite-order version, follow the same five-occurrence
transfer to the [fixed rotation](fixed-rotation-and-an-exact-free-hexagon-lower-test.md)
on $144r$ ports. Its triangular presentation is exactly $G$ by
the eliminations there and in the [clock](five-occurrences-and-the-fourth-power-clock.md).
Make $d$ copies of the ports indexed by elements of $G$. Keep
$V,\rho$ in each copy, and across $T$ multiply the copy index
on the right by the corresponding star letter in $G$, with
inverse in the other direction. These are still free hexagons
by the triangular words. The lifted $T$ still reverses $\rho$
because the multiplier is constant on a star. The graph on the
$V,\rho$ orbits in the [free-hexagon calculation](one-moving-involution-over-free-hexagons.md)
is the Cayley graph with one lifted triangle for each start and
each defining word. Its group after pinning a tree is trivial.
Every closed word is a product of conjugates of defining words
and their inverses in the free group, so its lift is killed by
the lifted triangles. The permutation action is connected since
the star letters generate $G$. This gives $288rd$ tetrahedra.
Left translations of the copy index commute with all three
permutations. Their subgroup recovers the initial table by
taking orbits. The centralizer has order at most $144rd$ by
transitivity, so listing the subgroup costs at most $(144rd)^d$.
The 48 readings and the exponential naming costs in the
period-six transfer are absorbed in $C_0^r$.

## A permutation specialization

Let $J,D$ be arbitrary permutations, use the given matching $H$,
and put
$$
    F=JH,\qquad \pi=JD^{-1}H,\qquad I=\pi H\pi^{-1},\qquad
    t l_i=\beta_{Fi},\qquad t n_i=\alpha_{\pi i}.
$$
Extend $t$ by the mate rule. Then (1) uses
$$
 c(J^2 D^{-1}H D H)+c(J H J D^{-1})+c(D)=3r+2,                  \tag{4}
$$
with transitivity as in (1). The group is
$$
                 z_{J i}=z_{Hi}^{-1} z_{H D i} z_{D i}^{-1}.       \tag{5}
$$
The permutations $J,D$ are recovered as $F H,H\pi^{-1}J$.

Indeed $B$ fixes the $\alpha$ sites and takes $f_i$ to
$\beta_{Fi}$ and $\beta_i$ to $f_{F H I i}$. Its square on $f$
uses $F H I F=J^2 D^{-1} H D H$. The permutation $C$ takes
$f_i$ to $\beta_{\pi i}$ and $\beta_i$ to $f_{F I i}$. Its
square on $f$ uses $F I\pi=J H J D^{-1}$. On $\alpha$ it uses
$F\pi^{-1}$ conjugate to $D$. Substituting the words in (2)
at $Fi$ gives
$$
           z_{Fi}=z_i^{-1} z_{\pi^{-1}Fi}z_{H\pi^{-1}Fi}^{-1}.
$$
Since $\pi^{-1}F=H D H$, replacing $i$ by $Hi$ gives (5).
A constant involution solves (5), so this specialization is
intended for finite group orders at least two. The exchanges
allowed in (2) can remove the constant assignment.

When $D$ commutes with $H$ and $J^2,H$ are transitive with
$c(J^2)+c(HJ^2)=r+2$, (4) just says that $D$ is a prefix of
$J H J$ in transposition distance. Transitivity is automatic.
Indeed $B^2$ on $f$ gives $J^2$. Using $B$ to move to $\beta$,
then $s^{-1}Q_S s$ and $B^{-1}$, gives
$F^{-1}I H I F=J^{-1}H J$, since $I=J H J^{-1}$. These two
permutations are jointly transitive and $B,Q_R$ reach all
other sites. For instance one can take all $J$ cycles of
length four and require the two matchings $J^2,H$ together
to be a single alternating circuit. Then $c(HJ^2)=2$.

## A character and determinant test when $D H=H D$

On the $r$ pairs of $H$ choose one representative each. The
induced permutation $D_H$ has a sign at each pair according as
$D$ preserves or reverses this choice on moving to the next
pair. Write $h,f$ for the counts of its cycles with positive
and negative sign product. Write $e$ for the number of even
cycles of $J$.

Form an integer matrix $N$ on these $r$ rows. For each even
$J$ cycle use the vector alternating $+1,-1$ there and zero
elsewhere, taking at each pair its value at the representative
minus its value at the mate. Also for each positive cycle of
$D_H$ use its signed invariant column, with entries $\pm1$
there and zero elsewhere. Let $\Delta$ be the determinant of
the abelian system (5). Then
$$
 \begin{gathered}
 \Delta\ne 0\quad\Longleftrightarrow\quad N\text{ has full column rank},\\
 |\Delta|\ \ge\
      2^{c(J)+c(D_H)-r}\det(N^tN),
               \quad\text{with equality if }e+h=r .              \tag{6}
 \end{gathered}
$$
Here $c(D_H)=h+f$ ignores signs.

Use the same symbols for operators on real arrays, so $Jz$
has entries $z_{Ji}$. The linear equation is
$$
       Lz=Tz,\qquad L=1+J,\qquad T=(1-D)(1-H).
$$
As $D$ commutes with $H$, $T$ is zero on the $H$ fixed subspace
and $2(1-D)$ on its orthogonal complement. Thus
$\langle Lz,z\rangle=\|Lz\|^2/2$ and
$\langle Tz,z\rangle=\|Tz\|^2/4$. Any solution satisfies
$Lz=Tz=0$. These are precisely alternating values on even $J$
cycles whose pair differences lie in the span of the positive
signed columns. This proves the first claim.

Assume full column rank. Take orthonormal columns $U$ for
$\ker L$ given by the normalized alternating vectors. Take
orthonormal columns $A$ for the image of $T$, of dimension
$p=r-h$, and set $B_0=A^t T A$. Then $T=A B_0 A^t$ and
$$
  |\det B_0|=2^{p+f}\prod_{\text{positive }O}|O|,\qquad
  |\det(L|_{(\ker L)^\perp})|
      =2^{c(J)-e}\prod_{\text{even }C}|C| .
$$
Indeed each signed cycle has characteristic polynomial
$x^\ell\mp1$ on a cycle of length $\ell$. At a root one
takes the derivative for the product over the other eigenvalues.

Compute $\det(L-T)$ by multiplying $\det B_0$ by the determinant
of the block matrix with rows $(L,A)$ and $(A^t,B_0^{-1})$.
Eliminate the nonsingular part of $L$, writing $L^+$ for its
inverse extended by zero. The remaining block matrix is
$$
    \begin{pmatrix}
        0 & U^t A\\
        A^t U & B_0^{-1}-A^t L^+ A
    \end{pmatrix}.
$$
Splitting off $\ker(U^t A)$ in the last coordinates and expanding
the first $e$ rows and columns gives, in absolute value, a
factor $\det(U^t A A^t U)$ times the absolute determinant of the
lower right compression to that kernel. On it the symmetric part
is $-\tfrac14$ times the identity. Indeed the symmetric parts
of the two inverses are respectively $1/4,1/2$ on their
nonsingular subspaces by the norm identities, and $A$ maps the
kernel into $(\ker L)^\perp$. Each singular value of the compression
is therefore at least $1/4$.

Finally the orthonormal coordinates of an array in the negative
$H$ subspace are its pair differences divided by $\sqrt2$.
Projecting off the positive signed columns there gives
$$
  \det(U^t A A^t U)=
    \frac{\det(N^tN)}
      {2^e \prod_{\text{even }C}|C|\prod_{\text{positive }O}|O|}.
$$
This is the Gram determinant after eliminating the mutually
orthogonal signed columns. Multiplying all factors and
$4^{-(p-e)}$ proves (6), with empty compression when $p=e$.

For example if every $J$ cycle has length four and $D$ is an
involution inducing a perfect matching on the $H$ pairs, then
$e=h=r/2$. The determinant is zero or at least 16 in absolute
value. To see this, add the first $e$ columns of $N$ into one
of them, replacing it by their sum while retaining the others.
The resulting column is even. After dividing it by two its
column sum is still even, since it has a signed unit just on
$H$ pairs of opposite alternating signs and there are evenly
many such pairs. All other columns have even sum. Hence
$4\mid\det N$, and (6) is exact.

[Verification of the substitutions, cycle counts and determinant](verify_paired_period_six.py)
