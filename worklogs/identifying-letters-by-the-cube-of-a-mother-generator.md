# Identifying letters by the cube of a mother generator

Use the [three blocks](a-twisted-square-in-the-three-block-mother-action.md)
in the free colour kernel of $\Gamma=A_4*_{C_3}S_3$. Write $G=H/R_H$
for the point stabilizer modulo the based first returns in the flag
action. Products act rightmost first. Write $a\le b$ for
$|a|+|a^{-1}b|=|b|$, with $|a|=n-c(a)$ on $n$ names.

**Theorem.** Choose any solution $D^2=YDZ$ and set
$$
 B=DZ^{-1},\qquad C=Y^{-1}D,\qquad A=R^{-1}D^{-1}.
$$
Take any permutation $R$ satisfying
$$
              Z\le ZR\le L,\qquad Y\le Y C R C^{-1}\le L       \tag{1}
$$
for some full cycle $L$. Use the fixed pair
$T=L_b\prod_i(c_i\ e_i)$ and $U=L_e\prod_i(b_i\ c_i)$ and the
third permutation
$$
       p(b_i)=c_{Bi},\qquad p(c_i)=e_{Ci},\qquad p(e_i)=b_{Ai}.
$$
Then $p^3|_b=R^{-1}$ and
$$
 \boxed{\displaystyle
 G\simeq \langle x_i\mid x_i x_{Di}=x_{Zi},\quad x_i=x_{Ri}
                      \quad(0\le i<n)\rangle .}                 \tag{2}
$$

Conversely (1) is necessary for $G=1$ for **every** third
permutation cycling these blocks in this direction. There is no
further orbit or cycle test needed if (1) holds and (2) is trivial.

For fixed $L$ and $n\ge3$, if $M$ different quadruples $(Y,Z,D,R)$
satisfy both tests then $S_{6n}\ge M/(48n)$. For varying $L$ we
may instead count simultaneous conjugacy classes of quadruples and
divide by 48. Indeed $CB=D,\ Z=B^{-1}CB,\ Y=CBC^{-1}$ and $R$
are all recovered from $p$ on the named blocks. Any correspondence
of fixed pairs carries the unique long cycles to their counterparts,
and their transpositions enforce the same correspondence on all three
blocks. This gives the stated factors by the three-block count.

## The two trees

Write $b_i,c_i,e_i$ also for the group letters. By the
[direct return calculation](three-positive-cycle-systems-from-complementary-packet-transports.md#direct-calculation-in-the-flag-stabilizer)
the systems of relations are $W(p),W(Tp),W(Up)$, one positive word
per cycle in the indicated order. Put $r=|R|$, $Q=CRC^{-1}$.
Counting the pure cycles and taking first returns on the other two
blocks gives
$$
 \begin{aligned}
 c(p)&=n-r,\\
 c(Tp)&=c(C)+c(LAB)=c(Z)+c(L(ZR)^{-1}),\\
 c(Up)&=c(B)+c(LCA)=c(Y)+c(L(YQ)^{-1}).
 \end{aligned}
$$
Both $\langle p,T\rangle$ and $\langle p,U\rangle$ are transitive.
Since $c(T)=c(U)=n+1$, the
[pairwise equalities](marked-colour-returns-and-the-components-of-the-four-colour-mother.md#pairwise-planarity-by-counting-the-mothers-relators)
for trivial $G$ force both of the last two counts to equal $n+1+r$.
These equalities are exactly (1), by the transposition triangle
inequality and $|Q|=|R|$.

For $W(p),W(Tp)$ form the bipartite graph of cycles with one
edge per common letter. Delete the $b$ edges. Under (1) the
remaining $2n$ edges on $2n+1$ vertices form a tree. Indeed index
the triples $(b_i,c_{Bi},e_{Di})$ by $i$. The $p$ vertices
identify indices along $R$. The $Tp$ vertices identify the
$c$ edges along $Z$ and the $e$ edges along
$D^{-1}BLA D=Z^{-1}LR^{-1}$. These generate a transitive
relation since $L$ is full. All vertices are incident.

Thus the $b$ letters determine the others by elimination at tree
leaves. The following assignment in the free group on the $b$ letters
makes all these words telescope, so there is no residual relation.
$$
 e_{Bi}=b_i^{-1},\qquad c_{Bi}=b_i^{-1} b_{Zi}.                 \tag{3}
$$
Each $p$ triple multiplies to one since $D=BZ$. Each mixed $Tp$
pair cancels and the $c$ cycles telescope along $Z$.

For $W(p),W(Up)$ delete the $c$ edges instead. Here the three
permutations on the triple indices are $R,B$ and
$D^{-1}LCA D=D^{-1}LCR^{-1}$. They generate a group containing
$D^{-1}LD$ since $CB=D$. Again the remaining edges form a tree.
The corresponding free assignment is
$$
 e_i=c_{Ai}^{-1},\qquad b_i=c_i c_{Bi}^{-1}.                   \tag{4}
$$
The $p$ triples now multiply to $c_i c_{R^{-1}i}^{-1}$, and the
mixed pairs and pure $b$ words of $Up$ vanish as well.

Combining (3) and (4) gives $c_i=b_i c_{Bi}=b_{Zi}$ and
$c_{R^{-1}i}=e_{Di}^{-1}=b_{Zi}$. At index $Zi$ the second
equation of (4) becomes $c_{Zi}=c_i c_{Di}$. Conversely (2)
gives (3) and (4) on taking $c_i=x_i$, $b_i=x_{Z^{-1}i}$,
$e_i=x_{Ai}^{-1}$. This proves the equivalence on group words.

## A transposition which kills a free generator

In cycle notation on five indices take
$$
 Y=(0\,4\,1\,2),\qquad Z=(1\,2)(3\,4),\qquad D=(0\,1\,2\,3),
 \qquad L=(0\,4\,3\,1\,2).
$$
Here $C=(0\,4)(2\,3)$ and $B=(0\,1\,3\,4)$. With $R=1$
the square equations in order give
$$
 x_1=1,\quad x_1=1,\quad x_2 x_3=x_1,\quad
 x_3 x_0=x_4,\quad x_4^2=x_3 .
$$
This leaves $x_4$ free with $x_0=x_4^{-1}$ and $x_2=x_4^{-2}$.
Set $R=(0\,2)$. Now $ZR=(0\,1\,2)(3\,4)$ and $YQ=L$,
so (1) holds. Identifying $x_0=x_2$ kills the whole group.
The third permutation has changed by one transposition.

## Arbitrary permutation coefficients

In the lift of $D$ sending $(i,a)$ to $(Di,a x_i)$ over any
group, leave $Y,Z,R,Q$ unlabelled. The two simultaneous equations
$$
            D^2=YDZ,\qquad DR=(YQY^{-1})D                       \tag{5}
$$
give precisely (2) on labels. Thus triviality is equivalent to
uniqueness of the unlabelled lift over every group, using the
presented group itself for necessity. At fixed $L$ the four
coefficients $Y,Z,R,Q$ together have at most $\mathrm{Cat}_n^4$
possibilities since $Y,Z,YQ,ZR$ are all prefixes. A superexponential
number of passing actions in this sector is equivalent to a
superexponential number of rigid solutions of (5) for **one**
coefficient tuple at each of a sequence of sizes.

One useful effect of the extra equation concerns simultaneous
orbits. Give the orbits of $\langle Y,Z,R,Q\rangle$ distinct free
letters $w_i$ constant within each orbit. Then
$x_i=w_i^{-1}w_{Di}$ satisfies both equations in (2) by (5).
Consequently a passing $D$ must preserve each of these orbits.
The smaller $\langle Y,Z\rangle$ orbits can now be joined.

[Checks on the trees, free words and quotient groups](verify_cube_identifications.py)
