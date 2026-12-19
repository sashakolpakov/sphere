# Folding the periodic quotients for partial matchings

Use left permutations on $n$ names in the [seven-block action of the flag mother](seven-block-lifts-of-the-twisted-square.md). Put $w=k=K=hP$, with $K$ full and $|h|+|P|=n-1$. Allow the involution $P$ to have $f$ fixed sites. For any numerical solution $H$ put $L=hH$. The equation says that $HKH^{-1}$ conjugates $L$ to $P$, so $L$ too is an involution with $f$ fixed sites. Write $G$ for the native stabilizer modulo all based returns.

The folded graph below has one vertex for each $(U,Q)$-orbit, and possible loops and parallel edges. Merging triples of $Q$-cycles to form the cube root $c$ joins its connected components. **If $G$ is finite, the two permutation maps $(Q U,U^{-1})$ and $(Q b^{-1},b)$ are planar on every component. The mixed triples, taken up to the involution $J$, join components of the folded graph in a tree.** This conclusion uses only vanishing rational first homology for $G$.

## Exact presentation on one set of names

Take the double of the names where $P,L$ toggle the extra bit and $h$ preserves it. In bank names $E_i=(i,0)$ and $O_i=(Pi,1)$ the first matching is $E_i\leftrightarrow O_i$. The bank permutations and matching registration are $a=h$, $b=PhP$, $g=PL$. Although $ab=K^2$ can have two cycles, the word computations in the [parity-exchanging reduction](an-arbitrary-parity-exchanging-matching-over-the-long-return.md) use no assumption on the number of coefficient orbits. Here $s=ga$ and
$$
 c=s^{-1}b=h^{-1}LhP,\qquad U=c^{-1}h c,\qquad Q=c^3=bU b^{-1}U^{-1},\qquad J=Pc.                                  \tag{1}
$$
Since $c$ is the product of the involutions $h^{-1}Lh$ and $P$, we have $J^2=1$, $JcJ=c^{-1}$ and $JUJ=b$. Set $T=UJU^{-1}=c^{-1}Lc$. The full original group has the presentation
$$
 G=\left\langle y_i\ \middle|\begin{array}{l}
 y_i=y_{Ui}\,y_{U c^{-1}b i}\,y_{U c^{-2}b i}\,y_{Q^{-1}b i},\\
 y_{Ti}=y_i^{-1}
 \end{array}\right\rangle .                                      \tag{2}
$$
Indeed change the sheet of each site letter in the doubled table. In the $x$ names it sends $x_i$ to $x_{Li}^{-1}$ because the opposite ends of each lifted $L$-pair have inverse letters. For $y_i=x_{ci}$ this is $y_i\mapsto y_{Ti}^{-1}$. Identifying the two copies before reducing the rows gives exactly the original presentation; after reducing it gives (2). This also handles old fixed sites of $L$: in the original row the right hand side is the identity there, since the two pairs of factors cancel.

## A quotient on the folded graph

Let $B(i)$ be the orbit of $i$ under $\langle U,Q\rangle$. Take a vertex potential $W_i=W_{B(i)}$ and put $Z_i=W_i W_{Ji}^{-1}$. It is constant on $Q$-cycles and $Z_{Ji}=Z_i^{-1}$. For each pair of $Q$-cycles exchanged by $J$, include an undirected edge between the respective $B$-vertices. Its oriented edge word is $Z_i$ or its inverse. A $Q$-cycle fixed by $J$ has $Z_i=1$. In each connected component of this graph fix one potential to $1$.

Impose the cyclic words
$$
                    Z_i Z_{c^{-1}i} Z_{c^{-2}i}=1.                 \tag{3}
$$
The entire resulting group on the vertex potentials is a quotient of $G$. To prove this, use $y_i=W_i W_{Ti}^{-1}$ in (2). We have $y_{Ui}=Z_i$ from $TU=UJ$. Also $T Q^{-1}b=UT$ because $Q^{-1}b=U b U^{-1}$ and $Jb=U J$. Hence $y_{Q^{-1}b i}=W_{bi}W_{Ti}^{-1}$. Inserting these identities in the first row and using $W_{J i}=W_{J b i}$ yields exactly (3) at $bi$, up to cyclic rotation. The inversion rows hold by $T^2=1$. Every edge word occurs as $y_{Ui}$, and along a spanning tree these words recover all potentials from their chosen root values. This proves surjectivity.

There is at most one relation per $c$-cycle: the successive triples in (3) are cyclic rotations because $Q=c^3$. For two $c$-cycles exchanged by $J$ their words agree up to cyclic rotation and inversion. A $J$-invariant $c$-cycle with just one $Q$-cycle gives $Z_i=1$. A $J$-invariant $c$-cycle made of three $Q$-cycles has a single invariant $Q$-cycle and two exchanged ones, so (3) there is a cyclic rotation of $1,Z_i,Z_i^{-1}$.

## Euler count and the tree

Exactly $f$ cycles of $c$ are invariant under $J$. In fact $P$ and $h^{-1}Lh=cP$ exchange the same pairs of $c$-cycles as $J$. On a preserved cycle number the sites modulo its length so that $c$ adds one. The two involutions act as $i\mapsto d-i$ and $i\mapsto d+1-i$ and have two fixed sites in total. On an exchanged pair they have none. Summing gives the claim, since each has $f$ fixed sites. There are exactly $f$ invariant $Q$-cycles as well: each invariant $c$-cycle keeps one constituent $Q$-cycle, whether it has one or three constituents.

Let $t_0$ count $J$-invariant $c$-cycles with three $Q$-cycles, $t_1$ the exchanged pairs with three, and $u_1$ the exchanged pairs with one. The number of edges of the folded graph is
$$
          e=(c(Q)-f)/2=t_0+3t_1+u_1,
$$
where $c(Q)$ here denotes the number of cycles of $Q$. Write $r$ for the number of $B$-vertices. As $Q U=bU b^{-1}$ and $2|U|=2|h|=n+f-2$, the permutation Euler formula for $(Q U,U^{-1})$ gives
$$
                         r=e+1+\gamma,
$$
where $\gamma$ is its total genus. The $J$ symmetry carries the orbit sets to those of $(Q b^{-1},b)$, and the cycle counts in its Euler formula are the same, so the total genus also agrees.

Write $k$ for the number of connected components of the folded graph, including isolated vertices. Its quotient on potentials has $r-k$ generators with at most $u_1+t_1$ relations by (3). Therefore finite $G$ requires
$$
                   k\ge 1+t_0+2t_1+\gamma .                        \tag{4}
$$
Conversely $\langle U,J,c\rangle$ is transitive because it contains $K=(cUc^{-1})(Jc^{-1})$. Before allowing the rotation $c$, the orbits under $U,J,Q$ are exactly the $k$ components. Rotating a preserved triple can join at most two components: its exchanged $Q$-cycles already lie in one component and its invariant cycle lies in one. An exchanged pair of triples can join at most three, since corresponding $Q$-cycles across the pair already lie in the same component. Unmerged cycles add no connection. Thus $k\le 1+t_0+2t_1$. Equality in (4) forces $\gamma=0$. Form the bipartite incidence graph of the $k$ components and the $t_0+t_1$ triple events, using two incidences per preserved triple and three per exchanged pair, counted with multiplicity. It is connected and has exactly one fewer edge than vertices. Thus it is a tree. The folded graph itself has total cycle rank $e-r+k=k-1$.

[Verification of the native words, fixed-cycle counts and Euler equalities](verify_folded_periodic_quotients.py).
