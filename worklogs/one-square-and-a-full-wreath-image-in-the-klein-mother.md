# One square and a full wreath image in the Klein mother

Take the mother and subgroup
$$
     \Gamma=\langle a,z,h\mid a^2=z^2=(az)^2=1\rangle,\qquad
     P=\langle a,h\rangle=C_2*\mathbb Z .
$$
On four blocks of $m$ cosets each fix the target
$$
                  G_m=S_m^4\rtimes A_4
$$
in its natural imprimitive action. The following growth test uses
**one fixed epimorphism $P\to G_m$** per size after maximization.
Even the block system is fixed in advance. Only the image of $z$
varies, and distinct choices have distinct kernels in $\Gamma$.

## The four blocks

Use even $m\ge 32$, a full cycle $S$ on $m$ names and two
permutations $E,D$ for which $E^{-1},D$ are prefixes of $S$.
Here a prefix $T$ satisfies $|T|+|T^{-1}S|=m-1$ with
$|T|=m-c(T)$. Require $\langle S,E\rangle=S_m$.

Write the permutations on blocks $0,1,2,3$ and their transports
as follows. Permutations compose rightmost first. Reverse
transports for each matching are the inverses.
$$
\begin{array}{c|c|c}
  &\text{block permutation}&\text{transports}\\ \hline
  H&(1\,2\,3)& S\text{ at }0,\ 1\text{ elsewhere}\\
  A&(0\,1)(2\,3)& 1\text{ at }0,\ E\text{ at }2\\
  Z&(0\,2)(1\,3)& X^{-1}\text{ at }0,\ X^{-1}D X\text{ at }1
\end{array}                                                       \tag{1}
$$
Here $H,A,Z$ are the images of $h,a,z$. Before choosing $X$
the first two images and both lifted pair isomorphism types
are fixed. In the second pair $H,Z$ use the change of coordinates
equal to the identity at block zero and $X$ elsewhere to get
transports $1,D$ on $Z$.

The only conditions left are
$$
             X^2=D^{-1}X E,\qquad
           \langle x_i\mid x_i x_{X i}=x_{E i}\rangle=1.         \tag{2}
$$
Let $T_m$ maximize the number of passing $X$ over the prescribed
$S,E,D$. For an absolute constant $C$,
$$
        T_m\le 48 S_{8m},\qquad
        S_N\le C^N\max_{\substack{360N+4\le m\le420N+5\\m\ {\rm even}}}
                                      T_m .                     \tag{3}
$$
Thus the full question already occurs with just the single
Klein square on blocks. The lifts can be restricted further
in the second inequality as described below.

## Calculation in the mother

Both pairs are transitive by the full $S$ return at block
zero. The two block cycles of $H A$ have transports conjugate
to $S E,E^{-1}$ and those of $H Z$ to $S D^{-1},D$.
Thus $c(H A)=c(H Z)=c(H)=m+1$ by the prefix conditions.
In particular no further cycle test is needed.

Commutation of $A,Z$ at block zero says
$E X^{-1}=X^{-1}D X$, hence the numerical equation of (2).
Use the [labelled block test](imprimitive-registrations-in-the-klein-square-mother.md#a-system-of-equations-over-the-symmetric-group)
with identity at block zero and $X$ on the other three.
The normalized labels there are precisely one label $x_i$
per arrow of $X$. As labelled permutations the equation reads
$X E=D X^2$, with all coefficients bare. Reading labels along
each path gives exactly the group in (2). In particular the
equivalence holds in nonabelian targets.

The block image of $H,A$ is $A_4$, since the conjugates of
the double transposition by the three-cycle generate the
Klein group. In the stabilizer of block zero, the action on
that block contains $S$ and $E$. For $E$ follow the sequence
$A,H,A,H,A$ from zero. It visits $1,2,3,1,0$. Now $H^3$
is supported on block zero alone, with transport $S^3$. Its
conjugates by the block stabilizer generate all permutations
on that block alone. Indeed $S^3$ is odd, and its commutator
with a transposition of successive sites of an $S^3$ cycle is
a three-cycle. Conjugating gives all three-cycles, hence the
alternating group, and oddness supplies the rest. Conjugate
to the other blocks. This proves $\langle H,A\rangle=G_m$.

The centralizer in the full symmetric group on $4m$ points
is trivial, since it must preserve each individual block support
of a symmetric factor and commute with that factor there.
For two different $X$, choose a word of $P$ mapping to the
first image of $z$. Its inverse times $z$ distinguishes the
kernels. These kernels are precisely the normal cores of the
index-$4m$ point stabilizers. In particular the actions are
pairwise nonisomorphic. The square comparison gives the first
inequality of (3).

## Keeping a full image on the fixed pair

Use the [universal short-cycle matching](an-involution-and-short-cycles-in-the-universal-twisted-square.md).
In its notation take $E$ to be the old $Z$, $D^{-1}$ the old
$Y$ and $X=B E$. They satisfy (2) with $E,D^{-1}$ both prefixes
of a full order $C$. The reversal $S=C^{-1}$ gives the desired
prefix convention. The input sizes are $360N\le n<420N$ and
there are at least two $B$-fixed sites $p,p'$ on distinct
$E$ triples among the constructed outputs, by the
[fixed site argument](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md#forcing-the-symmetric-group-with-four-or-five-new-names).

Insert four new sites just after $p$ in both $E$ and $C$.
When $n$ is odd also insert one site just after $p'$ in both.
Extend $D,B$ by fixed sites. This time the optional insertion
fixes the parity of the **degree**. Now $m=n+4$ or $n+5$
is even. The two prefix conditions are preserved by the
consecutive insertions. Indeed the old noncrossing blocks
retain their order, with new points added next to one member
of an old block in $E$ and as singletons for $D^{-1}$.
The matching equations are unchanged, since extending $E$
amounts to multiplying on the right by cycles of $B$-fixed
points. In particular $E B E^{-1}$ stays the same with the new
points fixed. In the old signed presentation only the images
under $E$ of sites moved by $B$ enter. Thus the word group is
unchanged as well. The inverse recovers $B=X E^{-1}$ and erases
the new sites. Specifying their locations costs polynomially many
choices. All older recovery losses are at most exponential.

It remains to check generation by $S,E$ alone, without $D$.
The permutation $E^{36}$ is a single seven-cycle. Its support
$T$ consists of five consecutive points of $C$, starting at $p$,
and two others. Any invariant block system with blocks of size
at least two must be fixed blockwise by this seven-cycle.
Otherwise it moves at least fourteen points. Hence the support
is in a single block. That block meets its translate by $C$
and therefore contains the whole $C$ orbit. This proves
primitivity.

For clarity one can obtain the alternating group directly.
The supports $T,C^4 T$ overlap in one to three sites. Indeed
the five consecutive sites give one step of size four. In
the graph of steps of size four on $T$, the
original run meets at least four distinct path components,
since a path of at most six steps cannot join two of those
first four points modulo $m\ge32$. The graph has no cycle
since a full step-four orbit has at least eight points.
Thus there are at most three edges.

Two seven-cycles $\alpha,\beta$ with this overlap generate a
three-cycle. For one common point take their commutator. With
at least two common points replace each cycle by the power
sending the first common point to the second. If the overlap
is two, $\alpha\beta\alpha\beta^2$ has a single three-cycle
and no other cycle of length divisible by three. For three
common points, write $i,j$ for the positions of the third,
counting from position zero at the first. The following tiny
multiplication table gives powers $r,s$ such that the commutator
of $\alpha^r,\beta^s$ has that same property.
$$
\begin{array}{c|c}
 (i,j)&(r,s)\\ \hline
 (4,4)&(1,1)\\
 \{2,5\}\times\{3,6\}\ \text{or}\quad
 \{3,6\}\times\{2,5\}&(2,3)\\
 \text{other pairs in }\{2,3,4,5,6\}^2 &(2,2)
\end{array}
$$
The table uses just two lists starting with $0,1$ and sharing
one other name at the indicated positions, with all remaining
names distinct. A power isolates the three-cycle.

Finally, take all conjugates of this three-cycle in
$\langle C,E\rangle$. Their support components form an
invariant partition, hence a single component. The generated
group contains the alternating group on a connected union
of triples. Indeed two triples meeting in two sites generate
the alternating group on their four sites, by conjugating
one three-cycle by powers of the other. When a new triple
meets the existing set at one site, move the shared site
within the set by conjugation. The resulting two triples
meet in two sites. Thus one can always enlarge by successive
three-cycles meeting the old set twice, which together with
its alternating group generate the enlarged alternating
group. Since $S$ is odd this gives $S_m$.

There are at most exponentially many prescribed pairs up to
naming, by noncrossing on the fixed cycle. With the size and
recovery estimates this proves the second inequality in (3).

[Checks of the block words, generation table, prefixes and simultaneous lifts](verify_one_square_full_wreath.py)
