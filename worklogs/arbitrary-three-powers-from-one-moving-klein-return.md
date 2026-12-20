# Three powers from one moving Klein return

Use the [one-moving-return calculation](imprimitive-registrations-in-the-klein-square-mother.md#one-moving-return-of-the-common-rotation)
in $\Gamma=(C_2\times C_2)*\mathbb Z$. The
[eleven-square](a-noncrossing-matching-from-one-moving-return-in-the-klein-mother.md)
and [thirteen-square](the-fifth-power-with-one-moving-return-in-the-klein-mother.md)
words are the two cases $p=2,q=3,r=1$ of the following family.

Fix arbitrary integers $p,q\ge2$, $r\ge1$, and
$\epsilon\in\{-1,1\}$. Set
$$
 a=(p+q)r+\epsilon,\qquad
 k=(p+q-1)(2r+1)+\epsilon .
$$
On $m$ sites take prescribed permutations $T,F$ with $T F$ full and
$c(T)+c(F)=m+1$. Solve for $M$ in
$$
        L=T M^{-r},\qquad Q=M^r F,\qquad L^p M^a=Q^q.           \tag{1}
$$
Products act rightmost first. Put arbitrary group labels on the
arrows of $M$ and keep $T,F$ bare. Multiply labels in traversal
order, using the inverse of the forward label for each reverse step.
A numerical solution passes if (1) forces all labels to be one over
every group. Then
$$
         \#\{\text{passing }M\}\ \le\ 48(4km)^2 S_{8km}.         \tag{2}
$$
In particular any additional numerical power conditions used to find
solutions must be omitted in the group test unless proved there.

## Changing the unknown

One may instead take the single unknown $P$ and use
$$
       L=T P^{-1},\quad Q=P F,\quad D=L^{-p} Q^q,\qquad
                       D P=P D,\quad D^r=P^a.                  \tag{3}
$$
Indeed $P=M^r$ and $D=M^a$ in (1). Conversely (3) gives
$$
                       M=P^{-(p+q)\epsilon}D^\epsilon .
$$
The two powers of $M$ then recover $P,D$ since
$a-(p+q)r=\epsilon$. This works also with labels, so the two
triviality tests agree. In particular one can take $P^a=1$ and
$L^p=Q^q$ numerically and retain the full equations (3) on labels.

## The cycle and the three lists

Put $s=p+q-1$, $d=s r+\epsilon$, $n=2s r+\epsilon$, and
$v=n+p+q=k+1$. Use $v$ turns in cyclic order. Between them read
the following signed letters from left to right:
$$
    U_0 F^{-1} U_1 F^{-1}\cdots U_{q-1} F^{-1}\,
           V T B_1 T B_2 T\cdots B_{p-1} T .                    \tag{4}
$$
Every $U_j,B_j$ consists of $r$ negative $M$ letters and $V$ of
$d$ positive $M$ letters. There are $n$ occurrences of $M$ in all.
Name the $F$ occurrences $F_0,\ldots,F_{q-1}$ in reading order,
and similarly $T_0,\ldots,T_{p-1}$. Turn zero precedes $U_0$.
Direct each underlying edge in the reading direction for a positive
letter and oppositely for a negative letter. Add reference loops
$F_*,T_*$ at turn zero.

Let $\phi$ be the single cycle on the $M$ occurrences reading
$$
                U_0,B_{p-1},\ldots,B_1,\overleftarrow V,
                          U_{q-1},\ldots,U_1.
$$
The arrow reverses the order inside $V$. In each other run keep
the original reading order. Use these three linear lists:

* For $M$, start at the last occurrence in $U_0$ and step by
  $\phi^{-r}$, taking all $n$ positions. This visits each once
  since $\gcd(n,r)=1$.
* For $F$, use $F_*,F_0,\ldots,F_{q-1}$.
* For $T$, use $T_*,T_{p-1},\ldots,T_0$.

Make one square per consecutive pair inside a list, in the order
$M,F,T$. There are $n-1+q+p=k$ squares. In square $j$ from zero
give the two tails the slots $4j,4j+1$ and their respective heads
$4j+2,4j+3$. Set $A,Z$ to XOR with $1,2$ respectively.

To specify the $H$ cycle at each turn, group slots by their
edge occurrence. At a tail take the comparison to the previous
list member before that to the next. At a head reverse these
orders. Omit absent comparisons. At each turn concatenate first
the group of the letter about to be read and then the group of
the preceding letter. At turn zero append, in order,
$$
                t+2,\ t,\ f+2,\ f
$$
where $t,f$ are the tails of $T_*,F_*$.

## Checking the two rotations

For $H,Z$ the graph of edges on turns is the cycle (4), with
parallel copies on internal list members and two loops at turn zero.
Each parallel pair bounds a two-step return because its endpoint
orders are opposite. Each loop has consecutive ends. Removing
extra parallel edges and loops leaves a single cycle with two
rotation returns. Thus $H,Z$ are transitive and $H Z$ has
$2+(2k-v)=v$ cycles.

For $H,A$ first keep the two references at their own separate
turns. Consider the following six-vertex rotation calculation.
There is a source and a target for each of $M,F,T$. For each
letter in (4), its two ends are at the corresponding vertices.
Join the outgoing end at a turn to the incoming end at that turn,
making one edge per turn, and do the same for each reference.
At a source take the reverse cyclic list order and at a target
the forward cyclic list order.

The internal $M$ turns run in parallel between the two $M$
vertices. Indeed each links the source at $i$ to the target at
$\phi i$. The remaining source occurrences, in the forward
cyclic list, are consecutive in the order
$$
 B_1^{\rm last},\ldots,B_{p-1}^{\rm last},
 U_0^{\rm last},\ldots,U_{q-1}^{\rm last}, V^{\rm first}.
$$
This follows by stepping backwards by $r$ along $\phi$.
Their images under $\phi$ are exactly the remaining targets,
in order
$$
 V^{\rm last},B_1^{\rm first},\ldots,B_{p-1}^{\rm first},
 U_0^{\rm first},\ldots,U_{q-1}^{\rm first}.
$$
Since $\phi$ commutes with the list shift, the complementary
intervals match in opposite vertex orders. The other parallel
families follow directly from the $F,T$ lists.

For clarity, suppress each parallel family to a single edge.
The following array names the edges and gives the resulting
rotations. Here $+$ denotes the source and $-$ the target.
$$
\begin{array}{c|c@{\qquad}c|c}
 x&M^+ M^-&M^+&(x,c,a,g)\\
 a&M^+ F^-&M^-&(e,f',b,x)\\
 b&F^+ M^-&F^+&(c,b,d')\\
 c&F^+ M^+&F^-&(d',a)\\
 d'&F^+ F^-&T^+&(e,g,h)\\
 e&M^- T^+&T^-&(h,f')\\
 f'&T^- M^-&&\\
 g&M^+ T^+&&\\
 h&T^+ T^-&&
\end{array}
$$
All families are nonempty since $p,q\ge2$ and $d\ge2$.
The five returns on these nine edges read
$$
             a d' c,\quad c b x,\quad x e g,\quad f' h e,
                          \quad g h f' b d' a .
$$
This is connected with Euler equality. Restoring the parallel
families adds a two-step return for each extra edge.

Now split each vertex into a path on its list members, joined
in linear list order. At each member keep its turn edge and
use the prescribed previous and next orders. Contracting this
path gives back the stated rotation, as the order at a source
is reversed and that at a target is forward. Instead contract
all the turn edges. Each joins two distinct occurrence ends,
and these edges form a matching. The resulting rotation is
precisely $H,A$ with the reference turns still separate. These
splits and contractions preserve connectivity and the number
of returns. There are $v+2$ vertices and $2k$ edges, giving
$v-2$ returns.

Finally the long return $g h f' b d' a$ encounters in order
the $T_*$ reference from source to target, turn zero from the
$T_{p-1}$ head to the first $U_0$ head, and the $F_*$ reference
from source to target. In the $f'$ bundle this is the edge
adjacent to the reference at $T^-$, since $T_{p-1}$ immediately
follows $T_*$ there. At $M^-$ this is the last $f'$ edge before
$b$. Thus, after contraction, one return meets $t+2$, the
first slot $u$ at turn zero, and $f+2$ in that cyclic order.
Appending the reference slots as prescribed postcomposes the
rotation by $(u, t+2, f+2)$, the reverse order, splitting this
return into three. Hence $H,A$ are transitive with $c(H A)=v$.

## Lifts, labels and recovery

All transports are one except
$$
        h_f=T F,\qquad z_f=F,\quad z_{f+2}=F^{-1},\quad
                           z_t=T,\quad z_{t+2}=T^{-1}.
$$
The two lifted pairs remain transitive by the full root return.
Each of $H$ and $H A$ has one prescribed full return and all
other returns trivial. The singleton $H Z$ cycles at $f,t$
have returns $F,T$. The steps at $t+2,f+2$ occur consecutively
and contribute $(T F) F^{-1} T^{-1}=1$. The three lifted cycle
counts are therefore $k m+1$.

Normalize the registration $g_0=1$ at turn zero, where a single
pin kills all root labels. On an edge $i\to j$ of transport $z$
the registered value is $g_j^{-1}z g_i$. The square condition
equates these values along each list. This gives the bare values
$T,F$ on the last two lists by their references and a single
unknown $M$ on the first. The second edge of each comparison
selects a tree on the turns, omitting just the first $M$ list
member from (4).

For a signed letter $X$ from turn $i$ to $i+1$ in reading order
one has $g_{i+1}=g_i X^{-1}$. Thus these values determine the
registration uniquely. Conversely the recursion closes precisely
when the reverse product of (4) is one. This reads
$$
                  (T M^{-r})^{p-1}T M^d=(M^r F)^q,
$$
which is (1) because $d=a-r$. All substitutions work with
arbitrary labels. At $m=1$ the relation becomes $M^\epsilon=1$,
so the base passes. The
[bound on forgetting the block system](imprimitive-registrations-in-the-klein-square-mother.md#the-cost-of-forgetting-the-blocks)
now gives (2).

[Checks of the lists, rotations, powers and labels](verify_arbitrary_klein_powers.py)
