# Two independent complements in the six-return mother

Use $F(t,p,q)$ with first returns $t,p,q,pt,qt,qp^{-1}$.
On $m$ indices let $S$ be the numerical long cycle, $|L|=m-c(L)$
and $L\le J$ mean $|L|+|L^{-1}J|=|J|$. Products act rightmost first.
Take **two independent shortest factorizations** of $S$ by choosing
$$
       P,P'\le S,\qquad D\le P^{-1}S,\qquad D'\le (P')^{-1}S .
$$
For each fixed choice put $E=D'D^{-1}$. Use $W(A;x)=1$ for product
one on each cycle of $A$ in forward order, with letter $x_i$ at $i$.

## The conjugator case

Take any $\lambda$ with $\lambda P'\lambda^{-1}=P$.
Give the cycles of $P$ free generators, writing $s_i=s_{Pi}$
for the corresponding letters. Take the presentation
$$
                  W(\lambda;s)=W(\lambda E;s)=1.                 \tag{1}
$$
If $b$ choices give the trivial group, then
$$
                            b\le144m S_{6m}.                      \tag{2}
$$
Thus the cost per index is six tetrahedra. For $D=1$ and
$D'=(P')^{-1}S$ this gives the [one-complement test](two-positive-cycle-lists-on-one-conjugator-in-the-mother.md)
with $K=\lambda$, $p=P'$, $r=P$, by relabelling $i=\lambda j$ in
both lists, so the letters in $j$ coordinates are constant on $P'$.
For $D=D'=1$ it includes the
[two noncrossing triple partitions](two-noncrossing-triple-partitions.md)
directly, with $\lambda=\sigma$ and $P'=\sigma^{-1}P\sigma$.
In particular it retains the unrestricted lower-bound problem.

## Independent block permutations

More generally, vary $\lambda$ over the **whole** symmetric group
and set
$$
 C=\lambda P'\lambda^{-1},\qquad M=P^{-1}C,\qquad
 Q=D^{-1}P^{-1},\quad Q'=(D')^{-1}(P')^{-1},\qquad
 \mu=\lambda (Q')^{-1}Q .
$$
Without any identifications, use $m$ letters $s_i$ and impose
$$
     W(\lambda;s)=W(\mu;s)=W(M;s_{Pi}s_i^{-1})=1.                 \tag{3}
$$
Bound (2) holds for the number passing (3) as well. The design
allows a separate flip on each of the $m$ two-element blocks.
Any nonempty set of flips fails over the group of order two.

For a permutation passing (3), the pair $P,C$ is plane in the
difference convention, so
$$
      c(P)+c(C)+c(M)=m+2o(P,C),
$$
where $o$ counts joint orbits. Whenever this holds one can drop
the third family in (3). Introduce letters $u_i=u_{Pi}$ and
$w_i=w_{P'i}$. On each joint orbit of $P,C$ set one $w_{\lambda^{-1}j}$
to one with $j$ in that orbit. The exact two remaining lists are
$$
     W(\lambda;u_i w_i^{-1})=W(M\lambda E;u_i w_{Ei}^{-1})=1.      \tag{4}
$$
Thus $\lambda$ is also the matching of two fixed sets of cycles.
The edge from the $P'$ cycle of $i$ to the $P$ cycle of $\lambda i$
has name $i$. In this incidence graph (4) keeps exactly one letter
per vertex except for one omitted per component.

## The action and a binary test for flips

Use $3m$ names $x_i,y_i,z_i$. Fix
$$
       h:x_i\mapsto x_{Si},\quad y_i\leftrightarrow z_i .
$$
Define $a$ on the three lists by
$$
       x_i\mapsto y_i,\qquad y_i\mapsto z_{Pi},\qquad
       z_i\mapsto x_{Qi},\qquad b=ha .
$$
The pair is transitive and
$$
  c(a)=c(QP),\qquad c(b)=c(SQ)+c(P),\qquad c(h)=m+1 .
$$
Since $S=(S Q)P(QP)^{-1}$ is shortest, the sum is $3m+2$.
Indeed $(QP)^{-1}=D$ and $SQ=S(PD)^{-1}$.

Define $a'$ by the primed formula on $x_i,y'_i,z'_i$, where
$(y'_i,z'_i)$ is $(y_{\lambda i},z_{\lambda i})$ in either chosen
order. The renaming commutes with $h$, so $a',b'=ha'$ are again
connected plane. Use the [reachable-list calculation](unique-continuation-on-reachable-lists-in-the-mother.md)
with
$$
      (t,p,q)\longmapsto(U,a,b),\qquad U=a^{-1}a'.
$$
The point stabilizer modulo the normal closure of the six first
returns is given by the words $W(U;s_{aj}s_j^{-1})$ with one
letter per $h$ cycle, based by setting the $x$ value to one.
The map $U$ recovers $a'$ and thus the complete block registration
and all flips from the images of $x_i$. The fixed transitive pair
has centralizer of order at most $3m$. This proves the counting
factor $48\cdot3m$ for all successes combined.

Write $Z,Z'$ for the two sets of $z$ names and $Y,Y'$ likewise.
Over $\mathbb F_2$ put
$$
          s=1_Z+1_{Z'}=1_Y+1_{Y'} .
$$
It is constant on the $h$ cycles and based. As $a^{-1}Z=Y$ and
$(a')^{-1}Z'=Y'$, we obtain
$$
          s_{aj}+s_j=1_{Z'}(aj)+1_{Z'}(aUj).
$$
This sums to zero on every $U$ cycle, while a single flipped block
already makes the assignment nonzero. The argument uses no assumption
on the cycle structure of $\lambda$.

## Reading the words without flips

The restrictions of $U$ to the $x,y,z$ banks respectively are
$$
             \lambda,\quad M,\quad Q^{-1}Q'\lambda^{-1}=\mu^{-1}.
$$
The three corresponding lists of letters are $s_i,s_{Pi}s_i^{-1},s_i^{-1}$
where $s_i$ is the value at the block $y_i,z_i$. Invert the last words
to obtain (3). If $C=P$ the singleton $M$ words exactly identify the
$P$ letters. Conjugating $\mu$ by $P^{-1}$ gives
$$
                 P^{-1}\mu P=M\lambda D'D^{-1}=M\lambda E ,
$$
so in this case the second family reads $W(\lambda E;s)$, proving (1).

For completeness the plane condition on $P,C$ follows from binary
rank alone. In the equivalent three positive lists on $a',b',U$
there are at least $o(a,a')+o(b,b')$ independent row dependencies.
On each orbit of $a',U$ equate the two sums, and likewise for
$b',U$. Independence follows from the rows of $a'$ and $b'$
respectively. Full rank then gives
$$
           c(U)\ge m-1+o(a,a')+o(b,b').
$$
This is the mean of the two Euler upper bounds from the pairs
$a,a'$ and $b,b'$ since $c(a)+c(b)=c(a')+c(b')=2m+1$.
Hence every orbit has equality. On the invariant $y$ bank the
second pair restricts to $P,C$.

Finally assume the plane condition on $P,C$. Write $d_i=s_{Pi}s_i^{-1}$.
Besides the third list in (3), $W(P^{-1};d)=1$ holds by telescoping.
The pair $P^{-1},M$ is plane on the same components, so
[plane integration](double-cosets-along-permutation-paths-in-the-mother.md#the-group-and-the-action)
of the identical lists gives
$$
      d_i=k_i^{-1}k_{P^{-1}i}=k_i^{-1}k_{Mi}.
$$
Thus $v_i=k_{P^{-1}i}$ is constant on $C$ cycles, and
$u_i=v_i s_i$ is constant on $P$ cycles. Conversely any such $v,u$
give a solution of the third list by $s_i=v_i^{-1}u_i$.
Basing one $v$ per component removes exactly the common left
multiplications. Set $w_j=v_{\lambda j}$. In each $\lambda$ cycle
shift the initial $v_i^{-1}$ to the end, pairing each $u_i$ with
$v_{\lambda i}^{-1}$. In each $\mu$ cycle use indices $Pi$ and
the same shift. The successor contributes
$v_{\mu Pi}^{-1}=v_{C\lambda E i}^{-1}=w_{Ei}^{-1}$.
This proves (4) over arbitrary groups.

[Checks of the action, both word substitutions and the flip obstruction](verify_two_independent_complements.py)
