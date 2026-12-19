# Interval differences for a conjugated matching

Here is a lower-bound test in the flag mother $\Gamma=A_4*_{C_3}S_3$ with only one unknown permutation. It uses a path for the free basis and a noncrossing matching for the right-hand sides. No uniform bound on the interval lengths is needed.

On $n=2s+1$ sites $0,\ldots,2s$, $s\ge1$, use
$$
     X=(1\,2)(3\,4)\cdots(2s-1\,\,2s),\qquad
     Z=(0\,1)(2\,3)\cdots(2s-2\,\,2s-1),\qquad L=ZX.
$$
Products act rightmost first. Let $[i]=\lceil i/2\rceil$. In $F_s$ on $g_1,\dots,g_s$ set $D_0=1$, $D_j=g_1\cdots g_j$. For a permutation $Y$ put $w=Y^{-1}$.

Count the $Y$ with
$$
              c(Y)+c(YX)=s+2,\qquad M=w Z Y\le L,              \tag{1}
$$
where $\le$ is the prefix order for transposition length and $c$ counts cycles. The second condition just says $M$ is a noncrossing matching with one fixed point in the order $L$. Impose
$$
             g_j = D_{[w(2j-2)]}^{-1} D_{[w(2j-1)]}
                   \qquad (1\le j\le s).                      \tag{2}
$$
Keep the permutation if (2) presents the trivial group, and write $H_s$ for the number kept. Then
$$
                         48 S_{8s+4}\ \ge\ H_s.                 \tag{3}
$$

The two $D$ words in each row cancel down to one consecutive interval, possibly empty or inverted. Once $M$ is fixed, assign its $s$ edges bijectively and with direction to the $s$ generators. Assign its fixed point to the last site of the $Z$ path. This determines $Y$ exactly. Thus the $2^s s!$ assignments at each fixed $M$ need just the first numerical test and the group test. The size $8s+4$ is independent of the sum of the interval lengths.

## The two blocks, also for arbitrary trees

In general take $X,Z$ on $n$ sites with $c(X)+c(Z)=n+1$ and $L=Z^{-1}X$ a full cycle. Equivalently their cycle incidence is a tree with one site per edge. Let $J$ exchange the two copies of each site on the blocks $+,-$. Define
$$
    A=(L,Z),\qquad B=J A,\qquad R=Z^{-1}Y,\qquad
    C(+i)=-Ri,\quad C(-i)=+R^{-1}i.
$$
These are the three permutations of the [one-involution test](one-free-involution-in-the-flag-mother.md) on $2n$ sites. The action preserves the two blocks as a system. The two opposite comparisons $C$ and $AB^{-1}=J$ are both fixed-point-free involutions.

The $A,B$ pair is transitive. Since $B^2$ on the plus block is $X$, the cycle counts are $1+c(Z), c(X), n$ for $A,B,AB^{-1}$ and sum to $2n+2$. The $A,C$ pair is also transitive. The square of $AC$ on plus sites is $L Y^{-1} Z Y$. Its compatibility condition is therefore precisely
$$
                             Y^{-1} Z^{-1}Y \le L .
$$

The two restrictions of $BC$ are $Y$ and $L R^{-1}$, the latter conjugate to $XY^{-1}$. Thus the last cycle condition is
$$
                        c(Y)+c(XY^{-1})=n+2-c(X).
$$
Transitivity of $B,C$ amounts to transitivity of $X,Y$, by following even words on the plus block. It follows from the group test below. In particular no extra test was suppressed in (1).

Set the $A$ letter on the plus block to one. Use one $d$ per $X$ cycle as the $B$ letters, writing $d_i$ for the letter at $i$, and pin one to one. A minus site $-Ri$ has the $A$ letter on the $Z$-cycle of $Yi$, and the $B$ letter $d_{Yi}$ since $B(-Ri)=+Yi$. Hence the entire relation at the $C$ pair is
$$
                      d_i = a_{Yi} d_{Yi}.
$$
Eliminate the $a$ letters. Exactly the values $d_{Y^{-1}j}d_j^{-1}$ must be constant on each $Z$-cycle. More than one $\langle X,Y\rangle$ orbit would leave a free quotient by setting all $a$ to one and giving the $d$ one value per orbit. The test of triviality is accordingly sufficient for transitivity. For the path use $d_i=D_{[i]}$, a free change of generators after pinning $d_0$. Equality across each $Z$ pair is exactly (2), including the displayed order of multiplication.

For the path, $A$ has exactly one $n$-cycle, which identifies the plus block. A common centralizer element of $A,B$ there commutes with $L$ and $B^2=X$. The latter has a unique fixed site, so that element fixes every site. It also commutes with $J$, hence is the identity. Thus the named $Y$ is recovered without any root ambiguity from the simultaneous conjugacy class. The [direct three-row count](native-sphere-tables-from-three-set-partitions.md) proves (3). For other trees the loss is at most $48(2n)$ by transitivity of $A,B$.

## Simultaneous cancellation

For example $Y=(0\,3)(2\,4)$ with $1$ fixed gives $M=(0\,4)(1\,3)$ and $c(Y)+c(YX)=4$. Writing the two equations as relators gives
$$
                           g_1g_2,\qquad g_2g_1g_2 .
$$
They kill both letters even though neither right-hand interval is empty. For the full interval problem the count needs to retain an unbounded logarithmic rate after imposing both (1) and (2).

The [verifier](verify_paired_path_differences.py) constructs the two blocks on arbitrary trees, checks all permutation identities and compares the path words after free and cyclic reduction.
