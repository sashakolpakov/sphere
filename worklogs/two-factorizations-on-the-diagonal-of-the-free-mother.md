# Two factorizations on the diagonal of the free mother

Use the [free mother and its eight returns](eight-returns-without-full-cycles-in-the-free-mother.md)
$$
 \Gamma=\langle a,b,c,d,e,f\mid a=e c^{-1} f b^{-1}d\rangle,
 \qquad a,c,ba,bc,d,f,fe,ed.
$$
Products of permutations act rightmost first. Put $c(P)$ for cycle
count, $|P|=n-c(P)$ and $o(\ldots)$ for the number of joint orbits
of a list. A prefix $A\le R$ satisfies $|A|+|R^{-1}A|=|R|$.
Write $G$ for a point stabilizer modulo all the based first returns.

## A test with a single free permutation

Fix $A,B\le R$ on $n$ names. Choose a permutation $D$ with
$\langle D,R\rangle$ transitive. Set
$$
 \begin{aligned}
 F&=D^{-1} A D,& J&=R^{-1}D R,& T&=R^{-1} B,\\
 F'&=D^{-1} A R^{-1}D,& J'&=D^{-1}R D R^{-1} D,\\
 U&=F J T=F' J' B.
 \end{aligned}                                                   \tag{1}
$$
The homomorphism to the symmetric group is
$$
 (a,b,c,d,e,f)=(F,D^{-1}R^{-1}D,D^{-1}B D,D^{-1},U D,D^{-1}).
$$
Indeed $ed=U$ and the mother relation is exactly (1). These
coordinates allow arbitrary $R$, including a system of many
separate cycles. They impose $f=d$ on the action. We will derive
the same equality on Schreier labels.

Set
$$
 r=c(R),\quad o=o(D,U),\quad t=o(F,J,T),\quad t'=o(F',J',B).
$$
If $G$ has no nonzero additive character over a field, then
$$
 \begin{aligned}
 c(D)+c(U)&=n+o,\\
 t+t'&=r+o,\qquad |B|-|A|=t-t',\\
 c(F)+c(J)+c(T)+c(U)&=2n+2t,\\
 c(F')+c(J')+c(B)+c(U)&=2n+2t'.
 \end{aligned}                                                   \tag{2}
$$
In particular when $R$ is full and $(D,U)$ transitive the two
prefixes must have equal length.

When (2) holds, take letters $z_i$ constant on $T$ cycles.
Make the bipartite graph on the $R$ cycles and $(F,J,T)$ orbits,
with an edge per $T$ cycle between its two containing parts.
Pin $z=1$ on any spanning tree. Then $G$ has exactly the presentation
$$
       h_i=z_i z_{R^{-1}i}^{-1} z_{R^{-1}D i},\qquad
       h_i=h_{F i}\quad\text{for all }i,                         \tag{3}
$$
where $h_i$ are abbreviations. This uses
$$
                |B|+1-t=|A|+1-t'
$$
unfixed letters and at most $|A|$ relations. Thus the return
test depends only on equalities of short words in the remaining
letters, even when the permutation cycles have unrestricted length.

## Derivation

Use arrow labels multiplying in traversal order. For a permutation
with all cycle products one, the labels have the form
$z_i^{-1} z_{P i}$, with independent left normalizations per cycle.
Call such a permutation pure. In the Schreier calculation coordinate
changes at the names act on the labels by $x_{ij}\mapsto
k_i^{-1}x_{ij}k_j$, with the base value fixed at one.

First, $A,R^{-1}A$ must be pure by the first and third returns
conjugated by $d^{-1}$. Their incidence graph on each $R$ cycle
is a tree by prefix equality. Their labels therefore come from a
common potential there. Indeed omitting one arrow from each cycle
leaves a connected graph with exactly the size of a tree and the
omitted values are forced. The same holds for $B,R^{-1}B$ and
the two potentials agree up to left constants because both give
the same labels on $R$. Thus $A,B,R$ can all be made bare, with
one residual coordinate change on each $R$ cycle.

The equality on cycle counts for $(D,U)$ follows from
[(5) of the eight-return calculation](eight-returns-without-full-cycles-in-the-free-mother.md#what-the-return-count-forces)
since the two triple orbit counts are $r,o$ and the first four
returns have $2n+2r$ cycles in total. The binary proof there
works over any field. Use oriented rows $z-Mz,z-Nz$ and take
the *difference* of the two sums on each joint orbit. The
coefficients in a dependency among these dependencies are then
constant up to the fixed signs on the three types, just as in
the binary calculation.

Consequently $(d,U)$ has an incidence forest. Temporarily
make both bare, as above. The returns of $f$ and $ef$ then
impose cycle products on the remaining $f$ labels along $d$
and $U$ respectively, because $f=d$ numerically and $ef$ is
conjugate to $fe$. Removing leaves of the forest kills every
one of these labels. Thus $f=d$ in all coordinates even on
labels. Conversely under this equality we need only purity of
$D$ and $U$. We can eliminate $U$ by (1) as an equality of
labelled permutations.

After purity of $D$, there are $|D|$ additive parameters, with
$r-1$ residual coordinate changes acting freely by transitivity.
There are $c(U)=|D|+o$ remaining equations. In each factorization
all three factors are pure. For $J'$ use its expression as a
conjugate of $D$ by $D^{-1}R$. Thus summing the equations over
each joint orbit of either triple gives zero. The two resulting
sets of dependencies have joint rank $t+t'-1$. Indeed both
partitions coarsen the $U$ cycles and together they connect
all names, since the combined generators contain $T,B$ and
$J$, hence $R,D$. It follows that $t+t'\le r+o$.

The product cycle inequality for three factors gives
$$
  2n+r+o+|B|-|A|\le 2n+2t,\qquad
  2n+r+o+|A|-|B|\le 2n+2t'.
$$
These left sides are precisely the two cycle sums of (2).
Addition now forces equality in both inequalities.

### Why equality gives potentials over every group

Here is a direct word argument for the cycle inequality and
its equality case. Take any list of pure permutations with
product the identity on labels too. Work on a joint orbit of
size $m$. Expand each permutation into a shortest product of
transpositions within its cycles, labelling each transposition
by increments of that permutation's own potential. This uses
one free parameter and its inverse per interchange before
imposing the product, and preserves the labelled product.

The transpositions form a connected graph on the $m$ names.
Pin the $m-1$ labels of a spanning tree by coordinate changes.
Make a second graph on the $m$ paths through the product,
joining two paths at their interchange whenever its label
is **outside** the tree. This graph is connected. For any cut
of the paths the interchanges across the cut have even degree
at every original name since the occupancy by the selected
paths returns to its initial value. A cut using only tree
edges would therefore use no interchanges, impossible for a
proper nonempty cut by transitivity. Hence at least $2m-2$
transpositions are needed. Applied to the three factors and
the inverse product this is exactly the cycle inequality.

At equality the second graph is a tree. The product equations
at its leaves successively kill the other labels, so all the
original permutations have a common potential. Conversely
such a potential always satisfies the product equations.

### Eliminating $D$ labels

Apply this argument to $F,J,T,U^{-1}$. Write $x_i$ for the label
of the arrow $i\to D i$. A common potential $z$ is constant on
$T$ cycles because $T$ is bare. The $J$ condition is
$$
                     x_i=z_{R^{-1}i}^{-1} z_{R^{-1}D i},
$$
which also implies purity of $D$. The $F$ condition is
$x_i x_{F i}^{-1}=z_i^{-1} z_{F i}$, giving (3). These
substitutions are reversible, with one left constant on each
of the $t$ parts. The residual changes on the $r$ parts multiply
the $z_i$ on the right. The graph in (3) is connected since
$R,J$ already generate a transitive action. Pinning its tree
removes exactly the two sets of freedoms, fixing the base
coordinate change at one. Indeed solve successively for the
left and right multipliers along the tree from that base.
There are $c(T)-r-t+1=|B|-t+1$ free letters. This normalization
also works for the nonabelian presentation, since the potentials
are recovered by multiplying along paths with the indicated
tree normalization.

## Size and universality

For $R$ a prescribed full cycle let $b_n$ count named triples
$(A,B,D)$ passing (2) and (3), where passing (3) means that
its group is trivial. All coordinates can be read from the
action, and an isomorphism must centralize $R$. Hence
$$
                         b_n\le384 n S_{16n}.
$$
In the other direction take any passing solution
$K^2=Y K Z$ of the [universal twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md)
on prefixes $Y,Z\le C$. Use
$$
 R=C^{-1},\quad A=Y^{-1},\quad B=R^{-1} Z^{-1} R,\quad D=K R .
$$
These are prefixes as required and $U=1$ numerically since
$D U=A K^2 R B=K R$. Thus $(D,U)$ has an incidence forest,
and the argument equating $d,f$ applies directly. Making
$A,B,R$ bare, purity on $U$ forces the same twisted square
on labels. With $k_i$ the labels of $K$ this gives
$k_i k_{K i}=k_{Z i}$, which kills every label by hypothesis.
This gives an injection for each fixed prefix pair. The
universal estimate therefore gives an absolute $L$ with
$$
             S_N\le L^N\max_{360N\le n<420N} b_n .
$$

[Checks against the eight returns, including noncommuting labels](verify_diagonal_factorizations.py)
