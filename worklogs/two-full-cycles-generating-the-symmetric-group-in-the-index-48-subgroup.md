# Two full cycles generating the symmetric group inside the index-48 subgroup

Use the [fixed subgroup](six-words-at-index-forty-eight-in-the-flag-mother.md) of the flag mother
$\Gamma=A_4*_{C_3}S_3$ and its fixed quotient $F(p,k,u)$. Use right path products throughout. An order on $d$ names means a simultaneous conjugacy class of **two full cycles** $P,K$. Count it in $L_d$ if it extends by at least one $U$ passing the four-word test
$$
                        u,\quad u^{-1}kp^{-1},\quad up,\quad ukpk^{-1}.
$$
Write $M_d$ for the same count with $\langle P,K\rangle=\mathfrak S_d$ required.

**Theorem.** For every $d\ge 2$ there is a single even degree $m=m(d)$ with
$$
                  d<m=d+O(\log(d+1)),\qquad
                          L_d\le M_m\le48S_{4m}.                        \tag{1}
$$
The first map is an injection of unrooted orders. Moreover all images give distinct normal kernels of epimorphisms $F(p,k)\twoheadrightarrow\mathfrak S_m$. Thus by the [comparison with unrestricted inputs](two-opposite-full-cycles-in-the-four-colour-mother.md), the growth question is equivalent to counting those normal kernels of the rank-two subgroup which admit a passing extension by a third permutation. No conjugator or witness for the third permutation is charged in the inverse. The full symmetric image is on the $m$ names of one fibre, with the induced $\Gamma$ action still imprimitive on $48m$ flags.

## Joining lists without losing the order

Use the positive presentation description of a pass. Put $V=U^{-1}KP^{-1}$, so $K=UVP$. We have $c(U)=c(V)$ and
$$
                      U,\quad V^{-1}UV \ \le\ P^{-1}.
$$
The cyclic $V$ words on the $U$-cycle names normally generate. For two such lists take the disjoint sums of $U,V$, and concatenate linear readings of $P$. Noncrossing in the individual intervals implies noncrossing in the new circle, and the positive group is the free product. The new $K$ is full since swapping the outgoing ends of the two last $P$ sites swaps two outgoing ends of the old $K$ in different components. First returns to either segment restore the original $K$ there. The auxiliary permutation $D=KP^{-1}=UV$ remains the disjoint sum of the old $D$ permutations. In particular on orders alone this operation is well defined given the two cuts.

A single site with identity permutations is allowed. For any odd $q=2a+1\ge3$, take the numerical successor $P$ on $0,\ldots,2a$ and
$$
              U=(a\ a-1\ \ldots\ 0),\qquad
              V=\prod_{i=0}^{a-1}(i\ a+1+i).
$$
The two nontrivial cycles in the prefix tests are individually in descending order on the intervals $[0,a]$ and $[a,2a]$. Both generator and relator counts are $a+1$. The singleton $V$ word at $a$ kills the long $U$ name, and the other $a$ words kill every remaining name. The cycles of $PU$ consist of $0,\ldots,a-1$ individually fixed and one remaining cycle, so the $a$ transpositions in $V$ join them to a full $PUV$. This proves fullness of $K$ too. Finally $D=UV$ is full, since the transpositions each join one new site to the long $U$-cycle. Two steps of $D$ send $2a$ to $2a-1$ for $a\ge 2$.

## One prime and a uniquely readable cut

Take $h\ge 2$ and let $t$ be the least integer such that
$$
                \sum_{\substack{4h<q\le t\\ q\ {\rm prime}}}\log q>10\log d .
$$
We have $t=O(h+\log d)$. For an elementary estimate put $\psi(x)=\sum_{p^r\le x}\log p$ over prime powers. For even $x$ every prime-power term in the valuation formula for $\binom{x}{x/2}$ contributes at most one, so
$$
                \psi(x)\ge x\log 2-\log(x+1).
$$
The sum for $r\ge2$ is at most $\sqrt{x}\log x$ by grouping by prime. Also $\psi(2h)-\psi(h)\le\log\binom{2h}h$ since every power in that interval contributes. Summing at powers of two gives $\psi(y)\le4y\log 2$ for $y\ge1$. Thus primes in $(x/16,x]$ alone contribute $\Omega(x)$ to the log sum for all sufficiently large even $x$.

Put $m$ equal to the least multiple of six at least $d+5t+4h+12+8h+29$, and $b=m-12-8h$. Choose the first $h$ with $2^h>m$. Such an $h=O(\log(d+1))$ exists by the estimate on $t$. All sizes now depend on $d$ alone.

Let $w_q$ count input sites in $D$-cycles of length divisible by $q$. Each site contributes at most $\log d$ to $\sum_q w_q\log q$, by factoring its cycle length. Hence some listed prime $q$ has $w_q<d/10$. Take the least such $q$. Concatenate the input, the $q$-site list and $b-d-q-4h$ singletons. Use the least lexicographic cyclic reading of the input $K$ in successor coordinates to make the choice deterministic. In the strengthened construction below, 29 of the singleton sites can instead carry extra information. Reserve the last $4h$ sites of this $b$-site body for the choice described below.

Read a zero at each fixed site of $D$ and a one at every other site, in $P$ order. For any two $h$-bit strings $i,j$, define the marker
$$
        000000\ 111\ \operatorname{code}(i)\ \operatorname{code}(j)\ 111,
        \qquad 0\mapsto1110,\quad 1\mapsto0111 .
$$
Each marker is realizable by singletons and the $q=3$ list. No proper suffix of any marker is a prefix of any marker. Short suffixes end in one while prefixes of length at most six consist of zeros. Longer prefixes begin with six zeros, which occur only at the start.

Scan the linear $b$-site body for all complete markers. Choose the least $i$ missing among their first fields, possible since $2^h>b$. Let $s$ be the bitwise sum modulo two of all their second fields. Append the marker with fields $i$ and $i+s$. In the resulting circle no other marker overlaps the appended one. The bitwise sum of the second fields of **all** markers is therefore $i$, and there is exactly one marker with this first field. This finds the cut even if the original order contained many markers. The next $d$ sites give the original $P,K$ by first returns. Only $d$ and the output order are needed. We have the common even size $m=b+12+8h$.

## Generating the full symmetric group

Continue to write $P,K,D=KP^{-1}$ for the enlarged permutations. A nontrivial block system invariant under the full $P$ must be given by residues modulo $l$ for some $1<l<m$ dividing $m$, since all classes are translates of the class of zero. The $q$-cycle on consecutive sites cannot stay inside one class. As $q$ is prime it would traverse $q$ distinct classes. Hence $l\ge q>4h$.

Use $\operatorname{code}$ of an $h$-bit string for the reserved $4h$ sites, again using only singletons and three-site lists. For any eligible $l$, the sites obtained by shifting this interval back by $l$ are entirely in the already determined part of the body, since $4h<l\le m/2$ and $b-4h\ge m/2$. Thus invariance under $D$ prescribes the residue of the image of each reserved site by comparison with the shifted site. Each image must itself be reserved, so its residue specifies it exactly. At most one bit string works for this $l$. Since $2^h>m$, choose a string failing all such congruences, then compute the final marker. This proves primitivity.

Raise $D$ to the least common multiple of its cycle lengths prime to $q$. This moves at least the $q$-segment, and at most $w_q+q< m/5$ sites. Here we use the [elementary double-transitivity and minimum-support calculation](one-full-generator-in-the-one-tetrahedron-subgroup.md#double-transitivity-and-a-small-support). Its first part uses only primitivity, a full cycle and $3\mid m$, all satisfied here. Thus for minimum nonzero support $s$ one has
$$
                         0\le4s^2-6s-(s-3)m.
$$
This convex quadratic is negative at $4$ and $m/5$ since $m>45$. Hence $s=2$ or $3$. By primitivity the conjugate supports connect the sites and generate at least the alternating group. The full $P$ is odd since $m$ is even, proving (1).

Two epimorphisms onto $\mathfrak S_m$ have equal kernel precisely when related by an automorphism of the target. For $m\ge8$ every such automorphism is inner. Here is a short verification. Among involutions, the transpositions are characterized by their class size $\binom m2$. For a product of $r\ge2$ disjoint transpositions the ratio of the class size to this number is
$$
                 \frac{(m-2)!}{2^{r-1}r!(m-2r)!}>1 .
$$
For $r=2,3$ check at $m=8$. For $r\ge4$ the minimum is at $m=2r$, already greater than one for $r=4$ and increasing thereafter. The maximal families of pairwise noncommuting transpositions with more than three members are the full stars of individual letters, since pairwise intersecting edges outside a star form a triangle. An automorphism permutes the stars, hence acts on transpositions and so on the whole group by relabelling letters.

[Permutation verifier including the marker inverse, exclusion of periods and small support](verify_two_full_symmetric_generators.py)

## Distinct kernels in the flag mother itself

In fact we can encode all $T_d$ input triples, including their witnesses. At the same $m(d)$, they induce **distinct normal kernels in $\Gamma$ with the same permutation image**. This image on $48m$ flags contains $A_m^{48}$. The distinction gives
$$
                              T_d\le 2 S_{4m}.
$$
The factor two allows orientation reversal. In this paragraph choose the cut by the least reading of the pair $K,U$ in $P$ coordinates. The inverse recovers $U$ as well by restriction to the old segment. For the injection on orders alone select just one witness per order.

### Distinguishing colours by their return counts

Use 29 of the body singletons before the reserved bits. For $F=V^{-1}UV$, impose the three conditions
$$
 \#\mathrm{Fix}(U^2)-\#\mathrm{Fix}(V^2)\equiv1\pmod5,\qquad
 \#\mathrm{Fix}(PU)-\#\mathrm{Fix}(PF)\equiv1\pmod3,\qquad
 c(U)\equiv0\pmod2 .
$$
Here and below all three conditions concern the final permutations. In the second test fixed sites count descending arrows to the previous site in $P$ order. Between different concatenated segments no arrow of $U,F$ crosses, so only descents to the immediate predecessor **within** a linear segment count. There is no wrap around any individual segment.

* Four groups of five sites may independently use five singletons or the five-site list. The latter adds $-3$ to the first difference in place of zero.
* Two groups of three sites may each use the three-site list in the order $0,1,2$ or $1,2,0$. The transpositions for $U,F$ are $(0\,1),(1\,2)$. The second reading loses exactly the first descent. This gives all residues for the second difference without changing the first one.
* Three final sites use three singletons or the ordinary three-site list. This changes the parity of $c(U)$ without changing either difference.

All reserved strings and markers have known contributions independent of their fields, since each bit uses one ordinary three-site list and one singleton. Thus these decisions can be made before choosing the string and appending the marker. All extra $D$-cycles have lengths 1, 3 or 5, which preserves the prime argument.

### The coarse kernel

Write $\Lambda$ for the kernel of $\Gamma$ on the 48 blocks. Recall $L$ is the index-24 kernel on flag lists and $H$ the stabilizer of the identity list on red. On $L$ the bank characters for all 24 lists are given by the three cuts of four positions into pairs. Indeed a path crossing colours $i,j$ changes bank exactly when its positions straddle the cut. The three nonzero characters sum to zero over $\mathbb F_2$, so $\Lambda$ has index four in $L$, and $[H:\Lambda]=2$.

For each pair of positions $i,j$ use a closed path $W_{ij}\in L$ crossing the two specified colours in order. Such paths can be taken as a conjugate of $(b^{-1}t)^2$ by a positional even permutation carrying the ordered pair to slots $0,3$. Here $b$ denotes the mother generator. Then $W_{ij}^2\in\Lambda$. On the base block the image of $H$ is $\mathfrak S_m$ by $P,K$, and $W_{13}^2$ acts with the cycle type of $PU$ or its inverse.
This is an odd permutation since $m,c(U)$ are even. The image of $\Lambda$ at this block has index at most two in $\mathfrak S_m$ and contains that odd element, so is $\mathfrak S_m$. Transitivity gives the same result at every block.

In particular, equality of two block kernels on $\Lambda$, even across different inputs, implies equality of the cycle types of all its words there by the automorphism calculation. Here are tests isolating the identity list on black red in every output. First use the actual colour names, before relabelling by the list.

| Colour pair | $W_{ij}^2$ on black red | On black blue |
|---|---|---|
| 01 | $P^2$ | $U^2$ |
| 23 | $K^{-2}$ | $V^2$ |
| 03 and 12 | identity | identity |
| 13 | type of $PU$ | type of $PU$ |
| 02 | type of $PF$ | type of $PF$ |

The table follows by squaring $C_i C_j^{-1}$. For white, transport by the first colour to black, which changes bank exactly for 2 and 3. Thus at a white block exactly one of 01 and 23 gives a permutation with two cycles. On black red both do and on black blue neither does. Indeed the squares of $U,V$ have more than two cycles by the marker singletons, and $PU,PF$ have $m+1-c(U)>2$ cycles by the prime segment. The latter count is below $m$ since $c(U)>1$.

So any candidate for the base block lies on black red and preserves the three opposite pairs of colours as sets of pairs. The fixed-point difference modulo three distinguishes 13 from 02. To distinguish 01 from 23, conjugate their squared words by $W_{03}$, which changes the bank since the unordered pair 03 is then read as 03 or 12. This reads the corresponding squares on blue and the fixed-point difference modulo five orders them.
Neither tag is invariant under negation. Fixing each of 01, 23, 13 and 02 fixes all four positions by intersections. The identity list on black red is therefore unique.

### The image and the inverse from the kernel

The derived subgroup $\Lambda'$ projects onto $A_m$ on each block. Its block kernels determine the block kernels on $\Lambda$, since an element of $\Lambda$ acts trivially in a coordinate precisely when its commutators with $\Lambda'$ vanish there. This uses the trivial centralizer of $A_m$ in $\mathfrak S_m$, immediate from the three-cycle supports. All 48 kernels on $\Lambda'$ are distinct. Otherwise transitivity and normality would transport an equal pair to one including the base, which the tests exclude.

Thus the image of $\Lambda'$ is $A_m^{48}$. Indeed in a subdirect product of copies of a nonabelian simple group with pairwise different kernels, induct on the number of copies. The kernel of projection to the preceding product maps to a normal subgroup of the last factor. If trivial there, the last projection factors through the preceding product and must factor through one coordinate because the images of distinct factors commute. That repeats a kernel. Otherwise the entire last factor occurs independently.

The image of $\Gamma$ is consequently the full preimage of its image in $\{\pm1\}^{48}\rtimes\mathfrak S_{48}$ under the fibre signs and block action. These data are constant. In the two banks $C_0$ has signs $(-,+)$, $C_1$ has $(+,+)$, $C_2$ has $(-,-)$ and $C_3$ has $(+,-)$, using the same numerical coordinates in all fibres. Inverse steps are fixed by these too. The position rotations have identity transports. The [sign computation](signs-in-the-flag-mother-at-index-forty-eight.md) gives image order exactly $768(m!/2)^{48}$.

Suppose two of the resulting actions have equal kernel $N$ in $\Gamma$. The identity on words identifies the two images of $\Lambda'$ in $\Gamma/N$, hence permutes their 48 simple factors. These are precisely the minimal nontrivial normal subgroups of the derived image, by taking commutators in any nontrivial coordinate. Thus the sets of coordinate kernels on $\Lambda'$ agree, and so do those on $\Lambda$. The tests select the same base kernel. After relabelling the base fibre the two representations of $\Lambda$ there are identical, by the automorphism argument above. They agree on $H$ too. Indeed conjugation by any $h\in H$ acts identically in the two representations on the image of $\Lambda$, whose centralizer is trivial.

We can now read $P,K,U$ on that fibre from the three fixed words of $H$. The marker and first returns recover the input triple up to simultaneous conjugation. Conjugate point stabilizers have equal core, which is their action kernel, so distinct inputs yield distinct $\Gamma$-conjugacy classes of stabilizers. By the [flag correspondence](extending-one-symmetric-quotient-of-the-flag-mother.md#the-induced-image-in-the-flag-mother) each unmarked output accounts for at most two such classes, as claimed.
