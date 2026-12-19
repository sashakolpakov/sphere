# Minimal transports in the two-involution mother

Take [the mother](two-free-involutions-and-one-shift-in-the-mother.md)
$$
        \Pi=C_2*\mathbb Z*C_2,\qquad x,t,y,
        \qquad w_{ij}=x^i t y^j\quad(0\le i,j\le1)
$$
with words run left to right. Use the passing actions with the two
transitive plane pairs specified there. Thus the table is
$1,a,u,Du$ with $x,t,y$ acting by $a,u,D$ and $a,D$ fixed-point-free.
A pass has all four triple charts transitive and plane by the
[binary cofactor argument](one-common-fixed-site-in-the-double-star-test.md#finding-the-sites-by-a-binary-cofactor).

## What the block quotient remembers

Consider a preserved partition into $p$ blocks of size $d\ge2$.
For each word $w$, put
$$
      \delta_w=d c(\bar w)-c(w).
$$
The bar means the induced permutation of the blocks. Each block
cycle of $\bar w$ contributes the transposition length of the
permutation on one fibre after going once around that cycle.
Let $f$ be the number of fixed blocks of $x$. Then $y$ has the
same number of fixed blocks, and
$$
 \delta_{00}=\delta_{11},\qquad \delta_{01}=\delta_{10},\qquad
 \delta_{00}+\delta_{10}=2d-2-d f/2 .                            \tag{1}
$$
In particular $f\le 3$. It has the parity of $p$ and vanishes for
odd $d$.

Indeed each fine triple has three cycle counts summing to $pd+2$.
The induced triple is transitive and its sum is at least $p+2/d$,
at most $p+2$, and congruent to $p$ modulo two. Thus every quotient
triple is plane as well. Subtract the fine sum from $d$ times the
coarse sum. For the two triples containing $x$ the deficits of the
two incident words plus $\delta_x$ sum to $2d-2$. The same holds
for the other pair of triples with $\delta_y$. Now $\delta_x=df/2$
by freeness upstairs, and similarly for $y$. Adding the equations
in each pair and then subtracting proves (1).

The quotient table itself passes, allowing the singleton returns of
$x,y$ downstairs. In the free three-generator calculation let $H$
and $K$ stabilize a fine site and its block. Fine returns are powers
of coarse returns with the same access paths. Hence the coarse normal
closure contains $H$. It also contains $K\cap\langle x,t\rangle$
by plane elimination on the quotient pair. These two subgroups
generate $K$, since $\langle x,t\rangle$ is transitive even on the
fine sites and thus its block stabilizer is transitive inside the
block.

## Length after choosing a tree

Take a fixed passing coarse action with $f=0$. Its undirected
Schreier graph uses one edge per involution pair and one per $t$
arrow, keeping distinct parallel edges. Choose a spanning tree.
Number the sheets in the other blocks by this tree from one root
block. Thus tree edges have identity transport and the $p+1$
remaining permutations determine the lift up to simultaneous
renaming. This describes classes over the fixed named quotient.

Put $b_x,b_y$ equal to the total transposition lengths on the
respective involution edges, $s$ that on $t$ arrows and
$e=b_x+b_y+s-(d-1)$. Connectivity implies $e\ge 0$ since the
transpositions must connect the $d$ sheets. In a pass, transitivity
of each of $(x,t),(y,t)$ separately gives
$$
                     b_x\le e,\qquad b_y\le e .
$$
For example the transpositions in $t,y$ alone must still connect
all the sheet names. In all four families together every $t$ arrow
occurs four times and each involution edge four times (once per
direction in two families). Formula (1) gives the following exact
loss in the triangle inequalities for cycle products,
$$
  \sum_{i,j}\sum_{C\text{ cycle of }\bar w_{ij}}
   \bigg(\sum_{\text{steps of }C} |\text{transport}|
                    -|\text{product around }C|\bigg)=4e .         \tag{2}
$$

## Every minimum-length choice on the shift passes

Choose the spanning tree by first spanning every component of the
$x,y$ graph and then connecting these $h$ components by $h-1$
shift arrows. There are $k=p-h+1$ free shift arrows. Let $d\ge 1$.
At $e=0$ the following list describes all passes for this choice
of tree.

* Give all involution edges identity transport.
* Take any transitive tuple of $k$ permutations of $d$ sheets
  on the free shift arrows with total transposition length $d-1$.

Necessity follows above. For sufficiency the key operation interchanges
the destinations of a $t$ arrow in each of two disjoint passing
actions. This joins the actions and merges one pair of cycles in
each family because $t$ occurs exactly once in each word. The two
required plane pairs remain transitive, since their modified directed
permutation cycles join across the two actions, and each cycle
equality loses exactly two from the sum of the old equalities.

For the full group, in a passing action remove one $t$ arrow and
the four returns through it. The remaining graph is connected
because the arrow belongs to a directed $t$ cycle. The remaining
group is trivial. Indeed restore the arrow using just its $t$
return, which solves for its label. Now the missing $xt$ and $ty$
returns follow separately by plane elimination on $(x,t)$ and
$(y,t)$ with one word omitted. The last missing word follows on
$(x,ty)$. This uses the
[one-word redundancy of a plane triple](nonuniform-digons-and-six-matchings-in-three-pairs.md#necessity-of-eight-local-equalities)
on the corresponding three matchings, with the involution powers
already imposed. Thus the restoration changes no group and obtains
the original passing presentation.

After these deletions on both sides, pin one cross arrow in the
joining tree. The merged $t$ return kills the other cross arrow.
This proves the operation preserves a pass. Factor the tuple
minimally into transpositions. Their underlying graph is a tree,
so starting from $d$ copies every next transposition joins two
different components. Use domain swaps, equivalently interchange
the two current outgoing destinations. This implements the tuple
and proves sufficiency.

## Counting up to renaming

The exact number of successful minimum-length lifts **with one
site over a specified base site marked**, up to isomorphism over
the base, is
$$
                 F(k,d)=\frac{\binom{kd}{d}}{(k-1)d+1}.          \tag{3}
$$
Indeed take a vertex for each sheet and a vertex of colour $i$
for each cycle of the $i$th shift permutation. Join a sheet to
each cycle containing it. This graph is connected and has $kd$
edges and $kd+1$ vertices. At a coloured vertex read the cycle
as the order of branches. At the root sheet read the colours in
order, and at any other sheet omit its parent colour. Thus the
series $B$ for a coloured branch, allowing a singleton, satisfies
$B=1/(1-zB^{k-1})$, and the complete rooted series is
$zB^k=B-1$. Conversely these ordered trees reconstruct the tuple.
Lagrange inversion gives (3).

For one fixed coarse action, forgetting the marking and projection
costs at most $pd$. Indeed an equivariant projection is forced by
the image of any one fine site, and for each projection there
are $d$ choices of mark. Thus these imprimitive actions give
$$
                          S_{2pd}\ge \frac{F(k,d)}{48pd}.
$$
More generally let $B_p$ count all passing coarse classes with the
two transitive plane pairs, and put $k_0=p/2+1$. Then
$$
            S_{2pd}\ \ge\
        \frac{B_p F(k_0,d)}
             {48pd\,(pd)^{\lfloor\log_2 d\rfloor}}.                \tag{4}
$$
In fact $h\le p/2$ and (3) increases with $k$ by adjoining an
identity. For a fixed transitive fine action the choice of block
system of size $d$ costs at most $(pd)^{\lfloor\log_2 d\rfloor}$.
Starting at a fixed fine stabilizer, build the stabilizer of its
block by adjoining one new element at a time. The index at least
doubles each time. It suffices to give the image of the fixed site
under each new element because the original point stabilizer is
already present. Pad short lists with the original site. The block
stabilizer determines the entire block system and hence its coarse
class. This proves (4).

For any fixed coarse action as above the number of connected lifts
of given excess $e$ is at most
$$
                  F(p+1,d)\binom{p+e}{e}\binom{d}{2}^{e}.         \tag{5}
$$
Factor all transports minimally and keep a spanning tree of their
transpositions. Within each transport move the omitted factors to
the end, conjugating them by retained factors as necessary. The
retained tuple is transitive of length $d-1$ and has the rooted
record (3). Use its canonical numbering. The omitted factors then
cost one weak composition and $e$ transpositions. This bound
includes nonpassing connected lifts.

In particular, $\log F(k,d)=O(d\log(k+1))$. At
$e=O(pd/\log(2d))$ the inventory over one base is at most
exponential in $pd$, uniformly in $p,d$. For an unbounded normalized
gain from lifts with $f=0$, (2) therefore requires unbounded
$e\log(2d)/(pd)$ even for a tree chosen to minimize that excess.
The estimate makes no claim about lifts with fixed blocks of $x,y$.

[Checks of the deficits, tree tuples and exact word eliminations](verify_minimal_transports.py)
