# Relative involutions over a passing cubic extension

Fix $Y,Z$ as in the [index-six subgroup of the cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md), with $Y^2=1$. Use permutations acting on the left. Fix one passing extension $Q$ on $n$ names, so
$$
 Q^2=YQZ,\qquad G_Q=\langle x_i\mid x_i x_{Qi}=x_{Zi}\rangle=1.
$$
Consider other numerical extensions $K=Q\pi$ with $\pi^2=1$. Set
$$
                   A=Z^{-1}Q,\qquad C=Z^{-1}\pi Z .
$$
In particular $Q=ZA$. For any $D$, the square equation for $D$ is equivalent to $Y=(DZ)(Z^{-1}D)(DZ)^{-1}$. Thus $A$ is an involution. The equation for $K$ becomes
$$
              A\pi=CAC,\qquad\text{equivalently}\qquad \pi=(AC)^2.       \tag{1}
$$
In particular $(AC)^4=1$ and $\pi$ commutes with both $A$ and $C$.

## A rank bound which drops a whole type of path

Draw the involutions $A,C$ with two edge colours, omitting fixed loops. In an alternating path on $r$ sites, $AC$ has order $r$ since it visits all sites in one cycle. On an alternating circuit of $2r$ sites it has two $r$-cycles. Thus the only orbits where $\pi$ moves names are four-site paths and eight-site circuits. On these $\pi$ exchanges antipodes on a circuit and reverses a path. Use the following counts.

* There are $h$ four-site paths with $C$ fixing both ends.
* There are $a$ four-site paths with $A$ fixing both ends.
* There are $t$ eight-site circuits.

The number of numerical extensions with $a+2t\le d$ is at most
$$
                               \exp(O(n))\,d!.                           \tag{2}
$$
There is no charge for $h$ in the factorial. The only rank hypothesis is that $G_Q$ has no nonzero character to $\mathbb F_2$. No rank or group test on the other extensions is needed.

To see this, mark the site types, including inner and outer positions on paths. This costs a constant number of bits per site. Install $\pi$ on its fixed sites and on all the $A$-fixed-end paths and eight-site circuits. On the former the inner pair is an $A$-pair, leaving a matching of $2a$ outer sites. On the latter $\pi$ pairs the $4t$ unordered $A$-pairs, with two ways to align each matched pair of pairs. The cost in choices is at most
$$
                    2^a a!\, 2^{4t}(2t)! \le 2^{O(n)}d!.
$$
Here $(2j-1)!!\le 2^j j!$, including the empty matching convention.

Call the union of the remaining $h$ paths $H$, its inner set $I$, its outer set $O=AI$. On $I$ we have $\pi=C$. On $O$ we have $C=1$. Use the following rules until no further values can be installed.

1. An installed pair installs its $A$-translate, by commutation.
2. At $i\in I$, either of $\pi i$ and $\pi(Zi)$ determines the other by $\pi(Zi)=Z\pi i$.
3. At $i\notin H$, knowing $\pi(Zi)$ gives $Ci$. Since $C$ preserves the complement of $H$, the value $\pi(Ci)$ is already installed. Now install $\pi(ZAi)=Z A\pi(Ci)$ using $CA=A\pi C$.

Each application is correct on the true assignment. The unknown sites form whole paths in $H$, since on such a path $A,\pi$ together act transitively. Let $u$ be their indicator over $\mathbb F_2$ and set $v_i=u_{Zi}$. At $i\in I$ the second rule gives $v_i=u_i$. At $i\in O$ the image $Zi$ is fixed by $\pi$, giving $v_i=0$. As $A$ exchanges $I,O$ and preserves $u$, we have $u_i=v_i+v_{Ai}$ on $H$. Off $H$, the third rule applied in both directions gives $v_i=v_{Ai}$.

Consequently $u_i=u_{Zi}+u_{ZAi}$ everywhere, precisely the character equations for $G_Q$. Thus $u=0$. This proves full recovery and (2). In particular, when all active paths have $C$-fixed ends and there are no active circuits, $\pi$ must be the identity. Indeed $1_H$ itself satisfies the same character equations if $H$ is the whole moving set.

The other pure path case is impossible too. Suppose $a>0$ and $h=t=0$. Now $C$ is fixed-point-free on the moving set $D$ of $\pi$. Because $C$ and $\pi$ are conjugate, their moving sets are exactly the same, and $Z$ preserves $D$. The two $C$-edges of each active path contain one inner and one outer site apiece. For each path $j$, its inner pair has a unique inverse $C$-edge under $Z$, lying on a path $f(j)$. Assign one binary value $u_j$ to both inner sites and zero to all other sites. The character equations are exactly
$$
                           u_i=\sum_{j:f(j)=i}u_j .
$$
Indeed the two inner sites of path $i$ are exchanged by $A$ and meet the two $C$-edges there. Each directed cycle of $f$ gives a nonzero solution. This contradicts the rank hypothesis.

## Independent choices using both sorts of paths

For every $m\ge1$ there are fixed transitive plane coefficients on $10m$ names and $2^m$ passing extensions forming a coset of an elementary abelian group. On each copy numbered by $j\in\mathbb Z/m$, put
$$
 A=(0\,1)(2\,3)(5\,6),\qquad
 Z=[8,5,6,9,3,0,2,1,7,4].
$$
The array gives images starting at zero. Only the step $Z(0,j)=(8,j+1)$ changes copy. Set $Q=ZA$ and $Y=Q^2 Z^{-1} Q^{-1}$. On each independently selected copy use the factor
$$
                 \pi_j=(0\,3)(1\,2)(4\,7)(5\,6).
$$
For $\pi$ the product of the selected factors, $C$ is the product over those same copies of $(1\,2)(4\,5)(6\,7)(8\,9)$. This gives (1) on every copy, with $h=a=1$ on each active copy and $t=0$.

On the roles $Y=(0\,4)(2\,7)(5\,9)$. Its pair at role 2 joins $(2,j)$ to $(7,j+1)$, and its other pairs stay in one copy. Of the three cycles of $Z$ on the roles, just $(0\,8\,7\,1\,5)$ advances the copy number. Of the two cycles of $YZ$ on the roles, just $(0\,8\,2\,6\,7\,1\,9)$ advances it. Thus
$$
                    c(Y)=7m,\qquad c(Z)=2m+1,\qquad c(YZ)=m+1.
$$
The long $Z$-cycle meets every copy and its $Y$ neighbours meet both other $Z$-cycles in each copy. This proves transitivity and the plane equality.

For the group test the two local arrays of $K=Q\pi$ are
$$
\begin{array}{c|rrrrrrrrrr}
 &0&1&2&3&4&5&6&7&8&9\\\hline
 \text{inactive}&5&8&9&6&3&2&0&1&7&4\\
 \text{active}&6&9&8&5&1&0&2&3&7&4
\end{array}
$$
Every image with role 8 is in the next copy. Rows 8 and 9 kill $x_8,x_9$ everywhere, so all remaining equations are local. On an inactive copy rows 4 and 7 kill $x_4,x_7$, and rows 2 and 6 give $x_2=x_6$ and $x_6x_0=x_2$, killing $x_0$. Rows $0,1,5,2,3$ then finish. On an active copy rows 5 and 6 kill $x_5,x_6$, and rows $0,2,1,3,4,7$ finish. This verifies triviality in arbitrary groups. All the extensions are distinct, and their relative changes commute and square to one. Forgetting the naming of this fixed transitive coefficient pair costs at most $10m$ choices.

## An active eight-site circuit can also pass

Here are the arrays on eight names.
$$
\begin{array}{c|rrrrrrrr}
 &0&1&2&3&4&5&6&7\\\hline
 A&1&0&3&2&5&4&7&6\\
 C&7&2&1&4&3&6&5&0\\
 Z&2&4&0&7&3&5&1&6\\
 Y&3&4&6&0&1&7&2&5\\
 Q&4&2&7&0&5&3&6&1\\
 K&5&3&6&1&4&2&7&0
\end{array}
$$
The relative involution is $(0\,4)(1\,5)(2\,6)(3\,7)$. The $Y,Z,YZ$ cycle counts sum to ten and the first two generators act transitively. In $G_Q$, row 5 gives $x_3=1$, then rows $3,2,1,0$ give $x_0=x_7$, $x_2=1$, $x_1=x_4$, $x_0=x_4^{-1}$. Row 7 gives $x_6=1$, so rows 6 and 4 finish. In $G_K$, row 5 gives $x_2=1$. Rows $2,7,6,3$ give $x_6=x_0$, $x_7=1$, $x_1=x_6$, $x_3=x_1^{-1}$. Now row 1 gives $x_4=1$ and rows 4 and 0 finish.

[Checks of the relative equation, binary rank, recovery and native words](verify_relative_involutions.py)
