# Reflecting a signed list and reading its two plane pairs

Use a [signed list](a-signed-permutation-and-one-relator-per-position-in-the-mother.md)
of size $k$, on $d=2k+1$ sites. With rightmost-first products take
$$
 X(j)=-j,\quad Y(j)=-1-j,\quad T=XY,\quad
 K=P^{-1},\quad Z=XK,\quad F=YZ .
$$
Assume the cycle test and just the binary relaxation of the group test.
Thus $c(Z)+c(F)=k+2$, $Y=KXK^{-1}$ and the only binary labelling
of $K$ satisfying $\widehat K^2=Y\widehat K Z$ with bare $Y,Z$
is the zero labelling. In particular $Y,Z$ are transitive and plane,
meaning their cycle counts together with $c(YZ)$ sum to $d+2$.

For $p=c(Z)$ and $q=c(F)$, the log of one plus the number of lists
at these parameters is at most
$$
      \min\{p,2q/3\}\log(2k)+O(k\log\log(3k)).                 \tag{1}
$$
In fact the first entry has a linear remainder. The proof does
not restrict the order of $Z$ or the number of $P$ cycles.

## Reflecting arbitrary cycles

Binary labels are added in traversal order. A labelled permutation
is pure when the sum on every cycle is zero, including fixed points.
Choose arbitrary pure labels on $X,Z$. Form the lifts, by the same
words in these generators, of
$$
                K=XZ,\qquad Y=XZXZ^{-1}X,\qquad F=YZ.
$$
The label on $Y$ is pure since $Y$ is conjugate to $X$, also in the
lift. Indeed the pure lifted $X$ is an involution.

Imposing purity on $F$ leaves only simultaneous differences of a
single site function. To see this first consider arbitrary labels
on $Y,Z$ pure on those permutations and on $YZ$. The joint
difference labels have dimension $d-1$ by transitivity. The whole
solution space has that same dimension. The $c(Y)+c(Z)+c(F)=d+2$
cycle equations on the $2d$ labels have exactly one dependence.
In a dependence, the coefficient of a product cycle must equal
the coefficient of every $Z$ cycle meeting it and every $Y$
cycle visited after the $Z$ step. Thus at each site the pure
$Z$ coefficient equals the pure $Y$ coefficient there, by
considering the product step arriving there from the preceding
$Z$ site. Transitivity forces a single common coefficient.
Summing all equations gives the dependence.

Subtract these differences on the original $X,Z$ as well. Along
any word the differences telescope, hence $Y,Z$ become bare.
Now the lifted $K$ satisfies its square equation, so it is bare
by the binary test. This proves the assertion.

The dimension before imposing purity on $F$ was $k+d-p$, hence
the $q$ extra equations have rank $k+1-p=q-1$. Replace $Z$ by
$Z^{-1}$ and write
$$
       K'=XZ^{-1},\qquad Y'=XZ^{-1}XZX,\qquad F'=Y'Z^{-1}.
$$
The word for $F'$ is a cyclic shift of $F^{-1}$ in the two
generators with $X^2=1$. This holds on the lifts too, so the
reflected purity equations have the same rank. On each orbit of
$Y',Z^{-1}$ their sum already vanishes by purity of both
permutations. These dependencies have disjoint supports, so
there can only be one orbit. This proves the reflected plane
condition.

## The two identifications

Put $B=YXY$ and $A=XZX$. We have
$$
                BA=F,\qquad YBF=BFYBY .                       \tag{2}
$$
In fact $XYX=ZXZ^{-1}$ and $X=YBY$, giving both identities.
Also $Y'Z=K^{-1}FK$ by shifting the first two letters of
$XZXZ^{-1}XZ$. Thus $K$ takes $Y',Z$ to $B,A$ and both
$Y,Z$ and $B,A$ are connected plane pairs with common product $F$.

The [mixed three-step code](two-coefficient-actions-and-a-mixed-relation-in-the-modular-mother.md)
now gives the second entry in (1). For precision, its incidence
rank proof uses just (2), transitivity of $B,F$ and the binary
square labelling test, all established here. Its alternating word
$$
                      YBFYBYF^{-1}B=1
$$
gives three $Y$ steps and three $B$ steps from every start. This
remains true at a fixed point, where the incidence column is zero.
Use the plane site graph of $Y,F$ and the anonymous chart $B,F$.
The resulting number of site names needed to identify the $q$
cycles of $F$ is at most $2q/3+O(d/\log(2d))$. The other costs
fit in the stated remainder.

For the first entry of (1) align the two plane pairs instead
on $Z$. Conjugating $B,A$ by $X$ gives
$$
               C=XYXYX,\qquad Z=XAX,\qquad CY=T^3.             \tag{3}
$$
Supply the plane pairs $Y,Z$ and $C,Z$ anonymously at exponential
cost. There are at most $p!$ identifications of their $Z$ cycles,
with at most exponentially many phase choices since the lengths
sum to $d$. Now $CY$ is known on the common names. It has at most
three cycles, as $T$ is full. Every cube root commutes with $CY$,
so its images on one site per cycle determine it. Hence at most
$d^3$ roots need be tried. Recover $X=TY$ and $K=XZ$. The single
fixed point of $X$ and the order $T$ recover the numerical
coordinates, hence the original list with no further naming cost.

## The signed relators in these coordinates

Write $a_{-i}=a_i^{-1}$ and $a_0=1$. The entire group test is
equivalently
$$
                        a_i=a_{Zi} a_{Ai}\qquad(i\bmod d).
$$
Indeed for $j=l-2$ we have $F^{-1}j=P(l-1)=s_l$,
$Yj=-(l-1)$ and $Bj=-l$. Thus $a_{F^{-1}j}=a_{Yj}a_{Bj}$
is the original ordered row at $1\le l\le k$. The other rows
give inverses under $j\mapsto-3-j$ and one identity at $j=k-1$.
Now substitute $j=Fi$ and use $YF=Z,\ BF=A$.

[Binary lift, two chart and cube root checks](verify_signed_mirror.py).
