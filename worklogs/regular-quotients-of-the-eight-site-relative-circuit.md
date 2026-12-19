# Regular quotients of lifts of the eight-site relative circuit

Work in the [cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md) with permutations acting on the left. Take the [active eight-site circuit](relative-involutions-over-a-passing-cubic-extension.md#an-active-eight-site-circuit-can-also-pass) with roles numbered from zero,
$$
 A_0=(01)(23)(45)(67),\quad
 Z_0=[2,4,0,7,3,5,1,6],\quad
 \pi_0=(04)(15)(26)(37).
$$
Use $m$ names on each role. Fix $Q,Z$ over $Q_0=Z_0 A_0,Z_0$ such that $A=Z^{-1}Q$ is involutive. Put $Y=Q^2Z^{-1}Q^{-1}$. Count involutions $\pi$ over $\pi_0$ such that $K=Q\pi$ is another numerical root of $K^2=YKZ$. The word **pass** for either root $D$ means that
$$
                   G_D=\langle g_i\mid g_i g_{Di}=g_{Zi}\rangle=1.
$$
Every numerical lift in this note has $Y^2=1$ because $Y=(QZ)A(QZ)^{-1}$. The numerical equation for $K$ is equivalent to $\pi=(AC)^2$ for $C=Z^{-1}\pi Z$.

**Result.** Suppose the coefficients $Y,Z$ are transitive together and satisfy $c(Y)+c(Z)+c(Y^{-1}Z)=8m+2$. If even one numerical lift has a common regular quotient on $M>60$ blocks of size $d=m/M$ in its normalized transport action, then the total number of numerical lifts over the fixed $Q,Z$ is at most
$$
                          2^m m^{2d-2}.                                 \tag{1}
$$
The bound includes other lifts which need not preserve the blocks. It is exponential if $M=\Omega(\log m)$. For a cyclic quotient it suffices to have $M>6$. If either root passes, every such quotient of order greater than 60 is cyclic. The cyclic quotients occur in every degree with both roots passing.

## All transports

Use the four $A$ edges and the $Z$ arrows from roles $0,1,6$ as a tree on the eight roles. Renumber once over this tree using the fixed $Q,Z$. All $A$ transports are now identity and the $Z$ transports in role order are
$$
                            (1,1,x,y,z,w,1,t).                        \tag{2}
$$
Since $\pi$ commutes with $A$, its transports at roles $0,1$ are the same $u$, and those at $2,3$ are the same $v$. The reverse transports are their inverses. There is an exact normal form with four free permutations $x,u,r,z$ when the coefficients are allowed to vary:
$$
 w=u r u^{-1},\qquad v=r u x,\qquad
 t=r u x r^{-1},\qquad y=v z u^2 x .                                  \tag{3}
$$
For fixed coefficients just impose these equalities with the given values in (2).

Indeed the transports of $C$ on $0\to7,1\to2,3\to4,5\to6$ are, respectively,
$$
            R=t^{-1}v,\quad S=x^{-1}u^{-1},\quad
            T=z^{-1}v^{-1}y,\quad H=u^{-1}w.
$$
The four forward transports of $(AC)^2$ give
$$
                  u=H^{-1}R=TS,\qquad v=RS^{-1}=HT.
$$
The reverse ones then follow by conjugating by $A$, which inverts $(AC)^2$. Setting $r=R$ gives (3), and the substitutions are reversible.

In particular $r=u^{-1}wu$ and $u=r^{-1}tr x^{-1}$. Thus either $u$ or $r$ alone specifies the entire extension. For a permutation $a$ write $|a|=m-c(a)$. The conjugacy class of $a$ has size at most $2^m m^{|a|}$: permutations of length $j$ are counted by the degree-$j$ coefficient of $\prod_{i=0}^{m-1}(1+iX)$ by successively inserting the largest letter into a cycle or leaving it fixed. Hence the number of lifts is bounded by
$$
                         2^m m^{\min(|w|,|t|)}.                       \tag{4}
$$
There is no independence assumption on the possible transports.

## Six returns

At role level $Y_0=(03)(14)(26)(57)$. Since $Y$ is involutive all four of its circuit returns are identity. The cycles of $Z_0$ and $Y_0^{-1}Z_0$ have these returns, based at the first role displayed:
$$
\begin{array}{c|c|l}
 j&\text{cycle}&F_j\\\hline
 1&(0\,2)&x\\
 2&(1\,4\,3\,7\,6)&tyz\\
 3&(5)&w\\
 4&(0\,6\,4)&xz w^{-1}x y^{-1}t^2\\
 5&(1)&yx^{-1}\\
 6&(2\,3\,5\,7)&t^{-1}y w z w z^{-1}.
\end{array}
$$
For example, the $Y$ transports from the eight roles are
$$
 (zwz^{-1}x^{-1},xy^{-1},t^2,xzw^{-1}z^{-1},
   yx^{-1},yw^{-1},t^{-2},wy^{-1}).
$$
The coefficient cycle equality is exactly $\sum_j |F_j|=2m-2$.

A common regular quotient means a partition of the $m$ names into blocks preserved by $\langle x,u,r,z\rangle$ on which the induced group acts regularly. This group contains every transport in (2), (3) and those of $Y$. The quotient is taken in the normalized coordinates. The induced coefficient action on $8M$ names is still transitive. Write $R_j$ for the permutation induced by $F_j$ there on the $M$ blocks.

We recall why $\sum_j|R_j|\ge 2M-2$. In the graph of the eight roles with arrows $Y_0,Z_0$, use the ten circuit words following $Y_0$, inverse $Z_0$, and $Y_0^{-1}Z_0$. Every arrow occurs once in each direction. Gauge a spanning tree to identity. The other nine arrows form a tree on the ten circuits, each joining its two incident circuits. Indeed the full circuit adjacency graph is connected by transitivity. A cut supported on the first tree would be an even subgraph of that tree by summing the circuits on one side modulo two. This proves the second tree assertion. Root the second tree and rotate each nonroot word to place the occurrence of its parent edge first. The words generate all remaining edge transports by leaf elimination. They have a product equal to one, by recursively cancelling the child edges against the corresponding parent occurrences, using the inverse pair in adjacent positions. Equivalently concatenate the path words starting at the root, then visit its children in reverse order of their occurrences, doing the same recursively. For rightmost-first products reverse the concatenation order. This gives a generating tuple with product one consisting of conjugates of the returns or their inverses, including four identities. It generates the full regular quotient group because the return action on a fibre is transitive and the ambient group on the fibre is regular.

Factor the tuple into minimal transposition words. Connectedness of the whole transposition graph requires at least $M-1$ mergers of cycles, since an edge first joining two different components so far is a merger. An identity product needs as many splits. On the other hand every cycle of $R_j$ lifts to at most $d$ cycles of $F_j$. Thus
$$
 2m-2=\sum_j |F_j|\ \ge\ d\sum_j |R_j|\ \ge\ d(2M-2).
$$
The surplus over $d(2M-2)$ is $2d-2<d\cdot 2$. The length sum on $M$ names is even by the identity product. Therefore
$$
                \sum_j |R_j|=2M-2,\qquad
                \sum_j (|F_j|-d|R_j|)=2d-2 .                         \tag{5}
$$

## Large regular quotients

Let $o_j$ be the order of $R_j$. Regularity and (5) give
$$
                     \sum_j(1-1/o_j)=2-2/M .
$$
For $M>60$ there are either two or three nonidentity entries. In the two-entry case the identity product and generation give a cyclic group and both entries are generators. In the three-entry case the reciprocal orders sum to more than one. In increasing order they are $2,2,q$ with $M=2q$, or $2,3,c$ for $c=3,4,5$ giving $M\le60$. In the first case the two involutions generate, with product of order $q$. This is the dihedral group of order $2q$ by the alternating normal forms.

Use the same letters for the induced transports in the quotient. In the cyclic case the two nonzero returns must be at positions 4 and 5 whenever $M>6$. This assertion also applies to regular cyclic groups of order $7$ through $60$, since a cyclic group generated by a product-one triple of orders $2,2,q$ has order at most two, and in the other three-entry cases the required order $12,24,60$ exceeds the least common multiple of the three orders.

Here is the computation in additive notation. On variables $x,u,r,z$ the six rows from (3) are
$$
 \begin{pmatrix}
 1&0&0&0\\3&4&1&2\\0&0&1&0\\2&-1&-2&0\\1&3&1&1\\1&2&3&1
 \end{pmatrix}.                                                       \tag{6}
$$
Deleting the two nonzero rows leaves a homogeneous system modulo $M$. The absolute determinants in lexicographic order of deleted pairs are
$$
                   2,6,1,1,3,\ 4,1,1,1,\ 5,5,3,\ 0,2,\ 2 .
$$
The adjugate shows that the determinant annihilates all four variables and hence their entire generated group. Only deletion of $4,5$ is possible. In particular $x=w=1$. The sixth row now gives $z=u^{-2}$, and (3) gives $t=v=y=u$ with $u$ generating.

For the dihedral case use the affine notation $(b,\epsilon)$ with $b\in\mathbb Z/q$ and $\epsilon=\pm1$, multiplying by
$$
                  (b,\epsilon)(c,\delta)=(b+\epsilon c,\epsilon\delta).
$$
The following table uses the four signs in the order $x,u,r,z$. Retain sign choices giving exactly two reflection returns. They are all listed. For each possible position $j$ of the rotation of order $q$, the three remaining returns must be identities. Their translation equations are homogeneous linear equations on the four translations. The first reflecting variable can have its translation set to zero by the automorphism adding a common constant to all reflections and fixing rotations. The table gives the absolute determinants on the three remaining columns, in increasing order of the possible positions $j$.
$$
\begin{array}{c|c|c|c}
 \text{signs}&\text{reflections}& j & |\det|\\\hline
 +-++&4,5&1,2,3,6&1,1,3,2\\
 -+-+&1,3&2,4,5,6&4,9,21,1\\
 +++-&5,6&1,2,3,4&3,3,3,0\\
 -++-&1,2&3,4,5,6&4,1,3,3\\
 +-+-&4,6&1,2,3,5&1,1,1,0\\
 ++--&2,3&1,4,5,6&6,3,3,3
\end{array}
$$
For example each letter contributes its translation multiplied by the product of preceding signs in a written word. An inverse letter has the extra multiplier $-\epsilon$ of that letter. The determinant must annihilate the translation of the rotation generator, so $q>30$ leaves just the two zero entries. In both, returns 1 and 3 are identities, giving $x=w=1$ here too.

In the original action $|x|+|w|\le2d-2$ by (5). These are fixed coefficient transports in the chosen coordinates. Now (4) proves (1).

## Exact native test when the first and third returns vanish

Assume $x=w=1$, in particular on the large regular quotient. Equations (3) give $r=1$, $t=v=u$, $y=u z u^2$. Both native groups reduce to the same presentation
$$
                   \langle a_i\mid a_i a_{ui}=a_{yi}\rangle .         \tag{7}
$$
Here and below a subscript on a permutation denotes application to the sheet name $i$. To check the reduction, write $g_j(i)$ at role $j$. For any root $D=ZB$ with $B$ involutive, rows at $s,Bs$ give $g_{Bs}=g_s^{-1}$ and one remaining row $g_s g_{ZBs}=g_{Zs}$. In the present instance $B$ has no fixed sites.

For $Q$, row 5 kills role 3 and hence role 2. Take $a_i=g_6(i)$. Row 2 gives $g_0(i)=a_{yi}^{-1}$. Thus $g_1(i)=a_{yi}$. Row 6 yields (7), and row 0 determines role 4 and hence role 5. These four rows represent the four paired roles.

For $K$, the involution $A\pi$ pairs $05,14,27,36$ with forward transports $u$ in each pair. Row 0 kills role 2 and hence 7. Row 2 gives $g_0(i)=g_6(u^2 i)$. Row 3 gives $g_1(ui)=g_6(ui)$. Taking $a_i=g_1(i)$, row 1 reads $a_i a_{u z u i}^{-1}=a_{u^{-1}i}^{-1}$. Replace $i$ by $ui$ and use $y=u z u^2$ to get (7). All eliminations are reversible.

The native group of a finer action surjects onto the corresponding group of a quotient by identifying generators above each site. Thus a pass forces (7) to be trivial. Neither surviving dihedral case has this property.

* For signs $+++-$, $u$ is a rotation and $y$ a reflection. Give $a_i$ the additive value 1 on the rotation coset and $-1$ on the reflection coset modulo 3. This is a nonzero character of (7).
* For signs $+-+-$, $u$ is a reflection and $y=u z$ a generating rotation. Name the regular sites $y^i,u y^i$, and the corresponding letters $a_i,b_i$, with $i$ modulo $q$. The rows read $a_i b_i=a_{i+1}$ and $b_i a_i=b_{i-1}$. Setting $b_i=a_i^{-1}a_{i+1}$ leaves $a_{i+1}a_{i-1}=a_i$. For a primitive $q$th root of unity $\mu$, put
$$
            a_i=\begin{pmatrix}
              \mu^2/(\mu-1)&\mu^i\\
              c\mu^{-i}&-\mu^{-1}/(\mu-1)
            \end{pmatrix},
 \qquad c=\frac{\mu^2}{\mu-1}\frac{-\mu^{-1}}{\mu-1}-1 .
$$
These matrices have determinant one. The two diagonal constants $\alpha,\delta$ satisfy $\alpha+\mu^2\delta=\mu$, $\alpha(\mu-1)=\mu^2$ and $\delta(\mu^{-1}-1)=\mu^{-2}$. Multiplication gives exactly the recurrence. The upper right entries give a nontrivial representation.

Conversely take $u$ a full cycle of any length, $x=r=1$ and $z=u^{-2}$. Then $y=t=v=u$, and (7) kills every letter. The only potentially nontrivial returns are $u^{-1},u$ in positions 4 and 5. They ensure transitivity and the required cycle sum. This realizes the cyclic alternative but gives only one numerical lift at fixed coefficients since $w=1$.

## The choice of identity on both forward relative transports

Even without a regular quotient, a connected plane lift with $u=v=1$ requires $m\le2$. Indeed $w=x^{-1}, t=x, y=zx$, so three of the returns have lengths $|x|,|x|,|z|$, while the remaining three have lengths of
$$
                P=(xz)^2,\quad R=x^3zxz^{-1},\quad S=x^{-1}z^2x^{-1}z^{-1}.
$$
They obey $|P|+|R|+|S|\ge|z|$. To check, let $R'=z^{-1}x^{-3}zx^{-1}$ and $S'=z^{-1}xzxz^{-1}$, cyclic shifts of the inverses of $R,S$. Then $x^{-1}P R' x S'=zx^{-1}zxz^{-1}$, conjugate to $z$.

Since $x,z$ generate transitively, $|x|+|z|\ge m-1$. The coefficient sum forces equality, and $|P|\le |z|$. The concatenation of minimal transposition words for $x,z$ consists of the edges of a tree, so $xz$ is a full cycle. Thus $|P|\ge m-2$ and $|x|\le1$. If $x=1$ then $S=z$ and $P=1$, giving $m\le2$. Otherwise $x$ is a transposition, $|P|=|z|=m-2$ and $R=1$. Now $x$ commutes with $z$, so its support is invariant under a transitive group and $m=2$.

[Checks of the permutation identities, return determinants and native reductions](verify_regular_quotients_eight_site.py)
