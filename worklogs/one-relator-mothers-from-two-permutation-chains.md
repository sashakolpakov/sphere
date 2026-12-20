# One-relator mothers from two permutation chains

Use rightmost-first permutations and traversal-order labels. Fix
an even integer $k\ge2$. In the free group on $c,r_1,\ldots,r_k,z$
form the words
$$
 c_i=c^{(-1)^{i+1}},\qquad D_0=1,\quad D_1=z,\quad
 P_i=D_i r_i D_i^{-1},\qquad D_{i+1}=P_i c_{i-1} D_{i-1}.
$$
Take the mother and its coefficient subgroup
$$
 \Gamma_k=\langle c,r_1,\ldots,r_k,z\mid D_{k+1}=1\rangle,\qquad
 L=\langle c,r_1,\ldots,r_k\rangle .
$$
Count homomorphisms to $\mathfrak S_n$ with $c=(0\,1\,\ldots\,n-1)$,
$r_i\mapsto\rho_i$, $z\mapsto Z$, subject to
$$
 1\preceq\rho_1\preceq\rho_3\preceq\cdots\preceq\rho_{k-1}\preceq c,
 \qquad
 1\preceq\rho_k\preceq\rho_{k-2}\preceq\cdots\preceq\rho_2\preceq c^{-1}.
$$
Here $u\preceq v$ means $|u|+|u^{-1}v|=|v|$ for transposition
length $|u|=n-\#\text{cycles}(u)$. The only remaining unknown
after the chains are chosen is $Z$. The point stabilizer $H$ in
$\Gamma_k$ must pass
$$
                     H=\langle\!\langle H\cap L\rangle\!\rangle_H.   \tag{1}
$$
The choice of point is immaterial by transitivity of $L$.

In fact $\Gamma_k$ is free of rank $k+1$. A basis is
$c,P_1,\ldots,P_k$. Given these letters freely, use
$D_{i+1}=P_i c_{i-1}D_{i-1}$ starting with $D_0=1$ forwards
on even indices and with $D_{k+1}=1$ backwards on odd indices.
Then $z=D_1$ and $r_i=D_i^{-1}P_iD_i$ give the inverse change
of presentation. The $k+1$ coefficient generators are free as
well, since their abelianized images form a basis and a subgroup
of a free group is free. Thus (1) compares two free groups of
the same rank $kn+1$.

If $B_{n,k}$ counts these passing homomorphisms **on the named set**,
then
$$
                   B_{n,k}\le 288(2kn) S_{24kn}.                   \tag{2}
$$
In particular it suffices to make $\log B_{n,k}/(kn)$ unbounded.
The two chains use at most $4^{kn}$ choices, since the cycles of
each prefix of a full cycle form a noncrossing partition in that
order, with their directions forced.

## One Schreier equation per name

Also write $D_i$ for the permutation of its word and $\pi_i$ for
the permutation of $P_i$. Set $X_0(j)=1$ and take one free letter
$X_1(j)$ per name. Form
$$
 S_i=D_i^{-1}c_{i-1}D_{i-1},\qquad
 X_{i+1}(j)=X_{i-1}(j) X_i(S_i j)^{-1} X_i(\rho_i S_i j).
$$
The quotient in (1) has the presentation with these $n$ letters and
the $n$ relations $X_{k+1}(j)=1$. Indeed, take the Schreier tree
along $c$ and kill all the remaining coefficient arrows. Their
based loops normally generate precisely the prescribed subgroup
since the tree lies in $L$. Reading $D_i$ gives $X_i$ by induction.
This uses every starting name for the relator. Equivalently put
$V_i(D_i j)=X_i(j)$ and $M_i=\pi_i c_{i-1}$. The presentation is
$$
 V_{i+1}(M_i j)=V_{i-1}(j)V_i(c_{i-1}j)^{-1}V_i(M_i j),
                 \qquad V_0=V_{k+1}=1.                            \tag{3}
$$

## Proof of the count

We give the three permutations for the
[station transfer, equation (2)](two-presentations-for-a-cycle-of-plane-permutation-pairs.md).
Use $k$ rows of $n$ names and an extra singleton row at either end,
0 and $k+1$. Regard all names at a singleton as the same vertex.
There are $h=2kn$ sites, specified by their endpoints as follows.

* $s_i(j)$ joins $(i,j)$ to $(i+1,j)$ for $1\le i\le k$.
* $t_i(j)$ joins $(i,j)$ to $(i+1,c_i j)$ for $0\le i<k$.

The order on the row 0 sites $t_0$ is $c^{-1}$ and that on the
row $k+1$ sites $s_k$ is $c$. At interior $(i,j)$ take
$$
    (s_{i-1}(j),\ t_{i-1}(c_{i-1}^{-1}j),\ t_i(j),\ s_i(j)),
$$
omitting nonexistent entries and reversing the order for even $i$.
Write $A$ for these rotations at even rows and $B$ for the
**inverse** rotations at odd rows. Take $C$ to be the matching
$$
                         t_{i-1}(j)\ \longleftrightarrow\ s_i(M_i j).
$$

Each pair is transitive and satisfies the station cycle identity
$\#U+\#V+\#(UV^{-1})=h+2$, with $\#$ denoting cycle count.
For $A,B$, connectivity follows by following the $s$ sites to the
top and using the $t_0$ sites at the bottom. Directly $AB^{-1}$
exchanges $t_{i-1}(j)$ with $s_i(j)$, and $\#A+\#B=kn+2$.

For the two other pairs take one parity at a time. At row $i$ of
that parity, the matching gives arrows $y\to\pi_i y$ between names
there, from the $t$ occurrence to the $s$ occurrence. For $i$
of the other parity it joins $j$ at $i-1$ to $M_i j$ at $i+1$.
This connects all names to the singleton of their parity. Rename
each interior row by $D_i^{-1}$. The first arrows become $\rho_i$
and the second preserve names by $D_{i+1}=M_i D_{i-1}$.

Follow a matching step and then the row rotation. At odd rows we
can use the actual rotations since $\#(BC)=\#(B^{-1}C)$.
On arriving from the nearer row to the singleton, the next step
uses a $\rho_i^{-1}$ arrow and returns to that nearer row. On
arriving from the farther row the step uses $\rho_i$ and returns
to the farther row. This follows from the four entries of the
displayed order. The singleton turns by its own full cycle.
At the last row the unused forward steps form the cycles of
$\rho_i$. Thus the cycle count is the sum of $\#(\alpha\beta^{-1})$
over neighbours in the respective list
$$
  (c^{-1},\rho_2,\ldots,\rho_k,1),\qquad (c,\rho_{k-1},\ldots,\rho_1,1).
$$
Each list has total distance $n-1$ by the chain test, giving
$kn/2+1$ cycles. Together with $\#C=kn$ and $\#A=\#B=kn/2+1$
this proves the identities.

Pin the singleton letters in the station presentation. Use
$V_i(j)$ as the cycle letter at even rows and $V_i(j)^{-1}$ at
odd rows. Eliminating the letter for each $C$ pair equates the
even times odd products at the two sites. This is exactly (3).
The transfer therefore bounds the number of simultaneous
conjugacy classes by $288 S_{12h}$. The fixed pair $A,B$ recovers
the site names up to $h$ choices since it is transitive. The
matching recovers all $\pi_i$. The equations for $D_{i+1}$ give
the even $D$ from row 0 upwards and the odd $D$ from row $k+1$
downwards. They recover $Z=D_1$ and all the coefficients. This
proves (2).

## Independent extensions with fixed coefficients

For $k=2$ use $V=\pi_2$ and $W=c\pi_1 c^{-1}$. The complete
numerical equations are
$$
 Z=c^{-1}V^{-1},\qquad
 \rho_1=V W V^{-1},\qquad \rho_2=W^{-1}c V c^{-1} W .
$$
With $x_i=V_1(c^{-1}i)$ and $y_i=V_2(i)$ the full group equations
are
$$
        y_{c^{-1}i}=x_{W^{-1}i}^{-1}x_i,\qquad
        x_i=y_{Vi}^{-1}y_i.                                       \tag{4}
$$
One may join any number of solutions by concatenating their full
cycles immediately after a chosen fixed point of each $V$, keeping
$V,W$ as disjoint sums. Indeed the change in $c$ is precomposition
by a permutation of these fixed points, which commutes with $V$.
Both coefficients remain disjoint sums satisfying the prefixes
since the copies occupy intervals. In (4) the affected $y$ letters
are unused on the right. After eliminating the $y$ letters the
quotient is the free product of the original quotients.

On five names take $\rho_1=(0\,1)(2\,4)$ and $\rho_2=(2\,4)$.
There are two choices
$$
 (W,V)=((0\,2)(1\,4),(0\,4))\quad\text{or}\quad
       ((0\,3)(2\,4),(1\,3)).
$$
Both fix 2 under $V$. In order $0,\ldots,4$, set $u_j=V_1(j-1)$
for $1\le j\le5$ with $j-1$ in this numerical order. The final
list $V_3$ in (3), writing signed indices for $u_j^{\pm1}$, is
respectively
$$
\begin{array}{c|ccccc}
 &0&1&2&3&4\\ \hline
 1&(4,-5,2,-4,1)&(1)&(2)&(3)&(5,-1,4,-2,5)\\
 2&(5)&(3,-4,2,-4,2)&(2)&(1,-2,4,-2,4)&(4)
\end{array}
$$
After setting the three singleton words to one the first line
kills letters 5 then 4 and the second kills 3 then 1.
Concatenate $m$ copies, using order $3,4,0,1,2$ within each copy.
One fixed pair of coefficients admits at least $2^m$ passing
extensions. Two of these extensions are conjugate exactly for
cyclic shifts of their binary strings. A conjugator must commute
with $c$, and the support of $\rho_2$ restricts such rotations
to shifts by multiples of five. Thus the construction gives at
least $2^m/m$ conjugacy classes of index-$5m$ stabilizers.

## A constraint on permuting parts of the copies

Let $\lambda$ be any function constant on orbits of
$\langle\rho_1,\rho_2\rangle$, with values in any group.
If $\lambda_{ci}\lambda_i^{-1}$ is constant on each $V$ cycle, then
(1) implies $\lambda_{Vi}=\lambda_i$. Indeed set
$$
 x_i=\lambda_{Vi}^{-1}\lambda_i,\qquad
 y_{c^{-1}i}=\lambda_{W^{-1}i}^{-1}\lambda_i.
$$
These satisfy (4) by $VW^{-1}=\rho_1^{-1}V$ and
$W^{-1}cV=\rho_2 W^{-1}c$. They must vanish on a pass.

In particular cut the full order after any set of fixed points
of $V$. Any union of resulting intervals invariant under both
coefficients must be invariant under $V$, by taking its indicator.
Hence a permutation of the parts across such a cut cannot be
registered by $V$ alone.

[Permutation, free-word and concatenation checks](verify_one_relator_chains.py)
