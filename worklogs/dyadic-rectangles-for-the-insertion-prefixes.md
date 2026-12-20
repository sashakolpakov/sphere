# Dyadic rectangles for the insertion prefixes

Let $N=2^d$ with $d\ge0$. Use the occupied set
$$
            S_0=\{(i,j)\in\{0,\ldots,N\}^2:N\mid ij\}.
$$
It includes the two axes. Write $s$ for the number of occupied sites
off the axes. There is a free basis with exact costs below and
$$
       s=\tfrac12(d+2)N,\qquad
       W+P\le \tfrac{45}{4}s+4N+1,                              \tag{1}
$$
where $W$ is the inventory of inserted words and $P$ is the sum of
the lengths of the individual insertion prefixes. This gives a linear
cost for the base array in the
[permutation search](one-cut-per-merge-suffices-for-the-permutation-test.md#from-differences-to-individual-prefixes).
The different freely chosen rectangles below are witnesses for this
one array. A lower bound on the number of permutations needs different
arrays.

## The array rule

For any occupied set, take time order by increasing row $i$, with
decreasing $j$ within a row. Spatial order is by increasing column
$j$, with decreasing $i$ within a column. Specify group elements
$A_{ij}$ for $0\le i,j\le N$, with $A_{-1,j}=A_{i,-1}=1$, and set
$$
 w_{ij}=A_{i,j-1}^{-1}A_{ij}A_{i-1,j}^{-1}A_{i-1,j-1}.           \tag{2}
$$
Require $w=1$ off the occupied set. Then $A_{ij}$ is the product in
spatial order of the words in rows through $i$ and columns through
$j$. Indeed
$$
       A_{ij}=A_{i,j-1}w_{ij}A_{i-1,j-1}^{-1}A_{i-1,j},
$$
where the last two factors read the old part of column $j$.
This also recovers all $A$ from just the occupied words.
The prefix seen when inserting $(i,j)$ is $A_{i-1,j-1}$ by the
two tie conventions. Row and column counts recover the occupied set
from the permutation by cutting its two orders into their known
bands.

## Rectangles and the basis

For an interior occupied site $x=(i,j)$ let $a=v_2(i)$, $b=v_2(j)$
and $u=a+b-d$. Choose any $t,l\ge0$ with $t+l=u$, independently at
each site. Put $\alpha=a-t$, $\beta=b-l$. Attach a distinct free
letter $z_x$ to the half-open rectangle
$$
    [i-2^\alpha,i)\times[j-2^\beta,j),\qquad \alpha+\beta=d .
$$
Both intervals are aligned to their lengths. The four corners
lie in $S_0$. At a fixed scale $\alpha$ the rectangles are disjoint,
since they are distinct tiles of the same dyadic grid. Define
$$
       A_{pq}=R_p\left(\prod_{x:\ (p,q)\text{ in its rectangle}}
                           ^{\text{increasing }\alpha} z_x\right) C_q .
$$
The guard letters $R_0,\ldots,R_N,C_0,\ldots,C_{N-1}$ are additional
independent generators, and $C_N=1$. The maximum depth of the product
of rectangle letters is at most $d+1$.

Assuming (2) is trivial at the empty sites, the occupied words form
a free basis. The array rule recovers all $A$. The last row and
column meet no rectangle, so $A_{p,N}=R_p$, $A_{N,q}=R_N C_q$
recover the guards. In $A_{i-1,j-1}$ every contributing rectangle has
anchor $(i',j')$ with $i'\ge i,j'\ge j$. The one at $x$ occurs
exactly once. Thus decreasing $i+j$ recovers every $z_x$.
There are exactly $s+2N+1$ generators and this many occupied words,
so surjectivity gives a free basis by Hopficity.

## Local calculation

Consider the four array entries at rows $p-1,p$ and columns $q-1,q$
for $p,q>0$. Set $a'=v_2(p)$ and $b'=v_2(q)$. Scales
$\alpha<d-b'$ cannot change across the column boundary $q$.
Scales $\alpha>a'$ cannot change across row boundary $p$.
When $a'+b'<d$, split after $\alpha=a'$. The four products
have the form $L_i T_j$ there, which gives $w_{pq}=1$.

At an interior occupied site the four words have the form
$L_i K_{ij} T_j$, where $L$ includes $R_i$ and the scales below
$d-b'$, and $T$ includes the scales above $a'$ and $C_j$.
The remaining scales $d-b'\le\alpha\le a'$ contribute exactly
the letters of rectangles having this site as a corner, each
in one of the four $K$ words. Substitution gives
$$
 w_{pq}=T_{q-1}^{-1}
   K_{p,q-1}^{-1} K_{pq} K_{p-1,q}^{-1} K_{p-1,q-1} T_{q-1}.
$$
The middle uses distinct letters and includes the anchor at $(p,q)$.
Its letters are disjoint from those of $T$, so the displayed length
is the number of incident corners plus $2|T_{q-1}|$.

At $(p,0)$ for $p>0$ use $A_{p0}A_{p-1,0}^{-1}$. The common
suffix cancels, leaving exactly two row guards and the corners
there. At $(0,q)$ for $q>0$ use $A_{0,q-1}^{-1} A_{0q}$. The
common prefix cancels, leaving the corners and one or two column
guards, just one at $q=N$. At the origin $w=A_{00}$ counts two
guards and the corners. Thus the axis guards in $W$ cost $4N+1$
in total.

## Exact cost

The interior prefix samples meeting the rectangle of $x=(i,j)$
come from the occupied sites in
$$
                (i-2^\alpha,i]\times(j-2^\beta,j].
$$
There are none strictly inside. There the valuations would be
strictly below $\alpha,\beta$. On the bottom row the column
must be a multiple of $2^{d-a}$, giving $2^t$ choices. On
the right column the row must be a multiple of $2^{d-b}$,
giving $2^l$ choices. Count the corner only once. Of these
samples exactly the $2^l-1$ on the right column above the
corner put $z_x$ into the suffix $T_{q-1}$ of the local calculation.

Each interior sample uses two guards in $P$ and one in $T$.
Axis samples have empty prefix. Counting all four corners of
every rectangle, including those on the axes, gives
$$
 \begin{aligned}
 P &=s+\sum_x(2^t+2^l),\\
 W &=4s+2\sum_x2^l+4N+1,\\
 W+P&=5s+\sum_x(2^t+3\cdot 2^l)+4N+1 .                         \tag{3}
 \end{aligned}
$$
The sums here use the interior sites only.

The number with excess $u\ge r$ is
$$
       T_r=(d-r+2)2^{d-r-1}\quad(0\le r\le d).
$$
Indeed both coordinates must be divisible by $2^r$. Divide both
by this power and use the same base count at $d-r$. For the base
count, each valuation $a<d$ supplies $2^{d-a-1}$ rows with $2^a$
allowed columns. The last row has $N$ columns. This proves the
formula, including $T_0=s$ and $T_r\le s2^{-r}$.

The last sum in (3) is minimized pointwise by
$t=\min(u,\lfloor u/2\rfloor+1)$, $l=u-t$, as follows by
comparing adjacent choices. The minimum $f(u)$ starts at four.
Its first increase is one, and for $k\ge1$
$$
       f(2k)-f(2k-1)=2^k,\qquad
       f(2k+1)-f(2k)=3\cdot 2^{k-1}.
$$
Using $T_r$ to sum these increases bounds $\sum_x f(u)$ by
$$
 s\left(4+\tfrac12+\sum_{k\ge1}
        (2^{-k}+3\cdot 2^{-k-2})\right)=\tfrac{25}{4}s,
$$
proving (1). For the simpler balanced choices
$t=\lceil u/2\rceil$, $l=\lfloor u/2\rfloor$, the same tail
sum gives $\sum_x 2^t\le 2s$ and $\sum_x 2^l\le 3s/2$.
Thus $P\le 9s/2$ and $W\le 7s+4N+1$ also follow separately.

[Direct checks of the array, rank, insertion order and exact costs](verify_dyadic_insertion_prefixes.py)
