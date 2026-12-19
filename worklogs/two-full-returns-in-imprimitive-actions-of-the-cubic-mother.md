# Two full returns in imprimitive actions of the cubic mother

Use the [cubic mother](../cubic-peripheral-amalgam.md)
$$
 \Lambda=\langle r,s,t\mid r^3=s^2=t^2=(rt)^2=(st)^3=1\rangle
       = S_3*_{C_2}S_3,\qquad p=rs .
$$
For a point stabilizer $D$, a return means the based element of $D$ obtained by going to a $p$ cycle, following it once and going back. Its conjugacy class in $D$ is independent of the path. Passing means these returns normally generate $D$.

**Theorem.** Let $D$ have index $6g$, free action of both factors, transitive $\langle r,s\rangle$ and $g+2$ cycles of $p$. Fix any two distinct cycles and a relative degree $q>1$. There is at most **one actual subgroup** $U\le D$ of index $q$ passing the return test for which both designated returns act as full cycles on the $q$ cosets. No regularity, branch inventory or normal-generation hypothesis on $D$ is needed. If such a subgroup exists, $D$ passes and $D/U$ is cyclic.

Indeed one full cycle already gives $D=\langle U,w\rangle$ for its return $w$. Each upstairs return is conjugate in $D$ to a power of a downstairs return. Thus if $U$ passes, so does $D$.

The subgroup $U$ is free of rank $gq+1$ by the Schreier graph of the amalgam. The quotient graph has $gq$ vertices of each factor type and $3gq$ edges, with trivial vertex stabilizers.
Hence at least $gq+1$ upstairs cycles are needed even after abelianization. The two designated cycles leave room for at most
$$
                          2+qg
$$
cycles in total. The cycle count has parity $gq$, since $r$ is even and $s$ consists of $3gq$ transpositions. Equality follows. In particular all the other returns have identity action on the fibre.

Now **every** upstairs return belongs to the core of $U$ in $D$. It is conjugate to a designated return raised to $q$ or to another return itself. Normal generation in $U$ gives $U=\operatorname{core}_D U$. A regular group with a full cycle is cyclic. On orienting the generator by the first designated cycle, the second return must have image $-1$ in $\mathbb Z/q$. Indeed the sum of the based $p$ returns is zero in $D_{\rm ab}$. In the Schreier graph for $r,s$, take the $rs$ walk from every dart in the cycle inventory. Each $r$ arrow is used once, hence sums to zero by $r^3$, and the $s$ arrows cancel in pairs. The base paths cancel as well. Since $D$ passes, the specified images fix the entire character, proving uniqueness.

In fact for a passing $D$ the character exists, regardless of whether its kernel passes. The $g+2$ returns span the free abelianization of rank $g+1$, and the sum identity lets us delete any one return and retain an integral basis. Send the two to $1,-1$ and all others to zero over $\mathbb Z$ and reduce modulo $q$.

### What one full return forces

More generally a single full return implies a passing base and a transitive upstairs $\langle r,s\rangle$. For the latter, paths in this pair reach every base dart, and at the distinguished cycle the relative return reaches every sheet. Euler equality upstairs now follows from the same rank and parity argument and the transitive permutation Euler inequality. Thus the index losses $q-c(\tau)$ of the remaining relative return permutations $\tau$ sum to $q-1$. If each of these has all cycles of a common length (which can vary with the return), one nonidentity costs at least $q/2$. Exactly one is nonidentity and it is full. This proves the same uniqueness per designated pair and forces a nonuniform cycle type in every nonregular lift with one full return.

## A balanced pass on eighteen states

Here is an [alternating cut system](complementary-cuts-and-one-full-cycle-in-the-flag-mother.md) with all ordered child pairs different. Number names $0$ through $17$. The full cycle in order is
$$
 \omega=(0,12,9,11,7,14,16,4,6,17,2,13,1,8,10,15,3,5).
$$
At position $j$ place an $A$ cut for even $j$, a $B$ cut for odd $j$. The incoming list at target $j$ is $(\omega_j,\omega_{j+1})$ with cyclic indices. In particular
$$
  A(\omega_j)=2\lfloor j/2\rfloor,\qquad
  B(\omega_j)=j \ \text{for odd }j,\quad B(\omega_j)=j-1\bmod18
               \ \text{for even }j .
$$
The two rooted maps have respective fixed points $0,15$. Their lists of opposite leaves in the [tree readings](uniform-reset-at-arbitrary-degrees-in-the-flag-mother.md#the-two-ordered-trees) are
$$
 (1,3,5,7,9,11,13,15,17),\qquad (8,10,12,14,16,0,2,4,6).
$$
Both concatenate to $\omega$ up to cyclic start. Both self slots are first. This verifies the rotation test on the variable side.

For $y_i=y_{A(i)}y_{B(i)}$ rows $0,15$ give $y_{17}=y_{14}=1$. Put $a=y_4$. Rows $14,5,16$ give $y_5=y_{16}=a^{-1}$ and $y_6=1$. Rows $4,6,7,3$ give $y_7=a$, $y_8=a^{-1}$, $y_3=1$, $y_{15}=a$. Rows $10,13,11$ give $y_{10}=y_{13}$ and $y_{11}=y_2=1$. Rows $17,9,2,1$ give $y_9=y_1=y_{12}=a$ and $y_{10}=y_{13}=a^{-1}$. Row $8$ reads $a^{-1}=aa^{-1}$ and row $12$ kills $y_0$. Thus the whole group is trivial. By [two-pair integration](one-product-equation-for-each-paired-triple.md#two-pairs-on-the-same-darts) this gives a pass for $\Lambda$ at index $108$.

## No lift of any degree greater than one at the two fixed returns

For reproducibility use right path products on darts. At $h=6i$ the positive and negative $W$ triples are $(h,h+1,h+2)$ and $(h+3,h+5,h+4)$. Pair like slots by $J$ adding or subtracting three. At target $j$ put
$$
 Z_+(j)=(6j+5,\ 6\omega_j+(j\bmod2),\ 6\omega_{j+1}+(j\bmod2)).
$$
The other triple is obtained by applying $J$ and reversing order. Their union defines $Z$. Take $r=W$, $s=JZ$, $t=J$. The matching $JZ$ gives $20$ cycles of $p$ with fixed darts $2,91$.

Choose these two fixed darts as the designated returns. The following integer shifts give the unique cyclic candidate in every degree. Give the three input/output slots at $i$ the values
$$
            v_{6i}=w_i,\quad v_{6i+1}=w_i+[i=0],\quad v_{6i+2}=0,
            \qquad v_{aJ}=v_a,
$$
where
$$
 w=(-1,0,1,1,2,1,2,-3,-1,-1,-1,-1,-1,0,-2,-1,-2,1).
$$
Keep $W,J$ sheet preserving. On the $Z$ arrow at $a$ add $v_{aZ}-v_a$ to the sheet coordinate. These shifts telescope around the triples and preserve the reversing identity with $J$, so the two factors remain free. The sum of $v_{ap}-v_{aW}$ around each $p$ cycle is zero except at $2,91$, where it is $1,-1$, respectively. These assertions are direct substitutions on the 108 darts. Thus reduction modulo $q$ realizes exactly the required character.

Index a lifted variable by the sheet of its output slot. Then the inputs at row $(i,k)$ have names $(A(i),k-w_i)$ and $(B(i),k-w_i-[i=0])$. The integral exponent matrix splits over the complex numbers into one block for each $z^q=1$, by substituting $x_{i,k}=z^k u_i$. The block is
$$
                (M(z)u)_i=u_i-z^{-w_i}u_{A(i)}
                                -z^{-w_i-[i=0]}u_{B(i)} .
$$
Direct expansion gives
$$
 \det M(z)=3-16z+38z^2-51z^3+38z^4-16z^5+3z^6
           = z^3 f(z+z^{-1}),\qquad f(v)=3v^3-16v^2+29v-19 .
$$
Here $f(2)=-1$ and $f'(v)=9v^2-32v+29>0$ everywhere. Every unit-circle value except $z=1$ therefore contributes absolute determinant strictly greater than one. The integral determinant is the product of these block determinants and has absolute value greater than one for every $q>1$. The transpose signed list has the same absolute determinant, so it cannot normally generate. This excludes **every** such lift of this action, including those for which no cyclic fibre structure was originally prescribed.

[Exact checks of the 108 darts, shift sums, product reductions and Laurent coefficients](verify_cubic_two_full_returns.py)
