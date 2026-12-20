# One interior per signed wire path suffices

Take the [paired wires](paired-wires-for-two-registrations-in-the-mother.md#arbitrary-signed-pairings-of-the-four-ports)
with $n$ indices. Products of functions here act rightmost first.
Retain only paths
$$
           A_i,\ (D_j,C_j)\ \text{or}\ (C_j,D_j),\ B_{f(i)},
                 \qquad j=g^{-1} f(i),                         \tag{1}
$$
with **both $f,g$ permutations**. The order of the two internal
ports is chosen independently per path. Count passing inputs up
to simultaneous renaming. An exponential bound here would give
one for the unrestricted sphere count, and superexponential growth
here would suffice for a sphere lower bound.

Equivalently take two permutations $u,v$, two signs $\alpha_i,\beta_i$
per index and one choice of order per path. The group test is
$$
                   x_{u(i)}^{\alpha_i}
                     = x_{v(i)}^{\beta_i} x_i.                 \tag{2}
$$
The rotation test is exactly that of the paired wires. At each
index use $X=(0,1)$, $Y=(2,4,3)$ and $Z=(5,7,6)$, with ports
$A=07,\ B=14,\ C=26,\ D=35$ in the stated socket orders. Connect
$A_i$ to the first internal port at $u(i)$ with sign $\alpha_i$,
and $B_i$ to the second internal port at $v(i)$ with sign $\beta_i$.
A positive sign matches sockets in order, a negative one swaps them.
Require connectedness and $n+2$ faces. In (1) this takes
$f=v^{-1}u$ and $g=v^{-1}$. The values on the two internal ports
at $i$ are both $x_i$, so (2) is exactly $a_i=b_i c_i$. As
[the track count](counting-signed-wires-by-pairing-their-tracks.md)
shows, the count in these units is bounded by
$C^n\lfloor 22n/113\rfloor!$.

## Reading a cubic input

Start with the [signed cubic system](three-occurrences-on-both-sides-in-at-most-seven-times-the-size.md).
There are $n$ cyclic words of length three and $n$ letters, each
occurring three times. Each letter has two poles with opposite orders
of its occurrences. A positive occurrence crosses from the positive
to the negative pole, a negative one the reverse. Turns link each
exit to the next entry on its word. The resulting connected rotation
on the poles is plane.

Colour the occurrences $I,A,B$, once each in every word and at each
letter. This is possible since the bipartite multigraph of words
against letters is three-regular. Take a perfect matching for $I$
and alternate $A,B$ on each cycle left over. Name the words by
indices and name each letter by the word of its $I$ occurrence.
Write $u(i),v(i)$ for the letters of colours $A,B$ in word $i$.
Each is a permutation.

Word $i$ has three turns, one joining each pair of colours, even
if some letters repeat. At its marked occurrence $I$, name the pole
incident with the $I,B$ turn $Y_i$ and the opposite pole $Z_i$.
Choose the letter orientation so the transition from $Y_i$ to $Z_i$
reads $x_i$. Insert a bivalent $X_i$ in the $A,B$ turn.

At $Y_i$ number the marked incidence 4, its successor 3 and its
predecessor 2. At $Z_i$ use 7, 6 and 5 respectively. Since the
orders at the poles are opposite, the other two occurrences of
this letter have socket pairs $35$ and $26$ in some order. These
are $D_i$ and $C_i$. Whichever of these occurrences has colour
$A$ supplies the first internal port, and colour $B$ supplies the
second. At $X_i$ number the side toward $A$ by 0 and that toward
$B$ by 1.

Now the two edges toward the sockets for occurrence $A$ of word $i$
come from $0$ at $X_i$ and $7$ at $Z_i$, by construction of the
turns $A,B$ and $I,A$. This is exactly one wire. The other two edges
toward occurrence $B$ come from $1$ at $X_i$ and $4$ at $Y_i$.
They give the other wire. The signs are determined, and the graph
has changed only by subdivisions. Thus no face or connectivity
condition has been lost.

Read word $i$ from the $X_i$ side of the $A$ occurrence, reversing
the cyclic word if needed. The first crossing gives
$x_{u(i)}^{\alpha_i}$, the next crosses the marked occurrence
from $Z_i$ to $Y_i$, and the last crosses the $B$ occurrence toward
$X_i$. The product is $x_{u(i)}^{\alpha_i}x_i^{-1}x_{v(i)}^{-\beta_i}$.
This proves (2) over arbitrary groups.

Conversely suppress every $X$ and put the three occurrence crossings
between $Y_i,Z_i$ at sockets $47,35,26$ respectively. Each $X_i$
recovers one three-letter word by the preceding description.
The pole rotations and all turns are restored. The choices of
letter orientations, word directions and starting points cost only
an exponential factor.

The cubic reduction cited above gives these inputs with
$n\le7(N+1)$ from unrestricted size $N$, at exponential loss.
In the opposite direction use the arbitrary signed pairing
transfer with $d=11n-3$ and count at most $6^n\,384d\,S_{16d}$
inputs. This proves the growth comparison.

## Why the internal order was left free

For a fixed colouring the first port at $i$ is $D_i$ exactly
when the successor of the marked incidence at $Y_i$ has colour
$A$. In particular changing the order of the two internal ports
is a genuine degree of freedom in this direct construction.
Take the three words
$$
                   (-1,1,-2),\quad(3,-3,1),\quad(2,-3,2)
$$
in signed-number notation. Put the three occurrences of each
letter in the displayed reading order at the positive pole, and
the reverse order at the negative pole. The rotation is connected
with five faces. The first two words force letters 2 and 1, then
the third kills 3. None of the colourings give $D,C$ at every
letter, as checked by trying the six permutations of the three
colours on each word. This example concerns the direct colouring
above only.

[Checks of rotations, signed cyclic words and the internal order](verify_one_interior_signed_wires.py)

## The all-positive fixed order is universal by a different reduction

Fix $D,C$ at every internal pair and $\alpha_i=\beta_i=1$ for
every $i$. This smaller family is **exactly the cubic square**
with no involution assumption required. Put
$$
       p=u v^{-1},\qquad q=v^{-1}u v,\qquad
       K=v,\quad Y=p^{-1},\quad Z=q .
$$
The last two letters here denote coefficient permutations.
The definitions give $p v^2=v q$, hence $K^2=Y K Z$.
Conversely recover $v=K,\ u=Y^{-1}K$, and the square equation
gives back the prescribed $Z$. At $v(i)$ equation (2) reads
$$
            x_{v q(i)}=x_{v^2(i)} x_{v(i)}.
$$
Consequently $y_i=x_{v(i)}^{-1}$ converts it to
$y_i y_{K(i)}=y_{Z(i)}$, and the substitution reverses.

To check the rotation, suppress the $X_i$ vertices.
Slot 2 at $Y_{v(i)}$ now joins slot 3 at $Y_{u(i)}$, giving
the directed $p$ cycles on the first bank. On the other bank
slot 7 at $Z_i$ joins slot 5 at $Z_{u(i)}$. The remaining links
join slot 4 at $Y_i$ to slot 6 at $Z_{v(i)}$. Thus naming the
second bank by its partners gives precisely the directed $q$ cycles.
On each bank the order is outgoing, partner, incoming. Following
an edge and then rotating gives one face per directed cycle.
On the remaining slots the first return to partner positions of
the first bank is $p^{-1}q^{-1}$. Consequently the rotation test
is joint transitivity of $Y,Z$ and
$$
                c(Y)+c(Z)+c(Y^{-1}Z)=n+2.
$$
Everything commutes with simultaneous renaming.

The [universal cubic extension theorem](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md)
therefore applies even with this fixed order and signs. In that
theorem $Y,Z$ can be prescribed with full symmetric image, so
their common centralizer is trivial. No two of its counted roots
are identified by simultaneous renaming. Thus the fixed-order
positive wire sector already carries the unrestricted growth
question, despite the obstruction for the specific colouring
procedure above. Equivalently the remaining unknown in that sector
is the permutation $v$ giving the registration between the two
banks of a fixed plane coefficient pair.
