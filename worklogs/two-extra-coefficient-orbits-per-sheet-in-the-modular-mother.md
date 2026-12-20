# Two extra coefficient orbits per sheet in an imprimitive modular action

Use [the free fibre on twelve blocks](a-free-fibre-on-the-twelve-modular-blocks.md)
with generators $x_i$ indexed modulo three. Put
$$
 \begin{aligned}
   r_i&=x_i x_{i-1}x_{i+1}x_{i-1}^{-1}x_i^{-1},\\
   s_i&=x_i^{-1}x_{i+1}^{-1}x_{i-1}x_{i+1}x_i .
 \end{aligned}
$$
These are the [two conjugate lists](two-rotations-on-the-free-fibre-of-the-modular-mother.md). For example, with the notation
$a,c,x$ of that note, $a^{-2}xa^2=s_0$ and the other $s_i$ are
its $c$ translates. The two products $r_0r_1r_2$ and $s_0s_1s_2$
are cyclic shifts of the same word. Use rightmost composition.

For a transitive permutation triple $X$ on $n$ sheets let $o_R,o_S$
be the numbers of joint orbits of the evaluated $r_i$ and $s_i$
respectively. Count passes by killing the first returns of the
three $x_i$ and $r_0r_1r_2$ on the free fibre.

**Construction.** Every $X$ gives a transitive triple $\widehat X$
on $12n$ sheets preserving the full filled group, with
$$
                 \widehat o_R=o_R+2n,\qquad
                 \widehat o_S=o_S+2n .
$$
The two rotation defects $2d+2o-\sum c_i-c_{\rm product}$
in degree $d$ are both preserved. The new action has a fixed
quotient on twelve roles. After induction to the modular
mother this gives one fixed quotient on 144 blocks of $n$ sheets.
Up to simultaneous renaming there are at most twelve inputs
giving a particular output triple, and at most 144 inputs giving
a particular induced modular action.

This makes the simultaneous regime of many orbits as general for
counting as all the original triples, up to constant factors of
degree. It does not multiply the independent choices per sheet.

## The role action and its arrows

Write $A=X_0,B=X_1,C=X_2$. On roles $0,\ldots,11$ use the three
involutions
$$
 \begin{array}{c|l}
   0 &(0\,1)(2\,5)(3\,4)(7\,8)(10\,11)\\
   1 &(1\,2)(5\,6)(7\,10)\\
   2 &(1\,7)(2\,3)(8\,9).
 \end{array}
$$
Each transposition stands for two independent generator arrows
in the free group action. Use bare transports except
$$
 \begin{array}{c|c|c}
    \text{generator}&\text{arrow}&\text{transport}\\ \hline
    0 &1\to0&A\\
    1 &0\to0&B\\
    2 &0\to0&C .
 \end{array}
$$
In particular the $0\to1$ arrow of generator zero is bare.
The transpositions form a tree, and one bare arrow in each
pair identifies the twelve copies. The returns to role zero
of $x_0^2,x_1,x_2$ recover the original triple. This proves
transitivity and the two reading bounds, since an equivariant
projection to a fixed transitive action is determined by one
image.

## Exact words

The following table evaluates the two lists on roles. In each
entry give the transpositions of the role permutation, followed
by **all** nonempty transport words as
$u\mapsto\text{word}$ indexed by their source role. Capital
letters may first be treated as free symbols.
$$
\begin{array}{c|l|l}
r_0 &(0\,11)(2\,6)(4\,8)
 &0\mapsto A^{-1},\ 11\mapsto A,\ 1\mapsto CBC^{-1}\\
r_1 &(0\,8)(4\,6)(9\,10)
 &0\mapsto A^{-1}B^{-1},\ 8\mapsto BA,\ 2\mapsto C\\
r_2 &(0\,3)(1\,11)(2\,4)(6\,7)(9\,10)
 &0\mapsto B^{-1}C^{-1},\ 3\mapsto CBA\\ \hline
s_0 &(0\,4)(5\,11)(7\,9)
 &1\mapsto A^{-1}B^{-1}CBA\\
s_1 &(0\,10)(1\,4)(2\,9)(3\,6)(7\,11)
 &0\mapsto CB,\ 10\mapsto B^{-1}C^{-1}A\\
s_2 &(0\,5)(3\,6)(9\,11)
 &0\mapsto C,\ 5\mapsto C^{-1},\ 7\mapsto A^{-1}BA
\end{array}
$$
These entries follow by traversing the five letters right to
left with the three transports above. For $r_0r_1r_2$ the
role permutation is
$$
                    (0\,3\,4\,6\,7\,8\,11\,1).
$$
The four fixed roles have empty reduced transport. The return
from role zero after eight steps has transport exactly
$r_0r_1r_2$ on $A,B,C$. For instance, multiplying the step
transports in reverse traversal order gives
$$
       A(CBC^{-1})(A^{-1}BA)C(A^{-1}B^{-1}CBA)(B^{-1}C^{-1})
                     =r_0r_1r_2 .
$$

Here is why the calculation gives the group, including the
effect of pinning. In the labelled action on all $12n$ sites
pin one bare direction per tree edge over each sheet, using
$0\to1$ on the first pair. Killing the pure returns makes
the other bare directions trivial, as well as all bare loops.
On the pair $0,1$ the remaining pure returns are exactly
those of $A$, and the two loops at zero give those of $B,C$.
Thus the only unpinned labels before these three systems of
relations are on the three displayed exceptional transports.
A tree on their original $n$ names completes the pinning.
The table is valid over the group of labelled permutations
with these three now arbitrary labelled transports. The mixed
returns therefore add precisely the old mixed words and empty
words. This proves the assertion for arbitrary noncommuting
labels.

## The two orbit calculations

For the $r_i$ the roles outside the component of zero form
$\{5\},\{9,10\}$ with bare arrows. Inside the main component,
access role 1 via $0,11,1$ and role 2 via $0,8,4,2$.
The two nonbare loops based by these paths give respectively
$r_0,r_1$ in the original symbols. The walk $0,3,0$ on
the $r_2$ arrows gives the original $r_2$. These are all
nontrivial based transports. Indeed a tree consists of the two
access paths, $0,3$, $2,6$ and $6,7$. The extra bare edge
$4,6$ gives the identity since the tree path is bare there.

For the $s_i$ the two bare components are $\{8\},\{3,6\}$.
Use the paths $0,4,1$ and $0,5,11,7$ to access the two
nonbare loops. They give $s_0,s_2$, and the two steps
$0,10,0$ of the $s_1$ arrows give $s_1$. Extend these paths
and $0,10$ to a tree by $7,9$ and $9,2$. The extra edge
$9,11$ has trivial based transport. This proves the orbit
formulas without a pass assumption.

Each separate list has the cycle counts of the three generators,
up to permutation. Their sum increases by $22n$, since the
role tree has eleven transpositions and the three exceptional
role returns replace three bare returns by the old permutations.
The product cycle count increases by $4n$. The increase in
$2d+2o$ is also $26n$, giving both defect identities.

In the long-return graph of the two lists, the extra orbits
give just two pendant paths of length two per sheet. Indeed
the role cycles of $s_2s_0s_1$ consist of one eight-cycle
and the fixed roles $3,6,8,11$. The corresponding $r$ roles
by $T_0=X_0X_2$ are $5,6,9,10$, with bare transports on
these four links. Thus the extra $s$ pair $\{3,6\}$ meets
the extra $r$ singleton $5$ and a main $r$ vertex. The
extra $r$ pair $\{9,10\}$ meets the extra $s$ singleton $8$
and a main $s$ vertex. In particular this padding does not
increase the cycle rank of the long-return graph.

The same substitution can be iterated. At depth $j$ the
degree is $d=12^j n$ and the two component counts have
each gained $2(d-n)/11$. For the fixed symmetric
coefficient family in the twelve-block comparison this gives
large simultaneous component counts without restricting the
original roots.

[Free-word and permutation checks](verify_modular_extra_orbits.py)
