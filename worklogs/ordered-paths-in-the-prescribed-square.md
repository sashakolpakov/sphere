# Ordered paths in the prescribed square of the flag mother

Work with $\Gamma=A_4*_{C_3}S_3$ and the
[prescribed-arrow test](one-permutation-with-prescribed-arrows-in-the-flag-mother.md)
for the coset action of degree $72(2q+f)$. Use its notation
$I,A,C,J,d,b_j=A d_j$, and put $D=d(J)$ in this note.
Products act rightmost first. A numerical solution has
$$
 t v C=A v,\qquad t|_J=d,\qquad t|_{I\setminus J}=v|_{I\setminus J}.
$$
Thus $vJ=D$, and $p=vCv^{-1}=t^{-1}A$ takes $b_j$ to $j$.
Assume
$$
             D\cap J=\varnothing,\qquad
             |J\cap O|\le1\quad(O\text{ a cycle of }C).          \tag{1}
$$
We show below that both restrictions preserve the universal comparison.

Record $K=v^{-1}J$ by a subset of $I$. Define
$$
 T=I\setminus J,\quad X=I\setminus K,\quad
 U=X\cap T,\qquad V=T\setminus D.
$$
Then $J,K$ are disjoint, $|U|=|V|=q-2f$, and $v$ restricts to
bijections $w:X\to T$ and $r:U\to V$. We count solutions whose
first-return presentation has no nontrivial solution in $\mathbf F_2$.
This is necessary for the trivial group. Put
$$
       e=q-2f-c(C).
$$

**Bound.** For fixed data including $K$, $r$ determines $v$.
There are no binary passes for $e<0$. Otherwise their number is at most
$$
               2^{2|V|}\,|V|^e .                  \tag{2}
$$
An additional exponential factor absorbs the choices of $K$ and
the coefficient tables up to renaming by the prescribed-arrow
comparison. In particular $e=O(q/\log q)$ suffices for an
exponential bound.

## Two ordered decompositions

We have $CJ\cap K=\varnothing$ since $p^{-1}J=b(J)$ misses $D$.
No cycle of $C$ lies entirely in $K$, since summing its first-return
rows would give zero. Hence every cycle of $C$ meets $U$.
This proves $e\ge0$.

* Use just the $C$ arrows entering $K$. They form paths beginning at
  $X$, since none can close. Each $j\in J$ is a singleton. The others,
  $P_u$ for $u\in U$, partition $T$. Let $F:T\to U$ remember the start.
* Use just the prescribed $p$ arrows $b_j\to j$. These cannot close
  either, by conjugacy. They form paths beginning at $T$ and ending
  in $I\setminus b(J)$. Each $d_j$ is a singleton. The others, $Q_y$
  for $y\in V$, partition $I\setminus D$. Write $h(z)$ for the last
  term on the path starting at $z\in T$ and define the bijection
  $\beta:I\setminus D\to T$ by $\beta^{-1}z=A h(z)$.

Conjugacy sends $P_u$ term by term to $Q_{r u}$. This recovers $v$
on $T$, hence $t,p$ and finally $v j=p^{-1}v Cj$ since $Cj\in U$.
Every candidate can be checked by the original equations.

Let $C_X$ mean first return to $X$, and $S$ first return to $U$.
The permutation
$$
               L=\beta\,v|_T=w C_X^{-1}w^{-1}                  \tag{3}
$$
has $c(C)$ cycles, all of length at most three.
Indeed for $i\in X$, $A^{-1}v(v i)=v C^{-1}i$ is the last term of
the path starting at $w C_X^{-1} i$. In particular, knowing $r u$
gives $L$ everywhere on $P_u$, and **one value $L z$ gives $r(Fz)$**
by taking the start of the path containing $\beta^{-1}Lz$.

## The group after both deletions

On letters indexed by $U$ alone, the first-return quotient of
the stabilizer has presentation
$$
 x_{S^{-1}u}=x_u x_{F(v u)}
       \big(x_{F(L v u)}\big)^{[C^{-1}u\in J]}\qquad(u\in U).  \tag{4}
$$
Indeed the rows indexed by $K$ identify $x_z=x_{Fz}$ for $z\in T$.
If $C^{-1}u=j\in J$ the row at $u$ now expresses $x_j$ as
$x_u x_{F(v u)}$. Substitute this into the row at $j$, using
$v j=L v u$. Each such elimination removes one generator and
one defining row. This proves (4) over arbitrary groups.

Following the rows backwards around each cycle of $S$ now gives
the positive word
$$
             x_{F y}x_{F L y}\cdots x_{F L^{a-1}y}=1
$$
for the corresponding length-$a$ cycle of $L$. Each $z\in T$
contributes one factor across these words. In particular the
matrix with rows indexed by cycles $O$ of $L$ and columns in $U$,
$$
                 M_{O,u}=|O\cap P_u|\pmod 2,                    \tag{5}
$$
has full row rank on a binary pass. Its rows are sums over
disjoint nonempty sets of independent rows of (4).

## Decoding from one conjugate

Record the permutation $R=r S^{-1}r^{-1}$ on $V$. Its transposition
length is $e$. There are at most $2^{|V|}|V|^e$ possible records.
Indeed, take the least unused letter to start each cycle, and
record a bit per letter to indicate cycle ends in this listing.
Only the $e$ noninitial letters need explicit names.

Record also by a subset of $V$ the $y=r u$ for which
$C^{-1}u\in J$. On the other sites $L y=R y$, so $r(Fy)$
is known. On the marked sites
$$
                   L y=d',\qquad L d'=R y ,
$$
where $d'$ runs bijectively through $D$ by (3).

On $U$ and a root $*$ draw edges $F y,*$ at the unmarked sites
and $F y,F d'$ at the marked sites. Add the edges $u,S^{-1}u$ for
all $u$. A component missing the root gives a nonzero binary
solution of (4) by its indicator. Thus this graph is connected.

All edges can be followed from known values without transmitting
the unknown pairs. Along the $S$ edges use $rS^{-1}=Rr$.
From $r(Fy)$ one obtains $L y=d'$ and then $L d'=R y$, hence
$r(Fd')$. Conversely from $r(Fd')$ one obtains $L d'$, hence
$y=R^{-1}L d'$ and $L y=d'$. This proves (2).

When $e=0$, $S$ is the identity. Then $L$ has lengths one and
two only by (1). For numerical candidates with every $C$ cycle
meeting $U$, the full group test in this case is precisely that
the graph above, omitting the $S$ loops, be a tree. Necessity
follows from connectivity and the edge count. Sufficiency
follows from (4), since at the root adjoining letters are
trivial and each ordinary edge identifies two letters as mutual
inverses.

## Why the restrictions preserve the comparison

In the [two-shore substitution](positive_shores.md#the-universal-placement)
let $h_0$ count rank-zero residues of the input on $N$ tetrahedra.
There are $h_0+N$ rank-one residues, by the flag Euler equality.
The counts of $\mathsf{AB},\mathsf{CD},\mathsf{AC}$ are
$4N,6N,4N$ respectively by their two-colour returns of lengths
$3,2,3$ on $12N$ black flags. The
[insertion table](an-involution-and-short-cycles-in-the-universal-twisted-square.md#insertion-i-throughout)
uses one per label in these three sets, counting both tree
edges and matched pairs for $\mathsf{AC}$, and one per
$\mathsf{BD}$ tree edge. Thus
$$
             q=216N,\qquad f=15N+2h_0-1,\qquad
             |U|=186N-4h_0+2,\quad e=90N-4h_0+2.
$$
Here $1\le h_0\le N+3$, by adding the tetrahedra in a spanning
tree order of the transitive face pairings.

For clarity check (1) in the thirty roles. Use $B_0$ for the
reversal and $R_0$ for the node rotation before the fixed sites
are inserted, including the extra three steps on black connectors.
The operations are disjoint. For an insertion indexed by $i$,
the new fixed site of $B$ follows $B_0 i$ in the rotation.
The fixed site of $Y$ is therefore $R_0 B_0 i$. The positive
sites $\ell_j$ indexed by $J$ are exactly these fixed sites of
$Y$. Those indexed by $K$ are the $B$ partners of the $e_j$
for $j\in J$, namely $Z B_0 i=B_0 R_0 i$ since $e_j=B Z B_0 i$.
Read the positive $Z$ lists by applying $B_0$ to put them into
$R_0$ coordinates. The two sets then have roles

| Insertion $i$ | 23 | 11 | 5 | 8 | 26 |
|---|---:|---:|---:|---:|---:|
| $J$ in rotation coordinates, $B_0 R_0 B_0 i$ | 20 | 8 | 2 | 11 | 29 |
| $K$ in rotation coordinates, $R_0 i$ | 17 | 5 | 26 | 7 | 11 |

The first row uses distinct list types $(19,20),(7,8),(1,2)$,
$(5,26,11),(17,29,23)$, once at most on each individual list.
The rows can intersect only at 11. An insertion at 8 on that
$b$ path requires its $\mathsf{AC}$ label to belong to the tree.
An insertion at 26 at the white endpoint requires the same label
to be outside the tree, since $b$ preserves it. Hence $J\cap K$
is empty, equivalently $D\cap J$ is empty. This proves (1) for
the full comparison. In these parameters (2) alone still has
an exponent linear in $N$ on the factor $|V|$.

[Checks of the path bijections, the elimination and decoding](verify_ordered_paths.py).
