# Scaled square circulations and exact four-packet thresholds

The independent square construction in
[bounded clock flows](bounded-clock-flows-on-a-fixed-ribbon-surface.md)
admits every integer threshold \(0,\ldots,D\), starting with just \(D+1\)
tokens per wire. The final **named colour words** recover every threshold.
For \(D=d\), forgetting the names and the lengths of monochromatic runs
still leaves
\[
  2^{(1/96-o(1))Hd\log_2 d}
  \qquad\text{records on }O(Hd)\text{ sites},\qquad H=2^{d+1}.
  \tag{1}
\]
The [whole-prefix sphere construction](routing-clock-prefixes-by-their-next-cut.md)
realizes these contracted records in \(O(Hd\log d)\) tetrahedra when
\(D=d\). Charging all individual transfers would cost \(O(HdD)\).
The logarithm of the count in (1) and the current sphere cost have the
same asymptotic order.

There is also an exact normalised subfamily: after first-return deletion
of private parked packets, its transport is the usual registered
suffix-threshold butterfly, with the lane index unchanged. This identifies
an existing permutation model inside the flow; it does not price the
geometric deletion.

## Schedule, thresholds and positive stock

Let \(d\ge4\) and \(D\ge1\). A wire is
\(x=(x_0,\ldots,x_d)\in\{0,1\}^{d+1}\). At stage
\(j=0,\ldots,d-1\), every pair \(10\to01\) in coordinates \(j,j+1\)
is a directed gate. It takes an ordered prefix from its donor stack and
prepends it, in the same order, to its receiver stack. There are \(H/4\)
disjoint gates per stage and \(K=Hd/4\) gates in total.

Initially every wire has \(D+1\) tokens of its own colour. The baseline
amount at every gate is \(D\). Its stock after stage \(j\) is
\[
                 D+1+D(x_{j+1}-x_0).
                 \tag{2}
\]

Use the complete three-stage slabs starting at
\(j=1,4,7,\ldots\), with \(j+2<d\). Fix the bits outside the four
coordinates \(j,\ldots,j+3\), requiring \(x_0=0\). The relevant six
local words are shown below. Words are written in coordinate order;
their integer values read the first coordinate as the least significant
bit.

| Name | Four bits | Integer |
|---|---|---:|
| \(A\) | \(1010\) | 5 |
| \(B\) | \(0110\) | 6 |
| \(C\) | \(1001\) | 9 |
| \(J\) | \(0101\) | 10 |
| \(E\) | \(1100\) | 3 |
| \(F\) | \(0011\) | 12 |

These six wires form a closed component of the three stages. Choose an
independent \(z\in\{0,\ldots,D\}\) and use:

| Stage | Gates and amounts |
|---|---|
| \(j\) | \(A\to B:D+z,\quad C\to J:D-z\) |
| \(j+1\) | \(E\to A:D,\quad J\to F:D\) |
| \(j+2\) | \(A\to C:D-z,\quad B\to J:D+z\) |

All other gates retain amount \(D\). The correction to stock, compared
with (2), is \((-z,+z,+z,-z)\) on \((A,B,C,J)\) after the first
stage and after the middle stage. After the third stage it is zero.
Thus choices in different slabs never accumulate a stock deficit.
Within a slab, different choices of outside bits have disjoint six-wire
components.

Every stock is at least one. On unperturbed wires this follows from
(2). On a perturbed wire \(x_0=0\), its baseline stock is at least
\(D+1\) and the deficit is at most \(D\). Its stock is at most
\(3D+1\). In particular each donor retains its original last token.
Call this token its **anchor**. The final row lengths, independent of
all thresholds, are
\[
                    L_x=D+1+D(x_d-x_0).
                    \tag{3}
\]

The number of independent thresholds is exactly
\[
             M=\frac H{32}\left\lfloor\frac{d-1}{3}\right\rfloor
              =\frac{Hd}{96}-O(H).
              \tag{4}
\]
Indeed, there are \(H/32\) outside assignments per slab. The four
varying positions and the separate fixed bit \(x_0\) use five bits.

## Indexed packet table at all three stages

At a slab entrance, write the current stacks as
\[
\begin{array}{lll}
A=A_1A_2a,&B=B_1b,&C=C_1C_2c,\\
J=J_1j_*,&E=E_1E_2e,&F=F_1f .
\end{array}
\]
Every capital packet has exactly \(D\) entries; each lowercase letter
is a single anchor. The packet occupants may have been rearranged by
any earlier slab. Write \(V[u:v]\) for the half-open indexed sublist
of a packet, omitting an endpoint when it is \(0\) or \(D\).

| Wire | After stage \(j\) | After stage \(j+1\) | After stage \(j+2\) |
|---|---|---|---|
| \(A\) | \(A_2[z:]a\) | \(E_1A_2[z:]a\) | \(E_1[D-z:]A_2[z:]a\) |
| \(B\) | \(A_1A_2[:z]B_1b\) | \(A_1A_2[:z]B_1b\) | \(B_1b\) |
| \(C\) | \(C_1[D-z:]C_2c\) | \(C_1[D-z:]C_2c\) | \(E_1[:D-z]C_1[D-z:]C_2c\) |
| \(J\) | \(C_1[:D-z]J_1j_*\) | \(J_1[z:]j_*\) | \(A_1A_2[:z]J_1[z:]j_*\) |
| \(E\) | \(E_1E_2e\) | \(E_2e\) | \(E_2e\) |
| \(F\) | \(F_1f\) | \(C_1[:D-z]J_1[:z]F_1f\) | \(C_1[:D-z]J_1[:z]F_1f\) |

The table follows by the six literal prefix operations above, including
the endpoints \(z=0,D\). It also proves that the four affected
\(D\)-packet slots, after normalising by the baseline transport, undergo
\[
\begin{aligned}
P'&=Q[D-z:]\,P[z:],\\
Q'&=Q[:D-z]\,R[D-z:],\\
R'&=R[:D-z]\,S[:z],\\
S'&=P[:z]\,S[z:],
\end{aligned}
\qquad (P,Q,R,S)=(A_2,E_1,C_1,J_1).
\tag{5}
\]
All other packet slots follow the baseline. For \(0\le a<z\), the
moving slots make the exact cycle
\[
 Q_{D-z+a}\longmapsto P_a\longmapsto S_a
 \longmapsto R_{D-z+a}\longmapsto Q_{D-z+a}.
 \tag{6}
\]
Slots outside these four selected intervals are fixed in this normalised
description. No angular phase or cyclic shift of an unaffected packet
is implicit in (5).

## Inverse using repeated colours; then anonymous records

Before stage \(j\), every token on wire \(x\) has its original colour
bit \(j+1\) equal to \(x_{j+1}\). Earlier gates have not changed that
coordinate. Reverse the stages. A post-gate receiver therefore consists
of a prefix of colours with original bit \(j+1=0\), followed by its old
stack of colours with bit \(j+1=1\). The latter is nonempty because its
anchor survives. Its maximal zero-prefix gives the exact amount,
including zero. Restore that prefix to the donor. Induction recovers
every gate amount and every \(z\).

Consequently all \((D+1)^M\) choices have distinct named outputs. After
deleting the anchor from each row, the remaining word contains
**\(D\) copies of each colour**, not one uniquely named token per
colour. Its row lengths are the known numbers
\(D(1+x_d-x_0)\), including empty rows. Reinsert the named anchors,
then use the preceding inverse. If an occurrence-labelled permutation
is wanted, recover the thresholds first and run the same program
forward on initially distinct occurrence labels. This offline
labelling is determined; it is not extra information read directly
from a repeated colour.

For the anonymous count retain the anchors. Concatenate rows in
numerical wire order, contract each maximal monochromatic cyclic run,
and forget colour names, root and orientation. Put
\(n=(D+1)H\). For a fixed resulting partition with \(r\) sites, the
number of named source outputs above it is at most
\[
                        2n\binom{n-1}{r-1}.
                        \tag{7}
\]
To see this, choose a cyclic origin and direction, and positive run
lengths totalling \(n\). Split the expanded word at (3). Its last
position in row \(x\) must have colour \(x\). These anchors force
every colour name; inconsistent assignments give no source. The
factor \(2n\) also permits an origin inside an expanded run. This is
the [previous run-contraction inverse](bounded-clock-flows-on-a-fixed-ribbon-surface.md#inverting-the-output-and-erasing-the-labels)
with the present initial stock.

Contraction need not be injective: the finite checker already finds
five named thresholds but only three contracted anonymous records at
\(d=4,D=4\). The uniform fibre bound (7), rather than exact anonymous
injectivity, is the assertion used here.

The total within-row run count starts at \(H\) and increases by at
most one per gate: only the donor cut can split an old run.
Concatenation does not increase that total. Thus
\[
 r\le H+K=H+Hd/4,\qquad
 \#\text{anonymous records}\ \ge\
 \frac{(D+1)^M}{2n\,2^{n-1}}.
 \tag{8}
\]
Taking \(D=d\) proves (1). More generally \(D\) between two fixed
positive multiples of \(d\) gives the same leading coefficient when
the exponent is written in \(Hd\log_2d\). Pigeonholing \(r\) costs
at most a further factor \(H+Hd/4\), so the leading bound holds at
one common contracted size. No factorial colour-renaming loss occurs.

## A private parked fibre is exactly a threshold butterfly

Take \(d=3\ell+1\). In the baseline, before stage \(j\), a traveller
\(D\)-packet is at the front of every wire with \(x_j=1\). A stationary
packet is present exactly when \(x_0=0\); its position is immediately
before the anchor. The original traveller address \(T\), with
\(T_0=1\), is obtained by moving the current bit \(x_j=1\) back to
position zero and shifting \(x_0,\ldots,x_{j-1}\) one place right.
At slab entrances and exits the perturbed stocks equal the baseline
stocks. At those times these are fixed slot coordinates, valid for
arbitrary current occupants. The statement is not a fixed-width
decomposition at the two intermediate levels of a perturbed slab.

Restrict to travellers with \(T\equiv1\pmod4\), and set
\[
 t=(T-1)/4.
\]
Its \(\ell\) successive three-bit digits are required to lie in
\(\{1,4\}\). These \(2^\ell\) travellers form a binary cube.
In slab \(j=1+3i\), choose thresholds only for its coordinate-\(i\)
edges in this cube; every other square has threshold zero.

The two affected traveller packets \(Q=E_1\) and \(R=C_1\)
have digit \(1\) and digit \(4\), respectively, in position \(i\).
They agree in all other digits. This follows directly by removing
the travelling bit: \(E\)'s remaining input triple is \(100\),
and \(C\)'s is \(001\). At the output the travelling bit is in the
last position, and the same normalised triples are read from \(C\)
and \(F\), respectively.

The two parked packets are at the fixed wire addresses with local
four-bit values \(5\) and \(10\). Each of these has both its first
and last three-bit subwords in \(\{2,5\}\), disjoint from
\(\{1,4\}\). Hence it cannot be used by a selected square of another
slab: an earlier or later slab tests one of those two subwords as
an untouched digit of its traveller cube. Different squares within
one slab have disjoint wires. Thus each parked packet is **private
to one selected gate**, for all \(\ell\), even when all the
thresholds are nonzero.

Identify input and output slots by the complete baseline transport.
The resulting permutation is a product of the factors (6).
Delete all private parked slots by first return. Since a parked slot
is fixed by every other factor, this deletion can be performed
factor by factor: after an orbit enters a private slot, only its
own factor can act until the orbit leaves that private set, after
which the other factors resume in the same order. Formula (6) becomes
\[
             Q_{D-z+a}\longleftrightarrow R_{D-z+a}
             \quad(0\le a<z),
             \tag{9}
\]
and all other traveller lanes remain fixed.

The result is precisely the \(\ell\)-stage suffix-threshold
butterfly on \(2^\ell\) wires and \(D\) lanes, with one independently
chosen threshold on each coordinate edge. Reversing the common lane
order makes it the prefix convention in
[threshold switches on fixed butterflies](threshold-switches-on-fixed-butterflies.md).
Every lane index is preserved. There are exactly
\[
                  (D+1)^{\,\ell 2^{\ell-1}}
                  \tag{10}
\]
different retained permutations. A traveller's input and output
determine its unique butterfly route: after stage \(i\), its
processed bits are those of the output and its remaining bits are
those of the input. Each lane occupies every switch input, so these
routes recover the full threshold array.

The deletion just used is a permutation first-return operation.
It is not the assertion that an arbitrary old sphere host permits
discarding those private packets and restoring its boundary for
free. Likewise, a cheap retained butterfly alone does not supply
the much larger full-flow anonymous source in (1).

## Verification

Run:

    python3 -B worklogs/verify_scaled_square_circulations.py

The standalone checker uses literal unit-token stacks and independently
compares the indexed table after **each** of the three stages. It
checks positivity, immutable anchors, the repeated-colour inverse,
reinsertion after anchor deletion, offline recovery of unique
occurrence labels, and the run bound. Its private-fibre check computes
first returns of the full flow permutation and compares them with a
separately implemented butterfly.

The default run passes 57 full-network fixtures through depth 13,
including 136,584 indexed local row comparisons. Six small full
families are exhausted, including their anonymous dihedral
run-contracted records. The private-fibre tests exhaust 103 arrays
at \((\ell,D)=(1,1),(1,3),(2,1),(2,2)\), and check nine further
arrays through \(\ell=4\). These finite checks protect the formulas
above; the all-size arguments are the stock, inverse and private-slot
proofs, and no native sphere test is claimed.
