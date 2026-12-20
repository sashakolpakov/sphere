# Paired wires for two registrations in the mother

Here is a sufficient input to the
[two-registration count](registering-two-minimal-products-in-the-mother.md).
It has one permutation, one arbitrary function, signs, and orders on
the fibres of the function. The only numerical condition left is one
rotation test on a graph of degrees two and three.

## The input

Use $n\ge1$ indices. Choose a permutation $f$, a function $g$ from
the indices to themselves, a linear order on every $g$-fibre and
two signs $\epsilon_i,\delta_i\in\{1,-1\}$ at each index. Require the
presentation
$$
       b_{f(i)}^{\epsilon_i} = b_i b_{g(i)}^{\delta_i}
                         \qquad (1\le i\le n)                  \tag{1}
$$
on $b_1,\ldots,b_n$ to be trivial.

At each index make three vertices with the indicated cyclic orders of
their slots
$$
                 X=(0\,1),\quad Y=(2\,4\,3),\quad Z=(5\,7\,6).
$$
Use four ports, each specified by an ordered pair of slots. The letters
in the last column describe the group calculation below.

| Port | Colour | Tail, head | Value |
| --- | --- | --- | --- |
| $A$ | red | $0,7$ | $a=X^{-1}Z$ |
| $B$ | blue | $1,4$ | $b=X^{-1}Y$ |
| $C$ | red | $2,6$ | $c=Y^{-1}Z$ |
| $D$ | blue | $3,5$ | $c=Y^{-1}Z$ |

For every index $i$ take the list
$$
       A_i,\ (D_j,C_j)_{j\in g^{-1}(f(i))},\ B_{f(i)} ,
$$
expanding the middle in the chosen order. Give $A_i$ sign $\epsilon_i$,
$B_{f(i)}$ sign $+1$ and both occurrences at $j$ sign $\delta_j$.
Pair successive red-blue positions, starting with the first two.
This gives $2n$ wires. On each wire connect the two tails and the two
heads when the signs agree, and cross the two connections when they
differ. These $4n$ connections pair all slots. Write $\mu$ for their
involution and $\pi$ for the given three rotations per index.

Require the graph to be connected and plane, equivalently
$$
                \langle\pi,\mu\rangle\ \text{transitive},
                   \qquad c(\pi\mu)=n+2 .                       \tag{2}
$$
Distinct inputs up to simultaneous renaming of the indices, with all orders
and signs included, count at most
$$
                384d\, S_{16d},\qquad d=11n-3 .                 \tag{3}
$$
In particular an unbounded normalized logarithm of this count would
suffice for the superexponential lower bound.

## A system with two registrations

Use right actions, so products of permutations run left to right.
Write $P,B$ for the two factors and $\Pi,S$ for their registrations.
The letter $B$ for a permutation will be distinguished from a port by
context. Put $R=\Pi P\Pi^{-1}$ and $T=S B S^{-1}$. We construct
$$
                   F=P^{-1}R=B T^{-1}.
$$
This gives $P B=R T$ without any restriction on the order of the wires.

On each group of eight slots take
$$
            \Pi=(0\,1)(2\,4\,3)(5\,7\,6),\qquad
            P=(0\,2)(1\,5\,3\,4\,6).
$$
The local $P^{-1}R$ is $(0\,7)(1\,4)(2\,6)(3\,5)$, the four
ports. Extra slots introduced below are fixed by $\Pi,P$.

Make a graph with one node per index and one edge per wire. It is
connected by (2). Select any spanning tree and distinguish its
$n-1$ wires. Use the following *local* numbers independently at each
wire, reversing the order of the blue port first if the two signs
differ.

* At an ordinary wire number the red pair $1,2$ and the blue pair
  $0,3$. Use $S=(0\,1)(2\,3)$ and $B=(1\,2)$. Then $T=(0\,3)$ and
  $B T^{-1}=(0\,3)(1\,2)$.
* At a tree wire number the red pair $0,3$ and the blue pair $1,5$.
  Add new slots $2,4,6$. Use
  $$
     S=(0\,2\,1)(3\,6\,5\,4),\qquad B=(0\,6\,3\,4\,1)^{-1}(2\,5).
  $$
  Here $B T^{-1}=(0\,3)(1\,5)$ with the other slots fixed.

The degree is $8n+3(n-1)=d$. The lengths are
$|P|=5n,\ |B|=(n+1)+5(n-1)=6n-4$, summing to $d-1$.
Every red pair is joined by $B$. At each index the red pairs join
the three cycles of $P$, since $07$ joins the doublet to the singleton
and $26$ joins the doublet to the five-cycle. Each tree wire also
joins the two indices and brings in all three new slots. Hence $P,B$
are jointly transitive. A shortest transposition expansion of their
concatenation is a tree, so $H=P B$ is full. Conjugacy gives the same
lengths for $R,T$.

The bipartite rotation graph on $\Pi,S$ cycles has orders $\Pi,S^{-1}$
and edges the slots. At the white vertices, removing all newly added
slots as pendant edges leaves two vertices of degree two per wire.
Suppress them to get precisely the rotation graph of (2). Thus
$$
              c(\Pi)+c(S)+c(\Pi^{-1}S)=d+2
$$
is equivalent to the cycle count in (2), with the same connectedness.
Indeed the uncontracted face permutation on black incidences has the
cycle count of $\Pi S^{-1}$. The last display is exactly the required
registration length sum $2d-2$ including the identity endpoints.

## Group calculation

Use potentials $h_u$ in an arbitrary group, with one value pinned.
For a factor $p$ with registration $s$ the equations of the
two-registration test say $h_u h_{u s}^{-1}$ is constant on cycles
of $s p s^{-1}$. These constants multiply to one in order on every
$s$ cycle. Renaming by $s$ identifies the corresponding positive
presentation with one letter per $p$ cycle read on the $s$ cycles.

For the eight-slot factor, in the order of its doublet, five-cycle,
singleton, denote these letters by $u,v,w$. The three words are
$uv,uvv,vwv$ up to cyclic shift. Hence $h$ is constant on each
$\Pi$ cycle, with no other condition from this factor. Call these
values $X_i,Y_i,Z_i$. At a tree wire the two words are $u^2 v,u^3 v$
up to cyclic shift for the five-cycle and doublet. Thus $h$ is
constant on each $S$ cycle there, and the three auxiliary values
are determined. At an ordinary wire the positive system has three
letters, with words $uv,vw$, so one free letter remains locally.
Directly its only equation is
$$
                        h_0^{-1}h_3=h_1^{-1}h_2 .
$$
In the original slot orientations this transmits the value of one
port to the other, inverted just when the signs differ.

At a tree wire the equations identify both pairs of connected end
values, giving the same signed transmission plus equality of the
first pair of end values. The variables at each index can be taken to
be $X_i,b_i,c_i$, with $Y_i=X_i b_i,\ Z_i=X_i b_i c_i$ and
$a_i=b_i c_i$. Pin $X$ at the root of the spanning tree. The extra
end equality uniquely determines the child's $X$ from the parent's
$X$ and the $b,c$ values. There are no further constraints on the
baselines $X_i$.

Along each list, $D_j,C_j$ have identical values. The wire equalities
therefore say exactly
$$
            a_i=b_{f(i)}^{\epsilon_i},\qquad
            c_j=b_{g(j)}^{\delta_j}.
$$
This proves (1), and all substitutions reverse over any group.
If the graph on indices is connected, (1) already implies
connectedness in (2). Otherwise assigning different constants on
different components of the slot graph would give a nonconstant
solution of the original equations. Connectedness on indices is
necessary here. A disjoint union of passing inputs still satisfies
the presentation alone.

Conversely, starting with any pairing of red and blue ports, follow
a wire from an $A$ port and continue from $C_j$ whenever the arrival
is at $D_j$. These paths match the $A$ ports to the $B$ ports by a
permutation. A closed component on $C,D$ ports only prevents a pass.
Over the binary field every such component leaves one independent
$c$ value before imposing the $n$ rows $a_i=b_i+c_i$. With $k$ closed
components these rows have $n+k$ unknowns. In their absence the lists
above are recovered, with signs uniquely normalized by fixing $+1$
at the $B$ end of each list.

## Readback

The eight-slot groups are the nonsingleton orbits of $\langle P,\Pi\rangle$.
Position 7 is the unique $P$-fixed site in its orbit. Propagating
the two permutations from there recovers the entire numbering.
The $B,S$ joint orbits of sizes four and seven recover the wires.
The $S$ cycles, after ignoring the extra sites, give the two
connections and thus their sign. This reads back the lists, the
permutation, the function and both sign assignments. The arbitrary
choice of a spanning tree costs nothing in this direction.
Name the sites in order along $H$ and apply the two-registration
count at $t=2$, giving (3).

[Checks of the two registrations, orders and presentations](verify_paired_registration_wires.py)

## Arbitrary signed pairings of the four ports

One can drop the colours entirely. Match the $4n$ ports in any
way, with a sign per wire. Use the same slot graph (2), joining
tails to tails and heads to heads for a positive sign, crossing
the two connections for a negative sign. Use the presentation
$$
        a_i=b_i c_i,\qquad
        \text{value at one end of a wire}
            =(\text{value at its other end})^{\text{sign}},
                                                               \tag{4}
$$
with values $a_i,b_i,c_i,c_i$ at $A_i,B_i,C_i,D_i$ respectively.
For connected plane inputs giving the trivial group, the count
up to simultaneous renaming is at most
$$
                    6^n\cdot384d\, S_{16d},\qquad d=11n-3.
$$

Indeed the wire graph on indices is connected and four-regular,
counting a loop twice. Orient an Euler tour and colour the two
outgoing ports at each index red and the incoming ones blue.
Use the same $\Pi$ as before. Choose $P$ separately at each
index from the following table. The words in the last column use
$u,v$ for the two cycles in displayed order and $w$ for the
singleton. They are read on $X,Y,Z$ in order.

| Red ports | $P$ | Words |
| --- | --- | --- |
| $A,B$ | $(0\,2\,4)(1\,5\,3\,6)$ | $uv,\ uvu,\ vwv$ |
| $A,C$ | $(0\,2)(1\,5\,3\,4\,6)$ | $uv,\ uvv,\ vwv$ |
| $A,D$ | $(0\,5)(1\,2\,7\,6\,4)$ | $uv,\ vvw,\ uvv$ |
| $B,C$ | $(0\,5\,4\,3\,7)(1\,2)$ | $uv,\ vuu,\ uuw$ |
| $B,D$ | $(0\,2\,6\,7\,3)(1\,5)$ | $uv,\ uwu,\ vuu$ |
| $C,D$ | $(0\,5\,4\,7)(1\,2\,3)$ | $uv,\ vuv,\ uuw$ |

In each row $P^{-1}\Pi P\Pi^{-1}=(0\,7)(1\,4)(2\,6)(3\,5)$,
and the two red pairs join the three $P$ cycles. In the last
column $uv=1$ reduces the longer word avoiding $w$ to $u=1$ or
$v=1$, then the remaining word kills $w$. Thus both the shortest
product proof and the group proof apply verbatim with (4).
For readback give the table row per eight-slot orbit. Each such
orbit has a unique fixed slot of $P$ whose number is specified by
the row. Starting there, applying $P,\Pi$ recovers all eight numbers.
This works independently of the cycle lengths since the two moves
are distinguished. Each of the six local pairs is transitive, also
seen from the red pairs since they belong to the commutator. The
two tracks at each wire now recover the signed pairing.

Another description places $C_i,D_i$ consecutively as two ends
of one internal segment carrying $c_i$. With the wires these form
paths between the $2n$ ends $A_i,B_i$ and possibly closed cycles.
The binary argument again rules out any closed cycle on a pass.
Thus (4) can use just one letter per path. Read its sign at one
end as positive and propagate using the wire signs and equality at
internal segments. Each $a_i=b_i c_i$ gives a signed triple, and
each path letter occurs exactly twice among the $a,b$ positions
counted together. There is no requirement that those two
occurrences have distinct types.
