# Six involutions and the first returns of adjacent products

Use right actions and the fixed mother
$$
   \mathcal M_6=\langle s_1,\ldots,s_6\mid
           s_i^2=1,\ s_1s_2s_3s_4s_5s_6=1\rangle .
$$
At a point stabilizer take the normal closure of all based first
returns of $s_i$ and $s_i s_{i+1}$, cyclically. In particular a
fixed point of $s_i$ contributes a length-one return. Call an action
passing if these normally generate the stabilizer. Let $J_d$ count
passing transitive actions on $d$ names up to simultaneous conjugacy.

This single mother carries the unrestricted growth problem. In fact
let $J^*_{4m}$ count only the classes represented by the four-block
action below. Then
$$
 \begin{split}
 J_d &\le 2304 S_{96d},\\
 S_N &\le\sum_{\ell=12N}^{19N-1} (4m)4^{m-1} J^*_{4m},
                       \qquad m=12\ell+1.                         \tag{1}
 \end{split}
$$
In the second line **all three** products $s_1s_2,s_3s_4,s_5s_6$
are fixed in advance. The first two are perfect matchings forming
one alternating circuit, the last has two cycles of length $2m$.
All the actions in this line preserve the same four blocks of
size $m$. Consequently unbounded $\log(1+J^*_{4m})/m$ is both
necessary and sufficient for unbounded $\log(1+S_N)/N$.

## Transfer by the ordered turns of the generators

For any even $n\ge4$ use the analogous mother $\mathcal M_n$.
Keep all $nd$ directed generator arrows as distinct edges. Use as
walks the pure returns, the cyclically adjacent returns and the
product of all $n$ generators starting at each name. This has total
length $4nd$. A based labelling by an arbitrary group imposes
exactly the indicated quotient. The squares hold by the pure rows,
and the long rows impose the product relation at every name.

At a name write $i^+,i^-$ for the outgoing and incoming ends of
generator $i$. Use $P$ for the pure occurrence, $L,R$ for occurrence
with the preceding and following generator, and $G$ for the global
product. Use the two orders
$$
          i^+:(P,L,G,R),\qquad i^-:(P,R,G,L)
$$
for odd $i$, reversing both for even $i$. These are opposite at the
two ends of an arrow. The turn graph joins $i^+$ to $i^-$ by the
pure turn, to $(i-1)^-$ twice by $L,G$ and to $(i+1)^-$ by $R$.
It is connected. There are $n$ digons between $L,G$ at the outgoing
ends. Suppress one edge of each such pair. The remaining graph has
two alternating $n$-cycles of diagonal edges, joined by the pure
edges. The displayed orders give one circuit along each $n$-cycle
and one quadrilateral for each pair of consecutive pure edges.
Thus the original return count for the rotation is $2n+2$, giving
$2n-4n+(2n+2)=2$.

Apply the [arbitrary signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles).
The size is $16nd$ and there are at most 48 readings of the ordered
walk system. For recovery choose a reference vertex of an abstract
reading and one fixed occurrence
there. Assign this slot its type in at most $8n$ ways. The rotation
and the turn involution propagate all other types locally by
connectivity. Following a walk across a generator edge preserves
its occurrence type $P,L,R,G$ and exchanges its two end types.
Thus the identification propagates globally, even for loops.
This recovers the directed Schreier action up to renaming. The
resulting factor $48(8n)$ gives the first line of (1) for $n=6$.

## A representation on four blocks

Use the [odd path](universality-of-the-two-matching-test-on-one-odd-schreier-path.md)
with $A(i)=-i,\ B(i)=1-i$ on odd $m$ names and any two involutions
$X,Y$ with one fixed point each. The six generators act on
$(j,i)$ with $j=0,1,2,3$. An entry $kD$ in column $j$ denotes
$(j,i)\mapsto(k,iD)$. Write $e$ for the identity.
$$
\begin{array}{c|cccc}
       &0&1&2&3\\\hline
 s_1&0X&1X&2e&3e\\
 s_2&1X&0X&3B&2B\\
 s_3&3A&2Y&1Y&0A\\
 s_4&0e&1Y&2Y&3e\\
 s_5&0ABA&3BA&2A&1AB\\
 s_6&2A&1B&0A&3A
\end{array}
$$
All are involutions. Set $U=s_1s_2,\ V=s_3s_4,\ W=s_5s_6$.
Here $U$ exchanges $0,1$ without changing the index and $2,3$
by $B$. Similarly $V$ exchanges $1,2$ without changing the index
and $3,0$ by $A$. Direct multiplication gives $W=VU$. Traversing
$U,V,U,V$ from bank zero advances the index by $BA$, a full cycle.
Thus $U,V$ form one alternating circuit, $W$ has two cycles, and the
action is transitive. The multiplication convention matters for
$BA$ and $AB$ in the last two rows.

## Exact based quotient

Use labels in any group, multiplying in traversal order. The
labels on $s_i$ steps are inverse in pairs and unit on fixed steps.
The $U,V$ labels are inverse on opposite steps by their returns.
They can all be set to one. Indeed the global equations force a
$W$ step to have the label of the reverse $UV$ path. A $W$ cycle
therefore kills the product around the alternating circuit. Pinning
all but one edge of that circuit sets the last label to one too.
This gauge is unique once based, and $W$ also has unit labels.

If two successive generators have unit **product labels**, on
each component of the two involutions their outgoing labels at a
name coincide and invert across either matching. A fixed step
therefore forces the labels of the component to one. Apply this
to the three pairs.

* The only variables from $s_1,s_2$ are signed $X$ steps on banks
  zero and one, with identical labels at the same index.
* The only variables from $s_3,s_4$ are signed $Y$ steps on banks
  one and two, again identical at the same index.
* On banks zero and two, $s_5,s_6$ have fixed steps of $s_5$,
  and on one and three they have fixed steps of $s_6$. Each bank
  pair contains an entire $W$ cycle of length $2m$. Thus this
  last pair contributes no variables.

Conversely every choice of the stated signed letters satisfies
these equations. Consider the three remaining adjacent returns.
A path component of two matchings contributes an empty reduced
word, since each edge is retraced with the inverse label.
An alternating circuit contributes one circuit word, the other
orientation giving the reverse inverse up to cyclic shift.

* The $s_6,s_1$ pair gives exactly the $B,X$ circuits on bank one.
  The other $X$ steps meet paths ending in bank two.
* The $s_4,s_5$ pair gives exactly the $Y,A$ circuits on bank two.
  The other $Y$ steps meet paths ending in bank three.
* Starting on bank zero, the $s_2,s_3$ circuit takes $X,Y,B,A$
  in order on its way back to that bank. It reads the $X,Y$ labels
  only. Every circuit meets bank zero, and tracing its other
  direction adds no relation.

This is precisely the [two-matching group](eliminating-both-fibre-permutations-by-two-schreier-forests.md),
including the order of the noncommutative products. The calculation
does not require that this group be trivial.

## Counting in the reverse direction

From an abstract six-generator action the fixed $U,V$ give the
numerical coordinates after choosing the image of one name. This
costs at most $4m$ by transitivity. Read $X,Y$ directly. The two
forest weights of the reduced odd-path test together are at most
$4^{m-1}$. They bound the number of readings even if the original
two fibre permutations are unrestricted. Apply the odd-path
inequality for $I_m$ to obtain the second line of (1).

[Rotation, action, word and rank checks](verify_six_adjacent_involutions.py)
