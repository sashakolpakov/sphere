# Paired loops saturate the internal circuit test for every permutation assignment

In the [signed matching model](routing-permutations-and-auxiliary-rank-in-the-signed-matching-model.md) of the cubic mother, write $A=Md$ and let $s$ be the number of components of the fixed wiring graph on the $M$ switch poles with the $M$ output poles attached by their star links. Count all the old internal circuits, say $q$. Take **any** wiring, inventory, assignment and switch orders, using the corresponding reversed orders on the program poles.

There is one enlargement of the wiring and inventory, independent of the assignment, with the following properties.

* $M$ stays fixed and $d$ becomes $3d$. The terminal function $\Phi$ on the whole symmetric group is unchanged. So are the signed group and the fixed point set.
* The enlarged record satisfies the [necessary internal circuit condition](internal-circuit-pairings-and-visible-program-transitions.md) $D=D^\perp$ for **every** assignment. Its two half-ranks are $g_O=A-M+s$ and $g_I=A$. The new short circuits alone span $2A-M+s-q$ dimensions, and the old internal circuits supply exactly the remaining $q$.
* The rank $\operatorname{rank}B$ of that note is the number of old program transitions used on terminal paths. Thus even this rank can be maximal without changing a single old transition.

These claims concern the test on the recovered permutations. They give neither a plane expansion by auxiliary letters nor the required independent weights in such an expansion.

## Uniform insertion

Replace each ordinary port $u$ by three consecutive ports $u^-,u,u^+$ in the cyclic list. Keep the old links. Join $u^-,u^+$ at the switch pole by a new wire and do the same at its registered program pole by a new transition. Use the same names on both sides, so that the expanded orders still reverse one another. The minus port is an input and the plus port an output, regardless of the direction of $u$. The added program on these $2d$ new input names is the identity at **every** program pole. Each insertion gives one internal circuit. Its two letters read $x_i x_i^{-1}$ up to direction and cyclic shift. No old alternating word changes.

## Rank calculation

Over $\mathbb F_2$ write $U_O,U_I$ for the **old** cycle spaces, including their radicals. The star link to each output is a bridge. There are $A+M$ wires and $2M$ poles, while there are $A$ program loops. Hence
$$
       r_O=\dim U_O=A-M+s,\qquad r_I=\dim U_I=A.
$$
For $S=O,I$ let $L_S:U_S\to\mathbb F_2^{2A}$ evaluate a cycle at its ordinary ports, using the registration to index the two spaces in common. Both maps are injective. On the wiring side the only edges missed have two star endpoints and are bridges.

The binary form on the new cycle space $U_S\oplus\mathbb F_2^{2A}$ has matrix
$$
               \begin{pmatrix} J_S & L_S^\top\\ L_S & 0\end{pmatrix}.
$$
Indeed the bracket at $u$ pairs with an old cycle exactly at the enclosed port $u$. The added loops do not interlace one another. By injectivity the radical is exactly $0\oplus\ker L_S^\top$. The half-rank is therefore $r_S$. In particular the old cycles embed injectively in the new nonsingular quotient even if the old form vanished.

The new circuits give the same coefficient vector on the two sets of added loops. Modulo the two radicals their span has dimension equal to the rank of
$$
         U_O\oplus U_I\longrightarrow\mathbb F_2^{2A},
         \qquad (x,y)\longmapsto L_O x+L_I y .
$$
Its kernel consists of equal selections at corresponding ordinary ports. Following the old wires and transitions propagates membership along each circuit and along each terminal path. Reaching an output forces zero by the bridge condition. Thus precisely the $q$ old internal circuits give a basis of the kernel. They are supported on the old edges, so their images are independent of all the added-loop classes. This proves
$$
                  \dim D=(r_O+r_I-q)+q=g_O+g_I .
$$
The automatic isotropy of the circuit span gives $D=D^\perp$. Finally, in the matrix $B$ each retained program loop has its own two bracket columns and no other retained loop uses either. This proves the last assertion.

## The part left to construct

In a connected repair of this enlarged record, full auxiliary rank still forces $a-k\ge 2A-M+s$. The number of new circuits has the right order even for that requirement. The unresolved step is realizing the needed weights by actual auxiliary registrations with a linear total number of occurrences and proving the full normal generation condition. Separately the terminal equations $\Phi(P)=P$ still have to hold on a large family. The calculation rules out using $D=D^\perp$ by itself to restrict those equations, even at constant multiplicative cost in the number of ports.

[Direct permutation and rank checks](verify_paired_loop_saturation.py)
