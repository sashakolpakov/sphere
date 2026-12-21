# Trace loss from the four corners of a virtual packet

At the original index of the flag mother $\Gamma=A_4*_{C_3}S_3$,
$$
                     S_N\le H_N\le C^N N^{3551N/25000}.
$$
The exponent coefficient is $0.14204<1/7$. The hypothesis is
full rational return rank. Full rank of the integer matrix
modulo a prime also suffices.

We use every possible four-row relation of the packet form.
Grouping its corners incurs a trace loss when different packets
cannot match all four corners. This gives six bounds for the
remaining dimension after successive disclosure thresholds.
No enumeration of links is needed.

## Input and reductions

Use transitive actions of $\Gamma$ on $12N$ flags free on
both factors. The packet graph has $N$ vertices from the
$A_4$ orbits and $2N$ edges from the $S_3$ orbits, called rows.
Each row has three slots. In the
[original-index transposition](counting-the-slots-of-independent-flag-packet-relations.md#permutations-at-the-original-index),
the fixed permutations are $\sigma=uv$ and $\kappa=av$, with
$\kappa$ pairing the ports by turns. The two cycles of $\sigma$
on one alternating $u,v$ circuit are its poles. We seek the
matching $v$ between poles. Each letter is one such circuit,
one crossing per slot. The signed exponent matrix maps letter
values onto the $n=N+1$ dimensional space of row circulations.
The initial records including the fixed turns and a tree of
letters cost $O(N)$ bits and leave $n$ independent columns.

Run the [two-walk code](identifying-signed-classes-by-two-walks-in-the-flag-mother.md).
A class groups unknown letters with specified relative signs,
and has two sides, also called poles. A short walk between
opposite poles of a class allows its disclosure. Two short walks
between corresponding poles of two different classes allow
their merger using that correspondence. These are injective
restrictions of the assignment space, preserving full column
rank. The code uses a weight threshold for classes and a fixed
maximum walk length $P$, specified below. At a stopped state
there are no overweight classes and neither walk rule applies.

Write $d$ for the remaining number of classes, $j$ for the
cumulative number of genuine binary joins and $K=n-d-j$.
At a stopped state each nonzero projected row uses three distinct
classes. Different supports meet in at most one class, and
repeated supports have identical signed words up to cyclic
order and reversal. Keep one representative per support.
There are $T$ such representatives of rank $d$. Set
$$
              e=2d-T,\qquad h_x=\#\{R:x\in R\},\qquad
                          \sum_x h_x=3T .
$$
The graph $G'$ on the $2d$ poles has three turns per support
and is simple. All walks here use these current turns.
Each turn can use the usual shortening through disclosed letters.

We use the following input from the
[quotient by turn sums](quotienting-by-the-turn-sum-in-each-flag-row.md#projecting-the-corner-vectors).
Orient the three turns per representative by one traversal of its
word. In each original packet with four active rows the six slots
are in six different classes. Its four rows give a signed
dependency, and the oriented turns split into four corner triangles.
Project the corner vectors in the $3T$ turn coordinates modulo
the line of $(1,1,1)$ on each support. Their rank is at least
$$
                     2T-A-h+d_0\ \ge\ 2T-d-K .                 \tag{1}
$$
Here $A$ counts the packets with four active rows, $h$ counts
modified circuits meeting the active rows and $d_0$ counts
genuine binary components. The inequalities used are the raw
corner rank after coalescing row copies, and
$A+h-d_0\le N-j$. They do not require any bound on the degrees.
In particular adding extra packet types can only increase this
projected rank.

## Virtual packets and two consecutive disclosures

We recall the local argument of
[virtual packets at the first label](virtual-packets-at-the-first-label-in-the-flag-mother.md#four-row-relations).
At a class $x$ write the rows $R_i=\{x,y_i,z_i\}$ with turns
$$
                 x^+y_i^+,\qquad x^-z_i^+,\qquad y_i^-z_i^-.
$$
The $2h_x$ neighbors are distinct. By the
[local exclusions](a-second-paid-step-after-a-degree-six-disclosure.md#a-local-choice-of-a-pair)
a different row cannot contain $y_i,z_j$. A row containing
two $y$ labels has their turn on the two plus poles, and
similarly for two $z$ labels. In particular a different row
uses at most two neighbors.

A virtual packet is the set of four supports
$$
        R_i,\quad R_j,\quad \{y_i,y_j,w\},\quad \{z_i,z_j,w\},
                    \qquad i\ne j .
$$
Linearity makes $w$ unique for $i,j$. All six labels are distinct.
The same pole of $w$ must meet $y_i^-$ and $z_i^-$, or the turn
$y_i^-z_i^-$ gives a disclosure. Thus using four formal indices
$a,b,i,j$ the labels are the edges $ab,ai,bi,aj,bj,ij$, with
poles at the corresponding ends. The four signed rows have the
alternating triangle relation with coefficients $\pm1$. Their
oriented turns with these coefficients are the four directed
corner triangles, one at each index. Two corners contain opposite
poles of the common label.

The pattern appears at every one of its six labels by the same
exclusions. Any two of its rows determine the whole packet.
Indeed they share a label, and at that label their two remaining
pairs must be joined in the two prescribed banks. The witness
is unique. We take all such packets once per set of four supports.
This includes all original packets used in (1) up to a common
orientation sign. Let $a_*$ be their number and $p_R$ the number
containing support $R$. Then
$$
              4a_*=\sum_R p_R,\qquad p_R\le h_x-1\quad(x\in R).
                                                                    \tag{2}
$$

One paid disclosure of $x$ and its disjoint binary joins lose
$1+h_x$ dimensions. In addition, a row $R=\{x,y_i,z_i\}$
permits two paid disclosures with total dimension loss
$$
                    h_x+h_{y_i}+h_{z_i}-p_R.                   \tag{3}
$$
For clarity, after disclosing $x$ merge each $y_j,z_j$ into $m_j$.
The remaining supports through $m_i$ number
$h_{y_i}+h_{z_i}-2-p_R$. Only the last two rows of a virtual
packet above can become duplicates, since a coincidence with two
unchanged labels would violate linearity. Take one row per support
through $m_i$ and disclose $m_i$ immediately. The resulting pairs
are a forest. A vertex $m_j$ has degree at most one, because two
different witnesses on $\{y_i,y_j\}$ and $\{z_i,z_j\}$ would be
merged by two walks through $y_i^-z_i^-$ and $y_j^-z_j^-$.
A cycle on the other vertices would use labels each of which
occurred with both $y_i$ and $z_i$. At an edge from $\{y_i,s,t\}$
of that cycle, both $s,t$ would be in the bank of $z_i$ at
$y_i$, contradicting their opposite banks. The case of an edge
from $\{z_i,s,t\}$ is identical. We can take every forest join,
with either sign on each edge. These are genuine binary joins on
separate rows. No intermediate walk reductions are needed and
the second mate is paid even if overweight.

## A matrix with bounded propagation

Suppose $h_x\le H$, where $H\in\{4,5,6\}$. Take an integer matrix
$U_0$ with one column per oriented corner of every virtual packet,
in the $3T$ unquotiented turn coordinates. Choose the orientations
within each packet to give its signed dependency. Let $B$ have
one column of four ones per packet on its four corner positions,
zero elsewhere. Its columns have disjoint supports and
$B^{\mathsf T}B=4I$. Set
$$
 U=D^{-1/2}U_0,\qquad D_{tt}=\max(1,p_R)
       \ \text{for a turn }t\text{ on }R,\qquad
 S=UB,\quad z=\operatorname{rank} S .
$$
Each row of $U_0$ on $R$ has $p_R$ entries of absolute value
one. The packet sums lie in the per-row turn-sum lines and give
the dependencies on the signed row representatives. In particular
$z\le T-d$. The normalization is invertible and preserves the
turn-sum lines. Hence for $r=\operatorname{rank} U$, (1) gives
$$
                          2T-d-K\le r-z.                        \tag{4}
$$

Every column has three occurrences. Rowwise Cauchy-Schwarz
therefore gives $0\le UU^{\mathsf T}\le3I$.
Fix a positive integer $\ell$ and use
$$
 q(t)=\frac13\sum_{i=0}^{\ell-1}(1-t/3)^i,\quad
 F=U^{\mathsf T}q(UU^{\mathsf T})U
    =I-(I-U^{\mathsf T}U/3)^\ell,\quad
 M=\tfrac14 B^{\mathsf T} F B .
$$
Both matrices are positive semidefinite contractions.
Since $q$ is positive on $[0,3]$, $M$ has rank $z$.

Take $P\ge2\ell+5$ for the two-walk cutoff. If an entry of $F$
is nonzero, its corners can be joined by at most $\ell$ steps
between triangles sharing a turn, by the polynomial in
$U^{\mathsf T}U$. Any pole of one corner is then within
$\ell+1$ edges in $G'$ of any pole of the other. Within a packet
$F$ is diagonal, since two distinct corners would give a walk
between opposite poles. Between different packets its $4$ by $4$
block is supported on a partial matching. Two entries in a row
or column would again give a disclosure via their common corner.
Moreover **each such partial matching has size at most three**.
If all four corners corresponded, every one of the six labels
would have short walks at both poles to the corresponding label
of the second packet. Different labels would be merged by the
two-walk rule. Thus all six agree and the four supports coincide,
contrary to taking the packet only once.

## Trace gap

Write $m=\operatorname{tr}F=4\operatorname{tr}M$ by diagonality
of the within-packet blocks. The block support bounds and
Cauchy-Schwarz give
$$
 m\ge\operatorname{tr}F^2
   \ge4\sum_i M_{ii}^2+\tfrac{16}{3}\sum_{i\ne j}M_{ij}^2.
$$
Hence $4\operatorname{tr}(M-M^2)\ge\sum_i M_{ii}(1-M_{ii})$.
For $0\le t\le1$, $1-t\ge t-t^2$. Applying this to the $z$
positive eigenvalues of $M$ gives
$$
                  4z-m\ge\sum_i M_{ii}(1-M_{ii}).              \tag{5}
$$

To bound each diagonal from below, take a normalized corner
column $u$ of $U$, and write
$\alpha=\|u\|^2=\sum_{t\in u}1/p_{R(t)}\ge3/(H-1)$.
Distinct columns share at most one turn, since two common turns
would specify two different common supports and thus the entire
packet. Different corners in that packet have disjoint turns.
It follows that
$$
 \langle u,UU^{\mathsf T}u\rangle
      =\alpha^2+\sum_{t\in u}\frac{p_{R(t)}-1}{p_{R(t)}^2}
      \le \alpha+\tfrac23\alpha^2.
$$
The polynomial $q$ is convex and decreasing on $[0,3]$. Applying
Jensen's inequality to the eigenvalues with weights from
$u/\|u\|$ proves
$$
 \begin{aligned}
  u^{\mathsf T}q(UU^{\mathsf T})u
   &\ge \alpha q(1+2\alpha/3)\\
   &\ge \frac{3}{H+1}\big(1-(2/3)^\ell\big).
 \end{aligned}
$$
This is a diagonal entry of $F$. For $\ell\ge9$ we can therefore
use $M_{ii}\ge\beta=26/(9(H+1))$ since $M_{ii}$ averages four
such entries. From (5) we get $4z-m\ge\beta(a_*-m/4)$, or
$$
                        m\le4z-\frac{4\beta}{4-\beta}(a_*-z).
                                                                    \tag{6}
$$

The trace approximates the rank **uniformly** at a fixed cutoff.
Here are explicit constants to make the error independent of $N$.
Take $b=10^8$ and $\ell=3b\,2^b$. The product of the $r$ positive
eigenvalues of $UU^{\mathsf T}$ is at least $5^{-r}$. Indeed it
is the sum of the principal minors of order $r$, and Cauchy-Binet
includes the square of a nonzero integer minor of $U_0$ divided
by a product of $r$ normalization factors at most five each.
There are consequently at most $4r/b$ positive eigenvalues below
$2^{-b}$, since all eigenvalues are at most three and $15<2^4$.
Each remaining positive eigenvalue loses at most
$(1-2^{-b}/3)^\ell\le1/(1+b)$ in replacing its contribution
one to the rank by its contribution to $m$. Since $r\le3T\le6d$,
$$
                     r\le m+10^{-6}d.                           \tag{7}
$$
The zero-rank case is immediate. The argument works for any
larger $\ell$ also. These large constants enter only the linear
remainder of the final code.

## Thresholds

For each integer $g$ from $16$ down to $11$, work until there
is no single paid disclosure giving at least $g/2$ dimensions
and no pair (3) giving at least $g$. At such a stop
$$
 H=\lceil g/2\rceil-2,\qquad h_x\le H,\qquad
                  \sum_{x\in R} h_x\le g-1+p_R .
$$
By (2) and $z\le T-d$ this gives
$$
 4(a_*-z)\ge\sum_x h_x^2-(g+3)T+4d
                   \ge \alpha_g d-\gamma_g e ,
$$
where the second inequality uses
$h_x^2\ge(2H-1)h_x-H(H-1)$ and
$$
            \gamma_g=6H-g-6,\qquad
            \alpha_g=2\gamma_g+4-H(H-1).
$$
The six cases are as follows.

| $g$ | $H$ | $\gamma_g$ | $\alpha_g$ | $\gamma_g/\alpha_g$ |
|---|---:|---:|---:|---:|
| 16 | 6 | 14 | 2 | $7$ |
| 15 | 6 | 15 | 4 | $15/4$ |
| 14 | 5 | 10 | 4 | $5/2$ |
| 13 | 5 | 11 | 6 | $11/6$ |
| 12 | 4 | 6 | 4 | $3/2$ |
| 11 | 4 | 7 | 6 | $7/6$ |

In each case $\beta(\gamma_g+1)\ge4$, so the coefficient of
$a_*-z$ in (6) is at least $4/\gamma_g$. By (4), (6), (7)
and $z\le T-d$,
$$
 \begin{aligned}
  K &\ge e + \tfrac4{\gamma_g}(a_*-z)-10^{-6}d\\
    &\ge (\alpha_g/\gamma_g-10^{-6})d .
 \end{aligned}
$$
Thus the dimension at stop $g$ satisfies
$$
             d\le r_g K,\qquad
             r_g=\gamma_g/\alpha_g+10^{-4}.                    \tag{8}
$$

## Encoding

At each stage first exhaust all free reductions, including
overweight disclosures. When the stage can continue take a
qualifying single or pair and repeat. Use the fixed walk cutoff
above throughout. The pair calculation permits the deliberate
second payment without intermediate reductions. In particular
the local estimates apply only at stopped states, and repeated
supports can be suppressed anew there. Once stage $11$ ends,
apply the existing [one-fifth finish](identifying-signed-classes-by-two-walks-in-the-flag-mother.md#stopping-at-a-prescribed-state).

Let $s_g$ be the number of paid disclosures at stage $g$, counting
a pair twice. Set $s_{10}$ to one fifth of the dimension at the
end of stage $11$. Write $f$ for all dimension losses before that
finish other than paid disclosures and the genuine binary joins
counted by $j$. Then
$$
 f+\sum_{g=10}^{16}(g/2)s_g\le n,\qquad
 \sum_{i<g}(i/2)s_i-r_g\left(f+\sum_{i\ge g}s_i\right)\le0
                                    \quad (16\ge g\ge11).
$$
The second family follows from (8) since the size at that stop
must accommodate the later losses, and $K$ there counts the
payments so far and at most $f$ other losses.

Multiply the first inequality by $3551/25000$ and the following
six, in decreasing $g$ order, by $10^{-6}$ times
$$
                   (4897,6833,8542,10360,12333,15000).
$$
Every $s_i$ has coefficient at least one and $f$ has coefficient
at least $1/200$. Hence
$$
                  \sum_{g=10}^{16}s_g+f/200
                           \le (3551/25000)n.
$$
The two-walk code with weight threshold
$L_0=\max(1,\varepsilon\log_2(2n))$ uses at most
$$
   \left(\sum_g s_g\right)\log_2(2n)
         +O_P\big(n+(n/L_0)\log_2(2n)+L_0 f\big)
$$
bits. It reconstructs the paired poles by the local walks and
the explicit mates, without transmitting the reduction order.
The fixed path bound is chosen before $\varepsilon$. Choose
$\varepsilon$ small enough that $f\log_2(2n)/200$ covers the
last error, allowing a linear term for the minimum threshold.
All other errors are linear. Substituting $n=N+1$ proves the
claim.

[Exact rational verification](verify_virtual_packet_trace.py)
checks the constants, the spectral identities on signed corner
systems, and the cost coefficients.
