# Smaller mother actions from the extra square words

Use the [exact ranks](the-exact-rank-of-extra-words-in-the-twisted-square.md)
with the same letters on $n$ names. In particular
$$
 S^2=YSZ,\quad D=Z^{-1}S,\quad X=Y^{-1}S,\quad
 U=Z^{-1}L,\quad E=Z^{-1}LY^{-1}Z,\quad W=ED=UX,
$$
and $Y,Z$ are prefixes of the full $L$. Put
$$
 \Delta=Y^{-1}Z=XD^{-1}=U^{-1}E,\qquad
 h=o(Y,Z),\quad k=o(D,X),\quad p=o(D,E,X,U).
$$
For a pass the square rows $x_i x_{Si}=x_{Zi}$ together with
the positive $W$ cycle products force every $x_i=1$ in every
group. The two additional statements proved here are as follows.

* If $k=h$, on **each** of the $p$ second records in the exact
  rank decomposition, the four matchings
  $1,D^{-1},X^{-1},W^{-1}$ give a passing action of the same
  free mother $F_3$. They have total degree $n$. One can use
  the second records instead of all the extra words if every
  solution of the square alone is a gradient.
* If $S^3=1$, then $k=h$ and the first records $(Y,Z,S)$
  have exponential inventory. This includes cases with
  nonzero square nullity and arbitrarily many $Y,Z$ orbits.
  With $R_n$ counting these passes at numerical $L$,
  $$
      R_n\ \le\ C^n
        \max_{\substack{m_1+\cdots+m_p=n\\m_i\ge1}}
                      \prod_{i=1}^p 48 S_{2m_i}.                  \tag{1}
  $$
  If $p=1$ the count is exponential without any assumption on
  $S_N$. With several records the unknown factor in (1) is
  internal to those records.

## The two complementary partitions

Let $\mathcal H$ be the $Y,Z$ partition and $\mathcal R$ the
$U,E$ partition. Both are coarser than the $\Delta$ cycles.
Their incidence graph with an edge per $\Delta$ cycle is a tree.
Indeed the pairs $Y,Z$ and $U,E$ are plane on each joint orbit in
the difference convention. For the second pair use that
$U=Z^{-1}L$ and $E=Z^{-1}(L Y^{-1}) Z$. Conjugating by $Z$
gives the two prefixes $L Z^{-1},L Y^{-1}$ of $L$.
Adding the two plane equalities and using
$cY+cE=cZ+cU=n+1$ gives
$$
                       c\Delta=h+o(U,E)-1 .
$$
The incidence graph is connected since $ZU=L$.

Thus any assignment $f_i$ constant on $\Delta$ cycles with values
in any group splits as $f_i=a_i b_i$, with $a$ constant on
$\mathcal R$ and $b$ constant on $\mathcal H$. Assign one vertex
value then propagate along the tree by multiplication and inversion.

## The return group on the second records

Suppose $k=h$. Then $D,X$ are plane in the difference convention
by $cD+cX+c\Delta=n+2h$. In the four-matchings test take $W^{-1}$
as reference on the three nonidentity matchings. The two resulting
permutations are exactly $E,U$. Thus by the
[plane pair elimination](a-single-walk-group-in-the-three-layer-action.md#elimination-on-two-rotation-pairs)
one can make these three matchings bare on each of their
components. The letters on the identity matching must now have
positive products one around all cycles of $D,X,W$. The
allowable gradients are $a_i a_{Wi}^{-1}$ for $a$ constant on
$\mathcal R$, since the far end of identity arrow $i$ belongs
to the component of black name $Wi$.

By [two-list elimination](matching-layers-in-the-prism.md#relation-to-the-contracted-free-mother)
on each orbit, the $X,D$ equations give exactly
$$
      x_i=f_i f_{Xi}^{-1}=a_i (b_i b_{Si}^{-1}) a_{Wi}^{-1},
                 \qquad f\text{ constant on }\Delta .
$$
Here $Xi=Y^{-1}Si$ and $Wi=UXi$. The inner factors solve
the square since $b$ is invariant under $Y,Z$. The $W$ words
hold on $x$ exactly when they hold on these factors. Thus a
pass of the original test makes all the inner factors one,
as required on every second record. The components of the
four-matchings action are the $p$ orbits of $D,E,X,U$, and
the permutations of the second record are recovered by
inversion and multiplication.

Conversely suppose all square solutions are gradients of the
displayed form $b_i b_{Si}^{-1}$ and the second records pass.
Such a solution satisfying the $W$ words would also equal
$a_i a_{Wi}^{-1}$ as above. Thus $a_i^{-1}b_i$ is constant
under $X,D$, using $Wi=EDi$ as well. This forces $b$ constant
on each $Y,Z,S$ orbit as follows.

Use the [tree on the two kinds of records](the-exact-rank-of-extra-words-in-the-twisted-square.md#identifying-the-component-records),
assuming the numerical conclusions of the rank test for this
converse. Each edge is a $D,X$ orbit. Split its value
$a_i^{-1}b_i$ as $A_i^{-1}B_i$ with $A$ constant on second
records and $B$ constant on first records. Then $a_i A_i^{-1}$
equals $b_i B_i^{-1}$, a function constant under both
$\mathcal R,\mathcal H$. It is globally constant. Thus $b$ is
constant on each first record as claimed.

## Cubic solutions on the first records

Assume $S^3=1$. Put $R=SZ$. Then
$$
 \Delta=R^2,\qquad X=R S^{-1},\qquad Z=S^{-1}R.
$$
Thus $\langle X,D\rangle=\langle X,R^2\rangle$ is conjugate by
$R$ to $\langle Z,R^2\rangle=\langle Y,Z\rangle$. In particular
$k=h$. We show the pair $Z,S$ is plane on every orbit, even
with the extra words in use. This extends the
[order-three determinant argument](order-three-solutions-of-the-universal-twisted-square.md)
to a singular square matrix.

Let $j=o(S,Z)$, $l=h-j$. On the exponent matrix of the square
alone the nullity over every field is $l$ by the exact rank
lemma, since the whole group passes. Thus its integer image
is saturated, by integer diagonal reduction. Use $P_A x$ with
entries $x_{Ai}$. Negating the square rows and reading them
at $Si$ gives
$$
        M=J-F B F^\top,\qquad J=I+P_{ZS}.
$$
Here $F$ has the $S$ cycle indicators as columns and $B$ is
diagonal with entries three for singletons and one for triples.
In particular $F^\top F=3B^{-1}$.

Over the rationals any $y$ in $\ker M$ satisfies $Jy=FBu$
with $u=F^\top y$. Using $J^\top J=J+J^\top$ gives
$3u^\top B u=2u^\top B u$, so $u=0$ and $Jy=0$. The same
holds for the transpose kernel. Thus $FB$ lies in the rational
image of $M$, and by saturation there is an integer matrix $V$
with $MV=FB$. The matrix
$$
                      N=2I+F^\top V
$$
is integral. For $y=Vx$ the same norm calculation using
$Jy=FB(x+F^\top y)$ gives $N^\top B N=B$. Also
$M^\top\mathbf1=-\mathbf1$, so $N^\top\mathbf1=-\mathbf1$.
Its weight-one columns therefore fill the weight-one coordinates
by negative unit vectors, and the same follows on the complement.
Thus $N=-P_\rho$ for some permutation on the $cS$ cycles.

Over the rationals and over $\mathbb F_2$ the map from $\ker J$
to $\ker(I-N)$ given by $y\mapsto -F^\top y$ is onto with
kernel $\ker M$. Indeed the integer kernel of $M$ reduces to
the full binary kernel by saturation and equality of ranks.
So $\ker M$ still lies in both $\ker J$ and $\ker F^\top$.
For $Jy=0$ put $x=-F^\top y$. Then $M(y-Vx)=0$, whence
$Nx=x$. Conversely if $Nx=x$, then $y=Vx$ has
$F^\top y=-x$ and $Jy=0$.

Consequently $\rho$ has $l$ fewer even cycles than $R$, by
the rational calculation, and $l$ fewer cycles in total by
the binary calculation. Each even cycle takes at least two
names. Thus
$$
               cS\ge c(R^2)-2l=c\Delta-2(h-j).
$$
Since $cY+cZ+c\Delta=n+2h$ and $c(Z^{-1}S)=cY$, this gives
$cS+cZ+c(Z^{-1}S)\ge n+2j$. Equality follows, as claimed.
Every transitive first record now costs at most exponential in
its size by the two-tree code for the pair $S,Z$, with $Y$
determined by those permutations.

Finally the [tree reconstruction](the-exact-rank-of-extra-words-in-the-twisted-square.md#identifying-the-component-records)
and the [four-colour count](recoverable-mergers-and-the-pure-triple-sphere-fraction.md#the-exact-fraction-in-two-independent-permutations)
give (1). At $p=1$ we have $h=k=j$, so the whole action
preserves each $Y,Z$ orbit before specifying $L$. For the
extra order, $U$ joins these orbits. More directly, when $p=1$
the square alone passes by the exact forest deletion. Its
components are transitive plane triples with only exponential
inventory by the argument above. To count their orders,
the tree on $\mathcal H,\mathcal R$ joins these components to
the plane $U,E$ pairs via their common $\Delta$ cycles. After
recording the anonymous components in rooted traversal order
each identification takes just one phase, giving an exponential
bound including all $L$.

[Checks of the two actions and singular order-three case](verify_extra_square_actions.py).
