# Dual equations for the commuting registers

Work in the mother group
$$
 \Gamma=\langle r,s,v\mid sv=vs\rangle,\qquad
 h=v s^{-1},\quad H=v r s,\quad K=H r .
$$
Products act rightmost first. Use the same letters for permutations
on $m$ names. Suppose $r$ is a full cycle and
$$
                       c(H)+c(r)+c(K)=m+2.                         \tag{1}
$$
These are the hypotheses of the [commuting registers](commuting-permutations-and-a-tree-in-the-free-mother.md).

Fix a name $o$, write $U=\operatorname{Stab}_\Gamma(o)$ and put
$$
 N=\left\langle
 U\cap a^{-1}\langle w\rangle a:
 w\in\{r,H,K,h\},\ a\in\Gamma
 \right\rangle.
$$
This subgroup is normal in $U$. Equivalently take all
$a^{-1}w^{\ell}a$ with $\ell$ the cycle length of $w$ at $a o$.
The access words $a$ are arbitrary.

For a permutation $p$ let $G(p)$ have generators $x_i$ and relations
$$
   x_i x_{p i}=x_{p s i}x_{v i},\qquad
   \prod_{i\in L}^{\longrightarrow} x_i x_{p i}=1
                      \quad(L\text{ a cycle of }h),               \tag{2}
$$
in forward cycle order. There are group isomorphisms
$$
         G(vr)\ \simeq\ U/N\ \simeq\ G(s^{-1}r^{-1}).              \tag{3}
$$
The left presentation is equation (4) and the $h$ products of the
commuting registers. It reduces to one generator
per $K$ cycle there. In particular the two systems in (3) have the
same solution counts in every finite group and identical abelian
invariant factors.

## Based arrow labels

Let $B$ be any group. Label an arrow $i\to g i$ by $b_i(g)\in B$
and transport a fibre coordinate $z$ to $z b_i(g)$. Labels multiply
in traversal order, so
$$
             b_i(g f)=b_i(f)b_{f i}(g).
$$
Labels on $r,s,v$ extend to $\Gamma$ exactly when the two readings
of $sv=vs$ agree at every name. A change of fibre coordinates acts by
$b_i(g)\mapsto d_i^{-1} b_i(g)d_{g i}$, with $d_o=1$.

Require identity products along all cycles of $r,H,K,h$. The
resulting labels up to these based changes are in bijection with
homomorphisms $U/N\to B$. The forward map on $u\in U$ is
$$
                          u\longmapsto b_o(u)^{-1}.                 \tag{4}
$$
The inverse is needed because of traversal order. For the reverse
map choose $a_i o=i$, $a_o=1$, and from a homomorphism $\phi$ use
$$
                   b_i(g)=\phi(a_{g i}^{-1} g a_i)^{-1}.           \tag{5}
$$
Here and below evaluate $\phi$ on the class modulo $N$. Products in
(5) cancel their intermediate access words. A cycle at $i$ uses
precisely a based return, and changing the access words only changes
fibre coordinates. In fact any labeling can be put into (5) by
making the labels along $a_i$ from $o$ all one, using
$d_i=b_o(a_i)^{-1}$. The identity cycle products and (4) are
preserved by all based changes.

## Fixing the two permutations

Every based class has exactly one representative in which all
$r$ and $H$ arrows carry the identity. Here is a direct verification.
Choose $R_i,P_i$ in $B$ with
$$
 b_i(r)=R_i^{-1} R_{r i},\qquad b_i(H)=P_i^{-1} P_{H i},
$$
by the identity cycle products. Form a connected bipartite graph on
the $r$ cycles and $H$ cycles, with one edge $i$ between its two
cycles. Give this edge the label $R_i P_i^{-1}$ from the $r$ side
to the $H$ side. The walks taking edge $r i$ forwards and $K i$
backwards, continuing at $K i$, have identity products. Indeed each
such step has label $R_i b_i(K) R_{K i}^{-1}$.

There are $m$ edges, $c(r)+c(H)$ vertices and $c(K)$ walks. Each
edge occurs once in each direction. The graph on walks joining the
two occurrences of each edge is connected since $K,r$ are transitive
together. More explicitly, the two walk indices for edge $j$ are
the $K$ cycles of $r^{-1}j$ and $j$. Take a spanning tree on the
original vertices. Its complementary edges still connect the walks.
Otherwise the nonempty cut of a set of walks uses only tree edges,
and the cut has even degree at each original vertex by summing
closed walks modulo two. This is impossible in a tree. By (1) the
complement is therefore a tree on the walks.

Multiply all $R_i$ in each $r$ cycle and all $P_i$ in each $H$ cycle
on the left by suitable constants to make the first tree labels one.
Walk identities persist, and leaves of the second tree force all
remaining labels one. Thus $R_i=P_i$ everywhere. Their common left
factor can normalize $R_o=1$, and taking $d_i=R_i^{-1}$ kills both
arrow families. Uniqueness follows from transitivity of $r,H$ and
$d_o=1$.

Write $q=s^{-1}r^{-1}$. In this representative the entire assignment
has the form
$$
              b_i(r)=1,\qquad b_i(s)=x_i^{-1},\qquad
              b_i(v)=x_{q i}.                                     \tag{6}
$$
Indeed $H=vrs$ forces the third formula. The two readings of the
commutation relation are $x_{q i}x_{v i}^{-1}$ and
$x_i^{-1} x_{q s i}$, so their equality gives (2) for $p=q$.
Also $b_i(h)=x_{s^{-1}i}x_{q s^{-1}i}$, and $s$ permutes the
$h$ cycles preserving forward order. This gives exactly the other
relations of (2). The $K$ labels are already one.

Explicitly (4) applied to the universal labels (6) maps
$U/N\to G(q)$. For its inverse, take $a_i$ along any path from $o$
to $i$ using $r^{\pm1},H^{\pm1}$. In (5) with $B=U/N$ and the
identity homomorphism, the two arrow families $r,H$ are already
trivial. Hence
$$
                 x_i\longmapsto [a_{s i}^{-1}s a_i]\in U/N          \tag{7}
$$
is inverse to (4). Composing in either order gives the identity
by the access path cancellation in (5) and the trivial labels on
all the chosen paths in (6).

## Exchanging the two systems

The automorphism $\alpha$ of $\Gamma$ fixes $s,v$ and sends
$$
                       r\longmapsto r'=r^{-1}v^{-1}s^{-1}.
$$
Its inverse sends $r$ to $v^{-1}s^{-1}r^{-1}$. Directly
$$
   r'=s H^{-1}s^{-1},\qquad H'=\alpha(H)=v r^{-1}v^{-1},\qquad
   K'=\alpha(K)=H' K^{-1}(H')^{-1},\qquad \alpha(h)=h.
$$
Thus the action precomposed by $\alpha$ still satisfies (1).
In the normalization argument only joint transitivity of the two
permutations is needed. Here $H'$ is full, so $H',r'$ are transitive
together.

In the new action the based groups are $U'=\alpha^{-1}U$ and
$N'=\alpha^{-1}N$ by the conjugate cyclic subgroup formulas.
Now $s^{-1}(r')^{-1}=v r$. Applying (6) and (7) in this new action
and then $\alpha:U'/N'\to U/N$ proves the left isomorphism of (3).
In particular (7) uses paths in the *new* $r',H'$ graph for the
left system, with each path word evaluated after substitution by
$\alpha$.

## Consequence for lower families

A candidate has $G(vr)=C_2$ exactly when, for every $B$, the only
labels (6) preserving commutation and the $h$ cycle products are
constant $x_i=b$ with $b^2=1$. The converse follows by taking the
universal target $B=G(q)$. Sending all variables to the nonidentity
element of $C_2$ always satisfies (2).

This also tests imprimitive candidates. Suppose a transitive lift to
$d$ sheets above the $m$ names has all first returns of the four
words acting trivially on the fibres. Its transport permutations,
with the product convention above, give a homomorphism from $U/N$
whose image acts transitively on a fibre. Thus $d$ divides
$|G(vr)|$ whenever the latter is finite. In particular a proposed
$C_2$ family admitting such a lift of degree greater than two fails
the group test.

## Several components

Suppose the whole $\Gamma$ action is transitive. For the right
presentation in (3) suppose only that $r,H$ satisfy (1) on each
joint orbit, using the orbit size in place of $m$. The graph on
these orbits with edges $i\to s i$ is connected since $r,H,s$
generate $\Gamma$. Choose an undirected spanning tree of that graph.
Then
$$
        U/N\ \simeq\ G(s^{-1}r^{-1})/
               \langle\!\langle x_i:\ i\to s i
                         \text{ chosen}\rangle\!\rangle.
$$
Indeed the first normalization works separately in each orbit.
The remaining changes of coordinates are one constant per orbit,
with the constant at the base orbit fixed. They make the $s$ labels
on the chosen edges one in exactly one way, by traversal of the
tree. Formula (7) now uses paths along $r,H$ and the chosen
$s$ edges, allowing inverses. For a chosen edge one can use that
edge to extend the access path from the parent orbit to its child.

For the left presentation in (3), suppose instead that $r',H'$
satisfy (1) on each of their joint orbits. The same conclusion
holds with $G(vr)$ and with the $s$ edges of a spanning tree between
these new orbits. Indeed the automorphism fixes $s$. The tree
equations are $x_i=1$ at the starting names of the chosen arrows,
including when an access path uses the arrow in reverse.

## Scope of the cycle hypothesis

The abelian invariant factors of the two **unpinned** presentations
agree even for arbitrary $r$ and commuting $s,v$ without (1).
Write $S,V,R,L$ for pullbacks by $s,v,r,h$, respectively, so that
$(Sx)_i=x_{s i}$ and $L=S^{-1}V$. Let $J$ sum entries on each
$h$ cycle. For $A=RV$ or $A'=R^{-1}S^{-1}$ the additive system is
$$
        M(A)x=0,\quad J(I+A)x=0,\qquad
        M(A)=I-V+(I-S)A.
$$
Use any finite abelian coefficient group $B$. The second equation
says $(I+A)x=(I-L)z$, with $|B|^{c(h)}$ choices of $z$. Then the
first says $(I-L)x=(I-S^{-1})(I-L)z$, or
$x=(I-S^{-1})z+w$ for $Lw=w$. Substituting back and multiplying by
$S$ gives
$$
                  M(A')^{\mathsf T}Vz+(I+SR)Sw=0,
$$
using $Vw=Sw$. As $Sw$ ranges over vectors constant on $h$ cycles
it is uniquely $J^{\mathsf T}u$. Thus pairs $(z,w)$ count the
kernel of the transpose of the stacked system for $A'$. By Smith
form that kernel has $|B|^{c(h)}$ times as many elements as the
original kernel for $A'$. Cancelling gives equal counts for every
finite cyclic $B$, determining all invariant factors.

The group statement needs a hypothesis. On six names numbered
from zero, take $r=(0\,1\,2\,3\,4\,5)$ and give permutations by
their image lists
$$
          s=[0,5,3,2,4,1],\qquad v=[0,3,1,5,4,2].
$$
Here $c(H)+c(K)=5$. Direct substitution in (2) over the symmetric
group on three letters gives 22 assignments for $p=vr$ and 16 for
$p=s^{-1}r^{-1}$. The checker tests all $6^6$ tuples in each system.

[Checks of the two equations and the based maps](verify_dual_commuting_registers.py)
