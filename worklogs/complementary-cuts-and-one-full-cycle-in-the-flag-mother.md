# Complementary cuts and one full cycle in the flag mother

Work in the [product test](one-product-equation-for-each-paired-triple.md) for $\Gamma=A_4*_{C_3}S_3$. Consider
$$
                       y_i=y_{A(i)} y_{B(i)}
$$
on $n>2$ states. Assume that the two images are disjoint and cover the states, that each map separately has just a rooted tree with one fixed loop, and that the ordered pairs $(A(i),B(i))$ are distinct. We require the connected rotation test and the trivial group. Uniform reset is impossible here. This family is nonempty.

Use **left composition** on states throughout. Write $I_x$ for the predecessor list of $x$ in the [two ordered trees](uniform-reset-at-arbitrary-degrees-in-the-flag-mother.md#the-two-ordered-trees). The argument there producing a common cyclic order $\Omega$ of the middle edges applies with the hypotheses above. Every branch away from a fixed loop ends at a leaf with a nonempty list. Thus the self slot is extreme in its list. A constant map would require the other map to be injective by distinctness of pairs, contradicting disjointness. Hence every list is a proper interval of $\Omega$.

Let $s$ be the successor of $\Omega$. A cut is placed just before the first entry of each list. The two partitions into $A$ and $B$ lists have a total of $n$ cuts. No gap can be uncut by both, since that would give a pair of consecutive states with identical children. Therefore **every gap is cut by precisely one partition**. Colour the name following it by the type of that cut. Define
$$
 P(x)=\operatorname{first}(I_x),\qquad
 L(sx)=s(\operatorname{last}(I_x)),\qquad d_x=|I_x|.
$$
Both $P,L$ are permutations. If $\rho$ advances to the next name of the same colour on $s$, then
$$
                 Ls=\rho P,\qquad Ls(x)=s^{d_x}P(x).                \tag{1}
$$

## Fixed coefficients

In the paired-triple chart call the two copies of row $i$ its positive and negative triples. Its output slot is distinguished in each. The coefficient matching $J'$ joins the positive output at $x$ to a positive input at $P(x)$, the negative output at $x$ to a negative input at $\operatorname{last}(I_x)$, and the negative triple $i$ to the positive triple $si$ along the remaining slots. Indeed $J'=JZ$ in right path order, and the $Z$ list at the positive variable pole is its output mate followed by the positive inputs in $I_x$. Taking the consecutive entries inside all lists gives exactly the last set of edges by complementarity.

Accordingly one can read $P,L$ **without the registration**. Name the positive triples arbitrarily. Temporarily name each negative triple by the positive triple at the other end of its unique mixed edge. The positive output arrows now give $P$, the negative output arrows give $L$, and the true mate of $x$ has temporary name $sx$. The input slot hit at each positive triple by an output gives the colour of that triple. Contracting the mixed matching shows that $\langle P,L\rangle$ must be transitive.

The coefficients up to renaming cost $O(n)$ bits by the connected rotation count. Thus all the remaining freedom resides in one full cycle satisfying (1). For a candidate $s$, use the intervals from $P(x)$ up to but excluding $\rho P(x)$ to read $I_x$. Check the recovered orders against both colours of slots, the rooted-tree hypotheses and distinctness. The two group tests below are interchangeable after the rank and rotation conditions.

## A count and the whole group

Let $b$ be the number of changes of colour around $\Omega$. There are exactly $b$ indices with $d_x>1$, since $d_x=1$ precisely when $P(x)$ and its successor have the same colour. For $d\ge2$ let $h_d$ count the lists of length $d$. The total number of classes in this sector with fixed profile is at most
$$
                             C^n\prod_{d\ge2}h_d!\le C^n b!.          \tag{2}
$$
For fixed coefficients mark the exceptional set $E=\{x:d_x>1\}$ and its image $s(E)$ with the respective lengths at both ends. These lengths cost $O(n)$ bits by the degree sum. Give the bijection within each degree. Elsewhere $s(Px)=L(sx)$ by (1). Every $P$ cycle meets $E$. Indeed the transpose presentation of the [two-pair calculation](one-product-equation-for-each-paired-triple.md#two-pairs-on-the-same-darts) has ordered equations
$$
              u_x=\prod_{j\in I_x}^{\longrightarrow}u_j .           \tag{3}
$$
On a missed cycle the corresponding rows $u_x=u_{P x}$ are dependent in abelianization, contradicting full rank. Propagating backwards with $L^{-1}$ therefore gives all of $s$. This proves (2), including an exponential bound when $b=O(n/\log(2n))$.

One can also see the obstruction in the original group. Set $y_x=1$ on $E$. The two children at the name $P(x)$ are $x$ and the target whose interval continues across the cut at $P(x)$. That second target has length at least two. The quotient has just $y_{P(x)}=y_x$ and the specified killings. It is free on the missed cycles.

Equation (3) admits a second exact presentation using just increments. The product of the $u_i$ around $\Omega$ is one. To see this, expand the $A$ root row along the rooted tree, cancelling the extreme self slot. The resulting ordered product on the leaves is one. Expanding those $B$ leaves once by their own lists reads exactly $\Omega$, up to cyclic start. Thus write $u_i=p_i^{-1}p_{si}$ with a single chosen $p_*=1$. Telescoping (3) and using (1) gives
$$
                 p_{P x}p_x^{-1}=p_{L s x}p_{s x}^{-1}.             \tag{4}
$$
Conversely (4) yields all of (3) by the same substitution. Prefix products from the basepoint recover the $p_i$ uniquely. There is no commutation in this elimination.

If every list has length two, the colours alternate and $\rho=s^2$. Put $Y=L$, $Z=P^{-1}$. Equations (1) and (3) are then exactly
$$
                 s^2=YsZ,\qquad u_i u_{s i}=u_{Z i}.
$$
This is the [twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md) with a single full unknown cycle. Here the coefficients are constrained by the given rotation. No common-prefix property for $Y,Z$ is assumed.

## An eight-state pass with distinct ordered children

Take the order and cut colours
$$
            \Omega=(2,3,0,6,7,4,1,5),\qquad (A,A,B,A,B,A,B,B).
$$
In order of state name $0,\ldots,7$ the lists are
$$
   (2),\ (3,0),\ (0,6),\ (6,7),\ (7,4),\ (4,1,5),\ (1),\ (5,2,3).
$$
Thus the ordered children in the same order are
$$
 (1,2),\ (5,6),\ (0,7),\ (1,7),\ (5,4),\ (5,7),\ (3,2),\ (3,4).
$$
Both tree readings give $\Omega$. The roots are $5$ and $4$. Rows $4,5$ kill $y_5,y_7$. Now $y_3=y_1$, $y_2=y_0$, $y_1=y_6$. Row $0$ kills $y_1$, then row $6$ kills $y_2$ and row $7$ kills $y_4$. This proves normal generation without a reset assumption. The distinct pairs preclude even the first twin contraction.

[Direct checks of the rotations, all three presentations and recovery](verify_complementary_cuts.py)
