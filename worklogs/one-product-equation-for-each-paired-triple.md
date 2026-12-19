# One product equation for each paired triple

Use right path products and the [mixed five-point family](forcing-both-signs-at-every-triple-of-the-five-point-lift.md) inside the flag mother $\Gamma=A_4*_{C_3}S_3$. The following asks for a bound on **one permutation of $g$ objects**. The coefficients can vary with $g$.

Fix on $6g$ darts a permutation $W$ with $2g$ cycles of length three and a fixed-point-free involution $J'$ such that
$$
               \langle W,J'\rangle\text{ transitive},\qquad
               c(WJ')=g+2 .
$$
Mark one dart $a$ and the other $b$ on each $J'$ pair. Require both marks in every triple. There are $g$ triples with two $a$ marks, called positive, and $g$ with two $b$ marks, called negative.

Choose a bijection $\pi$ from positive to negative triples. This determines a **unique** involution $J$ matching the triples in pairs, reversing cyclic orders and exchanging $a,b$. Indeed the minority darts must correspond. Set $Q=JJ'$ on the $3g$ darts marked $a$. Require $c(Q)=g$. Give each cycle of $Q$ a variable. At each positive triple read its two consecutive $a$ darts $i,j$ and its last dart $k$ marked $b$. Impose just
$$
                             s_{[i]}s_{[j]}=s_{[kJ]},                 \tag{1}
$$
where the brackets mean a $Q$-cycle. Count $\pi$ if these $g$ relations normally generate the free group on the $g$ variables.

Write $B_g$ for the maximum count over the fixed marked pairs above. The following holds for some absolute $C$ and $k=N+1$,
$$
         S_N^{(1)}\le C^k\max_{k\le g\le3k}B_g,\qquad
         B_g\le C^g\max_{30g\le m\le90g+8} S_{4m}.                    \tag{2}
$$

In particular unbounded $B_g^{1/g}$ is equivalent to unbounded $S_N^{1/N}$ by the [one-vertex comparison](../sphere-reduction.md#the-reduction-with-size-control). There is no second noncommutative test to pass. The [unimodular direction argument](a-mixed-direction-at-the-original-index.md) gives a sharper comparison at exactly $g=N+1$ on a restricted set of coefficients. The [component version](surplus-cycles-in-the-paired-triple-test.md) handles surplus cycles.

## Two pairs on the same darts

We show that the two groups of the [cubic word calculation](cubic-lists-in-the-trivalent-five-point-test.md#the-full-group-when-every-generator-has-mixed-signs) are isomorphic under full binary rank. Without that rank both groups have a nonzero binary character since their exponent matrices are transposes up to signs. The argument works for arbitrary signs until the use of the particular product equation (1).

Let $R=W^{-1}J'$ and $T=JW$. Then
$$
       T^2=1,\qquad J'R^{-1}=W,\qquad TR=JJ'.
$$
The involution $T$ exchanges paired poles. Use assignments in an arbitrary group. A triangle assignment is a tuple $s_i$ on all darts with
$$
        s_{iJ}=s_{iJ'}=s_i^{-1},\qquad s_i s_{iW}s_{iW^2}=1.
$$
This gives exactly (1) since the other pole reads the inverse relation. A word assignment is a tuple $x_i$ constant on $W$-triples, inverted across $J$, with ordered product one along every cycle of $TR$. The two cycles of $TR$ in an alternating circle give inverse words up to cyclic shift.

We use the elementary integration rule for a fixed-point-free involution $I$ and a vertex permutation $P$. On the $P$-cycles join paired darts by edges. Suppose the pair is transitive and
$$
                   c(P)+c(I)+c(IP)=6g+2 .
$$
Given group labels inverted across $I$ and with product one along every $IP$ cycle, there is a unique potential $q$ constant on $P$ and based at one prescribed dart with value 1 such that the label at $i$ is $q_i^{-1}q_{iI}$.

Indeed integrate along a spanning tree. On the $IP$ cycles the unused edges form a tree too. They are $c(IP)-1$ in number and connect those cycles, since the boundary of any proper nonempty set of cycles is a nonempty binary cycle of edges, which cannot lie in the original tree. Peeling leaves of the second tree forces the remaining labels to agree with their potential differences.

For $I=J',P=R^{-1}$ the rule applies immediately. Thus a triangle assignment gives a based tuple $q$ constant on $R$, satisfying
$$
                     s_i=q_i^{-1}q_{iW}
                         =q_i^{-1}q_{iJ'} .
$$
Define $x_i=q_i q_{iT}^{-1}$. For any $R$-constant $q$ these two formulas give
$$
      s_{iJ}=s_i^{-1}\quad\Longleftrightarrow\quad x_{iW}=x_i,
$$
by $WJW=J$. The $x$ labels invert across $T$ and hence across $J$ when constant on $W$. They telescope along $TR$ since $q_{iT}=q_{iTR}$. This is the word assignment.

To go back, the pair $T,R$ is transitive under the binary rank hypothesis. Otherwise choose a nonconstant binary $q$ constant on its orbits. Then $x=0$, so the displayed equivalence gives a binary triangle assignment. It is nonzero because $q$ cannot be constant on $W$ as well as $R$. This contradicts full rank. Now
$$
                 c(R)+c(T)+c(TR)=(g+2)+3g+2g=6g+2 .
$$
Integrate the word assignment for $I=T,P=R$ with potential $q^{-1}$ based at the very same dart. The formula for $s$ then gives a triangle assignment. Uniqueness for both integrations recovers the same $q$ in either direction. Taking the path products in the two presented groups themselves gives mutually inverse homomorphisms.

## Counting the bijections

The accepted permutations are exactly the passes of the [mixed five-point family](forcing-both-signs-at-every-triple-of-the-five-point-lift.md). A fixed marked pair $W,J'$ has at most $6g$ automorphisms since the image of one site propagates throughout. Conversely, up to relabelling there are at most $C_0^g$ such marked pairs by the rooted plane map count with a bit on each dart. Hence $B_g/(6g)\le D_g\le C_0^g B_g$. The comparison (2) follows.

In particular fix a marked pair and take a uniform bijection between its two classes of triples. Let $p_g$ be the maximum probability of passing over all such pairs, counting failure of the cycle count as a failure. Then $B_g=g!p_g$. The precise target for the lower bound is
$$
                            \sup_g g\,p_g^{1/g}=\infty .
$$
This also specifies the complementary upper-bound target in the same variables.

[Checks of the two pairs, integration and ordered products](verify_one_product_equation.py)
