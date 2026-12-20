# Simultaneous chain returns in the mother

Use products of permutations rightmost first and group labels in
traversal order. Write $c$ for the cycle count. A prefix $Y\preceq S$
of a full cycle on $n$ names means $c(Y)+c(Y^{-1}S)=n+1$. A plane pair here uses
the **product** convention
$$
 c(P)+c(Q)+c(PQ)=n+2o(P,Q),
$$
where $o$ counts joint orbits. Write $W(T;x)$ for all forward cycle
products of $T$ on the letters $x$.

## A chain with arbitrary intermediate permutations

Fix a full cycle $H$ of length $n$, and $d\ge2$. Choose $P_1,\ldots,
P_{d-1}$ freely subject to
$$
 \Delta_0=H,\qquad \Delta_t=H P_t,\qquad P_d=1,\qquad
 (P_t,\Delta_{t-1})\text{ plane for }1\le t\le d.
$$
Use one letter $h_{t,j}$ per layer and index, and set one to the identity
on each joint orbit in that layer. Set $h_1$ constant and impose
$$
 h_{t,j}^{-1}h_{t,P_t j}
    =h_{t+1,j}^{-1}h_{t+1,\Delta_t j},\qquad 1\le t<d.          \tag{1}
$$
Let $M=(4d-2)n$. For fixed $d,n$ the number of labelled lists
giving a group of finite order $e$ is at most
$$
           48M\binom{Me-1}{e-1} S_{2Me}                       \tag{2}
$$
via the six-return transfer. One marked slot recovers the list even
when the plane pairs are disconnected.

**Proof.** Use the [bipartite walk transfer](a-single-walk-group-in-the-three-layer-action.md).
Take one right vertex and one left vertex per joint orbit, with edges
$h_{t,j}$ oriented to the right. The bases form a spanning tree.
Use all squares in (1) in the displayed order, inverting the right
side, and all digons $h_{1,j}^{-1}h_{1,Hj}$. At each edge order the
occurrences $(X,Y,C,D)$ at both ends. Here $X,Y$ are the first and
second slots on the earlier layer of a square and $C,D$ the fourth
and third slots on its later layer. The digons use $C,D$ in that
order. Omit $X,Y$ on the last layer.

At the left end the turns join $X_j$ to $Y_{P_tj}$ and $C_j$ to
$D_{\Delta_{t-1}j}$. The three circuit counts are those of the plane
pair, by following a turn then rotating. Omitting $X,Y$ in layer $d$
removes one loop and one circuit per index from the identity case.
At the right end the turns join $X_{t,j}$ to $C_{t+1,j}$ and
$Y_{t,j}$ to $D_{t+1,Hj}$, plus $C_{1,j}$ to $D_{1,Hj}$.
This is connected. The circuits through $X$ are
$$
 X_{t,j}, D_{t+1,j}, C_{t,H^{-1}j},Y_{t-1,H^{-1}j},
$$
omitting the last slot if $t=1$. The remaining two circuits are on
$D_1$ and on $C_d,Y_{d-1}$. Thus $dn$ vertices and $M/2$ edges have
$(d-1)n+2$ circuits, as required.

The right turn graph and its rotation are fixed independently of the
list. One slot image identifies it with the numbered model, including
the slot types, by transitivity of the rotation and turn.
Reading the left turns now gives every $P_t$. For (2) apply the
[finite quotient argument](two-banks-of-signed-squares-in-the-free-mother.md#recovering-the-input-and-passing-to-trivial-returns)
to the $M$-slot action. In the lifted action the block through one
fixed slot costs at most the displayed binomial and determines the
entire block system. There are at most 48 readings and $M$ possible first slots.

## A four-layer specialization

Use a full $T$ on $n$ indices and permutations $\pi,\rho$. The chain
now has **twice** this width. Use $H(a_i)=b_i$, $H(b_i)=a_{Ti}$ and
$$
 \begin{array}{ll}
 P_1=\prod_i(a_i\ b_{T^{-1}i}),&
 P_2=(\ldots,b_i,a_{\pi i},b_{T^{-1}i},a_{\pi T^{-1}i},\ldots),\\
 P_3=F(\rho), & F(q)a_i=b_{T^{-1}i},\quad F(q)b_i=a_{q i}.
 \end{array}
$$
Thus $\Delta_1$ fixes $a$ and advances $b$ by $T$, $\Delta_2$ acts
by $\pi^{-1},\pi$ and $\Delta_3$ by $1,\rho$.
The first pair is plane because $P_1$ pairs neighbours. In the
second pair $\Delta_1$ reverses the $b$ order of $P_2$ and fixes $a$.
In the third pair the three cycle counts are
$$
 c(\rho T^{-1}),\qquad 2c(\pi),\qquad
 c(\rho\pi T^{-1}\pi^{-1}).                                  \tag{3}
$$
Assume this pair is connected and plane. For a four-layer chain the
group is precisely
$$
          c_i=c_{\pi i},\qquad W(T;c)=W(\rho;c)=1.           \tag{4}
$$

Indeed $h_2$ is constant on the $b$ bank, normalized to one.
Write $h_3(a_i)=u_i$, $h_3(b_i)=v_i$. The two rows at layer 2
give
$$
 h_2(a_i)=v_{\pi^{-1}i}^{-1}v_i=u_{\pi^{-1}i}^{-1}u_i .
$$
Hence $c_i=u_i v_i^{-1}$ is $\pi$-constant. The $a$ rows at layer 3
force $u_i=v_{T^{-1}i}$, so $c_i=v_{T^{-1}i}v_i^{-1}$. This integrates
to $v$ up to a common right factor, fixed by the base, precisely
when $W(T;c)=1$. The $b$ rows read
$$
 h_4(b_i)^{-1}h_4(b_{\rho i})=v_i^{-1} c_{\rho i} v_{\rho i}.
$$
The last layer has one base per $\Delta_3$ cycle. Its elimination
therefore gives $W(\rho;c)=1$.

In particular suppose $c(\pi)=c(\rho)$ and $\rho,\pi^{-1}\rho\pi
\preceq T$. It suffices that $W(\rho;c)$ on the $\pi$ cycles present
the trivial group. Indeed $W(T;c)$ follows by deleting innermost
noncrossing blocks. For connectivity of (3), an orbit indicator on
the $a$ bank is a function $f$ constant under $\pi,T\pi T^{-1}$
and $\rho T^{-1}$, by taking the two-step returns through the $b$
bank. Then $f(Ti)-f(i)=f(\rho i)-f(i)$ is $\pi$-constant and has
sum zero on each $\rho$ cycle. Triviality forces it to vanish.
Thus $f$ is constant and (3) sums to $2n+2$ by the prefix conditions.
This gives the transposed test of positive words on the two
noncrossing conjugates.

## The inverse twisted square via three turns

An extension of the chain search led to a simpler independent test.
Fix **any** pair $Y,Z$ on $m$ names satisfying
$$
                  c(Y)+c(Z)+c(Y^{-1}Z)=m+2 .
$$
Vary $r$ with $r^2=Y r^{-1}Z$. Put $p=r^{-1}Z$. Test the group
$$
        G=\langle x_i\mid x_i x_{ri} x_{pi}=1\ (1\le i\le m)\rangle.
                                                                    \tag{5}
$$
It always maps onto $C_3$. For fixed $Y,Z$ the number of $r$ with
$|G|=e<\infty$ is at most
$$
                  288m\binom{6me-1}{e-1}S_{12me}.                \tag{6}
$$
Thus it suffices to get unbounded log count per site with $G=C_3$.
There is no extra full-cycle requirement and the two cycle counts may
differ.

**Connectivity.** Each joint orbit of $r,p$ gives a free factor
mapping onto $C_3$ by sending every letter to the same element of
order three. Two or more orbits would give an infinite quotient
$C_3*C_3$. If $Y,Z$ have multiple joint orbits take a nonconstant
integer function $f$ constant on those orbits. The assignment
$x_i=f(ri)-f(i)$ satisfies (5) additively, since $r^2=Yp$ and $rp=Z$.
It is nonzero because $r,Z$ generate the same transitive group as
$r,p$. Thus finiteness forces $Y,Z$ transitive as well.

For transitive $Y,Z$ this is also a two-generator Schreier test.
Use $F(r,Z)$ with $Y=r^2 Z^{-1}r$ and first returns of
$Y,Z,Y^{-1}Z$. The cycle equality permits
[plane integration](dual-equations-for-the-commuting-registers.md#fixing-the-two-permutations)
to set the $Y,Z$ arrow labels to one by based coordinate changes.
Then the labelled identity $r^2=Y r^{-1} Z$ is exactly (5) on the
$r$ arrows. Conversely these relations make all $Y$ arrow labels one.

**Direct count.** Use the [signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
at one vertex with positive triangles (5). The three occurrences
of each letter have roles $0,1,2$ according to position in a row.
Use this cyclic order at the arrival end and its reverse at departure.
From arrival to departure the turns, indexed by the role just read,
are the three matchings
$$
        R_0=r,\qquad R_1=p r^{-1},\qquad R_2=p^{-1}.
$$
Indeed the three turns of row $i$ go from $i$ to $ri$, from $ri$ to
$pi$, and from $pi$ to $i$. At departure the role just read is the
preceding role, a cyclic shift, so the orders of turn colours are
opposite on the two sides. We have
$$
       R_0 R_1^{-1}=Y,\quad R_0 R_2^{-1}=Z,\quad
       R_1 R_2^{-1}=Y^{-1}Z.
$$
The turn graph is therefore connected and these three permutations
give its circuit counts, by following two successive turns with
rotation. Their sum is $m+2$, the plane equality on $2m$ ends
and $3m$ turns.

Subdivision in the transfer uses $6m$ slots and retains the matching
of each letter's two ends. Use the same finite quotient argument as
in (2). After at most $48\binom{6me-1}{e-1}$ readings, the original
unoriented walk system with orders is recovered. The connected turn
graph has at most two choices for its arrival class. Giving a single
turn its colour then determines all three matchings by the opposite
orders and connectivity. The matched ends now identify the two copies
of the letter set, so $R_0$ recovers $r$ and the products recover
$Y,Z$. One image of a letter in the fixed numbered pair determines
the naming by transitivity. This gives (6).

For example take $r$ a transposition on two names and $p=1$. Then
$Y=1$, $Z=r$, and substitution gives $G=C_3$. In arbitrary degree
coprime to three, take $p$ full and $r=p^2$. Then $Y=Z=p^3$ and the
relators are consecutive triples in reverse order. Comparing
successive rows makes the letters periodic with period three, hence
equal, giving $C_3$. These examples check the target order only.

The [verifier](verify_simultaneous_chain.py) constructs the chain
turns and compares the four-layer Smith factors with (4). It also
checks the direct triangle rotations, propagation of the colours,
the two connectivity tests and the labelled equations.
