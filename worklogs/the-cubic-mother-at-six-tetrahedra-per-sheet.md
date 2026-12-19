# The cubic mother at six tetrahedra per sheet

Let $\Lambda=C_3*C_3=\langle p,q\mid p^3=q^3=1\rangle$ and $w=[p,q]$.
Use the [nine-square test](the-nine-square-return-test-in-covers-of-k33.md).
Write $C(m)$ for the number of conjugacy classes **in $\Lambda'$** of
index-$m$ subgroups $H$ of $\Lambda'$ for which the first returns of
$w$ normally generate $H$. Take all conjugates of the appropriate
least positive powers, with access paths in $\Lambda$.
Equivalently count connected degree-$m$ covers of the named $K_{3,3}$
up to isomorphism over the base, filling the nine families of square
returns. The corresponding index in $\Lambda$ is $9m$.

We have
$$
                  S_N\le C(12N),\qquad C(m)\le144 S_{6m}.       \tag{1}
$$
The first inequality is from the nine-square test. The second replaces
$5184 S_{216m}$ there. It works for arbitrary cycle types. In particular
it does not require connectedness of any two-row subgraph.

## The three blocks

Write the vertices over the first shore as $X_i,Y_i,Z_i$ and those
over the other shore as $(j,i)$ with $j=0,1,2$. Use a spanning tree of
the **base** to identify the fibres. The neighbours of $(j,i)$ in
order are
$$
           X_{A_j i},\quad Y_{B_j i},\quad Z_i,\qquad
        (A_0,B_0)=(1,1),\quad(A_1,B_1)=(A,B),\quad(A_2,B_2)=(C,D).
$$
Only simultaneous conjugation of $A,B,C,D$ remains. Permutations
compose rightmost first. Read edge labels in traversal order.

For each $j$ let $M_j$ cycle those three neighbours in the displayed
order for every $i$. The four matchings on two copies of the $3m$
names are $1,M_0,M_1,M_2$. The generated action is transitive exactly
when the cover is connected, since the moves of $M_j^{\pm1}$ are
the two-step walks through vertices of type $j$.

After contracting the identity matching the returns with it are
precisely the directed triangles of $M_j$. In the path groupoid
modulo these returns replace each triangle by the three spokes from
$(j,i)$. Indeed if the spoke labels are $a,b,c$, the three directed
steps have labels $a^{-1}b,b^{-1}c,c^{-1}a$. Conversely pin the first
spoke and use the first two directed steps to solve for the others.
The last step follows by the triangle word. All paths between old
vertices are preserved with their products.

Each remaining return alternates a forward $M_j$ and a backward
$M_k$ for $j\ne k$. Its two steps keep using the same unordered pair
of types among $X,Y,Z$. After substitution these are precisely the
four steps of one square, iterated until first return. Conversely
each of the three unordered pairs of types occurs for each pair of
indices $j,k$, and the return periods agree. Thus all nine families
are imposed and the filled stabilizer is unchanged. The
[flag mother criterion](mother-group-permutation-coordinates.md#the-exact-sphere-subset)
gives $S^3$ for a pass.

An unmarked output has at most 48 readings by colours and shores.
Contract the chosen identity matching. Fix one site. There are at
most three ways to assign it a type, and every $M_j$ advances the
type by one modulo three. Connectivity determines the rest. Each
$M_j$-cycle recovers one vertex over $j$ together with all three
incidences. This recovers the cover over the named base, proving (1).

## A test on two lists of group elements

For a pair $(U,V)$ on $m$ names write *plane and connected* when it is
transitive and $c(U)+c(V)+c(VU^{-1})=m+2$. Assume this test on
$$
                   (A,C),\quad (B,D),\quad(BA^{-1},DC^{-1}).    \tag{2}
$$
Then the cover passes exactly when in **every group**
$$
                 x_i y_i=x_{A i} y_{B i}=x_{C i} y_{D i}        \tag{3}
$$
forces $x_i$ constant and $y_i$ constant. There is no restriction on
their two constant values.

Indeed consider the three matchings $M_0,M_1,M_2$ alone.
On the second shore $M_jM_0^{-1}$ acts on the three types by
$A_j,B_jA_j^{-1},B_j^{-1}$ respectively. The components are the
three blocks and each has trivial filled group by (2) and the
[plane calculation](three-positive-cycle-systems-from-complementary-packet-transports.md#direct-calculation-in-the-flag-stabilizer).
Contract these components. The identity arrows now go cyclically
between them. Traverse an identity arrow backwards before the forward
$M_j$ step and name the arrow by its site. The triangle rows read
$x_{A_j i} y_{B_j i} z_i=1$. Eliminating $z_i$ gives (3).
Pin any $x$ and any $y$ as a tree, for instance at the same index $o$.
This is equivalent to testing constancy since
$(x_i,y_i)\mapsto(x_o^{-1}x_i,y_i y_o^{-1})$
preserves the equations and sets both pins to one. For necessity
one can test in the pinned group itself.

There is a useful symmetry check. Even if (3) only forces constancy
in $\mathbb F_2$, all three pairs
$$
                    (A,B),\quad (C,D),\quad(A^{-1}C,B^{-1}D)       \tag{4}
$$
are plane and connected under (2). For the equations
$x_i+y_i=x_{A i}+y_{B i}$ each orbit of $A,B$ gives an independent
row dependence. The same holds on $C,D$ for the other $m$ equations.
The full rank $2m-2$ forces one orbit in each case. Changing the
reference to the $j=1$ family by naming the variables $x_{A i},y_{B i}$
gives transitivity for the third pair. The sum of the three cycle
scores in (4) equals that in (2), by cyclic rearrangement and inversion.
Each score is at most $m+2$, so equality holds separately.

## One full square and two independent prefixes

Fix the full cycle $Z$ on the $m$ numerical names. For a permutation
$R$ write $R\le Z$ if $c(R)+c(ZR^{-1})=m+1$. For a permutation $F$
let $W(F)$ give one positive word per cycle in its actual cyclic order,
using the same letter $u_i$ every time site $i$ occurs.

Choose $R,T\le Z$ independently, and take **any** permutation $P$.
The test is that these four families normally generate $F_m$,
$$
                W(P),\quad W(RP),\quad W(TP),\quad
                W(RZ^{-1}TP).                                    \tag{5}
$$
If $L_m$ counts all passing named triples $(R,T,P)$, then
$$
                            L_m\le144m\, S_{6m}.                  \tag{6}
$$
No condition (2) is imposed in this test.

Take $A=R^{-1}, B=ZR^{-1}, C=P, D=TP$. The square permutation
$BA^{-1}$ is $Z$. The subgraph on indices $0,1$ with all their
neighbours is connected. Suppress the degree-two vertices of types
$X,Y,Z$ to get the three matchings $A,B,1$ or their inverses.
Their pairwise cycle sum is $c(R)+c(ZR^{-1})+1=m+2$, so the
corresponding square returns kill its full group. Contract this
subgraph and pin the spoke from $(2,i)$ to $Z_i$ for each $i$.
Let the two other outgoing spokes be $g_i,h_i$.

The squares using $X,Z$ now give $W(P),W(RP)$ on $g$ and those
using $Y,Z$ give $W(TP),W(RZ^{-1}TP)$ on $h$. For the other two
families start at $X_{C i}$, visit $(2,i)$ then $Y_{D i}$ and
return via index $0$ or $1$ to the next $X$. The word factor is
$g_i^{-1}h_i$ and the two next-index permutations are
$$
                  C^{-1}TC,\qquad C^{-1}Z^{-1}TC .
$$
Their ratio is conjugate to a full cycle and their cycle counts
sum to $m+1$. The bipartite incidence graph of the two cycle
partitions, with one edge per name, is a tree. Each leaf word
kills its sole remaining factor. Thus $g_i=h_i$ for every $i$
and the full quotient is exactly (5), with no commutation of
factors. The normalized cover recovers the triple, up to the
$m$ rotations of $Z$. This proves (6).

Conversely, for any passing cover with $BA^{-1}$ full these prefix
conditions hold automatically. Indeed the three matchings $M_j$
together with the identity in any three-colour subset have plane
components by the flag test. For the subset $1,M_0,M_1$, the generated
action contains the full return on a type and transports it to both
other types. Its cycle equality reads $2m+c(A)+c(B)+1=3m+2$.
The component on type $Y$ in the subset $M_0,M_1,M_2$ gives the
prefix test on $DC^{-1}$. Thus (5) describes the entire specified
full-square sector, after numbering the full cycle.

The [three-family reduction](three-positive-cycle-systems-from-complementary-packet-transports.md)
already supplies the unrestricted growth problem inside (5). Its
passing triples automatically pass after the fourth family is added.
The fourth family can in fact remove a linear rank defect.

## Every family can be needed simultaneously

For $m=2k$ split the fixed $Z$ order into consecutive pairs and
let $Z_0$ exchange the two members of each pair. First use $Z_0$
in place of $Z$ just to define the local permutations. Independently
assign each pair a type in $\{0,1,2,3\}$. On that pair prescribe
the four permutations in displayed order (5) to be the identity at
the assigned type and the transposition at the three other types.
The first three specifications uniquely determine $P,R,T$ on
the pair. The fourth follows since the product of the four local
permutations is exactly the local transposition. Both $R,T$ are
prefixes of $Z$ since each is a submatching of consecutive pairs.

Restore $Z$. Only the fourth permutation changes, by left
multiplication by $RZ^{-1}Z_0R^{-1}$. This cycles one site from
every pair and fixes the rest. Thus exactly one old fourth-family
cycle from each pair participates in a single merged cycle.
On a pair of type $0,1,2$ the two singleton words in the assigned
family still kill both letters. On a pair of type 3 the unmerged
singleton kills one letter and a two-letter word kills the other.
This proves normal generation for all $4^k$ different named triples.

If $4\mid k$, use each type $k/4$ times. On deleting any one family,
assign equal binary values within every pair of the deleted type
and zero elsewhere. All unmerged words that remain vanish and
there is at most one merged word. The space of surviving characters
therefore has dimension at least $k/4-1$. This holds for the same
input for **each** of the four deletions, on a stock of
$k!/((k/4)!)^4$ different triples. The rank saving is linear while
the choices made independently within the pairs give only an
exponential count.

[Signed return and reconstruction checks](verify_cubic_mother_six.py)
