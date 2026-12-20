# From arbitrary modular links to the two cubic types

Use the [three-phase graph](three-phase-edges-in-the-modular-mother.md)
on $2r$ vertices with any of the 325 tables. Set $m=r+1$.
Assume the circuit presentation has full binary rank after
contracting a spanning tree. There is a linear construction of
a connected plane signed system on $h$ letters with $h$ cyclic
words, all letter multiplicities and all word lengths equal to
three, and
$$
                             h\le70m .
$$
It preserves the **group itself**, and the input can be
recovered with $O(m)$ bits of marks. Thus the alternating
letter/word graph construction applies even if some input links
have $k=3$, or join vertices of the same local type. This
conversion uses a spanning tree and two families of plane
permutation pairs. It does not require an individual edge to
admit a two-terminal substitution.

## The excess rows

Fix the tree and the slot convention of the linked note.
There are $m$ pairs of ends outside the tree, each contributing
one letter. The number of slots is $d\le 6m$, all counted as
departures. Let $\delta$ rotate slots at an end and $\pi$
carry arrivals to departures. An arrival is named by the
next departure in the alternating order. Write
$$
     \psi=\pi\delta,\qquad
     \alpha=\text{through matching},\qquad
     \beta=\delta^{-1}\alpha,\qquad \phi=\pi\alpha=\psi\beta .
$$
Composition is rightmost first. All sites of an end read the
same letter, and the other end of the pair reads its inverse.
Both $\alpha$ and $\beta$ are free involutions pairing inverse
readings. The words follow $\phi$ in traversal order.

For a signed list, each letter has two poles. An occurrence enters
its sign pole and exits the opposite pole. A turn joins that exit
to the next entry, and the two cyclic orders of occurrences at
paired poles are opposite. Here the entry of occurrence $i$ is
the departure $i$ and its exit is the arrival named $\alpha i$.
The turn from that exit goes to the departure $\phi i$. Thus
the turn graph with its cyclic orders is exactly the fixed
rotation on the ends. Each letter has degree $2,4$ or $6$,
counting both signs together.

Let $l=o(\pi,\delta)$ be the number of turn components. Binary
rank gives the following facts from the two rotation equalities
of the linked note.

* The matching $\alpha$ preserves each component, and therefore
  so does $\beta$.
* Both $(\pi,\alpha)$ and $(\psi,\beta)$ are plane, separately
  on each of their orbits.
* With $p=o(\pi,\alpha)$ and $q=o(\psi,\beta)$ there are
  $f=c(\phi)=m+p+q-l$ words, omitting empty traces.

Make a bipartite incidence graph with the $p$ and $q$ orbits
as vertices. Each word joins the two orbits containing its
slots. It has $l$ components since $\delta=\alpha\beta$.
Choose a spanning forest. It has $f-m$ edges, at least one
in each component.

**The words outside this forest imply all forest words in every
group.** At a vertex of the incidence graph the incident words
are precisely the faces of one connected plane pair. Each edge
of that pair reads inverse values on its two darts. Any one
face relation follows from the rest. To see this, contract a
spanning tree after gauging the edge values by vertex potentials
to set the tree to one. This only conjugates face words.
The remaining edges form a tree on the faces by connectedness
of the dual after contraction and the plane count. Peel all
leaves except the designated root face. Each peeled face forces
its remaining edge to one. This proves the assertion for the
last face, even with repeated letters in the original assignment.
Now peel the incidence forest, obtaining its missing words in
succession.

## Balancing without erasing any occurrence

For every forest word pick **one** turn and insert a private
positive letter there. The old words outside the forest imply
the unchanged version of each forest word, so the modified
word kills its private letter. Conversely, assigning the
private letters value one recovers all old equations. The
list is now balanced with $f$ letters and $f$ words.

These cuts keep the turn components connected. The cut after
$i$ is the link from the arrival named $\alpha i$ to the
departure $\phi i$. On the two sides its face names are
the $\pi$ cycle of $\alpha i$ and the $\psi$ cycle of
$\phi i$. Indeed a turn from an arrival $u$ reaches departure
$\pi u$, then the rotation reaches arrival $\delta\pi u$.
In the other direction the face step on departures is
$\pi^{-1}$. The $\delta\pi$ orbit of $u$ has the indicated
$\psi$ name after applying $\pi$. Consequently these dual
edges project to the chosen incidence edges by taking each
face to its plane-pair orbit. They are a forest, since a cycle
would project to a closed trail of distinct forest edges.
Deleting the selected links is contraction of that dual forest.
Each link is incident to two distinct faces at deletion, hence
does not disconnect its component and leaves it plane. The
insertion replaces its two loose ends by attachments to the
two degree-one poles of the private letter.

To connect the $l$ components choose one private letter $x_j$
in each. Number the components in any order. In order
$j=l-1,\ldots,1$ replace $x_j$ everywhere by $x_j x_{j+1}$.
This is a free basis change. At that step the unique old
$x_j$ is positive, and both poles of $x_{j+1}$ still have
degree one. The incident turn of $x_j^-$ moves to
$x_{j+1}^-$, while $x_j^-$ becomes a leaf at $x_{j+1}^+$.
Thus two components join and the opposite cyclic orders persist.
Only the $l-1$ letters $x_2,\ldots,x_l$ gain a second
occurrence.

## Making every letter cubic

The following steps preserve the group, balance, connected
plane rotation and opposite cyclic orders. Keep all occurrences
distinct even when their letters and signs agree.

* At a letter $z$ of degree at least four, retain two consecutive
  occurrences at its positive pole and give all other occurrences
  to a fresh letter $y$ with unchanged signs. Add $z y^{-1}$.
  Each old pole has been split into consecutive pieces with one
  new edge between them. At the positive poles use the old
  intervals followed by the new equality slots, and reverse the
  orders at the negative poles. Repeat on $y$ if needed.
* For degree one replace the sole positive $z$ by
  $z z^{-1} z$. This adds a loop at each pole, and opposite
  orders are possible with either choice of positive order.
* For degree two choose a positive occurrence $a$ of $z$.
  Such a choice exists for each original degree-two letter
  by the equal through counts, and for the joined private
  letters by construction. Replace that occurrence by
  $y y^{-1} z$ for a fresh $y$ and add $z y^{-1}$.
  In the positive order at $z$ put the equality occurrence
  immediately after $a$. At $y^+$ use the order first inserted
  occurrence, equality occurrence, second inserted occurrence.
  The old turn into $a$ now meets $y^+$, joined to $z^+$
  by two adjacent parallel edges with opposite orders. At
  $z^-$ the new edge ends at $y^-$ with a loop. Thus the
  reverse order at $y^-$ works as well. Each old turn is
  retained up to this local subdivision, including if it
  is itself a loop.

The two-letter equalities eliminate the new variables and the
adjacent inverse pairs freely cancel. The inverse record marks
the equality rows and the inserted occurrences. Identify the
letters of each equality preserving signs, contract the
corresponding pole links, and delete the inverse pairs. One
can do this in reverse stages by marking the operation types.
The splits involve at most six old occurrences per letter and
can be reversed by contracting their trees. Then delete the
marked copies inserted in joining components, and finally
delete the private letters. The original orders of all
surviving slots are restored.

Each original letter of degree $2,4,6$ gives respectively
$2,2,4$ cubic letters. The private letters give $f-m+l-1$
in total. Hence the new balanced count $g$ satisfies
$$
                  g\le4m+f-m+l-1\le10m ,
$$
using $f\le d\le6m$ and $l\le m$. Binary full rank is
preserved since the group is unchanged. Therefore the square
signed incidence has a perfect matching of actual occurrences
by expansion of its determinant modulo two. Apply the
[three-occurrences transfer](three-occurrences-on-both-sides-in-at-most-seven-times-the-size.md)
to get all word lengths three at cost $h\le7g$.
That transfer keeps the opposite orders and exact group, and
has a linear-bit inverse.

## Reading the original phase graph

Record an orientation of every cyclic word and a sign choice
for each letter where necessary. On undoing the transformations
the departures are the entries, and the arrivals are the exits.
Thus a turn and its endpoints recover $\pi$ by the next-departure
rule. The order of departures at each pole recovers $\delta$.
The other end of an occurrence names $\alpha$ by the same rule.
All these data are recovered together up to renaming.

A rooted record of the original spanning tree keeps its port
positions and link tables, together with the local bounces at
each tip. This determines the original named $\pi,\delta$,
independently of the missing pairs. Supply the decoded components
in the order of the originals and a single slot image per
component. For clarity about the cost of ordering, take the
component order in the joining step to be the original one.
Mark the chosen private letters and distinguish the occurrence
inserted in each join. Before deleting these marks the original
order is the directed path $x_1,\ldots,x_l$ recorded by the joins.
A single slot image identifies a whole component by transitivity.
The product of the component sizes is at most exponential in $d$.
This restores $\alpha$ on the original names and therefore every
link table, with total overhead $O(m)$ bits.

## Reading the alternating output

For completeness the last permutation change can be made directly
on those $h$ cubic words and letters. Take their incidence graph,
one link per occurrence, with the positive pole order at a letter
and the word order at a row. It is connected by connectedness of
the turn graph. Before any tree contraction give every link
$k=2$. On its row side bounce phase two to itself. On its
letter side bounce phase one to itself. In increasing order of
the other two departure phases on ports $0,1,2$, the local
permutations $\pi$ are
$$
            P=(0\,3)(1\,4)(2\,5),\qquad
            Q=(0\,4\,2)(1\,3\,5)
$$
respectively, by the three-phase turn rule. Thus the odd
$Q$ slots give the positive rotation and the even slots the
opposite rotation. Match the exit slot of each occurrence to
the even slot at its $P$ port and its entry slot to the odd
one. With the three row phases followed by the three letter phases,
starting numbering at zero, these are exactly the two tables
$(3,5,2,1,4,0)$ for a positive occurrence and $(5,3,2,0,4,1)$
for a negative occurrence. The $P$ involution
matches each even slot to the next port's odd slot. Hence
$\phi^2$ on letter slots is exactly the turn matching followed
by pole rotation. Every $\phi$ cycle arises once this way.

Give occurrence $e$ an incidence value $y_e$ from letter to
row. A turn from occurrence $e$ to $f$ in a word reads
$y_e y_f^{-1}$ in one direction and its inverse in the other.
The circuit equations impose precisely the facial products of
these values on the connected plane turn graph. Hence they are
equivalent to the existence of potentials $v$ at the poles with
$$
          v_{\mathrm{exit}(e)} y_e
                    = v_{\mathrm{entry}(f)} y_f .
$$
Indeed normalize one pole and integrate along a tree. Every
remaining edge follows by the same dual-tree peeling used above.
The values $x_L=v_{L,+}v_{L,-}^{-1}$ solve the signed words
by telescoping.

To see exactness, fix a base letter and normalize its negative
pole to one. Setting a tree of incidence values to one is equivalent
to quotienting by changes $y_e\mapsto t_L^{-1}y_e t_R$, with
$L,R$ the letter and row endpoints and $t_L=1$ at the base.
Every orbit meets the tree normalization once. Under this change
the pole potentials become $v_{L,\pm}t_L$. Thus we may instead
normalize all negative poles to one, leaving $x_L$ unchanged.
Given any solution of the signed words, set $v_{L,-}=1$ and
$v_{L,+}=x_L$. The displayed equations now determine the $y_e$
around each row from one starting value. They close by the signed
word equation, and the remaining right multiplication $t_R$
makes that starting value one. These constructions are inverse
over arbitrary groups and use only products and inverses.
The incidence graph with its link tables recovers the cubic
lists by its local types, port orders and through choices.

[Checks of the dual forest, redundant words, pole operations and inverse](verify_cubic_phase_conversion.py)
