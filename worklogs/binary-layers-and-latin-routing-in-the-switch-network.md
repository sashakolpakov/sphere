# Binary layers and Latin routing in the switch network

Use the [switch network](routing-permutations-and-auxiliary-rank-in-the-signed-matching-model.md) with $M$ switches, $d$ ports in each direction at every switch, one input and one output terminal per switch, and $M$ prescribed programs in $S_d$ that may repeat. A permutation $P$ gives switch $i$ program $P(i)$. The induced terminal permutation is $\Phi(P)$.

Here are two separate results.

* For a binary network with $d=2k$ and $M=k2^k$, fixed points can be built recursively with an exact number of independent bits at each step. Reversing one side of the paired schedule gives the same total count as the forward schedule. Even requiring every terminal to change at most one bit admits $2^{\Omega(M\log k)}$ fixed points.
* For a Latin network with even $d$ a single inventory of programs gives at least $\exp((1/2-o(1))Md\log d)$ **distinct terminal permutations**. This counts the image of $\Phi$. The pointwise equations needed to make these permutations fixed points are given below.

Neither result proves $\exp(\omega(Md))$ fixed points. This note concerns self-consistency alone. The conditions on the rotations and auxiliary ranks needed for a sphere transfer are separate.

## Binary switches

Use terminal names $(a,x)$ for $a\in[k]$ and $x\in\{0,1\}^k$. The ports of a switch are $(a,u)$ for $u\in\{0,1\}$. Fix any simple graph on $[k]$ and write $E_{ab}$ for its adjacency bits. The program with name $(b,y)$ acts by
$$
                     (a,u)\longmapsto (a,u+E_{ab} y_a)
$$
over $\mathbb F_2$. For each $b$ the active switches have names $(b,z)$ with $z_b=0$. The other half of the switches are unused. Wire their outputs back to their own inputs by the identity. These internal circuits have no effect on the terminal permutation.

For every class $a$, visit the $k$ stages in an order $<_a$. At stage $b$, a particle of class $a$ at address $x$ goes to switch $(b,z)$ with $z$ obtained by zeroing bit $b$ of $x$. It enters at port $(a,x_b)$. At the switch output add the **fixed** bit $E_{ab} z_a$ to its port bit, make that the new bit $b$, and keep all the other bits of $z$. Continue to the next stage of this class, or to the output terminal with the resulting name after the last stage. This specifies fixed wiring by bijections. At each stage, within a class, addresses correspond bijectively to switch and bit pairs. Every possible program preserves the class.

Write $D_b=\{z:z_b=0\}$ and $\rho_b$ for zeroing bit $b$. An array of functions $g_{ab}:D_b\to\mathbb F_2$ gives candidate transitions including the fixed correction, namely
$$
         x\longmapsto x+g_{ab}(\rho_b x)e_b
             \quad\text{at stage } b\text{ in class }a.
$$
Every such transition is a permutation. Take $g_{ab}=0$ on nonedges, including the diagonal. Let $F_{a,<b}$ be the composition of the earlier transitions of class $a$ before its visit to stage $b$, and $F_a$ the full composition. Set
$$
                       P(a,x)=(a,F_a x).
$$

**Exact equations.** For every ordered edge $(a,b)$ the required and sufficient equation is
$$
       g_{ab}(z)=g_{ba}\bigl(\rho_a F_{b,<a} z\bigr),
                      \qquad z\in D_b.                              \tag{1}
$$
Indeed the owner $(b,z)$ receives program $(b,F_bz)$. Its corrected action on class $a$ adds $(F_bz)_a+z_a$, which is exactly the increment at the unique visit to stage $a$ by that owner. Conversely every fixed point preserves classes, so that all its active transitions have this form. The array is recoverable from $P$. Go through the stages of each class in order. On any input, subtract the initial bit from the final bit at the current stage coordinate. This gives the value of the transition at the address computed with the preceding stages. These current addresses run through all names since the prefix is bijective.

## Solving a pair of layers

Choose a total order on the undirected edges, and use its restriction as the stage order in each class. Inactive stages may be inserted anywhere. For an edge $\{a,b\}$, both prefixes in (1) are already known when its turn comes. Make the functional graph with disjoint copies of $D_b,D_a$ as its vertex sets and arrows
$$
 D_b\xrightarrow{\rho_a F_{b,<a}}D_a,
 \qquad
 D_a\xrightarrow{\rho_b F_{a,<b}}D_b .
$$
Each component has exactly one directed cycle. This follows by following successors to their eventual cycle, which is unchanged on crossing an arrow in either direction. Give all vertices of each component a common bit. These choices solve (1) on this pair, and they are all the solutions. Thus the number of independent bits at this step is exactly the number of cycles of the two-step map on $D_b$, including its fixed points. Later pairs cannot invalidate these equations. Every partial solution extends, since zero is always an option on a new pair.

The number of cycles can depend on earlier choices. To count all solutions exactly one sums the descendant counts over these bit choices. Multiplying the counts at the successive steps of just one branch need not give the total.

## Reversing one order

Take a complete bipartite graph with sides $A_1,\ldots,A_p$ and $B_1,\ldots,B_q$, where $p+q=k$. Visit the $B$ stages in increasing order from each $A$ class and the $A$ stages in **decreasing** order from each $B$ class. A common edge order is increasing $(p-i)+j$ on $\{A_i,B_j\}$ with arbitrary ties.

For $a=A_i,b=B_j$, both prefixes preserve both bits $a,b$. The first arrow of the functional graph takes all of $D_b$ into the copy of $D_a\cap D_b$ in $D_a$, and the other arrow does the converse. On those copies no zeroing is needed. Hence the independent count for the pair, in bits, is exactly
$$
        c\!\left(
           F_{a,<b} F_{b,<a}\bigm|_{D_a\cap D_b}
          \right).                                                  \tag{2}
$$
The rightmost permutation acts first. The restricted set has $2^{k-2}$ points. Its $k-2-(p-i)-(j-1)$ coordinates outside the two sets of earlier stages are fixed pointwise as coordinates. Each setting of them contributes at least one cycle, so (2) lies between $2^{i+q-j-1}$ and $2^{k-2}$. The upper bound holds with equality whenever both prefixes are the identity. Summing just the uniform lower bounds gives $(2^p-1)(2^q-1)$ bits over the recursion. This lower bound applies to every branch.

Reversing the $A$ order throughout the $B$ classes does not increase the total count. Relabel $A_i$ as $A_{p+1-i}$ simultaneously in the class names, the addresses and the port names. This takes the reversed schedule to the schedule increasing on both sides. It conjugates all the maps in (2), giving an isomorphism even of the recursion trees for corresponding edge orders. Also, reading a binary port permutation backwards changes nothing, since each is an involution. The [checker](verify_binary_and_latin_routing.py) gives respectively 2, 12 and 8064 solutions for the complete bipartite sizes $(1,1),(2,1),(2,2)$ in either order. The first two counts also use independent enumeration of all binary tables.

## A larger lower bound by selecting fixed points of the prefix products

Still use the two bipartite orders with $p=\lfloor k/2\rfloor$ and $q=k-p$. Put $N=2^{k-2}$ and $h=\lfloor N/(4k)\rfloor$. For a pair $a,b$ and a setting of the other $k-2$ bits, take the four addresses with those other bits fixed. Choose $h$ such four-element sets at each pair. Require that the sets used at one class, over all its incident pairs, be disjoint. Set both $g_{ab}$ and $g_{ba}$ to one exactly on the selected sets, ignoring the corresponding port bit.

At a class $a$, a selected address changes just the coordinate of its selected neighbour. It stays in the same four-element set, so no other transition can apply. An unselected address never changes. In particular both prefixes at a new pair fix every address selected there. To verify (1) also at the unselected addresses, the new sets and their complement are preserved by both prefixes, and zeroing either of the two distinguished bits preserves membership. The same construction works in either orientation. Each resulting $P$ is an involution. One recovers all the selected sets by the coordinate changed at each terminal.

For the count, any earlier set sharing class $a$ with the new pair excludes at most two of its $N$ candidate sets. Indeed both have bit $a$ free, and only one more old free bit can vary among the new fixed coordinates. The same holds at $b$. At most $(k-2)h$ earlier sets have either endpoint in common. Hence at least $N/2$ candidates remain, at every step and independently of earlier choices. It follows that
$$
       \#\{P:\Phi(P)=P\}\ \ge\ \binom{N/2}{h}^{pq}
                      \ \ge\ (2k)^{hpq}                             \tag{3}
$$
for $k$ large enough that $h>0$. In particular the base-two logarithm is at least $(1/64-o(1))M\log_2 k$. In the sector where each address changes at most one bit, $(k+1)^M$ is an upper bound just by listing these coordinates. Thus (3) has the right order of logarithm in this sector.

For the whole binary construction, the prescribed programs act by at most $k$ independent flips per active switch. Their transitions determine the terminal permutation. This gives at most $2^{kM/2}$ fixed points, regardless of the choice of graph or orders.

## Two Latin stages preserve the class

On $d^2$ names $(a,u)$ take two banks of $d$ switches. In the first bank switch $u$ receives class $a$ at port $a$ and sends it to port $c=L(u,a)$ for a Latin square $L$ of order $d$. Connect port $c$ of this switch to input $u$ of switch $c$ in the second bank. Program switch $c$ by
$$
                        u\longmapsto L(u,\cdot)^{-1}(c).
$$
This is a permutation because $c$ occurs once in each column. The second switch outputs at port $a$, so the pair of banks acts by $(a,u)\mapsto(a,L(u,a))$. All entries of $L$ are visible in these outputs.

### A single inventory with many terminal permutations

Let $d$ be even, $s=d/2$, and take $r$ copies of the following system. A terminal in one copy is $(a,x)$ with $a\in[d]$ and $x\in[d]^s$. In succession for $t=1,\ldots,s$ update coordinate $t$ by the two banks, using a separate Latin square for each setting of the other $s-1$ coordinates. The wiring to the next stage uses the new address, preserving the class. There are
$$
     M=r d^{s+1}\ \text{terminals},\qquad
     r s d^{s-1}=\frac{sM}{d^2}\ \text{Latin squares},\qquad
     2d r s d^{s-1}=M\ \text{switches}.
$$
The terminal permutation determines every Latin square. At stage $t$, the final coordinate $t$ equals the value just written there. Earlier stages are already known by induction. They take the input names bijectively onto all current names, so these observations give every table entry.

Let $\mathcal L_d$ count the labelled squares. Their usual [successive perfect matching bound](latin-squares-as-triangles-in-spheres.md#source-entropy-and-the-missing-factor) gives $\mathcal L_d\ge(d!)^{2d}/d^{d^2}$. Across the $\mathcal L_d^{sM/d^2}$ choices, the histogram of all switch permutations has at most $(M+1)^{d!}$ possibilities. Keep a largest class and give the $M$ program names this one histogram. Every retained choice is realized by some bijection $P$, by matching equal permutations. Distinct choices give distinct terminal permutations. Thus **one fixed network with one fixed program list** satisfies
$$
          |\operatorname{im}\Phi|\ \ge\
             \frac{\mathcal L_d^{sM/d^2}}{(M+1)^{d!}} .             \tag{4}
$$
Taking for example $r=(d!)^2$ gives
$\log|\operatorname{im}\Phi|\ge (1/2-o(1))Md\log d$.
This is an image bound before imposing the fixed point condition.

### Where the extra equations enter

For a concrete identification, suppress the copy index, which is retained on every name. Identify the $d$ classes with pairs $(t,\epsilon)$ where $\epsilon=+,-$. Give the first-bank switch $u$ of the table at stage $t$ the name $((t,+),x)$ with $x_t=u$ and the other coordinates those of its table. In the second bank give switch $c$ the name $((t,-),x)$ with $x_t=c$ and the same convention. Write $Y_a(x)$ for the final address on class $a$ under the chosen Latin tables. Write $f(a,y)$ for the prescribed program of output name $(a,y)$.

With $L=L_{t,x_{\widehat t}}$ at that copy, the exact conditions within the Latin construction are
$$
\begin{aligned}
     f((t,+),Y_{(t,+)}(x))(a)&=L(x_t,a) &&(a\in[d]),\\
     f((t,-),Y_{(t,-)}(x))(u)&=L(u,\cdot)^{-1}(x_t) &&(u\in[d]).
\end{aligned}
$$
They are necessary because the terminal map itself must supply the two switch programs at their named positions. They suffice by programming according to that map and following the two bank transitions. The histogram step in (4) enforces only the multiset condition, leaving precisely this position-by-position problem.

[Checks of the binary recursion, reversal, address sets and Latin routing](verify_binary_and_latin_routing.py)
