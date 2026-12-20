# Compact signed turns for two planar pairs

Use rightmost-first permutations on $m\ge 1$ names. A **plane pair** here
means a transitive pair $(f,g)$ with
$$
                  c(f)+c(g)+c(g^{-1}f)=m+2,
$$
where $c$ counts all cycles. Words multiply in traversal order.

Choose a distinguished name $o$ and permutations $a,b,u,v$ with
$$
       ua=bv,\qquad (a,b),\ (u,v)\text{ plane pairs}.             \tag{1}
$$
Take one generator $P_i$ per name and use
$$
       P_o=1,\qquad P_iP_{ai}^{-1}=P_{vi}P_{bvi}^{-1}
                          \quad\text{for every }i.              \tag{2}
$$
Call the group $G$. The number $K_m$ of rooted tuples with $G=1$,
up to simultaneous renaming, satisfies
$$
                        K_m\le 96 S_{16m+4}.                    \tag{3}
$$
In particular, when $v$ is a fixed full cycle and $o$ is fixed, **all
different choices of the remaining permutations count**. A conjugacy
preserving $v,o$ fixes every name. An unbounded logarithmic count per
name would suffice for the superexponential lower bound.

## Transfer and recovery

Use the [single walk transfer for arbitrary graphs](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
with one vertex and an oriented loop for every $P_i$. Write each
four-letter walk in order as
$$
                   P_i\ P_{ai}^{-1}\ P_{uai}\ P_{vi}^{-1}.
$$
Mark the four roles $A,B,C,D$ respectively. Subscripts on ports
denote **loop names**, so for example the third port of this walk
is $C_{uai}$. Each loop has one occurrence of every role. Around
its source end take the order $A,B,C,D$ and around its target end
the reverse order. At $o$ insert the pin occurrence just before $A$
in the source order and reverse the entire order at the target.

Temporarily remove the pin. The turn graph splits into a source
and a target graph, with links
$$
\begin{array}{c|cc}
  &\text{first family}&\text{second family}\\ \hline
  \text{source}& A_i\longleftrightarrow D_{vi}&
                    B_i\longleftrightarrow C_{ui}\\
  \text{target}& A_i\longleftrightarrow B_{ai}&
                    D_i\longleftrightarrow C_{bi}.
\end{array}
$$
In each graph follow a link and then take the next port. At the
source, the $A,C$ circuits read $v,u^{-1}$ and the alternating
$B,D$ circuits read $v^{-1}u$ on $B$. At the target the corresponding
three permutations are $a,b^{-1},ba^{-1}$. Thus both graphs are
connected and plane by (1), each with $m$ vertices and $2m$ links.
This counts loops and parallel links without exceptions. Inserting
the one-letter walk adds a single link between the two ends of $P_o$.
It joins the graphs and merges the two circuits at the insertion gaps,
so the result is connected and plane. The total length is $4m+1$.

In the unoriented walk system identify the unique length-one walk.
Delete its link, remembering both insertion gaps. Choose which of
the two resulting components is the source. Every loop has one
end in each, so this orients all loops. The pin names $o$ and the
first port after its source gap is $A_o$. The source rotations
give the other roles there. Following a link gives the opposite role
$A\leftrightarrow D$ or $B\leftrightarrow C$, so connectivity gives
all source roles. The occurrences themselves identify the roles at
the target ends. The link table recovers all four permutations.
There are at most two readings after the factor 48 in the walk
transfer. This proves (3).

## Plane normalization

Write $W(f;X)$ for the forward products of the $X_i$ around the
$f$ cycles, each set equal to one. For a plane pair $(f,g)$ give
the arrows at $i$ labels $F_i,H_i$ respectively. For $d=g^{-1}f$
the equations
$$
       W(f;F),\quad W(g;H),\quad W(d;F_iH_{di}^{-1})
$$
are equivalent to $F_i=p_i^{-1}p_{fi}$ and $H_i=p_i^{-1}p_{gi}$
with one $p_o=1$. The potentials are unique.

Indeed the graph on the $m$ sites has $2m$ arrows. In the graph on
words, each arrow links its pure word to its mixed word. This graph
is connected since the three cycles at $i$ communicate and $f,g$
act transitively. Remove the links corresponding to any spanning
tree on the sites. A cut supported on this tree would be even on
the sites, by summing the walks on one side modulo two. Hence the
word graph stays connected. This proves the cycle-count upper
bound $m+2$ for any transitive pair. At equality the remaining
links are a tree on the words. Make site-tree labels one by vertex
coordinate changes and eliminate the other labels along leaf words.
This proves the assertion over any group.

## A general reduction to the difference cycles

Put
$$
 D=v^{-1}u,\qquad R=a^{-1}ua,\qquad J=a^{-1}b=Rv^{-1}.
$$
A pass even over $\mathbb F_2$ forces
$$
 c(D)=c(J),\qquad (v,R),\ (a,Da)\text{ plane pairs}.             \tag{4}
$$
Under (4) the group $G$ is isomorphic to the following presentation.
Take one letter $h$ per $J$ cycle, write $h_i$ for its value at $i$,
and pin $h_o$. Use only
$$
           Y_i=h_{a^{-1}i}h_i^{-1},\qquad
           W(D;Y_i^{-1}Y_{ui}).                                  \tag{5}
$$
There are $c(D)-1$ unpinned variables here. In particular, (1)
and (4) suffice by themselves when $D$ is full.

To prove this, set $Z_i=P_i^{-1}P_{vi}=P_{ai}^{-1}P_{uai}$
by (2). The $u$ label at $i$ is $Z_{a^{-1}i}$. Plane normalization
on $(u,v)$ gives exactly
$$
             W(v;Z),\qquad W(R;Z),\qquad
             W(D;Z_{a^{-1}i}Z_{Di}^{-1}).                        \tag{6}
$$
If $k$ counts the joint orbits of $v,R$, the first two families
have binary rank $c(v)+c(R)-k=m+2-c(D)-k$. This is the incidence
matrix of the two cycle sets with a link for every name. The mixed
rows sum to zero over the bits. Full rank requires $k=1$. The
cycle-count upper bound on $(v,R)$ gives $c(J)\le c(D)$.
Inverting each $P_i$ interchanges $(a,b,u,v)$ with $(v,u,b,a)$
in (2), giving the opposite inequality and the second pair in (4).

Under (4), the two pure families of (6) give
$Z_i=h_i^{-1}h_{vi}=h_i^{-1}h_{Ri}$ by normalizing $(R,v)$.
The mixed products for this normalization telescope since their
successive factors are $Z_i Z_{di}^{-1}$ along a $d$ cycle,
where $d=v^{-1}R$. The equality of potentials
at $vi,Ri$ is constancy on $J$ cycles. The last factor in (6) is
$$
 h_{a^{-1}i}^{-1}h_{a^{-1}ui}h_{ui}^{-1}h_{Di}.
$$
Multiplying on the left by $h_i$ and on the right by $h_{Di}^{-1}$
preserves each cyclic equation and gives (5). All substitutions
have unique inverses after the indicated pins.

## Full order and positive words

Suppose $v$ is full and $(u,v)$ is plane. The next calculation uses
only these two assumptions and $ua=bv$. Set
$$
 Q_i=P_{vi},\qquad L_i=Q_{Di}^{-1}Q_i,\qquad
 T_i=Q_{v^{-1}i}^{-1}Q_i.
$$
Equation (2) is equivalent, after the pin, to
$$
    T_{ai}=T_i L_{ai},\qquad W(D^{-1};L),\qquad
    W(u;L_i^{-1}T_{ui}).                                         \tag{7}
$$
Indeed $Q_{Di}=Q_iL_i^{-1}$ and $Q_{ui}=Q_iL_i^{-1}T_{ui}$.
The incidence graph of the $D$ and $u$ cycles on the $m$ names
is a tree, by transitivity and $c(D)+c(u)=m+1$. Hence the two
cycle tests suffice to reconstruct $Q$ uniquely from
$Q_{v^{-1}o}=1$, integrating on each new cycle from its shared
site. Since $v^{-1}u=D$, this recovers the given $T$ as well.
The first equation in (7) is (2) in the form
$T_i=Q_{v^{-1}ai}^{-1}Q_{Dai}=T_{ai}L_{ai}^{-1}$.

For a positive construction choose $v$ full, $u$ and
$U'=a^{-1}ua$ both prefixes of $v$, meaning
$c(f)+c(v^{-1}f)=m+1$ for $f=u,U'$. Require
$$
                       c(a)=c(u),\qquad Da\text{ full}.
$$
Take $b=uav^{-1}$. Both pairs in (1) are plane since $b$ is
conjugate to $Da$ and $J=U'v^{-1}$. The first equation of (7)
implies $W(a;L)$. The $a,D$ incidence graph is also a tree, so its
leaf products force every $L_i=1$. The entire group is therefore
the positive presentation with one letter per $a$ cycle and its
words read around the $u$ cycles.

## One relation per path

Let $m=2n$ and fix $v$ full. Take $a$ a fixed-point-free involution,
and $u$ an involution with $k$ transpositions. Require the following.

* Both $u$ and $aua$ are prefixes of $v$, equivalently their chords
  are noncrossing in that order.
* The pair $(D,a)$ is plane and transitive.
* Ignoring fixed points, the components of the $a,u$ edges are
  paths. Parallel edges of different types would form a cycle.

There are $q=n-k$ paths. Since $c(D)=k+1$, we have
$c(aD)=q+1$. Use one letter $z$ per $aD$ cycle, pin one of them,
and write
$$
                    L_i=z_i^{-1}z_{ai}.
$$
For each path list the sites $x_0,\ldots,x_{2s+1}$ from either
$u$-fixed end, using $a$ first. Define
$$
 \ell_j=L_{x_{2j}},\qquad r_0=1,\qquad
 r_{j+1}=\ell_j^{-1}r_j^{-1}\quad(0\le j<s).
$$
Use the one equation
$$
                              \ell_s r_s=1.                    \tag{8}
$$
These $q$ equations on $q$ free letters give exactly $G$. Thus,
for a fixed numbered $v,o$, the number of different passing pairs
$a,u$ is at most $96 S_{32n+4}$ by (3).

For the proof, (7) gives $L_{ai}=L_i^{-1}$. Apply plane
normalization to the two positive families $W(a;L)$ and
$W(D^{-1};L)$ as in (6). The potentials are constant on
$aD$ cycles and give precisely the stated $L_i$. At a fixed
point of $u$ the last test of (7) says $T_i=L_i$. The first
endpoint therefore gives $T_{x_1}=1$. On each successive $u$
pair the product from (7) is
$$
               \ell_j T_{x_{2j+3}} T_{x_{2j+1}}=1.
$$
Consequently $T_{x_{2j+1}}=r_j$, and the far endpoint is exactly
(8), including the case $s=0$. The even positions follow uniquely
from the $a$ equations. Finally $c(b)=c(Da)=q+1$ and
$c(a^{-1}b)=k+1$, giving the plane count for $(a,b)$. A pass
forces transitivity of this pair, since values of $P$ constant
on its joint orbits already solve every row. This verifies (1).

For example take $v=(0,\ldots,9)$ and
$$
 a=(0\,4)(1\,3)(2\,9)(5\,6)(7\,8),\qquad
 u=(1\,9)(2\,7).
$$
Pin the $aD$ cycle containing $0$. The paths $(0,4)$ and $(5,6)$
force the letters of the cycles through $4$ and $6$ to be one.
The path $(3,1,9,2,7,8)$ now has only the last letter, at $8$,
left to kill. This is a pass over arbitrary groups.

The [checker](verify_compact_signed_turns.py) constructs the actual
turns, recovers the rooted tuple after renaming, and checks the
coefficient and path substitutions over noncommuting labels.
