# Excess sheet changes and the first-return group

Use the [signed free mother with changes at turns](sheet-permutations-at-the-turns-of-a-free-mother.md).
The base words have $m$ occurrences in total, on $s$ letters.
Give the letters permutations $\alpha_x$ on $q$ sheets. Allow
$c$ orbits of the $\alpha_x$. At each directed turn $e$ prescribe
a permutation $\delta_e$, possibly the identity. Require the
$\delta_e$ to act transitively together. Put
$$
                  j=\sum_e (q-c(\delta_e))-q+1 .
$$
Here $c(\pi)$ counts cycles. The statements about groups below
need no rotation conditions. For the direct count in $S_{4mq}$
also require the connected plane base and lifted turns of that
transfer, with opposite orders at the two ends of a letter.

Write $G_0$ for the free product of the ordinary stabilizer
quotients on the $c$ orbits. On each orbit the quotient uses
the based first returns of the original words. Equivalently,
label the generator arrows, pin a spanning tree per orbit and
impose one product per original first return. Write $G_1$ for the
modified group on **all** the $sq$ arrows with no pins, using the
first returns of the words with changes at turns. Read a change
with identity label. This is exactly the labelled presentation
in the general fixed lift.

## A test by two permutations

The slots are the $mq$ pairs consisting of one base occurrence
and its starting sheet. Write $\sigma$ for succession in the
ordinary first returns and $\Delta$ for the permutation at the
entrance to each occurrence given by the change at the preceding
turn. The new succession is $\Delta\sigma$. Let
$$
 r=c(\sigma),\qquad r'=c(\Delta\sigma),\qquad
 u=\#\operatorname{Orb}(\sigma,\Delta).
$$
Form the rotation graph of $\sigma,\Delta$ with one edge per
slot between the two containing cycles. Put
$$
  2g=2u+mq-r-c(\Delta)-r',\qquad b=r-c-u+1 .
$$
Both are nonnegative integers, with $g$ the sum of the genera
in the permutation cycle formula. To see the assertion for $b$,
join each ordinary sheet orbit to each joint slot orbit by one
edge per common $\sigma$-cycle. This graph is connected since
the $\delta_e$ are jointly transitive. Thus $b$ is its cycle rank.

Over any field, write $\beta_i$ for the dimension of the
abelianization of $G_i$ with coefficients in that field. Then
$$
                      \beta_0+b+2g\ \le\ j+\beta_1.               \tag{1}
$$
Indeed on all arrows the solutions of the ordinary additive words
have dimension $q-c+\beta_0$, including the changes of coordinates
discarded by pinning. In each joint slot orbit the sum of the new
word rows equals the sum of the old word rows, since they use the
same signed arrows with the same multiplicities. Restricting to
ordinary solutions, the new rank is therefore at most $r'-u$.
Substitution of $r'=2u+q-1+j-r-2g$ proves (1).

## The actual relations supplied by the excess

There are explicit words $Z_1,\ldots,Z_j$ in the tree-pinned
ordinary presentation such that $G_1$ surjects onto
$$
                    G_0/\langle\!\langle Z_1,\ldots,Z_j
                                      \rangle\!\rangle .          \tag{2}
$$
If $u=r$ and $g=0$, the surjection is an isomorphism. Equivalently
the latter hypothesis is $r'=r+q-1+j$. In this case every
transposition in any minimal factorization of the changes splits
a current return. We give the words and both proofs.

At every slot $a$ on an ordinary return take the prefix value
$P_a$ of the pinned arrow labels on that return from an arbitrary
origin. For the signed letter label $Y_a$ we have
$$
                        Y_a=P_a^{-1}P_{\sigma a}.
$$
For each $\Delta$-cycle take its cyclic list of slots and omit
the last-to-first step. Put the remaining arrows $a\to d$ on
their respective **sheet** indices $i(a)\to i(d)$, retaining the
slot names as marks. There are $q-1+j$ edges and the graph is
connected since we only cut each permutation cycle into a path.
Solve
$$
              P_a h_{i(a)}=P_d h_{i(d)}                           \tag{3}
$$
on a spanning tree with one $h$ fixed to one. The $j$ remaining
equations give the promised words, a left side times the inverse
right side in each case. The omitted steps then hold as well.

On a generator arrow from sheet $v$ to sheet $w$ use the new
label $h_v^{-1}Y h_w$. At the slot level its signed version is
$$
       (P_a h_{i(a)})^{-1}(P_{\sigma a}h_{i(\sigma a)})
         =(P_a h_{i(a)})^{-1}(P_{\Delta\sigma a}h_{i(\Delta\sigma a)}).
$$
It satisfies every new word by cancellation. This gives a map
from $G_1$ into (2). To ensure surjectivity, choose the ordinary
spanning trees and the $h$ coordinates with care when $c>1$.


Specifically, choose one root $\rho$ per ordinary orbit. For
each slot $a$ take a path from its orbit root to its ordinary
word origin along the pinned tree, then the chosen prefix.
Its original value is still $P_a$. Denote its value on the new
labels by $P'_a$. We have
$$
                  P_a h_{i(a)}= h_{\rho(a)} P'_a
$$
where $\rho(a)$ is that orbit root. Set the initially fixed
$h$ at one of the roots. Equation (3) on the sheet tree now
recovers every root value successively, since after identifying
each sheet with its orbit root the tree still connects the
roots. The new labels on the ordinary pinned trees recover all
remaining $h$ from these, and undoing the change recovers all
pinned labels. This proves surjectivity. In particular at $j=0$
a pass forces every ordinary orbit to pass.

### When every change splits

Here $u=r$ forces $c=1$. Start with arbitrary labels satisfying
the new words. Factor the changes minimally and perform them
as transpositions applied on the left to the current successor.
A transposition changes the number of words by one, so each
step was a split. Undo the steps. Each merge preserves identity
products by concatenating cyclic representatives. This proves
the old return equations on the new labels.

There is a stronger consequence. Put a prefix value $P'_a$ on
each original return, now using these new labels as above. At
every step the two exchanged slots have equal prefix values. To
see this inductively, assume the current arrow labels on slots
are differences of these same prefix values along the current
successor, as holds initially. The intervening segment from
one exchanged slot up to the other is a new word after splitting,
hence has identity product by the undoing argument. Its product
is the difference of the two prefix values. Thus the old prefix
values still work after the split. This proves the assertion
and forces $P'_a=P'_{\Delta a}$ everywhere.

Normalize the new labels on the ordinary tree. In the notation of
the forward construction the recovered $h_v$ is the product of
new labels along the tree path from the single root to $v$.
Thus $P'_a=P_a h_{i(a)}$, and the equalities just proved are
exactly (3). These are inverse substitutions, proving (2) is
an isomorphism under the stated hypothesis.

Consequently for this sector it suffices to construct ordinary
actions with nontrivial group, and use $j$ changes beyond the tree
to give specific normal generators by (3). With only tree changes
there are no such additional words.

## Counting the choices of how to connect the orbits

Let $A(n,j)$ count transitive ordinary actions on $n$ sheets for
these fixed words, up to simultaneous renaming, whose ordinary
group can be normally generated by at most $j$ elements. For
$j=0$ this is exactly the ordinary pass count. Let $D(q,j)$
count passing tuples $(\alpha,\delta)$ up to simultaneous renaming
with the given excess. Then for an absolute constant $K$,
$$
 D(q,j)\le K^{mq}(mq)^j
     \max_{\sum n_i=q}\ \prod_i A(n_i,j).                        \tag{4}
$$
One may also require that the sum of the abelian dimensions
of the ordinary orbits be at most $j$ over any fixed field.
For prescribed named $\delta$ the bound also holds up to a factor
$q$ on named $\alpha$, by transitivity of the coefficient group.

Here is a detailed code. Store the rotation graphs of
$\sigma,\Delta$ with colours, separately by component. The count
is at most $K_1^{mq}(mq)^{2g}$. Choose a spanning tree in each
component. Outside the tree the dual graph stays connected by
the even cut argument. Delete the edges of a dual spanning tree.
Each deletion merges two circuits, leaving a connected
single-circuit record consisting of the first tree and $2g$
additional edges in total across all components. Encode the
rooted trees and the positions of the $4g$ additional ports
by linear lists and bitmaps. Specifying the pairs among these
ports costs at most $(4g)^{2g}$ choices, with cost one at $g=0$.
Use bitmaps for the deleted edges' ports in the resulting
circuit orders. Their pairs are noncrossing, because reversing
each deletion splits a circuit and two interleaving pairs would
force a merge on inserting the second one. Thus they have an
exponential record by parentheses. This proves the stated
count, including component delimiters.

At each ordinary orbit give its action up to renaming. Each is
eligible for $A(n_i,j)$ by (2), projecting the normal generators
onto its factor. The remaining task is to identify the ordinary
return cycles with the vertices of colour $\sigma$ on the rotation
records. Use the connected incidence graph defining $b$. Choose a
rooted spanning tree. Send the records in tree order. On each
record, mark the cycle for its parent, if present, and the subset
for its children. The order of the children is the order of these
cycles in a fixed scan of that record. One can use canonical
representatives of the ordinary actions. These marks cost $O(mq)$
bits and identify the tree edges without a permutation of the
components. There are at most $b!$ ways to match the remaining
cycles. For each matched cycle of length $\ell$, supply its cyclic
offset in at most $\ell$ ways. Their product is exponential in
$mq$.

The ordinary tuples now give sheet and occurrence names to all
slots. The recovered $\Delta$ determines all $\delta_e$. Including
the compositions of $q$ and using $b+2g\le j$ proves (4).

In particular at minimum total length $q-1$ this coefficient
construction cannot supply an unbounded logarithmic rate from
the connections between ordinary orbits alone. If $s=1$ each
transitive ordinary action is unique at a given size, so its
whole minimum-length sector is exponential, for arbitrary
signed base words. Bound (4) still permits an unbounded rate from
the excess when $j\log(mq)/(mq)$ is unbounded.

[Checks of (1), the prefix relations and inverse gauges](verify_excess_sheet_changes.py)
