# Local parities on the Schreier graph of coefficient orbits

Use the [cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md)
$\Lambda=S_3*_{C_2}S_3$, its index-six free subgroup $D=\langle k,z\rangle$ and
$L=\langle z,k^{-1}z^{-1}k^2\rangle$. Write $K,Z,Y$ for the permutations of $k,z,k^{-1}z^{-1}k^2$ on $n$ names, in path order. Thus $K^2=YKZ$. Assume $D$ acts transitively.

Contract each $L$-orbit in the Schreier graph, forget orientations and multiplicities and discard loops. Write $G$ for the connected simple graph, $[i]$ for the orbit of $i$ and $b$ for their number. The $k$-arrows give the edges $[i][Ki]$.

For a binary function $f$ on these $b$ vertices let
$$
             u_i=f([i])+f([Ki]).
$$
The entries satisfy $u_i+u_{Ki}=u_{Zi}$, since $[K^2 i]=[KZi]$. They span all even linear forms in $f$ by connectedness. They give exactly the $b-1$ dimensions of characters in the [unpinned presentation](counting-cubic-extensions-with-several-coefficient-orbits.md) when the group test passes.

## A sufficient condition for an exponential count

Fix $s,R\ge1$. Assume each $L$-orbit has at most $s$ names. Suppose there are at most $b-1+d$ distinct nonzero **even** linear forms in $f$ such that each $u_i$ is a sum of forms supported in the radius-$R$ ball about $[i]$. The list, supports and expressions may all depend on the action.

**Theorem.** Up to simultaneous conjugacy the number of such actions is at most
$$
                \exp\big(O_{s,R}(n+d\log(2n))\big).
$$
In particular $d=O(n/\log(2n))$ suffices for an exponential bound. No involution hypothesis, cycle equality or normal generation is needed. The estimate applies for example if arbitrary invertible binary changes of the coordinates $u_i$ within each orbit give at most $b-1+d$ different nonzero forms in total. Here $R=1$. Repeated values are counted just once, even across different orbits.

The maximum degree of $G$ is at most $2s$. Choose one expression for each simple edge from one of its arrows. Select a basis of $b-1$ members from the list. Delete from $G$ every edge whose chosen expression uses a nonbasis member, obtaining $H$ on the same vertices. Each nonbasis member has a support point, and all tails using it lie within distance $R$ of that point. Thus only $O_{s,R}(d)$ edges were deleted. Use distances in $G$ unless otherwise specified.

## The same chain for all paths

For $x\ne y$ in one component of $H$, the unique basis expression for $f(x)+f(y)$ is obtained by summing the edge expressions on **any** $H$-walk between them. Consequently every point of every support in this expression lies within distance $R$ of every such walk. Each individual support has diameter at most $2R$.

These supports connect $x$ to $y$. Indeed join two points whenever they occur in a common support of the expression. In each connected component of this auxiliary graph the sum of the coefficients is even, so $x,y$ must lie together. Thus there is a chain from $x$ to $y$ with steps of length at most $2R$, all of whose points are within distance $R$ of every $H$-walk between them.

Root each component of $H$ and use its **$H$-distances** from its root as levels. In each level $a$, join vertices into one class if they can be connected in $H$ at levels $\ge a$. These classes form a rooted forest. Each positive-level class has a unique parent since all its neighbours one level lower connect at levels $\ge a-1$. All edges stay inside a class or run to its parent or a child.

Let $W$ consist of points at distance at most $8R$ in $G$ from any deleted endpoint, so $|W|=O_{s,R}(d)$. Suppose a class of level $a$ contains $x\notin W$. Take any other $y$ in it. Use the preceding chain with two walks, one staying at levels $\ge a$ and one going through the root along shortest paths.

For any chain point $v$ within $5R$ of $x$ in $G$, both approaches of length $\le R$ to those walks use only $H$-edges. The high walk puts $v$ at level at least $a-R$. Its point of approach on the root walk therefore has level at least $a-2R$, hence lies within $2R$ along that walk of $x$ or $y$. Thus $v$ lies within $3R$ of $x$ or $y$. Take the first chain point outside the radius-$3R$ ball about $x$, if there is one. Its distance from $x$ is at most $5R$, so it lies within $3R$ of $y$. This proves
$$
                     \operatorname{dist}_G(x,y)\le8R .
$$
Every class meeting the complement of $W$ has bounded size. All other classes together have $O_{s,R}(d)$ vertices.

## Encoding the action

Order the forest and the vertices of each class arbitrarily. Its contour, class sizes and the choice of exceptional classes cost $O(b)$ bits. Inside ordinary classes and between ordinary parents and children, each vertex specifies a bounded subset of its own and its parent's vertices. This describes their edges in $O_{s,R}(b)$ bits. All edges incident to exceptional classes and all deleted edges can be specified by endpoint numbers in $O_{s,R}(d\log(2b))$ bits. This recovers $G$ without assigning external names to its vertices.

Give the size of every orbit, number its sites locally and specify $Z$ within it. Each $K$-image lies in its own or a neighbouring orbit, giving at most $(2s+1)s$ possibilities per site. Finally $Y=K^2 Z^{-1}K^{-1}$. This proves the theorem. The binary list itself never has to be transmitted.

For $b=1$ the hypothesis would bound $n$ by $s$. So this argument alone gives no estimate for the universal transitive symmetric coefficient action of arbitrarily large degree.
