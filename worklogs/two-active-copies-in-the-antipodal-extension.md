# Two active copies in the antipodal extension

Use rightmost-first permutations on $n$ names. Let $f,g,L$ act
transitively together and require
$$
           c(f)+c(g)+c(L^{-1}f)+c(Lg)=2n+2.                    \tag{1}
$$
Here $c$ counts cycles. Choose $\tau$ with all cycles odd and
$$
                  L^{-1}=\tau f\tau^{-2}g^{-1}\tau .            \tag{2}
$$
These are the numerical conditions for a family of the
[antipodal extensions](antipodal-powers-and-the-klein-four-action.md).
They allow a test on $n$ variables for a subspace of the
stabilizer characters. We retain the full group test separately.

Put
$$
             u=f^{-1}L,\qquad v=gL,\qquad T=\tau L .
$$
When $L$ is full, (1) means $u,v$ are arbitrary independent
prefixes of $L$ in transposition distance. Indeed the two
triangle inequalities for the factorizations $L=f u=g^{-1}v$
must both be equalities. In general (2) becomes
$$
                        \tau^3=T v^{-1} T^2 u^{-1}.             \tag{3}
$$
This follows by inserting $f=L u^{-1},g^{-1}=L v^{-1}$ and
multiplying (2) on the right by $L$.

## The permutation chart

Use names $+i,-i,a_i,b_i$. The first two copies are active.
The table displays the images of each name, with the signs
in the first two columns denoting copies.

| | $+i$ | $-i$ | $a_i$ | $b_i$ |
| --- | --- | --- | --- | --- |
| $A$ | $+f i$ | $a_i$ | $-i$ | $b_i$ |
| $\beta$ | $b_i$ | $-g i$ | $a_i$ | $+i$ |
| $B$ | $a_{L^{-1}f i}$ | $+L i$ | $b_i$ | $-g^{-1}L^{-1}i$ |
| $K$ | $-\tau i$ | $+\tau^{-1}i$ | $a_i$ | $b_i$ |

The $A,B,\beta$ orbits are the four copies of the joint
$f,g,L$ orbits, since at each name all copies are joined.
The cycle counts are
$$
 \begin{aligned}
 c(A)&=2n+c(f),& c(\beta)&=2n+c(g),\\
 c(BA^{-1})&=n+c(Lg),& c(B\beta)&=n+c(L^{-1}f).
 \end{aligned}
$$
For $BA^{-1}$ the first $n$ cycles pair the $+,a$ copies.
For $B\beta$ they pair the $-,+$ copies. This proves the
coefficient test by (1).

Compute $D=A^{-1}K B^{-1}K\beta$. It takes $+i$ to $-i$
and $-i$ to $+f^{-1}\tau^{-1}L^{-1}\tau^{-1}g i$.
Commutation with $K$ forces the latter to be $+\tau^{-2}i$,
which is precisely (2). The two inactive restrictions are
$$
                   D_a=\tau f^{-1} L,\qquad D_b=L g\tau .
$$
On an orbit $Q$ of $\tau$ of length $s$, the active $D$ return
to one copy is $\tau^{-2}$. If $s$ is even, the $K$ image
of $+i$ is outside its $D$ cycle. If $s$ is odd, $D$ has one
cycle there of length $2s$ and $D^s=K$, since
$-(s-1)\equiv1\bmod s$. This proves the numerical assertions.

## Full group and reading

On each $D$ cycle choose $\delta=\pm1$, set $P=D^\delta$ and
choose $k\ge2$ so that $P^k=K$. Thus $k$ is an odd multiple
of the half-length on active cycles and a multiple of the
length on inactive cycles. Set $\ell=2k+\delta$ there.
Put $\alpha=B^{-1}K\beta$. Using $W_j(r)=x_j\cdots x_{P^{r-1}j}$,
test triviality of the presentation
$$
      W_j(\ell_j)=W_{\beta j}(k_{\beta j})W_{\alpha j}(k_{\alpha j})
                      \qquad(j\text{ in all four copies}).       \tag{4}
$$
This is exactly the [long-run test](long-runs-in-the-positive-extension-of-the-mother.md).
With $h$ the sum of the $k$ values counted once per cycle, the
number of passing choices up to simultaneous renaming is at most
$$
                       C^{n+h}\sum_{j\le60n+3h} S_{4j}.
$$
Indeed, marking the four copies costs at most $4^{4n}$ choices.
The swaps of $A,\beta$ and $B(a_i)=b_i$ recover the identification
of the copies, and the other arrows give $f,g,L,\tau$. If $L$
is a prescribed full cycle the names cost at most $n$ further
choices. Taking the smallest possible lengths gives $h\le8n$.

## The character test

A subspace of the rational characters of (4) is exactly the
following space on $n$ names:
$$
        z_i+z_{\tau i}=z_{f i}+z_{L\tau f i},
   \qquad \sum_{i\in Q}z_i=0 \quad (Q\text{ a cycle of }\tau,\ u\tau\text{ or }Lg\tau). \tag{5}
$$
In the [zero cycle-sum calculation](antipodal-powers-and-the-klein-four-action.md#the-general-character-calculation)
put $y_{+i}=z_i$, $y_{-i}=-z_{\tau^{-1}i}$ and $y=0$ on
inactive copies. This is the full anti-$K$ space. On $+i$ the
equation for $M_\beta y,M_A y$ reads
$$
       z_i-z_{\tau^{-1}g\tau i}=-z_{\tau^{-1}i}+z_{f\tau^{-1}i}.
$$
Replacing $i$ by $\tau i$ and using $\tau^{-1}g\tau^2=L\tau f$
gives (5). The other active equations follow by anti-invariance
and the inactive ones vanish. The extra sum of $y_{\beta j}-y_{Aj}$
on an active $D$ cycle over $Q$ is
$-\sum_{i\in Q}(z_{\tau^{-1}g i}+z_{fi})=-2\sum_{i\in Q}z_i$
by the first equation. On inactive cycles these sums also need
to vanish. On an $a$ cycle of $\tau f^{-1}L$ this requires
$\sum z_{\tau^{-1}i}=0$. On a $b$ cycle of $L g\tau$ it requires
$\sum z_i=0$.
The first becomes the sum on $u\tau$ cycles by conjugating
by $\tau^{-1}$. All three sets of sums are included in (5).

## When both permutations have cube one

Suppose $\tau^3=T^3=1$. Equation (3) says
$u=T v^{-1}T^{-1}$. Set $p_i=z_{\tau^{-1}i}$. The space (5)
is equivalently
$$
 p_{ui}=p_i,\qquad
       \sum_{i\in Q} p_i=0\quad
    (Q\text{ a cycle of }T,\ \tau,\ u\tau\text{ or }u^{-1}\tau).
                                                                    \tag{6}
$$
Indeed zero $\tau$ sums make the left side of the first
equation in (5) equal to $-p_i$, also on fixed points.
The right side is $p_{T u^{-1}i}+p_{T^2u^{-1}i}$.
Replacing $i$ by $u i$ gives
$$
  h_i=p_i+p_{Ti}+p_{T^2i}=p_i-p_{ui}.
$$
Then $\langle h,p\rangle=\|h\|^2/3$ by the left side and
$\langle h,p\rangle=\|h\|^2/2$ by the right side since $u$
is orthogonal. Hence $h=0$, proving the first condition and
the $T$ sums. Conversely those conditions give this equation.
For $u\tau$ use $z_i=p_{\tau i}=p_{u\tau i}$, and for
$Lg\tau$ conjugate by $\tau$ to obtain $u^{-1}\tau$.
This proves (6).

## The path case

Take $L=1$ and require $f,g$ involutions. Then
$g=\tau^2 f\tau^{-2}$. By (1) both cycle counts are $(n+1)/2$.
The pair $f,\tau$ is transitive since $f,g$ are.
Writing $d_i=z_i+z_{\tau i}$, the first equation of (5) says
that $d$ is $f$-invariant. This change of variables is invertible
over the rationals since the $\tau$ cycles are odd. The sums
on $f\tau$ cycles and $g\tau$ cycles agree after the indicated
change of names. In detail, if $O$ is a $\tau f$ cycle then
$fO=\tau^{-1}O$ is an $f\tau$ cycle and $\tau O$ is a
$g\tau$ cycle. Summing $d_i=d_{fi}$ on $O$ gives
$\sum_{i\in O}z_{\tau i}=\sum_{i\in O}z_{fi}$.
As $u=f$ here, it suffices to impose the $\tau$ and $f\tau$
sums, with one common dependency. Triviality of (5) therefore
requires
$$
             c(f)\le c(\tau)+c(f\tau)-1.
$$
The permutation pair inequality gives equality, so $f,\tau$
are plane. Thus the path case has at most exponentially many
choices up to simultaneous renaming by the rooted plane map count.
