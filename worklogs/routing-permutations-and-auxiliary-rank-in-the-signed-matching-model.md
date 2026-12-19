# Routing permutations in the signed matching model of the mother

Let $M$ switches each have $d$ ordered input and $d$ ordered output
ports. A program $j\in[M]$ specifies a permutation $\pi_j$ of
$[d]$. The programs may repeat. A bijection $P$ puts program $P(i)$
at switch $i$. The fixed wiring is a bijection from the $M$ input
terminals and $Md$ switch outputs to the $M$ output terminals and
$Md$ switch inputs.

Following the wiring and the programmed transitions gives a terminal
permutation $\Phi(P)$ and $q$ closed internal circuits. Indeed each
internal port has one predecessor and one successor. A circuit
cannot be entered from an input terminal. The number $q$ can depend
on $P$.

We give a signed presentation on $M(2d+1)$ occurrences whose group
is **free of rank $M-c(P^{-1}\Phi(P))$**, where $c$ counts cycles.
It detects $\Phi(P)=P$ exactly. We then allow extra matched pairs
and arbitrary trees of binary identifications. In any successful
plane registration of this kind the sum $g$ of the genera of the
recovered network rotations satisfies
$$
                          g\le a-k\le q,                         \tag{1}
$$
where $a$ counts auxiliary pairs and $k$ is the binary rank of the
rows using only those pairs. There is an exact rank test below
for the remaining $a-k$ directions. Reusing an identification
path arbitrarily often does not enlarge the right side of (1).

## The fixed links and the group

Take two poles $O_i,I_j$ per index, each with port names
$$
              *,\quad \mathrm{in}_1,\dots,\mathrm{in}_d,\quad
                        \mathrm{out}_1,\dots,\mathrm{out}_d .
$$
A fixed link pairs two ports. At $I_j$ link $\mathrm{in}_u$ to
$\mathrm{out}_{\pi_j(u)}$. Use the network wiring for all remaining
links, representing input terminal $i$ by $O_i(*)$, output terminal
$j$ by $I_j(*)$, and the switch ports by the indicated ports at
$O_i$. A direct wire between two terminals works as well. These
data are fixed before $P$ is chosen.

Register $O_i$ with $I_{P(i)}$ by equal port names. A passage
across this registration from $O_i$ reads $x_i$, and the reverse
passage reads $x_i^{-1}$. Read one cyclic row for each alternating
circuit of fixed links and registration passages, in either
direction. There is one occurrence per pair of corresponding ports.

Every switch transition reads $x_i x_i^{-1}$. Thus a closed internal
circuit gives a freely trivial word. From input terminal $i$ one
reaches output terminal $\Phi(P)i$, and its star passage reads
$x_{R i}^{-1}$ and lands at input terminal $R i$, where
$R=P^{-1}\Phi(P)$. The remaining rows are indexed by the cycles of
$R$ and each letter occurs exactly once among them. Eliminating one
letter per cycle proves the rank formula. In particular a pass
has $M$ terminal rows, each reducing to a singleton.

## Conditions for passing to the cubic mother

Use the following conventions also for the expanded records below.
Each pole has a positive number of ports in cyclic order. With
$\sigma$ the product of these rotations and $\alpha$ the fixed
link involution, a connected record is plane if
$$
              c(\sigma)-c(\alpha)+c(\sigma\alpha)=2 .
$$
Each registration must reverse the two cyclic orders. The group
test uses the full signed alternating words. These are the
[paired poles of the signed word test](catalan-pairings-for-freely-trivial-port-excursions.md).
For a connected plane record with $N$ occurrences satisfying these
conditions and having trivial group, the
[signed diagram transfer and inverse](recovering-heegaard-diagrams-from-two-vertex-spheres.md#recovering-the-diagram)
give an unmarked sphere on $N$ tetrahedra and at most twelve
oriented, side-named diagram readings. Redundant rows are allowed.

Here is the permutation-map calculation specifying the input to
that transfer. Replace each pair of degree $s$ by an $s$-cycle,
one vertex per corresponding port pair. At each new vertex put
the two old link ends opposite one another and the two cycle ends
in the other opposite positions. Choose the order so that the
cycle follows the rotation at the first pole. Its reverse follows
the rotation at the second. For $s=1,2$ keep the loop or the two
parallel edges with their separate darts. Each old face step at
either pole now takes one extra edge along this cycle, so the face
count is unchanged. Each replacement adds $s-2$ vertices and $s$
edges and preserves connectedness. The resulting four-valent map
has one vertex per occurrence and genus equal to the number of
registered pairs. Its opposite-dart circuits are the new cycles
in one colour and the alternating rows in the other.

To see the group test algebraically, impose the faces and the
first colour of circuits as relators on the graph group. Each new
cycle can then be contracted completely. This restores the old
links and face relators with each two registered poles identified.
Equivalently add one oriented edge per registration to the original
graph and contract those edges, which form a matching. Before
contracting, use a spanning tree in the original connected graph.
Its face rows kill the old graph group by the plane map identity
(eliminate the remaining edges from leaves of the complementary
dual tree). This leaves one free generator per registration. The
second colour of circuits reads precisely the signed rows on these
generators. This verifies the hypotheses of the
[full return test](recovering-heegaard-diagrams-from-two-vertex-spheres.md#a-permutation-test-for-the-complete-positive-diagrams)
also when there are more rows than generators.

For counting, let $L_N$ bound the number of labelled assignments
recovered per unlabelled record, including any choices of marks
or network coordinates. Cutting the first colour recovers the
registered poles and their port correspondence up to the choice
of pole signs, which costs at most $2^N$ even if recorded. Thus
the number of assignments at size $N$ is at most
$$
      12\cdot 2^N L_N S_N
      \ \le\ L_N\exp(O(N))
             \max_{360N+4\le h\le420N+5} E_h .                 \tag{2}
$$
Here $E_h$ counts [extensions of one prescribed symmetric action
in the cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md).
For a linear-size transfer one wants $N=O(Md)$ and
$\log L_N=O(Md)$. A bounded palette per dart costs only this
much. An independent ordering of every large star can cost more
and requires a separate inverse. A fixed labelled plane record
with fixed port positions has at most $2N$ readings of its
underlying connected rotation since a single dart image determines
all the rest.

## Why the direct plane model only gives an exponential count

On each $I_j$ the program loops give a noncrossing pairing of its
ordinary ports in the star rotation. Indeed deleting all other
edges leaves a plane one-vertex map. Two interlaced loops alone
would have positive genus. By reversal, the corresponding jump
pairing at $O_i$ is also noncrossing. For a fixed order there are
at most $\mathrm{Cat}_d\le4^d$ such pairings. The actual transition
at every switch determines $\Phi(P)$, hence determines $P$ on a
pass, even if program names repeat.

There is an unlabelled version with varying rotations. Encode a
connected plane fixed map, mark the two pole types and each star
port, and send a noncrossing jump pairing per $O$ pole. This
costs $O(Md)$ bits by the plane tree and noncrossing encoding.
Start at any $O$ star and follow fixed links and jumps. Its
terminal $I$ star determines the mate by the fixed point condition,
and one star correspondence determines the entire reversing
registration. Internal circuits need no marks. Thus there are
only $\exp(O(Md))$ unlabelled direct plane registrations. This
is also a special case of the
[free excursion decoder](catalan-pairings-for-freely-trivial-port-excursions.md).

## Splitting a matched pair into a tree and adding auxiliary pairs

The following hypotheses describe the repairs covered by (1).
Begin with a connected plane record with reversing registrations.
There are $M+b$ principal pairs and $a$ auxiliary pairs. Each pair
has one free letter. The instructions concern the actual registered
record and can depend on the assignment.

1. **Smooth all auxiliary pairs.** Follow a fixed link, pass through
   an auxiliary registration whenever reached, and continue until
   a principal port is reached. This pairs the principal ports by
   new links. Set aside the closed circuits using only auxiliary
   pairs. In the words this sets the auxiliary letters to one,
   a quotient used for analysis. The full group still has to
   pass its original rows.
2. **Identify along a forest.** Choose $b$ rows that now have
   exactly two principal occurrences, at distinct letters. These
   rows identify two signed letters each. Require that the $b$
   edges on the $M+b$ letters form a forest. Choose signs on each
   tree so that every chosen row reads $x_u x_v^{-1}$ up to
   cyclic shift and inversion. Swapping the pole roles implements
   a sign change.
3. **Recover the proposed direct network.** In the smoothed graph
   the row $x_u x_v^{-1}$ supplies one link between the two $O$
   poles and another between the two $I$ poles. Contract both.
   The two copies of the forest ensure each contraction joins
   distinct vertices. The port identifications on the remaining
   ends still reverse the combined rotations, since the two
   removed links had corresponding end ports. Require the result
   to be exactly the direct network links and registrations above,
   with its induced rotations. These rotations can have positive
   genus.

These are the two copies of a tree in the
[binary identification rule](long-binary-identifications-in-the-cubic-extension.md#two-copies-of-the-forest).
A tree may serve arbitrarily many routes. A row may use the same
letter several times. Only the chosen tree rows must use distinct
letters at their two surviving occurrences. Their links are
disjoint as port incidences since each row uses its own passages.
No hypothesis about a chronological order of kills is needed.

If $D$ is the sum of the degrees of the auxiliary pairs (one pole
per pair), the exact cost is
$$
                         N=M(2d+1)+2b+D.                         \tag{3}
$$
The tree rows each use two principal occurrences. Every other
principal occurrence survives. Thus $b+D=O(Md)$ is the size
condition for this particular transfer. It charges each physical
tree edge once even if its identification is used many times.

### Which auxiliary weights must be independent?

Work over $\mathbb F_2$. Give a row its **weight** in
$\mathbb F_2^a$ by counting passages through each auxiliary pair
modulo two. Let $W$ be the span of the weights of the closed
circuits set aside in step 1 and let $k=\dim W$. If there are
many such circuits, repetitions can leave $k$ small.

Write $w_e$ for the weight of the original row giving tree edge
$e$. For an internal routing circuit $C$, take the row before
steps 1 and 2. Write $m_C$ for its principal occurrence parity
vector on the $M+b$ letters, and $w_C$ for its weight. The sum
of $m_C$ on every tree is zero because a visit to a contracted
switch contributes two occurrences. There is a unique subset
$F_C$ of tree edges whose binary boundary is $m_C$. Indeed the
incidence columns of a forest form a basis for the vectors of
even sum on each tree. Equivalently an edge is selected if the
sum of $m_C$ on one of its two sides is odd. Define
$$
             \bar w_C=w_C+\sum_{e\in F_C} w_e \pmod W,\qquad
             \ell=\dim\operatorname{span}\{\bar w_C\}_C .
$$
These are the weights after the binary identifications. Repeated
uses of a shared tree edge in a single row cancel in pairs.
Different rows can still receive the same correction.

**Exact rank formula.** The dimension of the mod-two
abelianization of the full signed presentation is
$$
                   M-c(R)+a-k-\ell .                             \tag{4}
$$
First eliminate the $b$ independent forest rows using their
principal columns. Modulo their span the principal coordinates
are the parities on the $M$ trees. The terminal rows have disjoint
nonempty supports there, one per cycle of $R$, and all other
remaining rows have zero principal support. Thus the terminal
rows add $c(R)$ to the rank, independently of their weights.
Eliminating the principal parts of the internal rows uses exactly
$F_C$ for each, leaving the stated weights. Together with the
pure auxiliary rows these contribute rank $k+\ell$. Subtraction
from $M+b+a$ proves (4).

A full pass therefore needs $\Phi(P)=P$ and $\ell=a-k$.
In particular $a-k\le q$. The **rank of the corrected weights**
must reach $a-k$ regardless of how often the trees are used. If the given weight rank counts all terminal-free rows
after forest elimination, that rank is $k+\ell$ and must equal
$a$. The genus bound below uses the pure rank $k$ alone.

These rank conditions are necessary for the nonabelian test. If
the original rows normally kill every auxiliary letter, setting
them to one leaves the group unchanged. The tree rows then give
ordinary eliminations and the remaining group is the free group
of rank $M-c(R)$ calculated above. This gives a sufficient
nonabelian certificate in that case.

## Why auxiliary-only rank limits the induced genus

For a rotation graph with $v$ vertices, $e$ edges, $f$ face
cycles and $s$ components, use $2g=2s-v+e-f$. The genus of a
disjoint union is the sum of the genera. Contracting a nonloop
edge with the induced rotation preserves genus, as does suppressing
a degree-two subdivision. We keep an isolated circuit as one
loop on one vertex.

We recall a binary form on the cycle space of a rotation graph.
This also gives a permutation proof of the rank assertion used
here. At each vertex choose any linear start for the cyclic order.
For a binary cycle $x$ let $x_i$ be the value on the edge at
port $i$, so the sum at each pole is even. Put
$$
 J(x,y)=\sum_v\ \sum_{i<j\text{ at }v} x_i y_j+\sum_e x_e y_e .
$$
Changing a start leaves the form unchanged by evenness. It is
alternating since at a vertex with $2t$ selected ends the first
sum for $x=y$ is $\binom{2t}{2}=t$ modulo two, and the $t$'s
sum to the number of selected edges. Deleting edges restricts the
form to the surviving cycle space. Two edge-disjoint circuits at
a common four-valent vertex contribute one just when their ends
alternate.

For clarity, $\operatorname{rank}J=2g$. Let $p_i$ be the sum of
$x$ on the earlier ports at its vertex. Then
$p_{\sigma i}=p_i+x_i$. The coefficient of $y_e$ for $e$ with
ends $i,\alpha i$ is $p_i+p_{\alpha i}+x_i$. For $x$ in the
radical these coefficients form a cut vector, the orthogonal
complement of the binary cycle space. Adding a constant to all
$p_i$ at each vertex therefore makes the coefficients zero.
Now $p_{\alpha i}=p_{\sigma i}$, so $p$ is constant on the cycles
of $\sigma\alpha$, and $x_i=p_i+p_{\alpha i}$. Conversely assigning
a bit to each face and taking these differences gives precisely
such a cycle in the radical, by telescoping around each vertex.
The kernel of the face assignments consists of constants on each
component, since $\sigma\alpha$ and $\alpha$ generate the same
orbits as $\sigma$ and $\alpha$. Thus the radical has dimension
$f-s$, giving rank $(e-v+s)-(f-s)=2g$. Isolated vertices can
be discarded throughout.

Now make the cycle replacement from the signed transfer on the
$a$ auxiliary pairs only. The resulting connected rotation has
genus $a$, since the original rotation was plane and the number
of faces is unchanged. Denote its cycle space by $V$ with the
form $J$ of rank $2a$. Let $U$ be the cycle space after deleting
the edges of the $a$ new cycles. This is the step 1 graph up to
subdivision, including the pure auxiliary circuits as isolated
components. The forest contractions of step 3 preserve genus.
Consequently $J|_U$ has rank $2g$, where $g$ is the genus of
the final network rotation.

The pure auxiliary circuits lie in the radical of $J|_U$, since
each is an isolated circuit there. Pairing them against the $a$
new cycles in $V$ gives exactly the weight matrix. At every
auxiliary passage the two relevant pairs of ends alternate.
Hence their images modulo the radical of $J$ on $V$ have dimension
at least $k$. To finish, choose a $2g$-dimensional nonsingular
subspace of $U$. In $V/\operatorname{rad}J$ its orthogonal
complement is nonsingular of dimension $2a-2g$. It contains the
images of those pure circuits as an isotropic subspace. Thus
$2k\le2a-2g$, proving $g\le a-k$. This part requires no assumption
on the full group. Together with (4) it gives (1).

## Consequences for program counts

Suppose the orders at the $O$ poles of the recovered network
are fixed, or range over at most $\exp(O(Md))$ choices jointly.
Let $h_i$ be the genus of the chord matching supplied at $O_i$
by the loops of its program, omitting its star port. The loop
submaps at the $I$ poles have disjoint vertex sets. Their
intersection forms are restrictions to mutually orthogonal
cycle spaces, and reversing cyclic order preserves genus.
It follows that
$$
              \sum_i h_i\le g\le a-k=\ell\le q                    \tag{5}
$$
on a pass. In particular switch visits in terminal rows cannot
supply any of the missing $\ell$ directions.

For one given cyclic order of $2d$ ports there are at most
$C^d(2d)^{2h}$ chord matchings of genus $h$. In the one-vertex
rotation, delete edges of a spanning tree in the dual. Each
deletion merges two different faces and the $2h$ remaining edges
give one face. Mark their $4h$ ends by a subset and give their
pairing in at most $(2d)^{2h}$ ways. All removed ends now occur
in known order on the single face and their matching is
noncrossing there, since reversing the deletions splits faces.
This proves the estimate including $h=0$.

At a prescribed upper bound $H$ for $a-k$, the number of distinct
passing $P$ under the stated order hypothesis is therefore at most
$$
                  \exp\big(O(Md+H\log(2d))\big).                  \tag{6}
$$
The list of the $h_i$ costs at most $(d+1)^M$ choices and the
program transitions determine the entire terminal map. The same
bound applies with any upper bound for $q$ in place of $H$.
For $\log(\#P)/(Md)$ to diverge, the construction thus needs
$(a-k)\log(2d)/(Md)$ unbounded and the same for the number of
independent corrected internal weights. If the target logarithm
is of order $Md\log d$ for growing $d$, these ranks and the
number of internal circuits have to be of order at least $Md$.

For an acyclic network $q=0$, every successful repair in this
model has $k=a$ and plane induced rotations. The same conclusion
holds if pure auxiliary rows already have full weight rank.
In this case the unlabelled direct decoder also works component
by component. A list of plane components with total size $O(Md)$
has only exponentially many encodings, including the composition
of their sizes. Thus one can drop the order hypothesis for this
case if the **recovered direct record** itself determines $P$
up to $\exp(O(Md))$ choices. If additional labelling information
is carried only by the auxiliary pairs or the trees, this last
inverse requires a separate argument. The rank restrictions do
not assume such an inverse.
