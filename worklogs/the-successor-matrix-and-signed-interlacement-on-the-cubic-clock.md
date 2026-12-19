# The successor matrix and signed interlacement on the cubic clock

In the [single-cycle action of the cubic mother](one-perfect-matching-on-the-full-cubic-clock.md) let $L$ be the numerical successor on $n$ sites and $M$ a matching with $k$ pairs, possibly leaving fixed sites. Put
$$
             Z=ML,\qquad Y=LML^{-1},\qquad W=YZ.
$$
Orient each pair $a$ from its positive to its negative end. Write $\epsilon_i$ for the corresponding sign at site $i$ and $a(i)$ for its pair when matched. Define two $k$ by $k$ integer matrices.

* $I_{ab}$ is the sum of the signs of the ends of $b$ strictly inside the cyclic interval from the positive end of $a$ to its negative end. This is the alternating matrix of signed interlacements.
* $H_{ab}=\delta_{ab}+\sum_{a(i)=a,\ a(Li)=b}\epsilon_i\epsilon_{Li}$, omitting terms with a fixed site at either end.

$H$ is the exponent matrix of the stabilizer quotient. In fact the relation on a positive end $i$ is $s_i s_{Li}=s_{LMi}$, with the two occurrences of each letter inverse and fixed slots set to the identity. Triviality therefore forces $\det H=\pm1$.

Over **any field** where $H$ is invertible put $P=H^{-1}-H^{-T}$. Then
$$
 \boxed{\ \operatorname{rank}(I-IPI)
       = k+2-c(Z)-c(W)=n+2-c(Y)-c(Z)-c(W).\ }                         \tag{1}
$$
In particular, once the stabilizer quotient is trivial, the whole cycle condition on a numbered matching is the single identity $IPI=I$ over $\mathbb F_2$. It is then equivalent to the same identity over the integers. Neither matrix test by itself establishes normal generation in the stabilizer.

## Switching a successor

Let $D$ be any matching with $b$ pairs on a cycle with successor $T$, and $A$ its signed interlacement matrix. Then
$$
                   c(DT)=1+b-\operatorname{rank} A .
$$
Indeed a function $h$ constant on $DT$-cycles satisfies $h_{T^{-1}i}=h_{Di}$. The jumps $h_i-h_{T^{-1}i}$ are opposite on a pair and zero at fixed sites. Their values at positive ends form a vector $u$. On every pair the sum of the jumps strictly between its ends vanishes, giving $Au=0$. Conversely, such a vector prescribes jumps of total zero, and summing them around the cycle recovers $h$ up to a free constant. The vanishing interval sums and opposite jumps give both required equations at each pair. This works in characteristic two as well.

Apply the formula to $M$ for $c(Z)$. To calculate $c(W)$, double the ordered sites to slots $a_i,b_i$ with $a_i$ immediately before $b_i$. Match the $a$ slots by $M$ and the $b$ slots by $Y$, transporting the orientations by $L$. The switched successor sends
$$
             b_i\longmapsto a_{M Li}\longmapsto b_{Y M Li}.
$$
Every cycle meets a $b$ slot, so the count is $c(W)$. In the order of the original pairs followed by their translated copies the doubled matrix is
$$
             J=\begin{pmatrix} I&I+H^T\\ I-H&I\end{pmatrix}.
$$
For the upper right block, move each end of the second copy from $a_j$ to $b_j$ first. This adds one on the diagonal as the positive end moves just inside its own interval. Moving it on to $b_{Lj}$ crosses the boundary $a_{Lj}$. This adds $\epsilon_j\epsilon_{Lj}$ in row $a(Lj)$ and column $a(j)$ if both are matched. These are all changes. The lower left block follows by skew symmetry.


## Eliminating the translated copy

The change of variables $(x,y)\mapsto(x-y,y)$ by congruence gives
$$
        \begin{pmatrix}I&H^T\\-H&H-H^T\end{pmatrix}.
$$
The kernel equations are $y=-H^{-T}Ix$ and $x=P I x$. Thus $v=Ix$ identifies the kernel with the vectors in $\operatorname{im}I$ fixed by $IP$, the inverse being $x=Pv$ with $y$ as above. It follows that
$$
           \dim\ker J=\operatorname{rank} I-\operatorname{rank}(I-IPI).
$$
Substitute $c(Z)=1+k-\operatorname{rank} I$ and $c(W)=1+\dim\ker J$ to get (1).

Invertibility also forces transitivity of $\langle Y,Z\rangle$. If $g_i$ is constant on each coefficient orbit then $x_i=g_{Li}-g_i$ satisfies all additive rows by $L^2=YLZ$. The reduction to the signed rows is reversible, so invertibility forces $x_i=0$. As $L$ is a full cycle, $g$ is constant.

## A restriction on every principal basis

On a pass let $r=\operatorname{rank} I$. Then
$$
              r\le\operatorname{rank} P=\operatorname{rank}(H-H^T).
$$
In fact choose any nonsingular principal submatrix $A=I_{U,U}$ of size $r$. Such a choice exists by eliminating a nonzero two by two principal block at each step in the alternating matrix. Put $V=I_{:,U}A^{-1}$. Since $V_U$ is the identity and $I=VAV^T$, the exact condition becomes
$$
                          V^T P V=A^{-1}.                              \tag{2}
$$
Both $V$ and the right side have entries in $\{0,1,-1\}$ over the integers. To see this, each principal submatrix of $I$ is again a signed interlacement matrix. Its rank is field independent by the switched successor formula. A nonzero principal determinant is therefore a unit, and is positive by skew symmetry. For $i\ne j$ the square of entry $ij$ of $A^{-1}$ is the determinant of its principal two by two block there. By the complementary minor formula this is the determinant of the complementary principal block of $A$. For a row outside $U$, the square of any entry of $V$ is the principal determinant obtained by replacing the corresponding index of $U$ by the outside row, using $I=VAV^T$. This proves both assertions.

## The perfect matching cannot reach full rank

For a perfect matching on $2k>0$ sites the row and column sums of $H$ over $\mathbb F_2$ are all one. Each pair has two outgoing and two incoming successor arrows. Thus $P\mathbf{1}=0$. On a pass, $IP$ is the identity on $\operatorname{im} I$, so $\mathbf{1}$ cannot belong to that image.

By the jump calculation, $\ker I$ consists exactly of the binary differences along the $M$ edges of a function on the $Z$ cycles. For each cycle the indicator function gives a difference vector whose coordinate sum is the cycle length modulo two. If all lengths were even, $\mathbf{1}$ would be perpendicular to $\ker I$, hence in $\operatorname{im} I$. There must therefore be at least **two odd cycles of $Z$**, since the sum of lengths is even. In particular full interlacement rank is impossible. When $k$ is even, $c(Z)=k+1-r$ is odd and at least three.

## A counting consequence

The [ordered permutation pair bound](six-occurrences-in-the-index-six-cubic-subgroup.md#using-the-cyclic-orders-at-the-joint-vertices) applied to $(M,L)$ gives at most $C^n r!$ numbered matchings with interlacement rank $r$. Its parameter is $n+2-c(M)-c(L)-c(ML)=r$, and marking the origin fixes all numbering. Thus the passing matchings with $\operatorname{rank}(H-H^T)\le b$ number at most $C_1^n b!$. In particular this count is exponential when $b=O(n/\log(2n))$. Equation (2) is a constraint in the remaining range, where the factorial estimate alone does not give such a bound.

[Checks of the doubled matrix, ranks and identity over three fields](verify_signed_successor.py)
