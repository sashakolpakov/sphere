# Distinct normal cores on seventy-two fixed blocks of the flag mother

Take the [flag mother](mother-group-permutation-coordinates.md)
$\Gamma=A_4*_{C_3}S_3$ and the index-24 colour kernel $F$.
Use the [four-edge graph](six-words-at-index-forty-eight-in-the-flag-mother.md#the-fixed-subgroup-and-its-basis)
for $F$. Its four matching rows go from black to white. The quotient
$\Gamma/F=S_4$ permutes the rows, with odd permutations also
exchanging shores. Compose permutations rightmost first.

For $m\ge7$ coprime to six put $L=(0\,1\,\ldots\,m-1)$ and
take all triples $Y,Z,D$ on these names satisfying
$$
\begin{gathered}
 Y,Z\preceq L,\qquad \langle Y,Z\rangle=A_m,\qquad
 Z^2=(0\,2\,1),\\
 Y\text{ contains }(0\,1)\text{ and a five-cycle},\\
 D^2=YDZ,\qquad \langle x_i\mid x_i x_{Di}=x_{Zi}\rangle=1 .
\end{gathered}                                                   \tag{1}
$$
Here $\preceq$ means prefix in transposition length. Let $h_m$ be
the number of these triples, zero outside the given degrees.

**Theorem.** Each triple gives a subgroup of index $72m$ in
$\Gamma$ satisfying the first-return normal-generation test.
The subgroups have pairwise distinct normal cores in **$\Gamma$**.
All coset images are the same permutation group
$$
                         A_m^{72}\rtimes J,
        \qquad J\le S_{72},\qquad |J|=2592.                      \tag{2}
$$
In fact, for any $k$ distinct triples at this $m$, the action of
$\Gamma$ on the disjoint union has image
$$
                         A_m^{72k}\rtimes J
$$
with the same $J$ acting diagonally. The unmarked outputs are
pairwise non-isomorphic and have trivial automorphism group. For
an absolute constant $K$ and $N\ge3$,
$$
 \boxed{\quad h_m\le S_{6m},\qquad
     S_N\le K^N\max_{360N+4\le m<420N+7}h_m.\quad}                \tag{3}
$$
The second bound also holds, with a change of constant, for the
maximum at fixed $Y,Z$ at each $m$.

## Three blocks of the free subgroup

Use the [cyclic three-block table](a-twisted-square-in-the-three-block-mother-action.md#cyclic-generator-of-order-three).
On blocks $b,c,e$ of size $m$ let $s_{uv}$ exchange $u,v$ without
changing names. Put
$$
 T=L_b s_{ce},\qquad U=L_e s_{bc},\qquad
 B=DZ^{-1},\qquad C=Y^{-1}D .
$$
The three arrows of $p$ on $b\to c\to e\to b$ have transports
$B,C,D^{-1}$ respectively. Take matching rows
$$
                  (M_0,M_1,M_2,M_3)=(1,T^{-1},U^{-1},p).
$$
Since $CB=D$, we have $p^3=1$, $Z=B^{-1}CB$ and $Y=CBC^{-1}$.
Thus the three transports uniquely specify the triple. The
first two free generators have fixed solvable image
$C_m^3\rtimes S_3$. Indeed $T^2,U^2$ isolate the squares of
the two clocks, hence the clocks as $m$ is odd. This supplies
the pure block exchanges and all three clocks.
The cited table computes the first-return quotient of the
stabilizer as the last presentation of (1).

All transports are even by (1) and the sign of the square equation.
Here are common words giving a whole simple factor **with the same
values for every triple**. Both $x=s_{bc}p$ and $u=s_{be}p s_{bc}$
fix block $b$ setwise, with transports $B,C$ there. Thus $w=x^{-1}ux$
acts on that block as $Z$. For $v=L_b$ the word
$$
            w^{-2}v w^2v^{-1}
$$
is supported on $b$, where it is
$(0\,1\,2)L(0\,1\,2)^{-1}L^{-1}=(0\,1\,3)$.
Its clock translates have connected supports and generate $A_m$.
Indeed a triple meeting a set already supporting its alternating
group in two letters adjoins the third. If it meets in one letter,
conjugating by the old group supplies triples meeting in the two
new letters, giving the same conclusion by successive additions.
The pure exchanges supply all three factors. Hence the full
$F$ image is $W=A_m^3\rtimes S_3$.

Two equal $F$ kernels would give an isomorphism fixing all these
common words. It fixes $W$ pointwise, since they include the three
simple factors and pure exchanges. Thus the two triples coincide.

## Recovering row names intrinsically

The six two-edge loops have images $M_i^{-1}M_j$ up to inversion
and conjugation. The same holds after exchanging shores. In $W$
the base $A_m^3$ is characteristic, being the last nontrivial
term of the derived series. Its three simple factors are permuted
under any isomorphism. Two loops, for $03$ and $12$, induce
three-cycles on the factors. The other four induce transpositions.
For a transposition take the order of its conjugation action on
the unique fixed factor. This is the order of the transport on that
block, since $A_m$ has trivial centre. The list is
$$
 \begin{array}{c|cccc}
      ij & 01&02&13&23\\ \hline
      \text{order} &m&m& |Z| & |Y|
 \end{array}
$$
because $Tp$ fixes $c$ with transport $C$ and $Up$ fixes $b$
with transport $B$. Here $|Z|$ is 3 or 6 and $|Y|$ is divisible
by 10. These and the odd $m\ge7$ are distinct. The two edges of
order $m$ locate row 0, and the other two distinguish rows 1,2,3.
Hence no nonidentity row permutation can transport one $F$ kernel
to another, including to itself.

This also proves the unmarked claim. The colours propagate from
one chamber and the shores from one vertex of the connected
bipartite graph. Once the rows are named, a shore exchange would
conjugate $(T,U,p)$ to the respective inverses of the target
triple. The unique long cycles of $T,U$ force the conjugator to
preserve $b,e$, hence also $c$. It cannot reverse the block
cycle of $p$. A shore-preserving isomorphism forces equal $F$
kernels, and an automorphism then centralizes $A_m^3$ on the
three natural blocks, so is trivial. This proves the first
inequality of (3).

## The fixed block quotient

Induce the three blocks from $F$ to $\Gamma$. This gives $24$
sets of three, permuted regularly on the first coordinate by
$S_4$. Call the resulting fixed group on 72 blocks $J$, and write
$N_0$ for the kernel in $\Gamma$. On one set of three the
matching rows are
$$
      (1,s,t,r),\qquad s=(c\,e),\quad t=(b\,c),\quad r=ts.
$$
The 24 maps from $F$ to $S_3$ have exactly three distinct kernels.
Indeed the sign remembers the split $03|12$. Its stabilizer has
order eight, generated by $(1\,2),(0\,3),(0\,1)(2\,3)$.
For each of these changes invert the rows if odd, then multiply
all rows on the left by the inverse of the new row zero.
The resulting three nonidentity entries are respectively
$$
       (t,s,r^{-1}),\qquad (rs,rt,r),\qquad (s,sr,st).
$$
In each case the first two are different transpositions and
the third is the second times the first. They are simultaneously
conjugate to $(s,t,r)$. Thus the three splits give the three kernels.

The joint sign image is the order-four even-sum subspace, as a
two-edge loop has negative signs for exactly the two splits that
separate its colours. The joint image of $[F,F]$ in $C_3^3$
projects onto every coordinate. Conjugating by a sign vector
positive only on one chosen coordinate and multiplying by the
original vector isolates twice that coordinate. Thus the joint
image contains all $3^3$ translations, and $|J|=24\cdot4\cdot27$.

## Independence in the full mother

For $k$ triples and every colour reading we have $24k$ maps
$\phi:F\to W$ with distinct kernels, by the order test and the
common words. Each maps $N_0$ onto $A_m^3$. Indeed $N_0$ kills
the permutation of the three blocks, while $F/N_0$ is solvable
and $A_m^3$ is perfect.

Consider all $72k$ simple projections of these restrictions to
$N_0$. Within one reading the three kernels are distinct and are
one $F$-orbit under conjugation. If two readings shared a projection
kernel, their three-element orbits would coincide. The intersections
of these three kernels would coincide as well, so the two maps
would have equal kernel on $N_0$. For each map $\phi$ one recovers
its kernel on $F$ by
$$
   \ker\phi=\{f\in F:[f,N_0]\subseteq\ker(\phi|_{N_0})\},
$$
since the centralizer of $A_m^3$ in $W$ is trivial. This contradicts
distinctness on $F$.

A subdirect product of nonabelian simple groups with distinct
projection kernels is the whole product. Indeed, induct on the
number of factors. If the kernel of projection onto all but the
last maps trivially to the last, the last map factors through a
product of the earlier simple groups. Exactly one of its commuting
normal factors can surject, repeating a kernel. Otherwise the kernel
maps onto the whole last factor. This proves the assertion.

Consequently the image on $N_0$ is $A_m^{72k}$. Choose the same
coset transversal of $F$ for every triple. All internal transports
are even, since the induced transitions use elements of $F$ in
the three-block representation. The action on blocks is the
diagonal $J$. Having the entire base therefore gives the stated
semidirect product. In particular different triples have different
kernels on $\Gamma$. These are exactly the normal cores of their
point stabilizers.

## Getting the prescribed coefficients

Use the [connected extensions](short_connected_wreath_six.md#starting-inputs)
through the last single lengthening, writing $(Y,Z,D)$ for
$(T,F,S)$ there. The coefficient pair is transitive with
$c(Y)+c(Z)+c(Y^{-1}Z)=n+2$ at the current degree $n$.
Choose a [common clock](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions)
for $Y,Z$ directly. At the last extension let $i,a=Di$ be the
two sites fixed by $Z$ and put $t=Da$. On three new sites $j,k,l$
the extension replaces $D$ by $D(j\,k\,l)$ and $Z$ by $Z(a\,k\,j)$.
It inserts $l$ just after $t$ in $Y$ and adds $(j\,k)$.
In the clock insert $l$ just after $t$ and then $k,j$ immediately
before $a$. For $Y$ the new pair is consecutive and the active
insertion is next to its neighbour. For $Z$ a singleton becomes
a consecutive triple and $l$ is fixed. This preserves both prefix
tests. Number from $k$, so $k,j,a$ become $0,1,2$. Now
$Z^2=(0\,2\,1)$.

The extension proof gives a five-cycle of $Y$, even signs and
transitivity. The translates of $\{0,1,2\}$ by $\langle Y,Z\rangle$
are connected by overlaps, since the set meets each generator
translate and their union over the group is all sites. Thus the
conjugates of $Z^2$ generate $A_m$. All other steps, including the
presentation-preserving changes and their inverse with a bounded
number of marks, are unchanged by this choice of clock. The
[reverse count](short_connected_wreath_six.md#counting-back)
gives the second inequality in (3), and the two prefix choices
cost at most $16^m$ in taking the maximum at fixed coefficients.

[Permutation, free-word and GAP checks](verify_three_block_cores.py).
