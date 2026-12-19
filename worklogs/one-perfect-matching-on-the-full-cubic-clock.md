# One perfect matching on the full cubic clock

Let $L=(0\,1\,\ldots\,2k-1)$ on a **numbered** circle. The only choice is a perfect matching $M$. Set
$$
         Z=ML,\qquad Y=LML^{-1},\qquad W=YZ.
$$
Put a free letter on one end of each pair and its inverse on the other, obtaining the circular list $s_i$. Apply both tests below.

1. $c(Z)+c(W)=k+2$, counting all cycles including singletons.
2. The $k$ relations $s_i s_{i+1}=s_{Mi+1}$, taking one $i$ per pair, present the trivial group. Here $Mi+1$ means the successor of the mate.

Let $F_{2k}$ count the matchings passing both tests. We may also require every cycle of $Z$ to have length at most twelve. Set $F_j=0$ in odd degrees. With or without the extra requirement the bounds are
$$
 F_j\le 48 j S_{6j},\qquad
 S_N\le C^N\max_{1\le j\le820N}F_j                                      \tag{1}
$$
for an absolute constant $C$ and $j\ge2$ in the first inequality. Thus **any** unbounded log count per position for this single list of inverse pairs gives the superexponential sphere lower bound. An exponential upper bound for these lists suffices too. The [signed matrix criterion](the-successor-matrix-and-signed-interlacement-on-the-cubic-clock.md) expresses the first test on a passing group by a matrix identity on the $k$ letters.

## The mother group

In the [six-block action](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md) of
$$
             \Lambda=S_3*_{C_2}S_3
             =\langle r,s,t\mid r^3=s^2=t^2=(rt)^2=(st)^3=1\rangle
$$
use $K=L$ for the transport of $t$ from block 3 to 0. Permutations act rightmost first. Then $K^2=YKZ$ holds identically since $M^2=1$. In the point stabilizer test $x_i x_{Ki}=x_{Zi}$ put $s_i=x_{K^{-1}i}$. This gives $s_i s_{Ki}=s_{KMi}$. The two rows at a pair force $s_{Mi}=s_i^{-1}$, after which either row suffices. A fixed point of a partial matching would give $s_i=1$.

Triviality forces $\langle Y,Z\rangle$ transitive. Indeed assign an independent free symbol $g_i$ to each coefficient orbit, constant on that orbit. Then $x_i=g_i^{-1}g_{Ki}$ satisfies all rows by the square, so $K$ must preserve the orbits. It is a full cycle. Now $c(Y)=k$ and the first test gives the required coefficient cycle equality. Apply the [pure square transfer](universality-of-the-pure-twisted-square-in-the-flag-mother.md), choosing a common full cycle above the coefficients as there. As in the [inverse for the symmetric extensions](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md#the-image-is-known-before-choosing-the-extension), each of at most 48 colour and shore readings recovers the triple up to simultaneous renaming for $2k\ge3$. The renamings preserving $K=L$ are exactly its $2k$ rotations. This proves the first inequality with no factorial division. For $2k=2$ there is only one matching and $S_{12}\ge1$ by the suspension of the six-triangle boundary of a triangular bipyramid.

## Making the unknown transport a single cycle

Start with the [universal involution construction](an-involution-and-short-cycles-in-the-universal-twisted-square.md) on $360N\le n<420N$ names, before prescribing a symmetric coefficient image. Its inputs are recoverable up to exponential cost. Here $M$ has $180N$ pairs, $K=MZ$, $Y=KMK^{-1}$, and the cycles of $Z$ have lengths two and three. Each $M$-fixed site lies in a three-cycle containing no other such site, by the distinct insertion positions there. In particular no two $M$-fixed sites are consecutive under $K$. There are $22N$ cycles of $K$. Indeed the four role circuits have first returns on $12N$ names with cycle lengths $2,2,2,3$ respectively, and those insertions only prolong circuits.

Take a graph with one vertex per $K$ cycle and an edge for each pair of $M$ between the cycles of its ends. This graph is connected because $\langle M,K\rangle$ contains $Y,Z$. Choose any spanning tree. For each tree edge $(i,j)$ of $M$ perform the [matched-pair insertion](long-coprime-changes-in-one-action-of-the-cubic-mother.md#forcing-the-full-symmetric-coefficient-action), including one extra fixed name after $f$. Explicitly, add $x,v,f,g$ and extend the permutations before the switch by
$$
                    M_*=(x\,v),\qquad Y_*=(v\,f),\qquad Z_*=(v\,f\,g).
$$
Multiply this extended $Z$ on the right by $(i\,x)(j\,v)$. The square, transitivity, coefficient cycle equality and full group are preserved. To see the group calculation directly, use $a_i=x_{Z^{-1}i}$ for the signed letters. The old equation $a_i a_{Zj}=a_{Zi}$ becomes $a_i=a_x$ and $a_x a_{Zj}=a_{Zi}$, with old subscripts on the right. All other old relations persist.

The new $K$ replaces just two old arrows by
$$
            i\longrightarrow v\longrightarrow K_{\rm old}j,\qquad
            j\longrightarrow f\longrightarrow g\longrightarrow x
                                      \longrightarrow K_{\rm old}i .
$$
Thus each step joins the two cycles at that edge. At any step they are distinct since previously joined edges form a forest of the chosen tree. In the end $K$ is a full cycle. Each old name acquires at most three extra successors along its $Z$ arrow, so the new $Z$ cycles have lengths from two to twelve.

This operation is invertible on unmarked outputs. The maximal runs of consecutive $M$-fixed names under $K$ of length two are exactly the ordered pairs $f,g$. In each case $x=Kg$, $v=Mx$, $i=K^{-1}v$, $j=K^{-1}f$. Undo all the indicated switches and drop the extra sites. Even the choice of spanning tree and the orientation of each selected pair are recovered.

## Removing the remaining fixed sites

Replace each $M$-fixed site in the single $K$ cycle by four consecutive sites $a,b,c,d$, paired $(a\,d)(b\,c)$. Keep the original site as $d$. Define $Z',Y'$ from the new matching and new full cycle. If the signed letter just after the four sites is $t$, the two new equations are
$$
                      s_a s_b=t,\qquad s_b s_b^{-1}=s_a^{-1}.
$$
They say exactly $s_a=1$ and $s_b=t$. Thus the preceding position still sees the identity, and elimination recovers the original group. This works one replacement at a time even at consecutive fixed sites.

For the cycle calculation let $u$ be the old successor of $d$. Extend the old $Y,Z,W$ by fixing $a,b,c$, and use these extensions on the right below. Then $Y$ fixes $u$ and
$$
    Y'=(a\,d)Y(a\,d)(b\,u)(c\,d),\qquad Z'=(a\,c)Z.
$$
Consequently
$$
     (a\,d)W'(a\,d)=(b\,u)(c\,Yd) W(a\,d).
$$
The three transpositions on the right each insert one fresh name into a cycle. Relative to the old counts before extension, $c(W)$ stays the same, $c(Y)$ increases by one, and $c(Z)$ increases by two. The coefficient equality persists and transitivity follows from the group test. The new $Z$ cycles added are $(a\,c)$ and $(b)$. In particular every final singleton of $Z$ is exactly a position $b$. Its predecessor and next two successors on the clock recover $a,c,d$. Shrink each quadruple and then undo all tree insertions.

Write $h=22N-1$. After joining there are $n+4h$ sites of which $n-360N+2h$ are fixed by the matching. The final even size is
$$
                  j=n+4h+3(n-360N+2h)=4n-860N-10<820N .
$$
Number the full cycle from any origin. The two inverses recover the old action up to simultaneous renaming. The exponential loss from the initial universal construction and summation over sizes give the second inequality of (1).

[Checks of the joining tree, full group, cycle counts and both inverses](verify_perfect_cubic_clock.py)
