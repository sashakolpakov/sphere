# Mark counts in coset cycles of the free mother

Use the [ordered runs](ordered-runs-for-the-equal-binary-product-test.md)
in the two-block action of $F(u,v)$. Let $X$ permute the $n$ sites
in the runs. Adjoin one fixed separator after each run and extend $X$
by the identity on those $u$ separators. The full successor $D$
visits the runs in the closing order. Write $m=n+u$ and
$H=X D X D^{-2}$. The numerical test is $c(H)+c(X)=m+1$, counting
separators in both permutations.

**Result.** When $X$ is one cycle on the run sites, the number
of passing inputs up to simultaneous conjugation is at most
exponential in $m$, with arbitrary run lengths. There is a
corresponding restriction on any number of cycles, given by
(4) below. Both use only the numerical test and vanishing
integral abelianization of the stabilizer quotient.

## Integral errors on the cosets

For a vector $z$ constant on $H$ cycles put
$$
 b_i=z_i+z_{D i}-z_{X i},\qquad w_i=z_i+z_{D i}+z_{D^2 i}.
$$
The following is an isomorphism of integer lattices on every pass,
even for $X$ without any fixed sites
$$
 \{z:z\circ H=z\}\ \xrightarrow{\ z\mapsto b\ }\
 \left\{b:\ \sum_{i\in C}(b_i-b_{D i})=0
                      \text{ for each cycle } C \text{ of } X\right\}.          \tag{1}
$$
Indeed $z_{X D X i}=z_{D^2 i}$ gives
$$
                  w_i-w_{X i}=b_i-b_{D X i}.
$$
Summation gives the required conditions. These are the signed
vertex equations of the graph with vertices the $X$ cycles
and edges from the cycle of $i$ to that of $D i$. The graph
is connected since $D$ is full. Hence the target has rank
$m-c(X)+1=c(H)$. The kernel vanishes over every field by the
[equal products](equal-binary-products-for-two-images-of-a-full-cycle.md)
test on the stabilizer quotient. The incidence equations have the
same rank in every characteristic. Equivalently the matrix from
the $H$ cycle basis has full column rank at every prime, so its
image is saturated. This proves (1).

Now restrict to $b$ zero on the separators. It also vanishes at
the start of each run by (1). With $p,s$ the predecessor and
successor within a run, missing entries read as zero, the free
choices of $b$ are exactly integer circulations on the $X$
cycles of run sites, with an edge $p(i)\to i$ for each noninitial
site $i$, carrying $b_i$. In particular a single such edge
within one cycle is allowed on its own.

On the runs put $y_i=z_{D i}$ and $t_i=w_i-b_i$. At a separator
$f$, $z_{D f}=b_f=0$, so the restricted equations are
$$
 \begin{aligned}
 w_i&=(L y)_i=y_{p(i)}+y_i+y_{s(i)},\\
 t_i-t_{X^{-1}i}&=b_{s(i)}-b_i,\\
 b_i&=y_{p(i)}+y_i-y_{p(X i)}.
 \end{aligned}                                                               \tag{2}
$$
Consequently $\sum_{i\in C}y_i=\sum_{i\in C}b_i$ on each cycle.
The existence of integral solutions for **every** circulation
will be important.

## One cycle on the runs

Choose marks with indicator $g$ satisfying $L g=\mathbf1$.
In each run, starting at position one, mark positions $2\bmod3$
if its length is a multiple of three, and positions $1\bmod3$
otherwise. For length $2\bmod3$ either choice works.
Write $M=\sum g_i$.

Suppose $X$ is full on the run sites. Take $b_j=1$ at a
noninitial site and zero everywhere else. By (2), $w$ is the
indicator of the forward interval $[p(j),j]_X$, **including
both ends**, plus an integer constant $k$. Thus
$$
        1=\sum_i y_i=g^{\mathsf T}w
          =\#\{\text{marks in }[p(j),j]_X\}+kM.                  \tag{3}
$$
For $M>1$ the interval contains exactly one mark.

Give the marks consecutive numbers around $X$ modulo $M$ and
give each unmarked site the number of the last mark visited.
Write $\gamma_i$ for these numbers. Along a run
$\gamma_j-\gamma_{p(j)}=1-g_{p(j)}$. This holds also for $M=1$.
Successive marks of each run therefore advance by **two**.
On the permutation $a\mapsto a+2$ of the residues, each run
occupies a consecutive segment. These segments partition the
residues because each residue occurs on exactly one mark.

To recover all the data choose breaks in this permutation
and the lengths of the unmarked ends of each segment, at most
one site before and one after. Every cycle of the permutation
has a break, including when it hosts a single run. The run
orders and the numbers on all their sites are now determined.
Each unmarked site is immediately before or after a mark in its
run. A site numbered $a$ can only follow the mark $a$ or precede
the mark $a+1$ there. Thus at most two unmarked sites have
any given number. One bit per residue orders these sites after
the mark in $X$. This uses at most $2^{4M}$ choices at fixed
$M$. The closing order of the runs is already determined by
the first return, as the incidence graph is connected. A
numbered $D$ costs at most $m$ additional choices.

The group test on one cycle also simplifies before imposing
any numerical equality. In multiplicative notation
$y_{p(i)} y_i y_{s(i)}$ has a common value $W$. The consecutive
triples imply $y_{j+3}=W^{-1}y_j W$, with indices local to
one run and the two end values one. If the first value is
$a$, the sequence starts $a,a^{-1}W,1$ and repeats up to
this conjugation. The end condition forces $a=1$ at length
$0\bmod3$ and $a=W$ at length $1\bmod3$. When these are the
only lengths, $y_i=W^{g_i}$. A mark gives a transition
$y_{p(i)}\to y_{p(X i)}$ from $1$ to $W$, and every unmarked
site keeps its value. Since $X$ is a permutation, $W=1$.
So in these lengths the group test is automatic over every group.

## Several cycles at once

In any abelian group choose $g_i$ such that $L g$ is constant
on each $X$ cycle $C$, with value $q_C$, and $\sum_{i\in C}g_i=0$
for each $C$. These cycles are on run sites only. Then there
exist numbers $\gamma_i$ in the same group such that
$$
 \gamma_i-\gamma_{X^{-1}i}=g_i,\qquad
 \gamma_i-\gamma_{p(i)}=q_{[i]}-g_{p(i)}\quad(p(i)\text{ present}),                \tag{4}
$$
where $[i]$ denotes the cycle of $i$. This includes binary marks
taken modulo the gcd of the mark counts on all cycles, and
also allows distinct weights on different cycles.

Indeed choose origins arbitrarily to satisfy the first equation.
For any integral circulation as in (2),
$$
 \sum_i q_{[i]} b_i=\sum_i q_{[i]}y_i=\sum_i g_i w_i
    =\sum_{i:p(i)\text{ present}}
                   (\gamma_i-\gamma_{p(i)}+g_{p(i)}) b_i.
$$
The last identity follows by summation by parts on $t$ in (2).
Thus the discrepancies in the second equation annihilate every
circulation. Integrate them on a spanning forest of the cycle
graph to correct the origins. The fundamental circulations give
the same correction on each remaining edge, proving (4).

One can impose (4) once in the abelian group presented by generators
$g_i,q_C$ and the two stated conditions on $g$. If no run has
length $2\bmod3$ then $L$ is unimodular by the tridiagonal
determinant recurrence $d_j=d_{j-1}-d_{j-2}$, $d_0=d_1=1$.
Writing $J$ for the matrix of cycle indicators as columns, the
group is then the cokernel of $J^{\mathsf T}L^{-1}J$.
This group can be trivial, so (4) alone does not give the
one-cycle count in general.

[Checks](verify_run_mark_counts.py) verify the integral
isomorphism, interval counts and simultaneous differences.
