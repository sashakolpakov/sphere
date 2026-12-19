# Two opposite full cycles suffice in the four-colour mother

Use right path products. Fix $P=(0\,1\,\ldots\,d-1)$. Take another full cycle $K$ on the same sites. The following is a test on this **one relative order**. Write $B\le A$ for $|B|+|B^{-1}A|=|A|$ in transposition length and $c$ for cycle count.

* Pick $U$ with
$$
                   U\le P^{-1},\qquad U\le KP^{-1}K^{-1} .            \tag{1}
$$
These are two noncrossing tests in specified full cyclic orders.
* Set $V=U^{-1}KP^{-1}$ and require $c(V)=c(U)=k$.
* Give each $U$-cycle a free generator. For each $V$-cycle take the positive cyclic word of its successive generator names. Require these $k$ words to normally generate $F_k$.

Let $T_d$ count passing pairs $(K,U)$ up to rotation of $P$, and $L_d$ count the different $K$ among them up to that rotation. For $d\ge 2$,
$$
               L_d\le T_d\le 48 S_{4d},\qquad T_d\le 4^d L_d .        \tag{2}
$$
Conversely for the one-vertex sphere count $S_N^{(1)}$,
$$
          S_N^{(1)}\ \le\ \sum_{3(N+1)\le d\le11(N+1)+8} 2^d T_d .  \tag{3}
$$

Thus unbounded logarithmic growth per site of the **orders alone** is equivalent to superexponential sphere growth. In the other direction a uniform exponential bound on the orders would settle the exponential upper bound. The [one-vertex comparison](../sphere-reduction.md#the-reduction-with-size-control) passes between the two sphere counts. The factor $4^d$ in (2) follows already from the first inequality in (1), by the Catalan count.

## The imprimitive action

Use four involutions exchanging the two shores of a flag table. Their six alternating first returns give the [four-colour normal-generation test](recoverable-mergers-and-the-pure-triple-sphere-fraction.md#the-exact-fraction-in-two-independent-permutations). This is a permutation description in the flag mother $\Gamma=A_4*_{C_3}S_3$ via the four rank colours. Each shore has a red and a blue copy of the $d$ sites. Write $\widehat P=(P,U)$, acting on red by $P$ and on blue by $U$. For a permutation $\sigma$, let $J_\sigma$ exchange red $i$ with blue $i\sigma$. Use the following four black-to-white bijections, with their inverses on white.
$$
 \sigma=K^{-1}U,\qquad
       C_0=\widehat P,\qquad C_1=1,\qquad C_2=J_\sigma,\qquad C_3=J_1\widehat P .
$$
The two shore bits and the two bank bits specify four blocks, with the regular Klein four action on the blocks. The individual permutations on one shore obtained by two successive steps include
$$
  C_0 C_1^{-1}=\widehat P,\qquad
  C_2 C_3^{-1}=\widehat Q=(K^{-1},V),\qquad
  C_0 C_3^{-1}=J_1,\qquad C_2 C_1^{-1}=J_\sigma .
$$
In particular the opposite pairs 01 and 23 have their two full cycles on exactly the same red names. The four matchings are transitive since $\widehat P$ is full on red and $J_1$ exchanges the banks. Every three-colour restriction is itself transitive since it contains one full red return and one bank exchange.

## Checking the four triples of colours

The two missing cycle counts are
$$
  c(C_1 C_3^{-1})=c(PU),\qquad
  c(C_0 C_2^{-1})=c(P\sigma U\sigma^{-1})=c(PF),
  \qquad F=V^{-1}UV .
$$
Indeed these permutations exchange banks, and squaring on red gives one step of the indicated return up to inversion or cyclic shift. For the latter use $\sigma=P^{-1}V^{-1}$. Also
$$
        F=(KP^{-1})^{-1}U(KP^{-1}).
$$
Consequently (1) says exactly $c(PU)=c(PF)=d+1-k$.

On each triple of colours the three pair counts sum to $(1+k)+d+(d+1-k)=2d+2$. This is the plane rotation equality on the $2d$ black names. Conversely if all four triples are plane, the two missing counts must have this value and $c(U)=c(V)$ follows by comparing triples. In particular the noncrossing conditions and the balance are necessary on this four-block pattern.

## The actual stabilizer

Fill the 012 and 013 returns first. Each of these two based path groupoids now has unique transport between any two of its objects by the connected plane rotation equality. Their common part consists of $1+k$ filled 01 circuits, hence the union has one letter for each such circuit with the red letter set to one. To see this directly, choose paths from a common root to every object in each of the two systems. The change of path is constant on a common circuit, and these changes with the root one fixed give exactly the gluing presentation.

The remaining 23 words alternate passages between the two systems. Start at black $i$, take colour 2 forward and colour 3 backward. At the white change the 01 name is the name of $i\widehat Q C_3$ in the common coordinates, since $C_1=1$. On a blue orbit of $\widehat Q$ this is red and contributes nothing. The black changes therefore read exactly the $U$-names in the order of $V$, with a uniform choice of sign absorbed in the generator names. The one remaining 23 word on red is redundant. In the connected plane 023 rotation any single face return follows from the others, as can also be seen by eliminating along a dual tree rooted at the omitted face. This proves equality of the full nonabelian groups.

For $d\ge2$, $k=1$ cannot pass since the only word would be the $d$th power of one letter. Thus the $d$-cycle of $\widehat P$ is unique. Its sites recover red, and $J_1$ identifies the blue copies. This recovers $P,K,U,V$ from the four matchings up to simultaneous conjugacy. Fixing $P$ leaves precisely cyclic shifts. An unmarked output has at most $24$ choices of propagated ranks and two choices of black shore. This proves (2).

## From arbitrary sphere inputs

Use the [positive cyclic word reduction](positive-presentations-and-binary-planar-rotations.md) on a one-vertex sphere. With $g=N+1$, it has $g$ generators used three times and $b\le g$ used twice. The number of occurrences is $n=3g+2b$. Take $U$ rotating the occurrences of each generator and $V$ reading the words. The number of words equals $c(U)=g+b$, and the exponent matrix is unimodular. The two rotations $U$ and $(V^{-1}UV)^{-1}$ give the connected plane turn graph by the paired cyclic orders, with
$$
                            f=n+2-2(g+b)=g+2
$$
faces. The bare positive word list recovers the input.

Apply [the common full-cycle padding](padding-positive-rotations-to-a-common-full-cycle.md). It preserves the positive group, the equality of the cycle counts, and both old permutations by first returns on the marked original subset. With $U,V$ now denoting the padded permutations we have
$$
      n\le d\le n+6f-4\le 11g+8 .
$$
There is a full cycle $P$ with $U,F=V^{-1}UV$ noncrossing in $P^{-1}$ and $PUV$ full. Set $K=UVP$, a cyclic shift of that full product. Conjugating the second noncrossing condition gives the second test in (1). Numbering along $P$ now gives an input counted by $T_d$. Marking the original subset costs at most $2^d$ possibilities per orbit. This proves (3).

In particular the factor left to estimate is precisely a fraction of full cycles. If $\lambda_d$ is the fraction of the $(d-1)!$ named $K$ admitting at least one witness $U$, then
$$
       \frac{(d-1)!\lambda_d}{48d}\ \le\ S_{4d},
       \qquad S_N^{(1)}\le\sum_{3(N+1)\le d\le 11(N+1)+8} 8^d(d-1)!\lambda_d .
$$
Here the factor $d$ covers the choice of cyclic origin. The argument does not estimate $\lambda_d$.

[Permutation and Schreier checks](verify_two_opposite_full_cycles.py)
