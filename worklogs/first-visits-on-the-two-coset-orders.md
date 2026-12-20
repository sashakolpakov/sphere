# First visits on the two coset orders

Use the [monotone endpoints](monotone-endpoints-in-the-free-mother.md)
of the free mother on a set $I$ of $m$ cosets. Compose permutations
rightmost first. Take subsets $C,D$ meeting every cycle of $h,t$
respectively. At $i$ use the first **strictly positive** visits
$$
 a_i=\min\{k>0:h^ki\in C\},\qquad
 b_i=\min\{k>0:t^ki\in D\}.
$$
A start at the only selected point of its cycle makes a whole turn.
The two words at $i$ are $y_{hi}\cdots y_{h^{a_i}i}$ and
$y_{ti}\cdots y_{t^{b_i}i}$. Equate them in that order.

The endpoint inequalities hold and each cycle has minimum length
one. Thus the transfer there uses $w=c(h)+c(t)\le 2m$. We give a
registration test on a **fixed** rotation, an exact shorter group
test, and an order bound for subgroups of registrations. Both signs
of a first-visit difference are allowed.

## Registration on the endpoint links

Keep the directed $U=t^{-1}h$ arrows on $I$ and a separate set $E$
of $m$ links with distinguished $H,T$ ends. At a site $j$ let
$H(j),T(j)$ be the lists of incident ends of these types, each in
order of **increasing** distance from its start. In the given rotation
the order is
$$
       U_{\rm out},\quad H(j),\quad
       \operatorname{reverse}(T(j)),\quad U_{\rm in}.
$$
Use $C,D$ for the sites with nonempty $H,T$ lists respectively.
Let $\widehat C,\widehat D\subseteq E$ be the sets of last links in
the corresponding nonempty lists.

Take a bijection $\alpha:E\to I$ carrying $\widehat C,\widehat D$
onto $C,D$ respectively. It proposes the start $\alpha e$ for each
link $e$. On links define $p(e)$ as the next link on the $H$ list
containing $e$. From a last link jump to the first link on
$H(\alpha e)$. Define $q$ using $T$ in the same way. Both are
permutations, since the jumps biject the last links with the first.
The entire numerical test is
$$
                         U=\alpha q p^{-1}\alpha^{-1}.            \tag{1}
$$
Indeed on an actual $H(j)$ list the starts are $h^{-1}j,h^{-2}j,\ldots$
through the first member of $C$ encountered in that direction.
Thus $p$ is the action of $h^{-1}$ on starts. Conversely put
$h^{-1}=\alpha p\alpha^{-1}$. Each cycle meets $C$, since one
reaches a last link by following its list. The predecessor sequence
at each $j\in C$ reads its entire specified list, hitting $C$ for
the first time at the last entry. This recovers exactly the desired
words, including their lengths. Likewise $t^{-1}=\alpha q\alpha^{-1}$,
proving (1) in both directions.

Require the rotation connected with $m+2$ circuits as in the cited
test. It then gives transitivity of $h,t$, since endpoints of each
edge belong to a single joint orbit. On a fixed such rotation rooted
at a site, the number of registrations passing the group test below
is at most
$$
                         K^m\sum_{j\le20m} S_{4j}
$$
for an absolute $K$. In fact a registration gives the rooted action
and lengths, which reconstruct the marked rotation with each link's
start. An automorphism of the rotation fixing the root fixes its
outgoing $U$ port, hence all ports by rotations and edge reversal.
Thus there is no extra factorial in the inverse.

## Exact group on directed paths

Introduce $x_e$ for the common word of link $e$. Write
$\epsilon_e=1_{\widehat D}(e)-1_{\widehat C}(e)$. The presentation
is equivalent over groups to
$$
                        x_{p(e)}=x_{q(e)} x_e^{\epsilon_e}
                                   \qquad(e\in E).               \tag{2}
$$
For $j=\alpha e$ the two expressions for its old letter are
$$
 y_j=x_{p(e)} x_e^{-1_{j\notin C}}
     =x_{q(e)} x_e^{-1_{j\notin D}}.
$$
Indeed a first-visit word starting at the predecessor of $j$
ends after its first letter if $j$ is selected, and otherwise
continues with the word at $j$. Conversely the displayed
substitutions telescope along both lists to give $x_e$ at each
start. Equating the expressions gives (2).

Draw the arrows $p(e)\to q(e)$ with $\epsilon_e=0$. These are known
before the choice of registration. At a link last on neither side
they join the two next links. Links last on both sides collectively
join the first links at each site of $C\cap D$. The graph is a
union of directed paths (including isolated points) and cycles.
A cycle precludes a pass. Indeed if there are $k$ exceptional links
with $\epsilon_e\ne0$, there are $k$ open paths and one additional
variable for each cycle after the indicated equalities, with only
$k$ relations left.

In the absence of cycles contract the paths. The remaining arrows
give a permutation of the paths by (1). Denote by $[e]$ the path
containing $e$. Each arrow from $A=[p(e)]$ to $B=[q(e)]$ carries
the equation
$$
                          x_A=x_B x_{[e]}^{\epsilon_e}.          \tag{3}
$$
A path containing an exceptional link will be called marked.
Every cycle of the path permutation must contain a marked path.
Otherwise mapping the variables of that cycle to the same infinite
cyclic generator and all others to one satisfies (3).

## One cancellation at each marked path

Suppose every marked path $R$ has its incoming arrow indexed by
an exceptional $e$ with $[e]=R$ and $\epsilon_e=-1$.
That arrow sets the preceding path variable to one. This hypothesis
fits $C=I$, where all exceptional signs are negative. The other
arrows may also have positive signs when both subsets vary.

Between $R$ and the next marked path, list the intervening unmarked
paths in order. Write $e_1,\ldots,e_l$ for the links indexing the
arrows **into these unmarked paths**. Assuming every cycle contains
a marked path, the entire group now has one generator per marked
path and one relation per such path,
$$
                  x_R x_{[e_1]}^{-\epsilon_{e_1}}\cdots
                            x_{[e_l]}^{-\epsilon_{e_l}}=1 .       \tag{4}
$$
The final unmarked variable is one by the next cancellation.
Working backwards through (3) gives $x_R$ as the product of
the powers with their original signs in reverse order. All
right factors are marked variables. This eliminates every
unmarked variable exactly once, including the case of no
intervening path where the equation is just $x_R=1$.

For example, if one marked variable is absent from the tails in
(4) and every other marked variable occurs there once, draw an
edge from $R$ to each tail variable in its row. The group is trivial
exactly when this is a tree rooted at the absent variable. Erasing
leaves proves sufficiency over groups. In any component away from
the root each vertex has indegree one. The sum of its rows modulo
two is zero, proving necessity. With $C=I$ all the words in (4)
are positive.

Here is a mixed-sign example with sites numbered from zero,
$h=(0\ 1)(2\ 4\ 5\ 3)$ and $t=(0\ 3\ 1\ 4)(2\ 5)$.
Take $C=I\setminus\{5\}$ and $D=\{0,1,2,5\}$. Identify links by
their starts. The paths are $R=(0,3,5)$, $S=(1,4)$ and $A=(2)$,
with path permutation $(R)(S\ A)$. The negative links $3,4$
cancel at $R,S$ respectively and the positive link $5$ enters $A$.
The two rows are $x_R=1$ and $x_S x_R^{-1}=1$.
The rotation is connected with eight circuits.

## Subgroups around one registration

Assume (2) has full binary rank at one registration. Identify the
links with their starts using this registration, so it is the
identity. Any subgroup of permutations $\tau$ all of which give
numerical registrations (1) has order $\exp(O(m))$. This also
bounds a coset of registrations containing one passing member.
No rank hypothesis on the other members is necessary.

Every $\tau$ preserves $C,D$. Write $\tau_C$ for its restriction to
$C$ extended by the identity elsewhere, and similarly for $D$.
The new predecessor permutations are $p\tau_C,q\tau_D$ because
only the jumps can change. Using (1) at both registrations gives
$$
     \tau p e=pq^{-1}\tau q f,\qquad
     f=\tau_D\tau_C^{-1}e=\tau^{\epsilon_e}e.                    \tag{5}
$$
Form the simple graph making each triple $e,p e,q e$ a clique,
omitting loops. It has at most $3m$ edges. Suppose a numerical
registration $\tau$ cycles $d\ge2$ disjoint nonempty sets $W_i$
in order, fixes their complement pointwise and there is no graph
edge between distinct such sets. Let $z$ be the indicator of their
union.

If $f=e$ then (5) gives $z_{p e}=z_{q e}$. Otherwise $e\in W_i$,
$f\in W_{i+\epsilon_e}$. Exactly one of $p e,q f$ moves.
If neither moved, (5) would give $p e=p f$. If both moved, then
$\tau p e\in W_{i+1}$ and $\tau q f\in W_{i+\epsilon_e+1}$.
But by (5) they are the $p,q$ images of the same point, contrary
to the separation of sets. Moreover when $p e$ moves, $q f$
is fixed and (5) gives $\tau p e=p f$, so $p f$ moves too.
The map $e\mapsto f$ permutes the exceptional moved points.
Propagation around its cycles shows $z_{p e}=z_{p f}$ there.
Consequently exactly one of $p e,q e$ moves there. In all cases
$$
                      z_{p e}=z_{q e}+\epsilon_e z_e
                                       \quad\text{over }\mathbb F_2 .
$$
This contradicts full rank. The
[permutation order estimate for separated sets](subgroups-of-numerical-realignments-on-residual-flags.md#from-one-permutation-to-an-arbitrary-subgroup)
now gives the claimed exponential bound since the graph has
linearly many edges. The argument applies to both signs. It
leaves arbitrary families of registrations that do not contain
a large coset.

[Registration, group, signed path and rotation checks](verify_first_visit_cosets.py)
