# Two power words in the relative free mother

Consider the [two signed runs](charging-the-two-signed-runs-once-per-cycle.md)
with $A=L$. We give a relative subgroup formulation with two
generators. The coefficient cycles give a tree. In the new formulation
the two power words can be tested by their **own** first returns.
There is a smaller quotient over groups, and a separate matrix
that must have full integral image.

## The mother and the inventory

Use permutations $h,k$ on $m$ sites. Permutations compose rightmost
first. Arrow labels multiply in order of traversal. Choose positive
integers $s$ per $h$-cycle and $r$ per $k$-cycle. Define
$$
 \begin{aligned}
 X=h^s,\quad &Y=h^{1-s},\qquad Z=k^r,\quad W=k^{1-r},\\
 B=ZX,\quad &N=YW,\qquad L=NB.
 \end{aligned}
$$
Require
$$
                 c(B)+c(N)=m+1,\qquad L\text{ full}.              \tag{1}
$$
Here $c$ counts cycles. The bipartite graph on $B,N$ cycles with one
edge per site is a tree by (1). Lift $h,k$ to arrows with unknown
group labels. Use these same exponents on the indicated cycles to
lift $X,Y,Z,W$. Require all $B,N$ arrows to have label one.
Call the presentation on the $2m$ labels $G$.

For constant $s,r$ this test is purely a relative subgroup condition.
Use the free mother $E=F(h,k)$ and
$$
            J=\langle k^r h^s,\ h^{1-s} k^{1-r}\rangle .
$$
If $H$ is the stabilizer of the origin then
$$
                 G\cong H/\langle\!\langle H\cap J
                               \rangle\!\rangle_H .               \tag{2}
$$
In fact on the $B,N$ arrows alone it suffices to impose their
first returns at all sites. One can then set every $B,N$ arrow to
one by a unique coordinate change pinned at the origin. Propagate
around the first cycle and then around each new cycle from its
unique previously reached site in the tree. Thus every closed word
in these two letters is killed. Using them for the access paths
reconstructs the based presentation with all their labels one,
giving (2). The argument with the arrows also holds for variable
lengths, using the prescribed path at each site in place of a
single word of $E$.

For a given $m$ and $w=\sum_{h\text{ cycles}}s+\sum_{k\text{ cycles}}r$
let $D(m,w)$ count the rooted actions and length choices up to
renaming with $G=1$. With an absolute $C$,
$$
                   D(m,w)\le C^{m+w}\sum_{j=1}^{24m+w} S_{4j}.    \tag{3}
$$
To see this, name the sites by $L$ from the root. Change variables by
$$
                f=h,\qquad g=X^{-1}kX .
$$
Carry $r$ along this conjugacy. Then $fg=L$, $B=f^s g^r$ and
$N=LB^{-1}$. The change is reversible including arrow labels since
$X$ depends only on $h$. Requiring pure $B,N$ is equivalent to
requiring pure $B,L$. The latter $L$ equation sets the $g$ label at
$i$ to $u_{gi}$ if the $f$ label at $j$ is $u_j^{-1}$. The $B$
equation is precisely
$$
              u_{gi}\cdots u_{g^{r_i}i}
                      = u_{f^{-1}Bi}\cdots u_{f^{-s_{Bi}}Bi}.
$$
This is the cited transfer at $A=L$, since
$f^{s+1}g L^{-1} g^r=f^s g^r$ on the given cycles. The inverse
recovers the rooted action and exponents. In particular the group
calculation in (2) costs linearly in $m$ even for exponents growing
with $m$, provided their sum over cycles is linear.


## Exact quotient on differences

Let $q=c(h)+c(k)$. Form the connected incidence graph of the $h,k$
cycles with one edge per site. It is connected because their action
contains $L$. Choose a spanning tree $T$. Set the product of the
original labels around each $h$-cycle and each $k$-cycle to one.
The resulting quotient of $G$ has the following presentation on
$d_i$, with $d_i=1$ for $i\in T$:
$$
  \prod_{i\in C}^{B} d_{Xi}d_{Bi}^{-1}=1
     \quad(C\text{ a }B\text{-cycle}),\qquad
  \prod_{i\in C}^{N} d_i d_{Wi}^{-1}=1
     \quad(C\text{ an }N\text{-cycle}).                          \tag{4}
$$
The superscript specifies the forward order. There are $m+1-q$
free letters before the displayed products.

Indeed on killing the cycle products the $h,k$ arrow labels are
$p_i^{-1}p_{hi}$ and $t_i^{-1}t_{ki}$ respectively. Let
$d_i=p_i t_i^{-1}$. Left multiplication of all $p_i$ in any single
$h$-cycle by a common element preserves the labels, and similarly
for $t_i$ on a $k$-cycle. The tree pins specify these choices
uniquely after fixing $p_o=1$ at the root $o$. The two equations on
the lifted arrows read
$$
 p_i p_{Bi}^{-1}=d_{Xi}d_{Bi}^{-1},\qquad
 p_i p_{Ni}^{-1}=d_i d_{Wi}^{-1}.
$$
By the $B,N$ tree the only conditions to recover $p_i$ are the
products (4). Then $t_i=d_i^{-1}p_i$ is forced, proving the claim.
For a pass of $G$ this smaller group must be trivial.

## Cycle products and rank

Take the two collections of joint orbits
$$
       \mathcal U=\operatorname{Orb}(X,Z),\qquad
       \mathcal V=\operatorname{Orb}(Y,W)
$$
of sizes $u,v$. Form the $(u+v)$ by $q$ integer matrix $M$.
Each column $D$ is an $h$- or $k$-cycle with exponent $a=s_D$
or $r_D$ respectively. Its entries are
$$
      M_{U,D}=a\,\frac{|U\cap D|}{|D|},\qquad
      M_{V,D}=(1-a)\,\frac{|V\cap D|}{|D|}.                      \tag{5}
$$
For example the first intersection on an $h$-cycle is a union of
$X$-cycles, each of size $|D|/\gcd(a,|D|)$, giving integrality.
The formula includes negative and zero powers.


**Integral test.** Trivial abelianization of $G$ forces $M$ onto
$\mathbb Z^{u+v}$. In particular, with
$x=c(X)+c(Z)+c(Y)+c(W)$, one must have
$$
                 x\le m-1+2(u+v),\qquad u+v\le q .             \tag{6}
$$
Indeed add all the additive $B$ rows on each $U$ and all the
$N$ rows on each $V$. In each sum the second factor is read
at the permutation of exactly the same set of sites. Every
complete $X$-cycle on $D$ gives $a/\gcd(a,|D|)$ times the
original $h$-cycle sum. The other factors have the corresponding
calculation with signed powers. Thus the resulting map factors
as taking the $q$ original cycle sums followed by $M$.
The row additions, considered as projection to the sums, are
onto. Trivial abelianization means the square matrix of the
$2m$ original rows is unimodular, proving the assertion.
The other inequality comes by adding the permutation cycle
inequalities for $(X,Z)$ and $(Y,W)$ using (1).

When $q=u+v$ this is one factor in an **exact determinant formula**.
In (4) drop one $B$ row per $U$ and one $N$ row per $V$. Write $D_0$
for the resulting square exponent matrix on the non-tree letters.
For the full $2m$ exponent matrix $D_G$ one has
$$
                    |\det D_G|=|\det M|\,|\det D_0|.              \tag{7}
$$
To prove it, take the independent cycle sums as $q$ coordinates on
the original label lattice, using one arrow per cycle to split this
map integrally. On the kernel use $p_i$ with $p_o=0$ and $d_i$
off $T$, an integral basis by the tree argument. On the output
take the $u+v$ sums of rows above, retaining all but one individual
row in each corresponding set. The first block is $M$ on the
cycle sums and zero elsewhere. On its complementary columns these
omitted individual rows are recovered by the zero sums. Change
coordinates within each $B,N$ cycle by keeping all but one arrow
and its cycle sum, dropping exactly one such sum in each $U,V$
since the total there is zero. The retained arrows on the cycles
form a tree on the sites by (1). They eliminate the $m-1$ free
$p$ values by unit pivots. The remaining sums are exactly the
exponents from (4) up to signs. All coordinate changes are integral
and invertible on the stated lattices. This proves (7) also for
singular matrices.


## Two useful consequences

When $h,k$ are full, $q=2$, so a pass requires $u=v=1$ and
$|s-r|=1$. The remaining determinant in (7) uses just $m-1$
columns. No choice of a different positive representative of
the same powers changes (4).

For an example of a restriction on the orbit sizes take $s=3,r=4$
and $h,k$ each with $t$ six-cycles and one fixed name, $t>0$.
Here $x=10t+4$ and $q=2t+2$, so (6) forces $u+v=2t+2$.
The fixed names are distinct by transitivity. On $\mathcal U$,
$X$ has all pairs except one fixed name and $Z$ all triples except
one fixed name. An orbit containing both exceptional names has size
one modulo six and hence at least seven. If they are separate their
orbits have sizes at least three and four, since their sizes are
respectively odd multiples of three and even numbers one modulo
three. Every remaining orbit has size at least six. Thus $u\le t$.
On $\mathcal V$ the roles of pairs and triples exchange, giving
$v\le t$, a contradiction.

There is a strict gap even when (4) is trivial **as a group**.
Take $h=k=(0\,1\,2\,3\,4)$, $s=3,r=2$. Then $B=1$ and
$N=h^2$ is full. Here $u=v=1$, $|\det M|=1$, and the singleton
$B$ rows in (4) identify all $d_i$ since $X=h^3$ is full.
Dropping one such row leaves a tree of equalities, so $|\det D_0|=1$.

Nevertheless (2) is nontrivial. Map the two free generators to
$h'=(0\,1\,2)$ and $k'=(0\,3)(1\,4)$. This kills $B$ and sends
$N$ to a five-cycle, since $k'(h')^2$ is a five-cycle. Every
element of $H\cap J$ has total $N$ exponent divisible by five
when written on $B,N$, by its original action. Its image is
therefore trivial. The commutator of $h,k$ lies in $H$ and has
nontrivial image. This detects a failed full return test despite
both smaller tests passing.

The conditions (4) and (5) address different parts of the test.
Equation (7) concerns abelianization only. Triviality of the
full label group is the hypothesis in (3).

[Direct word, quotient and determinant checks](verify_relative_power_words.py)
