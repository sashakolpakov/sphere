# A linear excess at simple outputs of the free mother

Use the [tight cut](pricing-both-halves-of-a-tight-cut-in-the-free-mother.md)
with its [intermediate pair](multiplying-two-factors-at-a-tight-prefix-in-the-free-mother.md).
There are contracted passing $F_3$ tables on $n=45t+1$ sites for all
$t\ge1$ with a proper tight prefix whose two optimized sizes sum to
$$
                           L=n+t+1 .
$$
At the output **all twelve incidences are simple**. For any three
distinct arrows $p,q,r$ the cycles of $p^{-1}q,p^{-1}r$ meet in
at most one site. The claim is for the displayed prefix. Other
prefixes or reducing the two resulting systems further can cost less.

## Counting the common edges

Take arrows $\alpha,U,V,\beta$ with $\alpha$ a tight prefix of
$C^{-1}$ in the output $A=U\alpha^{-1}, B=V\alpha^{-1},
C=\beta\alpha^{-1}$. In the incidence graph $G$ on $U,V$
vertices put $G_W$ equal to the subgraph on the moving edges of
$W$, omitting isolated vertices. Write $q_W$ for its number of
components. The first optimized size can be computed on $G_\alpha$.
Indeed the first factor originally uses $A,B$ on the support
of $\alpha^{-1}$. Its dual vertices, the $A^{-1}B$ cycles, are
carried to the $U^{-1}V$ cycles by $\alpha^{-1}$. At a fixed
site $i$ the two ends $[i],[A^{-1}i]$ go to $[i],[U^{-1}i]$.
Thus the fixed edge rank and hence the moving cycle rank are unchanged.

Suppose both factors move some sites and their supports cover
all sites. Let $h$ be the number moved by both and $v$ the
number of $U,V$ vertices incident to both supports. Then
$$
                    L-n=h-v+q_\alpha+q_\beta .
$$
In fact $|\alpha|+|\beta|=c(U)+c(V)-2$ in transposition length.
Add the two optimized costs $|W|+1+\beta(G_W)$, where
$\beta(G_W)$ denotes the cycle rank. The total edge count is
$n+h$ and the total vertex count is $c(U)+c(V)+v$.

## The 46 sites

Use [the twelve-name permutations](forcing-double-merges-in-every-order-of-the-four-arrows.md)
$F_1,F_2,F_3$, numbered starting with $a=0$. Let $P,Q,R$ be
their respective disjoint doubles on $0,\ldots,23$ in the two
consecutive blocks. Put
$$
 T=(1\,13),\qquad H=(9\,21)(10\,22),\qquad
 (X,Y,W)=(PT,QT,RH).
$$
Take a second copy $X',Y',W'$ identifying just $1,13$ with
their originals, naming the other sites $24,\ldots,45$
in order. Extend by the identity. Use
$$
            (\alpha,U,V,\beta)=(W,XTX',YTY',W').
$$
Here $c(\alpha)=c(\beta)=30$, $c(U)=c(V)=17$.
The moving supports have size $24$ each and intersect at
$1,13$, which are parallel in the intermediate graph. Each
support is connected on nine vertices of each bank.
The common vertices are exactly the $U$ and $V$ cycles incident
to $1,13$. The $U$ cycle through $0$ is that common cycle.
The $V$ cycle through $0$ misses the second support.

[Direct checks](verify_shared_cost.py) give all four cycle sums,
all connected plane tests and the twelve simplicity tests by
multiplication, as well as tightness. For the group use the
positive words of $A,B,C$. The words avoiding $0$ already kill
all $45$ other letters. This check uses only free substitutions.
Repeatedly choose a shortest remaining word having some letter
occurring just once up to inversion, solve for that letter,
substitute throughout and cyclically reduce. Break ties by
initial list order and then position in the word. The script
makes all $45$ eliminations and checks no relations remain.
Any word containing $0$ now kills the remaining generator.

## Taking products at site zero

Multiply $t$ copies arrow by arrow identifying only site $0$.
For two copies with old arrows $E_p$ and new arrows $F_p$,
the product $G_p=E_pF_p$ satisfies
$$
 F_p(G_p^{-1}G_q)F_p^{-1}=(E_p^{-1}E_q)(F_qF_p^{-1}).
$$
Thus at each reference the two local cycles through $0$ concatenate,
with all others unchanged. This preserves connectedness and
simplicity, since any intersection involving both copies can
only occur for two concatenated cycles, and each local intersection
then consists just of $0$. Each return cycle count adds with
one subtracted. Hence all required cycle sums and the plane
equalities persist. Taking $p$ the first arrow, the positive
word list still contains every new local word avoiding $0$.
In this conjugation the new words use $F_qF_p^{-1}$, exactly
the convention of the free substitution check. Eliminate the
new private letters. The remaining words use $E_p^{-1}E_q$,
a simultaneous conjugate of the old list, proving the group
assertion by induction.

The intermediate pair $U,V$ also concatenates directly, preserving
its cycle sum relative to $A,B$. Lengths of $\alpha,\beta$ and
of $\beta\alpha^{-1}$ add over copies, so the prefix stays tight.
Both supports are connected. On the first side the copies share
an active edge. On the second they share just the $U$ vertex
through $0$. Thus $h=2t$ and $v=t+1$, giving the stated excess.
The common intermediate graph still has parallel edges, even
though none of the twelve output tests detects a parallel pair.
