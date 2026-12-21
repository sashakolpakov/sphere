# Short permutation words and unrestricted sheet permutations

Work in the [one matching test](one-free-involution-in-the-flag-mother.md)
of the flag mother $\Gamma=A_4*_{C_3}S_3$. We count **outputs**, with
simultaneous renaming already allowed at exponential cost. There are
two results.

* For a fixed length of permutation words, if all numerical identities
  below hold on the full parameter space, the number of passing
  matchings on $n$ names is at most
  $\exp(O(n\log\log(4n)))$. With boundedly many copies of each sheet
  action it is at most $\exp(O(n))$. In fact only a local test on
  ordinary transpositions is needed. The counted outputs need only
  pass binary rank.
* For the full group test even **one** parameter $p\in S_d$ used
  twice in each of two words suffices for the entire growth question.
  Both words are conjugations by the same diagonal action, and **all**
  parameters may be required to pass. If there is superexponential
  growth it occurs already with $t$ copies of the action where
  $t\to\infty$, $t=o(\log d)$ and $n=td$. The reduction in this
  direction increases the size very substantially.

## Three equations

Fix permutations $P,R$ and a perfect matching $Q$ on $n$ names.
Consider two permutations $a,b$ satisfying
$$
           aP=Pa,\qquad bR=Rb,\qquad cQ=Qc,\quad c=b^{-1}a .       \tag{1}
$$
The output is $Q'=aQa^{-1}=bQb^{-1}$. In the application the
three pairs from $P,R,Q$ are transitive and plane. These properties
then hold with $Q'$ as well. A binary pass means that
$$
 fP=f,\qquad gR=g,\qquad (f+g)Q'=f+g
              \quad\Longrightarrow\quad f,g\text{ constant}      \tag{2}
$$
over $\mathbb F_2$. The full test demands that for any group,
values $u_i,v_i$ constant on cycles of $P,R$ respectively and with
$u_i v_i=u_{Q'i}v_{Q'i}$ must each be constant. This is equivalent
to the pinned test by left and right normalization. In particular
it implies (2).

Use independent parameters $p_j\in S_{d_j}$. A layer on the $n$ names
has disjoint named lists of lengths $d_j$, on each of which it applies
$p_j$ or its inverse in the specified indexing. A parameter may occur
on several lists, with either orientation, in any layer. Unused names
are fixed. Arbitrary fixed permutations are allowed between layers,
before the first, and after the last. Specify $a,b$ by at most $L$
layers each. Let $t_j$ count all list occurrences of $p_j$ across
both words, ignoring unused parameters. Thus
$$
                          \sum_j d_j t_j\le 2Ln .
$$
All lists, words and fixed permutations are prescribed before counting.
No compatibility of the fixed permutations with the lists is needed.
We use natural logarithms and allow constants to depend on $L$.

## Odd uses of an arrow

At a chosen evaluation satisfying (1) label each forward arrow
$x\mapsto p_j x$ by a different binary basis vector $e_{j,x}$.
Use the same label in every copy and in reverse. Give fixed steps
zero labels. A path reads their binary sum. Express (1) by three
closed words, for instance
$$
         P^{-1}a^{-1}Pa,\qquad R^{-1}b^{-1}Rb,\qquad
                         Q^{-1}c^{-1}Qc.                          \tag{3}
$$
Call an arrow exceptional if its label occurs oddly on at least one
row of one of (3).

For each $j$ form a graph on $[d_j]$. Join $x,y$ if replacing only
$p_j$ by $p_j(x\,y)$ makes any identity (1) false. Write $\omega_j$
for its clique number, equal to one in an edgeless nonempty graph.
With $M=4L$, the number of exceptional arrows of $p_j$ is at most
$$
                 3(2M+1)(1+2t_j)^M\,\omega_j .                    \tag{4}
$$
Indeed choose a witnessing row for each such arrow. Sort by word
and by the exact set of steps using the chosen arrow, recording
the list and orientation at each such step. In a class of this
sorting draw an auxiliary directed edge $x\to y$ if the row chosen
for $x$ uses another arrow $y$ in the class. The outdegree is
at most $M$, so a subset of at least a $1/(2M+1)$ fraction is
independent in the underlying graph, by successive removal of
a vertex of degree at most $2M$ and its neighbours.

Any two different members $x,y$ of this subset are adjacent in
the graph defining $\omega_j$. Follow both old rows after swapping
the outputs of $p_j$ at $x,y$. At an indicated step the two rows
are in the same copy and use the two indicated arrows. Forward or
backward, they exchange continuations. At all other steps neither
row sees a changed arrow. Thus the new paths exchange final names,
since the number of exchanges is odd. The original starting names
were distinct by bijectivity at the first exchange. The word can
no longer be the identity. Counting classes proves (4). This
argument makes no group assumption on any neighbouring evaluation.

## How the rank forces short descriptions

Erase the labels of all exceptional arrows. Write $\alpha_i,\beta_i,
\gamma_i$ for the remaining sums on the paths of $a,b,c$ starting
at $i$. The sums on (3) vanish, so these three lists are constant
on the $P,R,Q$ cycles respectively. Moreover
$$
              \alpha_i=\gamma_i+\beta_{ci}.
$$
This follows by cancellation in $bc=a$. At an output name $s$
put $f_s=\alpha_{a^{-1}s}$ and $g_s=\beta_{b^{-1}s}$. They are
constant on $P,R$ respectively and $f_s+g_s=\gamma_{a^{-1}s}$
is constant on $Q'$. Apply (2) coordinate by coordinate.
In particular $\alpha$ is a constant vector. Mark the originally
exceptional arrows and at most $L$ more arrows, those contributing
to this constant in one row. Every unmarked arrow now occurs
evenly on **every** row of $a$.

The following count uses upper bounds $w_j\ge\omega_j$ throughout
the family to be counted. Define
$$
      e_j=\min\{d_j,L+3(2M+1)(1+2t_j)^M w_j\}.
$$
For any set $J$ of parameters to record in full the logarithm of
the number of possible outputs is at most
$$
 O_L\left(n+\sum_{j\in J}d_j\log(2d_j)+
  \sum_{j\notin J}\left(e_j\log(2d_j)+d_jt_j\log(2t_j)\right)\right).
                                                                    \tag{5}
$$
For $j\notin J$ record the marked arrows by their two endpoints.
Treat these and the parameters recorded in full as known steps.

Here is the decoding argument, including the cost of crossing
between copies. In each row of $a$ indicate which layer steps are
unknown and pair these steps by equal arrow labels. Record the
orientations and for each pair the two copy indices for that
parameter. There is no need to give the parameter name. Use indices
among all $t_j$ copies in the two words and self-delimiting integers.
A row costs $O_L(1)$ bits plus $O(\log(2t_j))$ for each unknown use.
Each list is traversed by exactly $d_j$ starting rows.

On the line of successive positions in a row, keep the known steps.
For each paired couple of unknown steps, connect the two ends
corresponding to the same forward input, and likewise the two ends
corresponding to the same forward output. These new edges identify
equal indices in two known lists once one of the names is read.
Indeed the name and the position of the step in the word identify
the current list, hence the parameter, even on a backwards traversal.
Every internal position has degree two and the start and end have
degree one, so the start leads to the end. The known steps are
invertible on their recorded domains, since the images of the marked
arrows are recorded too. This determines $a$ and proves (5).

If the identities hold for all choices of the parameters, take
$w_j=1$. This also works if only all single transposition neighbours
of the counted choices satisfy (1). Then
$e_j=O_L(t_j^M)$. Record in full those parameters with
$t_j\ge\log(2d_j)$. Their cost is $O_L(n)$. On the remainder
$e_j\log(2d_j)=O_L(d_j)$ since any fixed power of $\log(2d_j)$
is $O_L(d_j)$ here. The last term of (5) gives
$O_L(n\log\log(4n))$, or $O_L(n)$ for bounded $t_j$.
Both conclusions still hold with $w_j\le d_j^{1-\eta}$ for any
fixed $\eta>0$, with constants now also depending on $\eta$.
For a bounded number of copies it suffices even to have
$w_j=O(d_j/\log(2d_j))$.

At bounded word length this isolates an intermediate range of
multiplicities. For example if every $t_j$ is either bounded by
a fixed constant or at least $\epsilon\log(2d_j)$ with fixed
$\epsilon>0$, the unrestricted parameter test gives an exponential
bound. This permits the list sizes and the number of parameters
to grow together.

## How much of a diagonal conjugation can move between packets

Take $d$ packets of $t$ names each. On them write
$T_p(i,x)=(p i,x)$ for $p\in S_d$. Suppose (1) holds universally
for
$$
                  a=T_p^{-1}U T_p,\qquad b=T_p^{-1}V T_p
$$
with fixed $U,V$. If there is even one binary pass, both $U,V$
preserve each packet individually outside a common set of
$O(t^8)$ packets. Indeed we have $L=2$ and $4t$ list occurrences.
In the passing evaluation mark the exceptional arrows as before
and the at most four further arrows required to make both
$\alpha,\beta$ zero after erasure. If $U$ takes a name from
packet $p i$ to packet $p j$ with $i\ne j$, the corresponding
row of $a$ uses precisely the arrows at $i,j$ once each.
Both must be marked. The same holds for $V$. Taking the images
under $p$ of the marked indices proves the claim.

Consequently the number of outputs is at most
$$
                          d^{O(t^8)}(t!)^d .
$$
Specify the preimages under $p$ of the exceptional packets,
which determines $a$ there, and the internal permutation at
each remaining packet. When $t=o(\log d)$ the first factor is
$\exp(o(d))$. Thus any unbounded rate in this range has to
come from the different internal permutations.

## Why two uses with growing multiplicity suffice

Call the following special case the diagonal conjugation problem.
On $d$ copies of $t$ names write $T_p(i,x)=(p i,x)$ for $p\in S_d$.
Use two fixed permutations $U,V$ and the words
$$
                  a=T_p^{-1}U T_p,\qquad b=T_p^{-1} V T_p.
$$
Require (1) and the full group test for every $p$. Take the maximum
number of distinct matchings over fixed $P,R,Q,U,V$ satisfying these
conditions and the three transitive plane tests. Then the logarithm
of this maximum divided by $td$ is unbounded if and only if
$\log S_N/N$ is unbounded. One can restrict the forward construction
from an unbounded sphere family to $t\to\infty$ and $t=o(\log d)$.

Indeed the [one-matching transfer](one-free-involution-in-the-flag-mother.md)
bounds the number of these named matchings by $48td\,S_{2td}$.
Conversely, if the sphere rate is unbounded, the same transfer
gives fixed $P_0,R_0$ on $t$ names with unbounded normalized log
counts of matching partners. Keep one simultaneous conjugacy type
of $P_0,Q_i$ and one of $R_0,Q_i$. This loses only an exponential
factor since a transitive plane pair has a rooted plane map code
of linear length. For some reference matching in this family
choose maps commuting with $P_0$ and $R_0$ respectively taking
the reference to each $Q_i$. Restrict to common images of one
specified name $x_0$ under the two maps separately, losing at most
$t^2$. Rebase at a surviving matching $Q_0$ by composing each map
on the right with the inverse map for the new reference. We now have
$d$ distinct matchings and
$$
   Q_i=u_i Q_0 u_i^{-1}=v_i Q_0 v_i^{-1},\qquad
   u_iP_0=P_0u_i,\quad v_iR_0=R_0v_i,\quad
   u_i x_0=v_i x_0=x_0 ,
$$
with $\log d/t$ unbounded. Pass to a subsequence on which it tends
to infinity. Index the copies from zero.

Take $U=\bigoplus_i u_i$ and $V=\bigoplus_i v_i$. Use $Q$ equal
to the direct sum of $d$ copies of $Q_0$. Let $J$ cycle just
the $d$ copies of $x_0$ and define
$$
             P=(\bigoplus_i P_0)J,\qquad R=(\bigoplus_i R_0)J.
$$
Every $a$ commutes with $P$ and every $b$ with $R$ since the
local maps fix the chosen name. Both conjugations give the same
output, with matching $Q_{p i}$ on copy $i$. This proves (1).

For the three pairs each of the old cycles remains contained in a
new cycle of its generator. The join connects all copies, so all
pairs are transitive. Both $c(P)$ and $c(R)$ lose $d-1$ cycles,
and $P^{-1}R$ is conjugate to the old direct sum. Likewise
$c(PQ')$ and $c(RQ')$ each lose $d-1$ since the extra cycle
$Q'JQ'$ on the right meets one old cycle in each copy.
This proves the plane equalities. Pinning the shared $P,R$ cycles
pins the two cycles through $x_0$ in every constituent test.
The full group test therefore holds separately on every copy and
hence globally. The $d!$ outputs are distinct, and simultaneous
relabelling costs at most $td$ by transitivity of $P,R$. The
normalized logarithm is at least
$$
             \frac{\log(d!)-\log(td)}{td}
                  =\frac{\log d-O(1)}{t}.
$$
This proves the equivalence. The construction spends the entire
inventory of distinct smaller tables as a list of coefficients.
The calculation transfers an unbounded rate if present. It does
not amplify a bounded rate to an unbounded one.

[Permutation checks](verify_sheet_words.py) test swaps of two
continuations, recovery from paired occurrences in different
copies and the shared-cycle construction.
