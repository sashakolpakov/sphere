# Registering packet orders and pricing the inactive clock

For every rooted cyclic order $\beta$ on $g\ge 2$ labels there is a native sphere schedule recovering $\beta$ from two marked initial circles and a marked collection of triples. After erasing complete triples from the return, its literal column count is
\[
                   B=12g-2+\sum_{i=1}^{g-1} d_i,
\qquad
 d_i=\#\{j>i:\ j\text{ is strictly between }i
                  \text{ and }i-1\text{ clockwise in }\beta\}.
\]
The digits $d_i$ have precisely the permutation inversion-code ranges. The surplus charges only individual clock letters still waiting for activation. Any saving that makes the physical realization sublinear in the logarithmic inventory, while preserving its registered rows and trivial group, would transfer to unmarked spheres.

## Displacement and registration

Let $\alpha=(0,\ldots,g-1)$ and write $\beta=(i_0,\ldots,i_{g-1})$ with $i_0=0$ and $\tau(i_t)=t$. Use $3g$ names $p_i,r_i,w_t$. The initial permutation $P$ has two circles. In its register $p_i$ is followed by $r_{\alpha i}$ and $r_j$ by $p_j$; the other circle is the clock $W=(w_0,\ldots,w_{g-1})$. The endpoint $Q$ consists of the registered triples
\[
                          (p_i,r_i,w_{\tau(i)}).
\]
Root each initial circle and mark its role and the $Q$ rows. This reads the assignment of each register index $i$ to its clock position $\tau(i)$, even if rows and variables are renamed. Only fixed-alphabet markings and two origins are involved.

The displacement $P^{-1}Q$ is $\alpha^{-1}$ on the $p$ indices. Its other cycle alternates $r_i\mapsto w_{\tau(i)-1}$ and $w_{\tau(i)}\mapsto r_i$, cyclically in time. Its length is $3g-2$. One shortest path splits the register into the $g$ pairs $C_i=(p_i,r_i)$, splits the clock into $g$ singletons and joins each pair to its prescribed singleton by the swap $(r_i,w_{\tau(i)})$. Select the entire intermediate layer of pairs and singletons, as well as the registered endpoint triples.

## The other shortest path

First target the single circle $Q'$ in which the same triples occur consecutively in $\beta$ order. The displacement $P^{-1}Q'$ acts by $\alpha^{-1}$ on the $p$ indices and by the $g$ disjoint transpositions $(r_i,w_{\tau(i)-1})$ on the other sites. Finally $Q'$ splits into the $g$ triples of $Q$ using $g-1$ transpositions on clock sites. Both parts together have the required length $3g-2$.

For the first part let $A$ shrink from $\alpha$ to the identity, and call $i$ active when its transposition $(r_i,w_{\tau(i)-1})$ has been used. In the current permutation $p_j$ goes to $r_{A(j)}$. An inactive $r_h$ goes straight to $p_h$. An active $r_h$ goes to $w_{\tau(h)}$; the route then follows the clock until the next active index $k$ in cyclic $\beta$ order, where it goes to $p_k$. The first return on the $p$ indices is $BA$ for $B$ the $\beta$ cycle on the active set.

Activate $0$ first, joining the initially separate clock and register. For $i=1,\ldots,g-1$, put $p=i-1$. Activate $i$ and then remove $p$ from the remaining $\alpha$ cycle of $A$. Between these two transpositions, $A(p)=i$. Retain the daughter starting at $p_p$. It begins $p_p r_i w_{\tau(i)}$, followed in full clockwise $\beta$ order by contributions from the labels $j$ strictly between $i$ and $p$. Each $j<p$ contributes the entire triple $(p_j,r_j,w_{\tau(j)})$, since it is already fixed by $A$ and active in $B$. Each $j>i$ contributes just the still-inactive $w_{\tau(j)}$. After that arc the route returns to $p_p$.

Start with a two-step excursion swapping $p_{g-1}$ and $r_0$ at $P$. Its daughter singleton $r_0$ is retained. Traverse the first path from $P$ to $Q$ and the second backwards. The two complete paths use $2(3g-2)$ switches, and the excursion gives exactly $2(3g-1)$. The displacement is transitive on each of its two supports; the extra swap connects them. The selected group is trivial. The middle layer on the first arm sets $r_i=p_i^{-1}$ and $w_t=1$ for all $i,t$. The $Q$ triples and all the long parts of the daughters disappear in this quotient. Every daughter gives $p_{i-1}=p_i$, and the excursion pins $r_0$. These equations kill every name in the nonabelian group. The native realization therefore gives an $S^3$ triangulation of $10B$ tetrahedra. [Native sphere criterion](realizing-selected-permutation-cycles-in-the-six-word-action.md)

## Physical erasure and exact enumeration

Moving from the stored $Q$ triple toward the return daughters in reverse transfer order, every occurrence of a triple for a retired $j$ is a complete copy until the first pivot term involving that $j$. Any occurrence of its clock site as an inactive singleton happens still later in this reading direction. Thus all complete copies can be successively erased against their actual registered template. No registered site is deleted. [Endpoint erasure and the moving pivot](moving-a-pivot-through-arbitrarily-reordered-packets.md)

The initial circles, intermediate packet/clock layer and registered $Q$ layer each cost $3g$. The extra pin costs one. The $g-1$ pivot daughters retain three fixed sites apiece and precisely $d_i$ remaining inactive sites in transfer $i$. This proves the stated formula. The usual inverse recovers a numbered native action in at most $48B$ ways. The markings and origins cost at most $\exp(O(B))$ across all inputs of any one size. [Native inverse](realizing-selected-permutation-cycles-in-the-six-word-action.md)

The digits give a bijection from rooted cyclic orders to
\[
                       \prod_{i=1}^{g-1}\{0,\ldots,g-1-i\}.
\]
Starting with just $g-1$, insert $i-1$ into the circle on $i,\ldots,g-1$ after passing $d_i$ other sites clockwise from $i$. This is exactly the restriction of the defining gap, since smaller intermediate labels have yet to be inserted. Hence the generating polynomial for the excess above $12g-2$ is
\[
                    \prod_{k=0}^{g-2}(1+z+\cdots+z^k).
\]
In particular the mean excess under the uniform cyclic order is $(g-1)(g-2)/4$. The number of orders with excess at most $D$ is at most $\binom{D+g-1}{g-1}$ by dropping the digit caps. The count of short *literal* arrays consequently has bounded logarithm per column.

There is also a restriction on simply erasing more idle sites. The $C_i$ and the unary clock rows form a disjoint layer of bigons and singletons. Every daughter still has only two residual sites after removing its complete tokens from that layer, and the $r_0$ pin and daughters already kill the group with that layer. Thus the [two-residual-dart reconstruction](smoothing-complete-bigon-references-in-the-native-word-array.md#two-residual-darts-per-word) applies to native arrays retaining this specific structure. An improvement can change the presentation or the return path. The exact formula does not justify replacing a long gap by a symbol at zero physical cost.

The [registered-clock verifier](verify_registered_packet_clock.py) executes both full permutation paths, checks all switches and their transitivity, reconstructs every daughter directly, tests the physical erasures and plane rotations, and decodes the order from the final numbered rows. It also checks the digit inverse and the total physical cost.
