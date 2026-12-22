# Recovering the conjugator from first returns off the leaves

Use the [bank-exchanging Schreier action](the-two-banks-with-an-involutory-final-return.md)
with $m\ge2$. Fix the full cycle $P$ on $2m$ sites and the two
noncrossing perfect matchings $E,F$. Here $W=P^{-1}F$ and we
seek $U$ with $U F U^{-1}=E$. Require the orbit equalities (1)
there. Write $\beta$ for the binary abelianization dimension of
the presented group. This is zero for the trivial group and one
for $C_2$.

Call a site a leaf if it is fixed by $W$, and write $C$ for the
other sites. Put $v=c(W|_C)$ and let $J$ denote the first return of
$U$ to $C$. At **fixed $J$** the number of $U$ with
$\beta\le b$ is at most
$$
                             K^m b! .                            \tag{1}
$$
Consequently the total at fixed $v$ is at most
$$
                             K_1^m v!\,b!.                       \tag{2}
$$
One may sum over $E,F$ at the same exponential cost. In particular
the cases of interest have an exponential bound for
$v=O(m/\log(2m))$, with no bound on the number of orbits of $U,W$.
The count allows the two conjugated matchings to have different
incidence graphs on the cycles of $W$.

## First returns and terminal names

The $F$ pairs join the $W$ cycles as a tree. Since $m\ge2$, each
has at least one site in $C$. Orient each pair with one such
site first, using the smaller one if both are possible. Its
two outputs under $U$ in this order form some $E$ pair.
Send a bit per $E$ pair indicating the order of those outputs
and use the fixed ordering of the inputs above.
We will recover the correspondence between the two lists of pairs.

For a site $a$ its terminal is the first site in $C$ encountered
starting **at** $a$ and following $U$, if there is one. Write
$t(a)$ for it. Initially $t(a)=a$ is known on $C$. For any
ordered output $(a,b)$ the first input is $J^{-1}t(a)$. Thus
whenever both terminals are known, we recover the entire input
pair, including its order. If that pair has a leaf $x$, the second
input, we can now set $t(x)=t(b)$. Iterate this rule.

For the proof consider a directed graph with one node per input
pair. Draw an arrow for each leaf $x$ from the node whose outputs
include $x$ to the input pair containing $x$. Every node has
indegree zero or one. Each weak component is a rooted tree or
contains one directed cycle with trees growing outwards.
The preceding iteration removes the trees from the tips inwards,
leaving just the cycle nodes. Indeed a leaf gets a recorded
terminal at the step removing its own input pair. This argument
also proves that the decoder finds the remaining sets without
knowing the correspondence.

Each remaining output pair now has one site of unknown terminal.
That site is the leaf on the next node of the same cycle.
If it is the second output, the first terminal still identifies
the input pair immediately. Call such a node right. This identifies
the correspondence at all right nodes, even on cycles consisting
entirely of right nodes. In that last case the leaves themselves
form a whole cycle of $U$ disjoint from $C$.

## Square roots on the remaining nodes

All other remaining output pairs have their unknown terminal on
the first output. Call this set $B$ and let $I$ be the unmatched
input pairs. Each contains exactly one leaf. From an output in
$B$ follow its first site to the input containing it, then as
long as that input is right follow its known second output to
the next input. This gives a **known bijection** $a:B\to I$.
On the cycles it simply skips all right nodes. Put
$$
             X(i)=J(\text{first site of }i),\qquad
             Y(j)=t(\text{second site of }j)
                    \quad(i\in I,\ j\in B).
$$
Both lists are known. If $f:I\to B$ is the missing bijection,
following $U$ from the first site of $i$ gives
$$
                         X=Y f a f .
$$
In particular $Y$ is injective and has the same image as $X$.
Thus $(a f)^2=a Y^{-1}X$ is known. Every choice of its square
root determines $f$.

The number of cycles of $a f$ is the number of original directed
cycles with at least one nonright node. We next show it is at
most $\beta$.

## Binary bound on the number of cycles

Use equation (3) of the bank comparison in binary form *before*
pinning the orbit constants. Restrict to values zero on all $W$
cycles meeting $C$. The remaining columns, indexed by the leaves,
are exactly the binary incidence columns of the directed graph
above. A leaf occurs once in its input row and once in its output
row. The kernel therefore has dimension the number of directed
cycles, by the degree condition on the graph.

The full solution space modulo constants on the $U,W$ orbits
has dimension $\beta$. The orbit constants in the restricted
space are precisely those on $U$ cycles entirely in the leaves,
since $W$ fixes those sites. These are exactly the directed
cycles consisting entirely of right nodes, one for each such
orbit. Subtracting proves $c(a f)\le\beta$.

## Counting

Squaring an odd cycle leaves one cycle with a unique root on that
support. Each even cycle of the root pairs two equal-length cycles
of the square. Mark which cycles to pair, and designate one in
each pair as first. The pairing between the marked lists has
at most $b!$ choices. Interleaving two matched cycles of length
$l$ takes just one offset among $l$. Marks and offsets together
cost $O(m)$ bits. This proves (1).

The rotations $J,W|_C$ form a plane pair on each joint orbit.
Indeed start with $U,W$, using the plane equality
$c(U)+c(W)+c(U W^{-1})=2m+2o$ from the bank comparison.
Deleting a fixed site of $W$ by first return simply bypasses
that site in the other two permutations if it is moved by $U$.
If it is fixed in both, delete the singleton orbit. Both moves
preserve the equality. Thus the two-tree recording used in the
bank comparison gives at most exponential choices of this pair
up to simultaneous naming. Naming $W|_C$ costs at most its
centralizer order, at most $2^{2m}v!$ by permuting cycles
and giving offsets. This proves (2).

[Checks of reconstruction and the residual square](verify_leaf_conjugator.py)
