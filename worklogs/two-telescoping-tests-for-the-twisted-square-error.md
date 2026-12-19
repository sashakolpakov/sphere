# Two telescoping tests for the twisted-square error

In the three-block coset action of the [flag mother](reading-the-twisted-square-error-around-its-cycles.md) fix $Y\le K\le V$ and $Z\le V$ with $V$ full, and allow **any** permutation $D$. Write $W(P;u)$ for one product of the words $u_i$ per cycle of $P$ in the forward order. The group test uses
$$
 C=DK^{-1},\qquad M=DZD^{-2}Y,\qquad
 G=\langle x_i\mid W(C;x),\, W(M;u)\rangle,\qquad
 u_i=x_i x_{Yi}^{-1}x_{D^{-1}Yi}^{-1}.
$$
Define $Z_*=D^{-1}Y^{-1}D^2$ and $Y_*=D^2 Z^{-1}D^{-1}$. Write
$$
      H(D,L)=\langle b_i\mid b_i b_{Di}=b_{Li}\rangle .
$$

**Theorem.** In either of the following two cases, if the prefix test in the middle column fails, $G$ maps onto $\mathbb Z$. If the prefix test holds, the last column gives the entire group.

| Fixed coefficients | Necessary prefix | Group at that prefix |
|---|---|---|
| $K=Y$ | $Z_*\le Z$ | $H(D,Z_*)$ |
| $K=Z$ | $Y_*\le Y$ | $H(D,Z)$ |

There is no order restriction on $D$. In particular one can let the right coefficient of a passing twisted square run over its **entire upper interval** at the original three-block cost.

## The common forest test

Suppose the relators can be written as $W(Q;w)$ and $W(M;w)$ on the same list of $n$ words. The bipartite graph of the two cycle sets has edge $i$ between the two cycles containing it. Its component count is $o=o(Q,M)$. Its cycle rank
$$
                    d=n-c(Q)-c(M)+o
$$
is a lower bound for the free abelian rank of the quotient on the $n$ original generators. Indeed on each component the sums of the two sets of exponent rows agree. If $d=0$, successive leaves force each $w_i=1$ in the group and these individual relations suffice.

Moreover $d=0$ holds precisely when
$$
                      |Q|+|M|=|M Q^{-1}|.
$$
For a forest, the product of the two rotations, with the first inverted, has one cycle per component by leaf removal. Conversely the equality gives $c(M Q^{-1})=c(M)+c(Q)-n=o-d$. Each component contains at least one cycle, forcing $d=0$.

## First reading

Take $Q=D^{-1}Y$ and $w=u$. Multiplying the $u_i$ around $Q$ cancels $x_{Qi}^{-1}$ with the next initial letter. The remaining letters $x_{Yi}^{-1}$ run around $YQY^{-1}=YD^{-1}$. Thus $W(Q;u)$ gives exactly $W(DY^{-1};x)$ after inversions and changes of cyclic start. This is the first system for $K=Y$.

Conjugating $Q,M$ by $D^{-1}$ gives $Z_*^{-1}, ZZ_*^{-1}$, so the forest equality is $Z_*\le Z$. The individual words $u_i=1$ give $H(D,Z_*)$ on putting $b_j=x_{Dj}$ and $i=D Z_*j$, since $Y D Z_*=D^2$.

## Second reading

Set $P=Y_*$, $B=DZ^{-1}$ so that $P=D B D^{-1}$ and $M=P^{-1}Y$. Move the first letter of each $u_i$ to the end of the preceding segment in its cyclic $M$ word. Naming that segment by $j=Mi$ gives exactly $W(M;w)$ with
$$
                w_j=x_{Pj}^{-1} x_{B D^{-1}j}^{-1} x_j.
$$
Indeed $Pj=Yi$ and $D^{-1}P=B D^{-1}$. Take $Q=P^{-1}$. Around a $Q$ cycle the last letter of $w_j$ cancels with the first letter of $w_{Qj}$. The middle letters traverse $B^{-1}$ since $B D^{-1}Q=B^{-1}(B D^{-1})$. Thus $W(Q;w)$ gives exactly $W(B;x)$, which is the first system at $K=Z$.

The forest equality now says $|P|+|P^{-1}Y|=|Y|$, hence $Y_*\le Y$. The words $w_j$ are cyclic shifts of the individual words from the first reading with $P$ in place of $Y$. Since $P D Z=D^2$, they give $H(D,Z)$.

## A constraint at arbitrary coefficients

Let $B_1=DY^{-1}$ and $B_2=DZ^{-1}$, and let $d_i$ be the cycle ranks of the two auxiliary graphs above, using $Q=D^{-1}Y$ and $Q=Y_*^{-1}$, respectively. For **every** passing quadruple,
$$
                d_i\le c(C)-o(C,B_i),\qquad i=1,2.             \tag{1}
$$
Indeed adjoin $W(C;x)$ to either auxiliary presentation. The sum of the $C$ rows over each common orbit already follows in abelianization from the $B_i$ rows. This leaves at most the right side of (1) new dimensions. The resulting group is a quotient of $G$, proving the inequalities.

## A weighted lower bound without enlarging the action

Fix $V=(0\,\dots\,n-1)$ and $n\ge3$. For each pair $D,Y$ with $Y,Z_*\le V$ and $H(D,Z_*)=1$, use $K=Y$ and **every** $Z_*\le Z\le V$. The triples $D,Y,Z$ are distinct. The [three-block lower comparison](reading-the-twisted-square-error-around-its-cycles.md#forgetting-the-names) gives
$$
 48n S_{6n}\ \ge\
 \sum_{\substack{D,Y:\ Y,Z_*\le V\\ H(D,Z_*)=1}}
     \prod_{J\in\operatorname{Cyc}(Z_*^{-1}V)}
                \operatorname{Cat}_{|J|}.
$$
Indeed multiplying on the left by $Z_*^{-1}$ identifies the upper interval with the prefixes of $Z_*^{-1}V$. The second reading adds a disjoint contribution by taking each $D,Z$ with $Y_*\le Z\le V$ and $H(D,Z)=1$, choosing $K=Z$ and $Y_*\le Y<Z$. Its weight is the product of Catalan numbers over the cycles of $Y_*^{-1}Z$, minus one.

These factors are at most exponential. The first sum includes every instance of the [universal twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md), so unbounded logarithmic rate for this sum alone is equivalent to the unrestricted target.

[Checks against the three initial return systems, both forest tests and the binary rank bounds](verify_twisted_error_telescoping.py)
