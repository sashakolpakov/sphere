# A free group on a matching of the steps of one path

Use the [universal odd Schreier path](universality-of-the-two-matching-test-on-one-odd-schreier-path.md) for $\Gamma=A_4*_{C_3}S_3$. Here is one lower-bound problem with just one arbitrary perfect matching, one bit per pair and one noncrossing involution. Its final words use each free generator at most four times altogether. The assumptions of this smaller problem need only hold on the family used for a lower bound.

Take $m=4g+1$. Fix the alternating path on $0,\ldots,4g$ given by
$$
 U=(0\,1)(2\,3)\cdots(4g-2\,\,4g-1),\qquad
 A=(1\,2)(3\,4)\cdots(4g-1\,\,4g).
$$
Pair the $2g$ ordinary $U$ edges arbitrarily. Take $B$ exchanging each pair of edges by either of the two identifications of its ends. Fix $4g$ in $B$. Require $A,B$ to form one path.

Give each pair of $U$ edges a free generator. At the two sites of one edge put that generator, and at the two sites of the other put its inverse. Put 1 at $4g$. Denote this array by $c_i$. Choose $V$ with one fixed site and all other sites paired, noncrossing in the single cycle $U A$ (rightmost first). Put $Y=B V B$. On every alternating circuit of $A,Y$ record a factor
$$
                              c_i^{-1}c_{Y i}
$$
at each step $i\to Y i$, following it by the neutral step $A$. Ignore the path. The test is that these words normally generate $F_g$. Each site contributes at most once.

If $D_g$ counts these passing triples of matching, bits and $V$, then
$$
                           S_{72(4g+1)}\ge D_g/1728.             \tag{1}
$$
The choice of which edge receives the positive letter is immaterial and is not counted. Before the tests there are $(2g)!/g!$ choices of $B$.

## Why this is the exact test

Set $X=B U=U B$, with $X$ also fixing $4g$. Each nonsingleton component of $B,X$ is an alternating four-cycle. Give the directed $X$ step from $i$ the label $l_i$, with $l_{Xi}=l_i^{-1}$ and the fixed label trivial. Its $B,X$ row reads $l_i l_{Ui}=1$. Thus $l_{Ui}=l_i^{-1}$ and $l_{Bi}=l_i$, leaving $g$ independent letters.

Give the $Y$ step starting at $i$ the label $y_i$. Read the $R$ words of the [reduced presentation](eliminating-both-fibre-permutations-by-two-schreier-forests.md) starting just before $Y$. Without $Y$ switches the order of slots is $XAB$, conjugated by $B$ to $UA$. Integrate on the fixed $A,U$ path to get potentials $p_i$ with
$$
             p_0=1,\qquad p_{Ai}=p_i,\qquad p_{Ui}=p_i l_i .
$$
The unswitched transition from $i$ to $XABi$ reads $l_{ABi}=p_{Bi}^{-1}p_{B X A B i}$. Thus it has potential $p_{Bi}$ at slot $i$.

After switching, use $\widetilde y_i=p_{Bi} y_i p_{BYi}^{-1}$. Each $R$ word becomes, up to conjugation, the product of these new labels around a switched circuit. They are inverse at the two ends of each pair. The matching $Y$ is noncrossing in $XAB$ by the hypothesis on $V$. An innermost pair with no other endpoints inside its short interval produces a circuit reading just its one label up to inversion. This kills it. Bypassing that pair in the other circuit leaves the same problem on the shorter list. Thus the $R$ rows are exactly equivalent to
$$
                    y_i=p_{Bi}^{-1}p_{B Y i}.
$$
Conversely if $V$ is allowed to be arbitrary with one fixed site, the [overlap theorem](signed-intersections-of-alternating-coset-cycles.md) requires $m-c(R)\le 2g$ since there are only $g$ first-bank circuits. Switching $2g$ chords on one circle gives at most $2g+1$ circuits, with equality precisely for a noncrossing matching by the binary rank formula. Thus these hypotheses on $A,B,U$ force noncrossing in any passing example.

Finally set $c_i=p_{B i}p_i^{-1}$. Directly $c_{B i}=c_i^{-1}$, $c_{4g}=1$ and
$$
                    c_{U i}=p_{B i}l_{B i} l_i^{-1}p_i^{-1}=c_i .
$$
Conversely any such array integrates uniquely with $p_0=1$ on the $A,B$ path by $p_{Ai}=p_i$, $p_{Bi}=c_i p_i$. Then $l_i=p_i^{-1}p_{U i}$ has $l_{B i}=l_i$, $l_{U i}=l_i^{-1}$ and $l_{4g}=1$.

This is an invertible change of free generators. In the last bank of circuit words the formula
$$
                  y_i=p_i^{-1}c_i^{-1}c_{Yi}p_{Yi}
$$
telescopes since $p$ is constant along $A$. These are exactly the proposed words, up to conjugation.

To count, take the unique renaming to the numerical $A,B$ path, and choose the path-shaped trees of the two-forest inverse to recover numerical $P,Q$. From them recover $X,Y$, then $U=BX$. The original names are forced by the $U,A$ path now visible, with $0$ the unique $A$-fixed site. This recovers $B,V$ and proves (1).

[Free changes of generators and direct word checks](verify_path_matching_free_words.py)
