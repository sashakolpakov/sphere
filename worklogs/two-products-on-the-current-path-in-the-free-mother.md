# Two products on the current path in the free mother

Use the imprimitive action with three layers
$$
 \Lambda=\langle h,L,U\mid LhL^{-1}=UhU^{-1}\rangle ,
 \quad h=(012),\quad U=(p,q,1),\quad U^{-1}L=(t,t,t).
$$
As in the [three-layer group calculation](a-single-walk-group-in-the-three-layer-action.md),
the test on one layer is the quotient of a point stabilizer in
$F(t,p,q)$ by the based returns of $t,p,q,pt,qt,qp^{-1}$.
Here is a sufficient test using only **subsequences of one path**.
It also admits a version allowing cancellation between the two
subsequences. The tree can be unbalanced and both initial directions
are allowed.

## The process

Choose a rooted ordered full binary tree with $r\ge1$ internal
vertices. Each internal vertex has an arrow to one child and a
letter. Read the path from the root following the arrows. A step
selects any letter of this path, changes its arrow to the other
child and replaces the letter by a new one. The input is the list
of selected depths. A path need only be stored as a list. At a
change, exchange the suffix strictly below the selected letter with
the suspended list at that vertex. The old suffix is stored intact
until the next change there, including its own suspended lists.

After $s$ changes the $n=r+s$ letters ever installed are a free
basis. Measure in any common free basis. For a path $P$ let
$$
 R(P)=\prod_{\text{right arrows in forward order}}g_i,\qquad
 L(P)=\prod_{\text{left arrows in reverse order}}g_i .
$$
Here $g_i$ is the letter carried by that arrow at the given time.
For each step use $P$ equal to the selected suffix **before**
the exchange, omitting the selected letter. Include once the
initially suspended path at every internal vertex. Define
$$
             A=\sum_i|g_i|+\sum_P (|R(P)|+|L(P)|).
$$
These lists have only $n$ pairs of products. In particular there
is no separate charge for the depth of the selected vertex.
On the complete tree with all arrows initially left there are
$d^s$ candidate lists of depths at height $d$. For any one initial
state write $F(b)$ for the number of inputs with $A\le b$.
Then for an absolute $K$,
$$
             F(b)\le K^n\sum_{1\le j\le 7n-2+6b}j S_{4j}.       \tag{1}
$$
One can use independent free bases for the two directions.
Given a mixed basis, reading each subgroup on its coset graph
and erasing a spanning tree gives a basis of that subgroup
without increasing lengths. In the other direction take the free
product of the two bases.

## The cost with cancellation

There is a second test with the same process. At installation
of a letter $g_i$, including at initialization, let $P_i$ be
the path now suspended there. Put
$$
                     z_i=R(P_i)^{-1}g_i L(P_i)^{-1}.
$$
At a change let $P_a,P_b$ denote the paths starting at the
left and right children of the selected vertex, respectively.
One is active and one is suspended. Write $g_*$ for the letter
on the **right** arrow there, old or new according to the direction
of the change. Use
$$
           B=\sum_i|z_i|+
             \sum_{\rm changes}|R(P_a)^{-1}g_* R(P_b)| .       \tag{2}
$$
One can use $B\le b$ in (1). In (2) the $L$ products only enter
in the definition of $z_i$. In particular one need not bound
their lengths separately.

## Verification by insertion and deletion

The $z_i$ are a free basis. Process initial letters from the
leaves upward, then changes in time order. The flanking words use
only earlier letters. Use the
[preferred path list](flipping-one-letter-on-the-preferred-path-in-the-free-mother.md#from-letters-to-factors).
Each subtree has one vacant leaf. At an internal vertex put its
$z_i$ in the vacancy of the child opposite the arrow. Keep the
other vacancy. Write $C,D$ for the products strictly before and
after the vacancy in leaf order. Then
$$
                         C=R(P),\qquad D=L(P)
$$
on the current path from this subtree. Indeed, on a right arrow
the left child contributes $C_a z_i D_a=g_i$ before the right
child. Its state has been suspended since installation, so this
identity persists. The left arrow gives $C_b z_i D_b=g_i$ after
the left child.

Insert initial factors in leaf order, skipping the vacancy.
At a change insert the new factor at the vacancy and delete the
old factor. This exactly exchanges the two vacancies at that
vertex. Higher vertices follow the active path, so their factors
are outside this subtree. The motion from the gap before insertion
to the gap before deletion has length
$$
                 |z_* D_a C_b|=|R(P_a)^{-1}g_* R(P_b)|.
$$
For a change towards the right read the product forward from
the new right-arrow factor. In the other direction read its
inverse starting just beyond the right child's initial segment.
The frozen child identity holds for the right arrow in both
directions. The gap of deletion is exactly the next vacancy.

Delete the final factors from left to right. Installing the
initial list, moving to the first vacancy and reaching the left
end for the last sweep cost together at most three times the
factor inventory. With the inventory the
[edit price](inserting-and-deleting-free-factors-in-the-six-return-mother.md)
is thus at most $4\sum |z_i|$ plus the movement sum in (2).
This is at most $4B$. It is at most $6A$ since the inventory
is at most $A$, a right arrow participates in at most two
changes and each suspended path is charged on suspension and
at most once on reactivation.

The edit matching reads the input. Name the initial insertions
by their vertices in known leaf order. Each change deletes a
factor at a vertex already named by its insertion. Give the
new insertion that vertex name and read its depth. This argument
also permits the initial tree and its directions to vary by
transmitting them with $O(r)$ bits. The six-return edit count
now gives (1).

## A sparse graph for choosing the two bases

There is a sufficient statistic computable without free words.
Use the paths charged in $A$. For each direction on each path,
join consecutive letters of that direction in the order of its
product. Give each distinct directed adjacency weight equal to
its number of uses. There are at most $r+3s$ distinct adjacencies.
Initially the root path and the suspended paths partition the
vertices. On exchange the two old suffixes retain all internal
adjacencies. The active prefix acquires at most two new adjacencies
for the new letter's direction and one for the other direction.
The suspended suffix acquires no adjacency.

Take a maximum weight forest on the letters, treating opposite
orientations as parallel edges. Let $M$ be the total omitted
weight. Then
$$
                              A\le6n+2M.                         \tag{3}
$$
For the proof take an edge per letter, identifying the head of
the first with the tail of the second for each chosen adjacency.
The result is a forest because one joins two different components
at every identification. At the vertices put distinct free
generators except for one identity per tree. The edge differences
from tail to head are a basis by reading paths. A run of forest
adjacencies now has length at most two by telescoping. There are
at most $2n+M$ such runs across the two lists per path, including
single letters, and at most $2n$ in letter inventory. This proves
(3). The path test also permits cancellations through several
letters at once.

[Checks of the two path products, free substitutions, factor motions,
adjacency bound and six-return actions](verify_two_products_current_path.py)
