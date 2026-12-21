# An involution in the two-image binary test

Use the [two-image test](equal-binary-products-for-two-images-of-a-full-cycle.md)
on a full cycle $D$ of $m$ sites, with products rightmost first. Here
$a=DXD^{-1}$ is an involution, with fixed sites allowed. Put
$$
 X=D^{-1}aD,\qquad Y=Da,\qquad Q=XY^{-1}=D^{-1}aDaD^{-1},
 \qquad R=DQ .
$$
In particular $c(X)+c(Q)=m+1$ means
$$
               2c(Q)=m-f+2,\qquad f=\#\operatorname{Fix}(a).      \tag{1}
$$
We count the $a$ satisfying (1) for which
$$
                     z_i z_{Di}=z_{Xi}=z_{Yi}                    \tag{2}
$$
forces all $z_i=1$ in every group.

**Result.** There are at most $\exp(O(m))$ such involutions at fixed
$D$. There are none for $f=0$. In this class under (1), testing (2)
only over the two additive groups of orders two and three is sufficient.

## The two reflections

We have
$$
           aRa=R^{-1},\qquad R^3=aQ^{-1}aQ .                     \tag{3}
$$
Indeed $R=aDaD^{-1}$, so $aR$ is conjugate to $a$, and
$Q^{-1}aQ=R^{-1}DaD^{-1}R=R^{-1}aR^2=aR^3$.

The equations (2) are equivalent over every group to
$$
  z_{Qi}=z_i,\quad z_{ai}=z_i^{-1},\quad z_i=1\ (ai=i),\quad
                  z_i z_{Ri} z_{R^2i}=1.                          \tag{4}
$$
The first equality is exactly $z_{Xi}=z_{Yi}$. Applying
$z_j z_{Dj}=z_{Xj}$ at $j=i,Xi$ gives $z_{DXi}=z_{Di}^{-1}$.
This is the second equality since $DX=aD$. For $ai=i$, the site
$j=D^{-1}i$ is fixed by $X$, giving $z_i=1$ directly from (2).
Finally
$X=Q R^{-1}aR Q^{-1}=QaR^2Q^{-1}$. At $j=Qi$ the equation
$z_j z_{Dj}=z_{Xj}$ becomes the last one of (4), reversibly.
The first two equations of (4) already give $z_{R^3i}=z_i$ by (3).

## Three inequalities attaining equality

Use the graph with vertices the cycles of $Q$ and one edge for
each pair of $a$, including a loop for each fixed site. Its
components are the $o$ orbits of $\langle a,Q\rangle$. Let $g$
of them be bipartite. The pair $Q,aQa$ has exactly $o+g$ joint
orbits. Indeed it generates the images of the words with an even
number of $a$ steps, by grouping successive pairs of such steps.
The even words distinguish two classes exactly on a bipartite
component.

On sites take also the graph of the nontrivial pairs of $a,aR$,
with two different colours. There are $f$ path components, counting
isolated sites as paths, since the two involutions have $2f$ fixed
sites in total. Call the remaining $k$ components circuits, including
doubled edges. Each path gives one $R$ cycle, on which $a$ acts as a
reflection. Each circuit gives two $R$ cycles of the same length,
exchanged by $a$ with reversed order. This follows by alternating
the two involutions, reversing at fixed endpoints. Equivalently an
orbit of $\langle a,R\rangle$ is either one $R$ cycle with $a$
acting by $j\mapsto s-j$ in its cyclic coordinates, or two $R$
cycles exchanged in this manner. In the former case $a$ or $aR$
has a fixed site.

Let $t$ paths and $s$ circuits have their $R$ cycle length divisible
by three. Thus
$$
                   c(R^3)=f+2k+2t+4s .
$$
The cycle inequality in the difference convention for $Q,aQa$
has third count $c(R^3)$, by (3). It gives, using (1),
$$
  2c(Q)+c(R^3)\le m+2(o+g),\qquad k+t+2s\le o+g-1.               \tag{5}
$$
The inequality follows by expanding $Q^{-1}(aQa)R^3=1$ minimally
into transpositions, since at least $m-(o+g)$ joins and equally
many splits are needed.

Each orbit of $\langle a,R^3\rangle$ lies inside one of the $o$
components. In a path counted by $t$ the three residue classes
modulo three of its cycle are permuted by $a$ as a reflection, so
they give two such orbits. In a circuit counted by $s$, six residue
classes are paired across its two cycles, giving three such orbits.
Every other path or circuit contains just one such orbit. Hence
passing from $\langle a,Q\rangle$ to $\langle a,Q,R\rangle$ joins
at most $t+2s$ components. Since $D=RQ^{-1}$ is full,
$$
                            o-1\le t+2s .                         \tag{6}
$$

In the additive group of order three the first three equations of (4)
leave a free parameter per bipartite component and none on the others.
The sum of the three terms in the last equation is constant on each
$R$ cycle and changes sign under $a$. It vanishes on a path and on
any circuit with length prime to three, and contributes at most one
equation on each of the remaining circuits. Hence
$$
                              g\le s .                            \tag{7}
$$

As $s\le k$, equations (5) through (7) force
$$
              g=k=s,\qquad o-1=t+2s .                            \tag{8}
$$
In particular $Q,aQa$ is plane on every joint orbit. Form a bipartite
incidence graph with the $o$ components on one side, the $t+s$
paths and circuits that split on the other, and one edge for each
$\langle a,R^3\rangle$ orbit in such a split. This graph is connected
by transitivity of $D$ and has $2t+3s=o+t+s-1$ edges. It is a tree,
so in particular the local components incident at each split are distinct.

## A converse for the group

Assume the tests over the two additive groups pass. In any group
the first three equations of (4) kill every component containing a
fixed site of $a$, and leave one letter with opposite signs on
the two sides of a bipartite component. They leave a letter of
order dividing two on a nonbipartite component without a fixed site.

In a path on $l$ sites write $a:j\mapsto b-j$ in $R$ coordinates.
At least one of $2j=b$ and $2j=b-3$ modulo $l$ has a solution.
Such a site is fixed by $a$ or $aR^3=Q^{-1}aQ$, and has value one.
If $3\nmid l$ all values on the path are equal. Otherwise the site
is in the unique residue class fixed by $a$ modulo three. Its two
other classes have mutually inverse values. In either case every
product of three consecutive values is one.

Thus the last equations at paths add no relations, and each
circuit contributes one relation. Indeed in the reverse cycle the
products are inverses up to cyclic rotation, and the values are
three-periodic. The binary rank test forces all nonbipartite
components to contain a fixed site, since there are just $k=g$
remaining equations and the $g$ bipartite components already
contribute $g$ unknowns. This also proves $f>0$, since otherwise
$o=g$ and (8) would give $o-1=2o$.

The remaining equations each involve one signed occurrence for
each incident bipartite component, deleting the trivial values.
Their incidence graph is a forest by (8). The binary rank test
gives a perfect matching by the determinant expansion. Hence the
group is trivial. For detail, match each row to one variable.
After contracting the matching, direct each other edge from
its row to its variable. There is no directed cycle since the
incidence graph was a forest. A sink row kills its matched variable
and the argument iterates. This works for every group.

## Counting

We need only (1) and the ternary rank test for this part. Encode the
tree in (8) rooted at one of its component vertices, with ordered
children. At each component vertex encode the local restrictions
of $Q,aQa$ on their one or two joint orbits, up to names. They are
transitive plane pairs in the difference convention, so each takes
a number of bits linear in its size. One direct code is to use
the bipartite incidence graph with the first rotation reversed.
Store a rooted ordered spanning tree and the remaining positions
in its corners. The leftover edges match positions noncrossingly
in the tree circuit, since every one must split the circuit count
to attain the plane equality. Both the positions and the parenthesis
matching cost linearly many bits. Given the two permutations, the
involution $a$ interchanges them by conjugation, so its image at
one site per joint orbit determines it by propagation. These images
also cost at most linearly many bits per component. Sizes and list
boundaries can be recorded in unary.

Now the local $\langle a,R^3\rangle$ orbits are known by (3).
Mark each orbit unused, parent or child according to its incidence
in the tree. Order the children of this vertex by these marked
positions in the local code, so there is no permutation cost.
At split vertices there are only two or three ports. This recovers
the partition into $\langle a,R\rangle$ orbits, with each unused
orbit retained singly. Each part contains at most six $R^3$ cycles.
The image under $R$ of one site in each such cycle specifies $R$
there since $R$ commutes with $R^3$. The cost for a part of size
$l$ is at most $6\lceil\log_2(l+1)\rceil$ bits, linear in $l$.
Finally recover $D=RQ^{-1}$ and choose its origin. The total code
has $O(m)$ bits as claimed.

A split circuit does occur. For the successor on names $0,\ldots,17$
take
$$
 a=(0\ 1)(2\ 10)(3\ 15)(4\ 11)(6\ 13)(7\ 12)(8\ 14)(9\ 16).
$$
The two fixed sites are $5,17$. Here $o=3$, $g=k=s=1$, $t=0$,
and the one circuit equation kills the only remaining letter.

[Checks](verify_cubic_reflections.py) compare both group systems
and the binary and ternary ranks with the component and circuit
conditions.
