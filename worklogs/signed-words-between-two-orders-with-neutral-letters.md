# Signed words between two orders with neutral letters

In the free mother $F(t,p,q)$ use first returns of
$t,p,q,pt,qt,qp^{-1}$ with all access paths. There is a direct
construction in which the only free permutation to be retained
is the order of the letters. One can put arbitrary numbers of
occurrences at each letter. Two noncrossing matchings then give
the entire remaining group over ordinary noncommuting variables.

## The input and bound

Use $s\ge 1$ neutral symbols $R_i$, indexed cyclically starting at
zero. Interleave $n\ge1$ variables $Y_j$ in two orders as follows.
For $i=0,\ldots,s-1$ list
$$
                   R_i,\ A_i \qquad\text{or}\qquad R_i,\ B_i ,
$$
where $A_i,B_i$ are lists of variables. Each variable appears
once in each order. Empty lists are allowed. Name the variables
by first appearance in the first order. Fix the two vectors of
list sizes, each of sum $n$.

Replace each symbol by a block of occurrences of any length,
including zero. Use the same occurrences in both orders, in the
same order inside each block. Let their total number be $d$.
Choose a noncrossing perfect matching in the first expanded order
and another in the second. Call the matching involutions $p_*,q_*$.
On each alternating component start at any occurrence, take a
$q_*$ step, then a $p_*$ step, and continue to the start. Read
the signed word on the visited occurrences with alternating signs
starting positive. Erase the neutral occurrences **after** assigning
the signs. Require these words to present the trivial group on the
$n$ variables. Starting elsewhere gives a cyclic conjugate or its
inverse. A two-occurrence component is read just once.

Write $D$ for the number of successful inputs with these list
sizes and this total length, counting also the choices of
multiplicities and both matchings. Put
$$
                       M=2s+6n+d .
$$
Then
$$
                      D\le 48M\, S_{2M}.                         \tag{1}
$$
For example, with $s=n$ and one variable per list, write the
orders as $R_i,Y_i$ and $R_i,Y_{\sigma i}$. A set of $K$ different
permutations for which the signed words can be made trivial as
a presentation at a common $d$ gives
$$
                     S_{16n+2d}\ge \frac{K}{48(8n+d)}.             \tag{2}
$$
For a range of $d$ one can sum (1) over the range. No
permutation of the variable names is lost. In particular any
family with $\log K/(n+\max d)$ unbounded suffices.

## The permutation action

Take one $t$ cycle per symbol. Think of a position on a cycle as
an occurrence on an arrow from the first of two sites to the
second. The two matching involutions $p,q$ pair the occurrences
at the first and second site respectively. On the $d$ given
occurrences they are $p_*,q_*$. Complete them by the following
$2s+6n$ positions. On each line pair successive positions $0,1$,
$2,3$, etc. by $q$ and use the other alternating pairing for $p$.
The displayed signs indicate the direction of traversal.
$$
 \begin{aligned}
 C_i &: R_i R_{i+1}^{-1},\\
 W_j &: Y_j R_{v(j)}^{-1} R_{v(j)} Y_j^{-1} R_{u(j)} R_{u(j)}^{-1} ,
 \end{aligned}
$$
where $Y_j$ belongs to $A_{u(j)}$ and $B_{v(j)}$.
Occurrence names $C_i[h],W_j[h]$ use zero-based subscripts.
Let $X(E)$ be the block supplied at symbol $E$.
Use these cycles for $t$, concatenating lists inside parentheses.
$$
\begin{aligned}
 R_i:\quad (&C_{i-1}[1],\ X(R_i),\
     (W_j[5],W_j[4])_{Y_j\in A_i},\
     (W_j[1],W_j[2])_{Y_j\in B_i},\ C_i[0]),\\
 Y_j:\quad (&W_j[0],\ X(Y_j),\ W_j[3]).
\end{aligned}
$$
Both indexed lists use their stated order. This also works for
$s=1$ since the two positions on $C_0$ are distinct.

## The local counts

Consider $p$ with rotation $t$ and $q$ with rotation $t^{-1}$.
Reversing the whole second rotation preserves its orbit and
circuit counts, since $q=q^{-1}$. First omit all the $X$ blocks.
The $C$ positions form a polygon through the $R$ cycles at
either site. For $p$ each $W_j$ gives two parallel links from
$R_{u(j)}$ to $Y_j$ and a loop at $R_{v(j)}$. For $q$ these
roles of $u,v$ are interchanged. The two ends of each loop are
consecutive. Each added double link is consecutive at the old
vertex, with a new vertex at the other end. These operations
preserve connectivity and the plane count, increasing the number
of circuits by one per loop and one per double link.

For $p$, follow the polygon in increasing $i$. At $R_i$ enter
at $C_{i-1}[1]$ and follow successors. The first gap is $X(R_i)$.
At $W_j[5]$ take the link to $W_j[0]$, pass $X(Y_j)$ and come
back via $W_j[3]$ to $W_j[4]$. The consecutive loop pairs give
no further gaps. Thus one circuit meets all first-order blocks
exactly in the first order.

For $q$, enter at $C_i[0]$ and use predecessors. Now the double
links for $B_i$ are met backwards. At $W_j[2]$ enter $Y_j$ at
$W_j[3]$, pass its block backwards and return via $W_j[0]$ to
$W_j[1]$. After the loops, pass $X(R_i)$ backwards. This circuit
visits the reverse of the second expanded order, as needed.

Restoring either matching on its circuit preserves the plane count.
One can insert an outer pair first, splitting the circuit into
two, and use the noncrossing property to continue separately on
the two intervals. Consequently both pairs of permutations are
transitive and plane, and so is the required joint action
transitive.

## The group and the inverse

By the [single walk calculation](a-single-walk-group-in-the-three-layer-action.md)
the point stabilizer modulo the six families of first returns
is the group with one generator per $t$ cycle, one tree pin
between the two sites and the alternating words of $p,q$.
Pin $R_0$. The $C_i$ force all $R_i=1$, and the $W_j$ reduce
freely to the empty word even before those substitutions.
What remains is precisely the specified signed presentation.
This proves the group assertion without any test on the
abelianization. On a pass the four-colour transfer costs $2M$
with at most 48 readings of $t,p,q$ up to simultaneous renaming.

To see that the data can be read, choose $C_0[0]$ in at most $M$
ways. The permutation $t^{-1}q$ gives the successive $C_i[0]$
and hence all the named $R_i$ cycles. Between $C_{i-1}[1]$
and $C_i[0]$, take the last $2(|A_i|+|B_i|)$ positions as the
two lists of pairs. All earlier positions are $X(R_i)$. In
$A$ order, applying $p$ to the first position of each pair gives
$W_j[0]$ and names the variable. Its cycle with first and last
position omitted is $X(Y_j)$. In $B$ order applying $q$ to
the first position gives the same $W_j[0]$, recovering the
second order on those names. Restrict $p,q$ to the recovered
blocks to obtain both matchings. This proves (1).

The [checker](verify_neutral_letter_orders.py) tests the rotations
and the inverse on anonymously renamed actions. It also compares
the integer abelianization from the six actual return families
to the one obtained from the signed words.
