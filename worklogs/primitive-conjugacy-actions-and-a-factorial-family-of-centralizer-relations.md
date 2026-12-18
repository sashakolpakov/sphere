# Primitive conjugacy actions and a factorial family of centralizer relations

Here is a sufficient test inside a filled Schreier group $E$. It allows the transport permutations in the test to generate alternating, symmetric or imprimitive wreath groups of arbitrarily large order. It also gives a factorial family of explicit centralizer relations. Identifying these relations with the peripheral words of a comparable native action is a separate condition.

## A test on actual conjugates

Suppose $g_1,\ldots,g_r$ generate $E$, $w$ normally generates $E$, and elements $w_i$ indexed by a finite set include $w=w_o$. Suppose one has proved in $E$ the conjugacies
$$
                     g_j w_i g_j^{-1}=w_{\alpha_j i},
$$
where $A=\langle\alpha_1,\ldots,\alpha_r\rangle$ is transitive. The $w_i$ may coincide. Equality between them defines an $A$-invariant partition, so its blocks give exactly the distinct $E$-conjugates of $w$. Let $P$ be the induced permutation group on this partition. It is both a quotient of $A$ and a quotient of $E$ because the displayed generators have the same action on the actual elements. The image of $w$ normally generates $P$ and belongs to the **centre of the point stabilizer** $P_{[o]}$. Indeed $w$ fixes itself, and an element fixing this conjugate lifts to an element of $E$ centralizing $w$.

If $E$ is perfect and nontrivial, at least one nontrivial quotient action of $A$ on a block system must therefore be perfect and must have a point stabilizer whose centre contains a normal generator of the induced group. Otherwise $P=1$, so $w$ is central and its normal closure is cyclic. A cyclic perfect group is trivial. At most $rq$ conjugacies are required for $q$ formal labels and $r$ generators of the true group.

For example, $S_q$ has no nontrivial perfect quotient for $q\ge5$, since its only nontrivial proper normal subgroup is $A_q$. In the natural primitive action of $A_q$, the point stabilizer $A_{q-1}$ has trivial centre. Both transports pass the sufficient test. The same holds in the natural imprimitive action of $A_q\wr A_m$ on $m$ blocks of size $q$, for $q,m\ge5$. An invariant partition either refines the natural blocks or coarsens them: if a block of a partition meets two natural blocks, applying an individual alternating factor that fixes its point in the other block fills the first natural block. The primitivity of each factor and the top leaves only the discrete, natural and indiscrete partitions. The natural quotient has centreless point stabilizer $A_{m-1}$. In the full action the point stabilizer is $(A_{q-1}\times A_q^{m-1})\rtimes A_{m-1}$. A central element cannot permute the last $m-1$ nontrivial factors, and its component in every centreless factor must then be the identity.

## An explicit factorial stock before the native return test

Let $F=\langle a,b\rangle$ be free. On odd $q\ge9$ sites put $B(i)=i+1$ modulo $q$, and let
$$
               A=(1\ 2)\tau,
$$
where $\tau$ is any full cycle on the $q-4$ sites outside $0,1,2,3$. Since $q-4$ is odd, $A^{q-4}=(1\ 2)$. Its $B$-translates generate $S_q$. There are $(q-5)!$ choices of $\tau$ and a simultaneous conjugacy class contains at most $q$ of them by the centralizer of $B$. Use the action $a\mapsto A,b\mapsto B$ and set $H=\operatorname{Stab}_F(0)$. In the free group on **two** letters one has the exact normal-closure identity
$$
        \langle\!\langle [a,h]:h\in H\rangle\!\rangle_F
                      =[F,F],\qquad
        F/\langle\!\langle [a,H]\rangle\!\rangle_F\cong\mathbb Z^2.
$$
To see this, in the quotient let $x_i=u_i a u_i^{-1}$ for any word $u_i$ sending 0 to $i$. The commutator relations make the choice immaterial. The actual conjugates are therefore a quotient of the natural primitive $S_q$ set. If all $q$ conjugates are distinct, $a$ acts on them as the nonidentity permutation $A$. But every element of $S_{q-1}$ fixes the conjugate labelled 0 and must centralize $A$ in this action. In particular $A$ would belong to the centre of $S_{q-1}$, a contradiction. Hence the conjugates all coincide and $a$ commutes with $b$. All imposed relators are commutators, proving the equality.

A linear-size expanded presentation uses $x_0=a$, $b x_i b^{-1}=x_{Bi}$ and $a x_i a^{-1}=x_{Ai}$ for all $i$. Its equivalence follows by following a word through the two Schreier transitions: a closed word based at zero centralizes $a$, and conversely the $x_i$ are its access conjugates. In this stock there is an even shorter certificate when $q$ is prime. Take $k=3$ (fixed by $A$), so $-k$ belongs to the long cycle and is moved. Keep the $b$-clock with $x_i=b^i a b^{-i}$ and $b^q a b^{-q}=a$, and just the two $a$-comparisons at $k$ and $-k$. Commuting $a$ with $x_k$ and conjugating by $b^{-k}$ gives $[a,x_{-k}]=1$. The second comparison gives $x_{-k}=x_{A(-k)}$. The nonzero difference of these indices is coprime to $q$, so translation by $b$ makes every $x_i$ equal. Two further word relations whose exponent vectors form an integral basis of $\mathbb Z^2$ would now make this abstract quotient trivial.

## Two checks on native realization

The direct extension to the rank-three colour kernel uses the four matchings $(1,1,A,B)$. Its filled point stabilizer is the usual two-permutation rotation group: the duplicated matching gives singleton returns removing that generator, leaving the $A,B,A^{-1}B$ circuits. This transitive rotation has Euler characteristic $c(A)+c(B)+c(A^{-1}B)-q$. In fact **exactly one** $\tau$ gives the sphere. For a full numerical $B$ the planar equality is precisely that the cycles of $A$ form a noncrossing partition in $B$-order, each read in that order. Here the four blocks are already prescribed and noncrossing, and they force the increasing long cycle on $4,\ldots,q-1$. The same three-colour residue rules out all the other $\tau$ whenever $1,A,B$ constitute a single triple of colours, regardless of the fourth matching. [Native planar marginal test](two-planar-permutation-maps-and-the-remaining-sphere-relators.md)

Also consider the turn graph of the linear conjugacy presentation in the basis $a,b,x_i$ with $x_0=a$. It has vertices for the two germs of each generator, with an edge for every cyclic turn in a relator. Before identifying $x_0=a$, the turns of $a x_i a^{-1}x_{Ai}^{-1}$ join each local pair of germs of each $x_i$ to both controller germs of $a$ as $i$ ranges over the sheets. The second system does the same with the two germs of $b$. After identifying $x_0=a$ this still gives a $K_{4,2(q-1)}$ subgraph if the stated conjugacy words are retained as written. Even freely reducing the relators at $i=0$ can remove at most the neighbours associated to those rows; restricting to sites $i\notin\{0,B0,B^{-1}0\}$ preserves a $K_{4,2(q-3)}$. This particular turn graph cannot be the planar chart of a signed native presentation. A sphere construction would require a different selection of native conjugation or pin relations while still retaining the input permutation.

[Checks for the factorial stock, the native marginal, and the two-comparison certificate](verify_factorial_conjugacy_transport.py)
