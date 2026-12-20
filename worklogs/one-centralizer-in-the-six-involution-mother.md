# One centralizer carries the count in the six-involution mother

Use [the adjacent returns of six generators](six-involutions-and-their-adjacent-returns-in-the-mother.md)
with right actions. At each degree it suffices to fix $s_3,s_4,s_5,s_6$
and $s_1s_2$, varying just $s_2$ in the centralizer of $s_1s_2$.
The prescribed product is a perfect matching. One can restrict the
unknown to a copy of a symmetric group times a fixed bank exchange.
The group test has just **two** lists, and the other four generators
can be constructed from one noncrossing matching.

## More general coefficients

Let $U$ be a perfect matching on $d$ names and $P$ an involution
such that $U,P$ form one path. Then $S=UP$ is full. Take **any**
$J\preceq S$ in transposition length. Let $L=J^{-1}S$. On each
$L$ cycle, write $L=DE$ as two involutions forming a path on that
cycle, keeping each cycle separate. For instance on indices where
$L$ adds one take $D:i\mapsto-i,\ E:i\mapsto1-i$. Put
$$
       s=(U X,\ X,\ J,\ D,\ E,\ P),\qquad X^2=1,\quad XU=UX.
$$
The product is one. For involutive $J$ this is the stated mother.
For arbitrary $J$ drop the relation $s_3^2=1$ from the mother and
keep its pure returns. The same ordered turn proof applies verbatim,
since the directed-arrow proof imposes the squares only through the
pure returns and the choice of permutations.

Attach a letter $x_i$ to each name, with
$$
  x_{iU}=x_i,\qquad x_{iX}=x_i^{-1},\qquad
  x_i=1\quad\text{if }iX=i\text{ or }iX=iU .
$$
Thus there is one free letter for each pair of $U$ pairs exchanged
by $X$. Impose just the cycle products, reading $x_i$ at site $i$,
on
$$
                        XJ,\qquad U X P.                         \tag{1}
$$

For fixed $U,P,J$ let $C(U,P,J)$ count $X$ for which this group is
trivial. Then
$$
                     C(U,P,J)\le 2304 d S_{96d}.                 \tag{2}
$$

Indeed in the based quotient pin the $U$ steps, whose labels are
the products of the first two generator steps, and the $P$ steps.
Their labels were inverse on opposite moves by their returns, and
their pairs form a tree. The long product now says that the $L$
step from $iJ$ has label inverse to the $J$ step from $i$.
Pure $J$ returns and $DE$ returns force all those labels to one.
To see it, index edges by $i$ between its $J$ cycle and the $L$
cycle of $iJ$. This is a tree since $JL=S$ is full and
$c(J)+c(L)=d+1$. The two sets of product equations use each edge
once at each end, so leaves kill all labels. The $D,E$ labels
vanish as each component is a path. For $UX,X$ the two outgoing
labels coincide at each point and invert along both involutions,
by the unit $U$ labels. This gives exactly the stated letters.
The two remaining lists are (1), starting each return at the
nonconstant label. Every substitution reverses, with all products
in group order. Since $U,P$ act transitively, at most $d$ numerical
readings occur per action. This proves (2).

## The fixed subfamily sufficient for both growth questions

Set $d=4n$ and list the names in the order
$T_1,\ldots,T_{2n},B_{2n},\ldots,B_1$. Pair $T_i,B_i$ by $U$ and
$B_i,T_{i+1}$ by $P$, leaving the two outside ends fixed. This
order is $S=UP$. Fix $J$ to be a noncrossing perfect matching.
For a perfect matching $\lambda$ on $2n$ indices, let $X$ apply
$\lambda$ and exchange the banks. Then $UX$ acts by $\lambda$
on both banks.

The two lists give precisely the
[one free matching test](one-fixed-noncrossing-involution-and-one-free-matching-in-the-mother.md).
For the second list identify $T_i,B_i$ with $L_i,R_i$ in that
test. Each closed alternating circuit yields its word and the
inverse up to cyclic shift, and a path gives an empty reduced word.
Consequently for $M_n$ the maximum of this restricted count over $J$,
$$
 S_N\le C^N\sum_{a=3(N+1)-1}^{6(N+1)-4} M_{24a},\qquad
 M_n\le2304(4n) S_{384n} .
$$
The earlier one-matching transfer has a smaller size constant. The
point here is that all these actions live in the **same** six-generator
mother, with four generators held fixed over each count. In subgroup
language they are counted up to conjugacy at a loss of at most $4n$,
since the fixed products propagate the numerical names.

[Direct tests](verify_one_hex_centralizer.py)

## Two independent noncrossing permutations

There is a further relaxation. Fix the full cycle $S$. Choose
**independent** $V,J\preceq S$, with arbitrary cycle lengths.
Choose an involution $X$ with $X V X=V^{-1}$. For each pair of
$V$ cycles exchanged by $X$, put one letter on every name of one
cycle and its inverse on every name of the other. On cycles
preserved by $X$ put unit labels. Test the ordered products of
these labels on just the cycles of
$$
                             XJ,\quad XS .                        \tag{3}
$$
Thus $XJ$ is on a shortest path from $X$ to $XS$. The two
permutations $V,J$ prescribe respectively which letters coincide
and which intermediate products are imposed.

At fixed $S$ even the count of **all** passing triples $(V,J,X)$
is at most $2304d S_{96d}$. To see it put $U=V^{-1}$,
$P=(US)^{-1}$, and use the same six generators. Drop the square
relations at positions 3 and 6, keeping both pure returns. The
first generator $UX$ is an involution. We can still pin $U,P$:
their cycles have product-one labels and dropping one arrow per
cycle leaves a tree since $PU=S^{-1}$ and $|U|+|P|=d-1$.
Here $|g|=d-c(g)$. The same argument gives unit $J,D,E$ labels.
At a $V$ cycle preserved by $X$, the two reflections $X,UX$
differ by one step, so at least one has a fixed point there.
On exchanged cycles the labels have exactly the stated form.

The last return $UXP$ can be written $XPU=XS^{-1}$ by cutting
after $U$, since the labels are constant on its cycles. The
$XS^{-1}$ equations are equivalent to those for $XS$: reverse the
walk, then start again just before $X$, using inverse labels on
opposite $X$ steps. This proves (3). All three permutations are
read back, and $S$ fixes the naming up to $d$ choices.
