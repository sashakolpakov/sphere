# Two active roles and two positive word lists in the modular mother

Here is an exact lower-bound test on one cyclically ordered set.
Use rightmost composition. Write $c$ for the number of cycles, including
fixed points. On $n$ names put $Y=(0,\ldots,n-1)$ and take any two
noncrossing permutations $Q,R$ in this order. Thus
$c(D)+c(YD^{-1})=n+1$ for $D=Q,R$. Choose **any** bijection of
their cycles respecting lengths and cyclic orders. Write $P$ for
the resulting permutation from $R$ to $Q$, so $P R=Q P$.

Set
$$
              W=YQ^{-1},\qquad T=WP .
$$
Give each cycle of $R$ one letter, writing $z_i$ for the letter at
$i$. Use two positive lists, in forward order,
$$
 \mathcal G(P)=
 \left\langle z_i\ (z_i=z_{Ri})\ \left|\
   \prod_{i\in C} z_i=1\quad (C\text{ a cycle of }P\text{ or }T)
 \right.\right\rangle .                                             \tag{1}
$$
Let $D_n$ be the maximum number of $P$ with $\mathcal G(P)=1$
at fixed $Q,R$. There are no other tests. Then
$$
                     D_n\le 72n\cdot2880\, S_{8640 n}.                \tag{2}
$$
In particular even a slowly diverging $\log D_n/n$ suffices. The
test allows arbitrary numbers of cycles of $P$ and arbitrary joint
orbit counts for the two noncrossing inputs. The
[one-list test](two-noncrossing-orders-and-a-conjugator-in-the-free-mother.md)
is recovered when $P$ has $c(R)$ cycles and $T$ is full.
Below we also give the exact number of independent list positions
needed after two sets of dependencies.

## The six roles as a Schreier calculation

Use the [index-twelve free subgroup](a-free-fibre-on-the-twelve-modular-blocks.md)
of $M=C_2*C_3$, with free generators $x_i$ and return words
$x_0,x_1,x_2,L$, where
$$
 L=\prod_{i=0}^2 (x_i x_{i-1})x_{i+1}(x_i x_{i-1})^{-1}
$$
in increasing order, with subscripts modulo three. Take the regular
six-point quotient with
$$
 X_0=(0\,3)(1\,4)(2\,5),\qquad
 X_1=(0\,4)(1\,5)(2\,3),\qquad X_2=1 .
$$
Use $n$ names in each role. Keep $X_0,X_1$ involutive and let
$X_2$ act only at roles 0 and 1. Gauge the five role-tree edges
of the alternating circuit to the identity, leaving the $X_1$
step $2\to3$ with permutation $h$. The two active permutations of
$X_2$ are $A^{-1},B^{-1}$ in role order.

All the following substitutions hold on labelled permutations
as well. Pinning the role tree and killing the pure returns
identifies opposite arrows with their inverses and removes the
four unused loops. This leaves the pure returns of $A,B$ and
no pure return of $h$. The word $L$ is trivial on roles. In the
order $0,\ldots,5$, the inverses of the six transports of $L$
are
$$
        A^{-1}h^{-1},\quad B^{-1}h^{-1}A^{-1},\quad h^{-1}B^{-1},\quad hBA,\quad AhB,\quad ABh .
$$
For example the signed occurrences of $x_2$ are read right to
left in $L$, with signs $-,+,+,-,+$. Inverting the final
transport allows listing the inverse steps in traversal order.
Cyclic shifts, inverses and repeated words leave the based
normal closure unchanged. We are therefore testing just
$$
                      A,B,hA,hB,hAB,hBA .
$$
This works for arbitrary permutations in the two active roles.
Put $u=hA,v=hB,w=hAB$. In reverse,
$h=v w^{-1}u$, $B=u^{-1}w$, $A=u^{-1}w v^{-1}u$.
Up to conjugacy and inversion the list becomes
$$
                u,v,w,u^{-1}w,v^{-1}w,wv^{-1}uvu^{-1}.
$$
Finally write $u=wp,v=wq$, take $y=v$, and let $r=p^{-1}qp$.
These are invertible free changes of generators to $p,q,y$.
The six words become
$$
                   p,q,y,yq^{-1},yq^{-1}p,yr^{-1}.                 \tag{3}
$$
In particular the last word is obtained by cyclically shifting
$wq^{-1}p w q p^{-1} w^{-1}$ and cancelling. Giving $p,q,y$
the permutations $P,Q,Y$ above makes this action transitive.

## Elimination of the arrows

Normalize the $Y$ cycle to one using its pure return. For a
noncrossing $Q$ the returns of $Q,YQ^{-1}$ then force all $Q$
labels to one. Indeed take the $Q,YQ^{-1}$ cycles as vertices.
Each $Q$ arrow indexes an edge between its $Q$ cycle and the
$YQ^{-1}$ cycle of its target. This graph is connected by the
full order and has $n+1$ vertices. At a leaf the one incident
label is trivial, so the tree peels over every group. The
identical argument applies to $R,YR^{-1}$ since the pure $R$
returns already follow by conjugacy.

Read labels along paths in traversal order. With $Q,R$ bare,
$P R=Q P$ says exactly that the $P$ label at $i$ agrees with
the one at $Ri$. Conversely these equalities give bare $R$.
Both $P$ and $WP$ now read $z_i$ from their source $i$.
This proves (1) as an isomorphism of groups, with no abelianization.

For the count, simultaneous renaming of the free triple costs at
most $n$ on the chosen numerical order $Y$. For a transitive
action a map onto either specified quotient is determined by
one image. Recovering the two projections therefore costs at most
$12\cdot6$. With the roles marked, restriction along the five
tree edges recovers $h,A,B$ up to a common renaming. The
modular degree is $72n$, hence the
[modular comparison](one-return-in-the-modular-mother.md)
$U_{12n}\le2880 S_{8640 n}$ gives (2).

## Delete exactly a tree of words

Put $a=c(R)=c(Q)$ and $D=YR^{-1}$. Let $\mathcal A$ be the
orbits of $P,T$ and $\mathcal B$ those of $R P R^{-1},T$.
Use one edge per word of (1) on the disjoint union of these
two vertex sets. A $T$-cycle joins the two orbits containing it.
A $P$-cycle $C$ joins its $\mathcal A$ orbit to the $\mathcal B$
orbit containing $R C$.

This graph is connected. Indeed functions constant on the
orbits and agreeing on all edges are identical by the $T$
edges and hence invariant by $R$ by the $P$ edges. Joint
invariance by $P,T,R$ implies invariance by $Y=T R P^{-1}$.
With $b=|\mathcal A|,b'=|\mathcal B|$, the permutation
cycle inequalities give
$$
       c(P)+c(T)\le a-1+2\min(b,b').
$$
Here $TP^{-1}=W$, $T(R P R^{-1})^{-1}=D$ and both
$W,D$ have $n+1-a$ cycles. On the other hand at each vertex
the sum of the $P$ words equals the sum of the $T$ words in
abelianization. On the second side use $z_{Ri}=z_i$. These
are $b+b'-1$ independent dependencies by connectedness.
Thus a pass even in binary rank forces
$$
              b=b',\qquad c(P)+c(T)=a+2b-1.                       \tag{4}
$$

At equality the permutation inequalities are equalities on
every orbit. One may discard **any spanning tree of words**,
retaining just $a$ positive words on $a$ generators. For the
proof, on an $\mathcal A$ orbit form the incidence rotation
with vertex permutations $P,T^{-1}$. Each edge has its letter
at the first end and its inverse at the other, reading the
second equations backwards. The face count is $c(W)$ on this
orbit. Take the missing equation as root and contract a tree
by substituting the equations away from it. The resulting root
word has the two opposite occurrences of each remaining edge
in noncrossing pairs by plane equality, so reduces to the empty
word. Indeed the contraction preserves faces and one vertex
with $k$ edges has $k+1$ faces only if every chord splits a
cycle, which forbids alternating endpoints. This argument with
independent edge labels still holds after identifying letters.
On the other side use $R P R^{-1},T^{-1}$ and the face count
of $D$. Now remove leaves of the chosen tree of words.

For instance, when $T$ is full and $c(P)=a$, both sides have
one orbit and the $T$ word can be dropped. If $P$ is full
one can instead drop its word under the symmetric count.

## Relation with the unrestricted count

The one-list reduction works without assuming $T$ is full.
Take $Q=X,R=S,P=V$ from the
[common order construction](two-noncrossing-orders-and-a-conjugator-in-the-free-mother.md#transfer-and-extraction).
Then $c(P)=a$, and the $P$ words alone present the trivial group.
Adding the $T$ words preserves this. In fact the $T$
edges in our dependency graph are exactly a spanning tree for
these inputs. They number $2b-1$ by (4), and a disconnected
subgraph would give a nonzero row dependency on the $P$ words
by taking a cut. This contradicts their full binary rank.
The general comparison is therefore
$$
 S_N^{(1)}\le\sum_{j=0}^{N+1}16^{n_j} D_{n_j},
                    \qquad n_j=3(N+1)+2j .
$$
Together with (2) and the [one-vertex comparison](../sphere-reduction.md)
this gives growth equivalence. There is no need
to enforce equality of the two counts $c(P),c(Q)$ when seeking
the lower bound.

## Free variation on all singleton cycles

Fix the matching on the nonsingleton cycles of $R$. On the
remaining $s$ fixed sites $I$ choose any bijection $f$ to the
fixed sites $J$ of $Q$. There is either no successful completion
or the exact number is
$$
                       \prod_{C\in\operatorname{Cyc}(\delta)}
                                   \operatorname{Cat}_{|C|}          \tag{5}
$$
for one explicit permutation $\delta$ independent of $f$.
Here $\operatorname{Cat}_j=\binom{2j}{j}/(j+1)$.

To compute it erase the undecided steps from $P,T$.
For $j\in J$ follow the fixed $P$ steps from $j$ up to the
first point of $I$, calling the endpoint $a(j)$ and the word
traversed $A_j$. Similarly start at $Wj$ for $T$, obtaining
$b(j)$ and $B_j$. These are bijections $a,b:J\to I$ since
the deleted steps have sources $I$ and targets $J,WJ$
respectively. Set $\delta=b a^{-1}$.
Keep the equations on cycles avoiding $I$. Add for each
$\delta$ cycle, in its forward order, the word
$$
                 \prod_{k\in C} A_{a^{-1}k}^{-1} B_{a^{-1}k}.        \tag{6}
$$
If this fixed presentation is trivial, (5) applies. Otherwise
there are no passes.

Indeed on $I$ the two first returns are $\alpha=af$ and
$\beta=bf=\delta\alpha$. Each variable $z_i$ for $i\in I$
occurs only twice, once in each list. Treat these occurrences
as edges joining the $\alpha$ cycles to the $\beta$ cycles.
A cycle of this incidence graph gives a nonzero binary solution
supported on its edges, so a pass requires a forest. This means
$\alpha^{-1}$ is noncrossing on the individual $\delta$ cycles.
For the details let $d$ count the components. In a forest the
two cycle counts sum to $s+d$ and the permutation inequality
gives $c(\delta)\le d$. The opposite inequality always holds,
so each component is one $\delta$ cycle. The forest equality
there is precisely the noncrossing equality for $\alpha^{-1}$
since $\beta=\delta\alpha$. The converse follows on each cycle.

In a tree component put $u_i=z_i A_{fi}$. Its first set of
words is the product of the $u_i$ around the $\alpha$ cycles.
The second uses $u_i A_{fi}^{-1}B_{fi}$ along $\beta$. The
first words allow writing $u_i=t_i^{-1}t_{\alpha i}$ and
the second $u_i A_{fi}^{-1}B_{fi}=s_i^{-1}s_{\beta i}$.
The potentials $t_i,s_i$ can be taken identical because each
family has an independent left multiplier per cycle. Start
at one vertex of the tree and propagate the multipliers across
each shared site. Pin one common value at one site. The result
is unique since only a common left multiplier remains. Now
$t_{\delta k}=t_k A_{a^{-1}k}^{-1}B_{a^{-1}k}$ for $k=\alpha i$.
Eliminating the potentials gives precisely (6) by reversible
substitution. Thus every noncrossing choice gives the same
remaining group. Counting those choices gives (5).

[Free substitutions, binary checks and tree elimination](verify_two_roles_positive_lists.py)

The [bounded cycle construction](one-extra-turn-pair-per-letter-in-the-two-positive-lists.md)
preserves the signed list group with $W,T$ perfect matchings
and $Q,R$ having cycles of length at most three.
