# The twelve-slot action of the free product $A_4*C_2$

Use
$$
     \Delta=\langle e,f,u\mid e^3=f^3=(ef)^2=u^2=1\rangle
                         =A_4*C_2 .
$$
On $12N$ slots fix $E,F$ acting as $N$ copies of the regular
$A_4$ action. The only variable is a perfect matching $U$.
Permutations compose rightmost first, group words run left to
right. Require transitivity and normal generation of the point
stabilizer by first returns of just
$$
                              eu,\qquad fu .                     \tag{1}
$$
Take all access paths as usual. Write $R_N$ for the number of
passing matchings on the **fixed named slots** and $L_N$ for the
number of passing subgroup conjugacy classes. Then
$$
 S_N\le L_N\le48 S_{24N},\qquad
        \frac{R_N}{12^N N!}\ \le L_N\le\
                 \frac{12N R_N}{12^N N!}.                        \tag{2}
$$
Thus the lower bound sought is equivalent to
$$
        \limsup_N \frac{\log R_N-N\log N}{N}=+\infty.             \tag{3}
$$
Equivalently if $p_N$ is the success probability of a uniform
perfect matching, the quantity is $(\log p_N+5N\log N)/N$ up to
a bounded additive term, since the denominator of $p_N$ is
$(12N-1)!!$. Even a slowly unbounded gain suffices.

## Removing the second block

Start with the [two-block test](two-block-actions-are-universal-for-the-five-returns.md)
with $T=1$. Then $H=U$. For the free generators $e,f,h$ the table
$1,A,B,D$ with
$$
          A=(FE)^{-1},\quad B=E^{-1},\quad D=B U^{-1}
$$
has the six families $e,f,ef,h,eh,fh^{-1}$. The first four are
the defining powers in $\Delta$ because restrictions to both
factors are free, and the last two give (1). To see the order
of the first factor directly, the regular twelve-slot example
has $4+4+6=14$ cycles of $E,F,FE$. The planar pair calculation
for $E,F^{-1}$ kills its stabilizer by those three families.
Thus the presented factor has order twelve, attained in $A_4$
by two three-cycles with product a double transposition.

The flag input in the two-block test has exactly these restrictions,
proving the lower inequality for $L_N$. Each table recovers $E,F,U$
up to simultaneous conjugation. This gives at most 48 readings by
colours and shores at size $24N$. The group centralizing $E,F$
has order $12^N N!$ by regularity. On a transitive triple every
automorphism is determined by the image of one site, giving (2).
In general the regular $A_4$ packets need not be a block system
for $U$. The two-block extension always gives the imprimitive
version.

## A nonabelian comparison on copies of a cube

On a packet, join the $E$-cycle and $F$-cycle of each slot by an
edge. This is the cube graph. The two subgroups of order three are
distinct, so two of their cosets meet in at most one slot. The
resulting simple cubic bipartite graph on four plus four vertices
is $K_{4,4}$ minus a matching.

For $R=E,F$ let $G_R$ have vertices the cycles of $R$, one edge
for every pair of $U$ and the given cyclic order at each vertex.
Write $a,b$ for their respective component counts. A pass requires
both graphs planar, tested separately by
$$
              c(UE)=2N+2a,\qquad c(UF)=2N+2b .                  \tag{4}
$$
Indeed the three matching restrictions $1,B,D$ and $A,B,D$ use
these two tests after identifying one of their matchings. For the
second, naming by $B$ gives $B^{-1}A=F^{-1}$ and $B^{-1}D=U$.
For the first use $B^{-1}=E$ and $B^{-1}D=U$. The cycle equalities
are necessary already for binary rank by
[the four-matching dependence count](five-returns-for-directed-walks-in-the-free-mother.md#extracting-the-smaller-group).
The triple $1,A,D$ then has
$$
            \#\operatorname{Orb}(A,D)=a+b-N                      \tag{5}
$$
since its three counts are $6N,c(UE),c(UF)$. In particular we need
$a+b\ge N+1$.

For a slot $i$ denote its two cube endpoints by $e_i,f_i$ and its
packet by $k_i$. Under (4), a connected action passes exactly when
in every group
$$
            p_{e_i}q_{f_i}^{-1}=p_{e_{Ui}}q_{f_{Ui}}^{-1}
                            \quad\text{for all }i                \tag{6}
$$
forces the existence of $s$ on packets satisfying
$$
              p_{e_i}^{-1}p_{e_{Ui}}=s_{k_i}^{-1}s_{k_{Ui}}
                            \quad\text{for all }i .               \tag{7}
$$

To prove it, fill the defining powers. The $E,F$ arrows can be
contracted in each regular packet by the planar calculation above.
The $U$ arrows give a graph $G$ on the $N$ packets with $6N$
unoriented edges. Thus before (1) the stabilizer is free of rank
$5N+1$. Use a label $z_i$ on the edge leaving slot $i$ with
$z_{Ui}=z_i^{-1}$. The first family of (1) says the products
around the faces of $G_E$ are identity, the second says the same
for $G_F$. On each planar component these conditions are equivalent
to labels being vertex differences. For instance use the planar
pair calculation on $E,U$ with identity on the $E$ arrows, so
potentials are constant around each $E$-cycle. Hence
$$
                 z_i=p_{e_i}^{-1}p_{e_{Ui}}
                    =q_{f_i}^{-1}q_{f_{Ui}},
$$
equivalent to (6). Triviality of the filled group says exactly
that the labels are differences on $G$ itself. For necessity
normalize along a tree of $G$. For sufficiency use labels with
values in the presented group, pinning tree edges. Equation (7)
kills every remaining generator.

In particular the number of solutions of (6) in a finite target
of size $h$ is at least $h^{N-1+a+b}$. For each choice of $s$
with a fixed root the resulting edge labels are distinct, and
each allows one free left multiplier on each component of the
two cubic graphs. For a pass this is exact in every finite target.
In the binary test one therefore needs rank $7N+1-a-b$ on the
$8N$ cube variables. This retains all $6N$ pair comparisons while
using only the two fixed endpoints of each slot.

[Checks of the table, component counts, cube and rank equations](verify_twelve_slot_action.py)
