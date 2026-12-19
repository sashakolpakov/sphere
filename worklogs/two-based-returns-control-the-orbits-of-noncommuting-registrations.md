# Two based returns control the orbits of noncommuting registrations

Consider the [single-arrow lifts](registration-words-and-commuting-lifts-of-arbitrary-four-cycle-tables.md) of an arbitrary passing four-cycle table in $\Lambda=S_3*_{C_2}S_3$. On the $m$ index arrows of the base choose arbitrary permutations $\sigma_i$ of $k$ sheets. Put $G=\langle\sigma_1,\ldots,\sigma_m\rangle$. The join on the one chosen $X$ arrow is a fixed full cycle $H$, with no restriction on its relation to $G$.

For a passing lift the **actual partition into $G$ orbits on the named sheets** is determined by two return permutations. The two permutations themselves have at most $16^k$ choices in total. In particular the following three bounds hold.

1. Fix $t\ge5$. Suppose on each orbit the finite permutation image has a point stabilizer with no quotient $A_s$ or $S_s$ for $s>t$. Then for this base and join the inventory of passing tuples is at most $\exp(O_t(mk))$. This covers all solvable $G$ and all registrations with solvable point stabilizers.
2. For nilpotent $G$ the two connected plane pairs with the join determine every $\sigma_i$ after naming just one sheet in each chart above the common root. This same reconstruction holds for arbitrary $G$ when the two based graphs below fold to one vertex.
3. For arbitrary $G$, if $h$ is the number of orbits of the base $(X,U^2)$, the inventory is at most $\exp(O(mk))(k!)^{h-1}$. In particular the extra cost is exponential when $(h-1)\log(2k)=O(m)$.

The bounds count registrations over the chosen base. A bound for the whole mother would have to control the bases as well.

## Two distinguished returns

Use the notation and the two lists $f,e$ of [the registration words](registration-words-and-commuting-lifts-of-arbitrary-four-cycle-tables.md). Set $W=UJ$. First omit the join, keeping the registration. Write $j_*$ for the chosen source of the $X$ arrow and $r=Xj_*$. Recall that $Y=VW=XJ$ and $Z=XK$. In the base take the cycle of each containing $r$ and start at $r$. In the unjoined lift read one turn, giving permutations $E_Y,E_Z$ on the fibre of $r$. Both belong to $G$. When the join is restored, the last step of either turn applies $H$ after all the other transports. The two new returns are $HE_Y,HE_Z$.

For either list write $E$ for its distinguished unjoined return and $P_a$ for the unjoined returns on the other cycles. They obey
$$
             |HE|+\sum_a |P_a|=k-1,\qquad |E|\le\sum_a |P_a|,
                 \quad |g|=k-c(g).                                 \tag{1}
$$
The equality follows by counting lifted cycles as in the commuting proof. For the inequality use $(V,W)$ for $Y$ and $(X,K)$ for $Z$. These are connected plane rotation systems. In the unjoined lift every vertex rotation has trivial return, since $V,X$ fix the sheet coordinate, while $W,K$ still consist of four-cycles. The product of the face returns transported to one basepoint in a suitable order is the identity. Indeed, keep a spanning tree, giving the edges of that tree identity transports by changes of sheet names at vertices. In the dual tree join faces one edge at a time. Each new boundary reads the two previous words up to conjugation and cancels the common edge. At the end a traversal of the original tree has identity product. This proves the inequality by conjugacy invariance and subadditivity.

By (1) and $|H|=k-1$ we have $|HE|+|E|=k-1$ in either chart. Thus $E^{-1}$ lies on a transposition geodesic to $H$, with at most $4^k$ possibilities.

## Why these two permutations suffice for the orbits

Take any function $b$ on the sheets constant on the joint orbits of $E_Y,E_Z$. Use an additive group such as $\mathbb Z$. On the **lifted** index arrow out of $(i,s)$ put the label
$$
                         b(\sigma_i s)-b(s).
$$
In each of the two lifted registration lists every step records the change in $b$ due to the registration, ignoring the join. Inverse traversals give the negative of the label at their source before reversal, exactly as required by the lifted predecessor index. The sums vanish on every cycle avoiding the join. On a cycle meeting the join, split just after each traversal of that arrow. The label sum in each piece is $b(E_Ys)-b(s)$ or $b(E_Zs)-b(s)$, again zero.

Normal generation on the lifted table now makes all labels zero. Thus every such $b$ is constant on $G$ orbits, proving
$$
                    \operatorname{Orb}(G)=\operatorname{Orb}(E_Y,E_Z). \tag{2}
$$
This uses triviality of the group of the lift. The numerical cycle tests alone gave (1).

## Counting by the finite point stabilizers

Once $E_Y,E_Z$ are known, consider each of their joint orbits separately, in order of its least sheet. On an orbit of size $q$ first encode the transitive action of the free group of rank $m$ up to conjugacy. Under the point-stabilizer hypothesis this costs $\exp(O_t(mq))$ uniformly in $m$. Here are the details of uniformity in [the point-stabilizer argument](counting-schreier-actions-by-alternating-quotients-of-the-point-stabilizer.md).

At a maximal subgroup step with parent index $a$, relative degree $s$ and remaining degree $b=q/(as)$, a primitive group $P$ up to conjugacy costs $s^{O(\log s)}$ possibilities by [Pyber–Shalev](https://www.sciencedirect.com/science/article/pii/S0021869396968180). Schreier generators cost at most $s|P|^{1+(m-1)a}$ choices including a point. If $P$ omits $A_s$, use $|P|\le4^s$ by the [primitive order bound](https://www.renyi.hu/~maroti/primitive.pdf). Thus the log costs away from large natural alternating steps sum to $O_t(mq)$ since the indices $as$ grow at least geometrically. At a natural alternating step with $s-1>t$ one has $b\ge s-1$. Indeed the final stabilizer maps to a subgroup of the primitive point stabilizer of index at most $b$. If $b<s-1$, simplicity and the order of $A_{s-1}$ force that subgroup to contain $A_{s-1}$. This would give the excluded quotient, since the original action kernel acts trivially in the primitive image. The extra log costs are consequently at most a constant times $mq\sum_b \log(1+b)/b$, again $O(mq)$ by geometric growth in reverse. Recording the sequence of indices costs at most $2^q$.

Evaluate the two fixed return words on this abstract action. By (2) their values are transitive together on the orbit. An identification matching both named returns is determined by one image, hence costs at most $q$. These identifications recover every generator on all the named sheets. Multiplication over orbits and the $16^k$ choices prove the first bound. The condition may be put on the point stabilizers in $G$ itself since their images on individual orbits are quotients.

## What the based charts recover

Record the two connected plane pairs of the joined lift
$$
              (\widehat X,\widehat K),\qquad (\widehat V,\widehat W).
$$
Each costs $\exp(O(mk))$ up to renaming by the [ordered graph count](six-occurrences-in-the-index-six-cubic-subgroup.md#using-the-cyclic-orders-at-the-joint-vertices). In each chart distinguish the mark $(r,1)$. The projection to the specified base pair is determined by this image since both generators and their inverses commute with projection. Running the first rotation around its base cycle applies $H$ at $r$, so this one mark gives all sheet names in the fibre of $r$. Undo $H$ on arrows of the first rotation arriving there. This recovers the unjoined charts based at the same named fibre. We can now evaluate the sheet permutation of **every loop** in either base chart starting at $r$, without identifying any other fibres between the charts.

In particular, bring each face return to $r$ using a path selected in advance in its own base chart. This gives values of known words in the $\sigma_i$. Traversal order is reversed when writing the product as permutations acting on the left. The exponent sums are unchanged. The access paths give conjugations and hence do not affect these sums. The integer rows span $\mathbb Z^m$ by the base registration lemma.

Suppose two tuples with the same recorded data generate nilpotent groups. Pair the two evaluations to obtain a subgroup $D\le S_k\times S_k$ generated by the paired tuples. This group is nilpotent since it lies in a product of two nilpotent groups. The based words have values in the diagonal and their images generate $D/[D,D]$ by the integer row span. In a finite nilpotent group any subgroup generating the abelianization is the whole group, since every maximal subgroup is normal of prime index. Hence $D$ lies in the diagonal, proving uniqueness.

## A finite folding test with unrestricted group

In the unjoined $(X,K)$ chart the $X$ steps have identity transports. Also $K^2=U^2$ has identity transport. Contract these steps and identify the two copies of each directed transport. Write $x_j$ for the orbit of $j$ under $X,U^2$. The resulting graph has one edge per index,
$$
                       x_{A_i}\xrightarrow{w_i} x_{B_{i^+}}.
$$
Indeed the two forward $K$ steps out of $A_i,C_i$ go to $D_{i^+},B_{i^+}$ and both carry $\sigma_i$. The two reverse transports are their inverses. All based loops in this graph can be evaluated from the first chart, since moves inside a contracted vertex can be made with identity transport. This alone gives the third bound. Choose a spanning tree in this graph and record the $h-1$ permutations on it. A loop out to any other edge, along it and back in the tree recovers that edge's transport.

In the unjoined $(V,W)$ chart contract the $V$ steps and identify $A_i,C_i$ since the two-step move between them through $D_{i^+}$ has identity transport. Write $a_j$ for the resulting vertex. The edges are
$$
         a_{A_i}\xrightarrow{w_i}a_{D_{i^+}},\qquad
         a_{B_i}\xrightarrow{w_i}a_{A_{i^+}}.
$$
This follows by reading the four steps in $(A_i,D_{i^+},C_i,B_{i^-})$. Again all based loops can be evaluated. Identify $x_r$ with $a_r$ and take both graphs together, so every loop based there is known as a product of excursions in the two graphs.

Fold any two equally labelled arrows with common source by identifying their targets, and likewise with directions reversed. These operations preserve the subgroup of the free group read by based loops. Indeed a move between vertices identified by a fold can be inserted into an old path by following one of the arrows backwards and the other forwards, with freely trivial word. If the final graph has one vertex, each $w_i$ is therefore the word of a based loop. Its sheet permutation is known, proving the claimed reconstruction. This test needs only the base and $j_*$.

For an example where folding stalls, use the [three-cycle transfer](three-cycle-transfer-of-square-words.md) of the square $(0\,1\,2)$ fixing port $3$. In type order $A,B,C,D$, numbering from zero within the three indices, the base has $\tau=(0\,1\,2)$ and
$$
              X=(0\,10)(1\,9)(2\,11\,6)(3\,7)(5\,8)
$$
with site $4$ fixed. For $j_*=7$ the folded graph has three vertices. One can label them $0,1,2$ with the following directed edges.
$$
\begin{array}{c|l}
 w_0 & 0\to0,\quad 2\to1,\quad 1\to2\\
 w_1 & 1\to0,\quad 2\to2\\
 w_2 & 0\to1,\quad 2\to2
\end{array}
$$
This is a passing base. Thus replacing normal generation by subgroup generation at an arbitrary join would need another argument. The example itself cannot give a factorial family. For $\sigma_0=a,\sigma_1=b,\sigma_2=c$ the $Y$ equation is
$$
             |Ha^2|+|a^2|+2|bc|+2|c|=k-1 .
$$
It forces $b=c=1$. Then the $Z$ equation gives $|H|+2|a|=k-1$, so $a=1$ as well.

[Checks of orbits, based words and the three-vertex example](verify_two_based_registration_returns.py)
