# Four positive lists and the extra period on each alternating polygon

Use the notation of [the common kernel](a-common-kernel-of-four-cycle-lists-in-the-free-mother.md),
with the same three connected plane pairs. The group need not
initially pass. On one letter $t_i$ per site take the positive
cycle words of
$$
                         U,\quad V,\quad X^{-1},\quad Y^{-1}.
$$
Write $\Pi$ for this presentation. Put $b=o(D,W)$.
Take the triangle presentation $\Gamma$ on $A_i,C_i,B_i$ constant
respectively on $U,W,V$ cycles with $A_i C_i B_i=1$ and two
letters pinned at the same site $r$. The order $U,W,V$ is
equivalent to $U,V,W$ by inverting letters and reversing words.

Use the incidence graph of $D,W$, whose $b$ components have
one edge per site. Crossing a $D$ vertex from edge $i$ to edge $j$
has transport $1$, and crossing a $W$ vertex has transport
$A_j A_i^{-1}$. Multiply on the left as one traverses a walk.
Let $R$ be the normal closure in $\Gamma$ of transports of all
closed walks. Then
$$
                        \Pi\cong F_{b-1}*(\Gamma/R).             \tag{1}
$$
It suffices to take the fundamental cycles of a spanning forest.
In particular if the two opposite actions $D,W$ are perfect
matchings this adds just one word per alternating polygon,
including length two. For a pass $\Pi$ is free of rank $b-1$.

## Three potentials

Use any coefficient group. A labelling satisfying the four
positive lists is equivalent to three lists of potentials
$f,g,h$ with $f_r=g_r=h_r=1$ satisfying
$$
 \begin{aligned}
 f_{Ui}&=f_{Vi}=f_i t_i,\\
 g_{Ui}&=g_i t_i,\qquad g_{Wi}=g_i,\\
 h_{Vi}&=h_i t_i,\qquad h_{Wi}=h_i .
 \end{aligned}
$$
For the first pair put $t_i$ on the oriented edge from the
$U$ vertex to the $V$ vertex of its plane incidence graph, using
the rotations $U,V^{-1}$. Positive words around the two lists
are exactly the vertex products, reading inverse letters at the
second ends. Such labels are differences of face potentials. For
an explicit count choose a tree in the primal. Its complementary
edges form a tree of the dual and their labels determine the face
potentials after fixing one. These differences satisfy every word
by telescoping. The tree-edge letters are forced by solving from
the leaves, proving agreement. Here the dual vertices are the
$D$ cycles and differences read $f_i^{-1}f_{Ui}$, since
$f_{Ui}=f_{Vi}$. For the second pair use $U,X^{-1}$, whose
difference on the face side is $X^{-1}U^{-1}=W^{-1}$.
It is connected plane because $U,W$ are, using $X=U^{-1}W$.
The same applies to $V,Y^{-1}$.

The potentials give the triangle letters
$$
          A_i=f_i g_i^{-1},\quad C_i=g_i h_i^{-1},
                 \quad B_i=h_i f_i^{-1}.
$$
Conversely, for given triangle letters one must have
$$
                   f_{Di}=f_i,\qquad
                   f_{Wi}=A_{Wi} A_i^{-1}f_i.
$$
These are precisely the transport equations defining $R$.
When consistent they leave one freely chosen value of $f$
on each component other than that of $r$. Then put
$g_i=A_i^{-1}f_i$, $h_i=B_i f_i$, $t_i=f_i^{-1} f_{Ui}$.
The first list holds by $D$-invariance, the other two by
$U,V$ constancy of $A,B$ and $W$ constancy of $C$.
These substitutions are inverse over arbitrary groups, proving
(1).

[Tests over the symmetric group on three letters](verify_four_cycle_words.py) check (1) by comparing homomorphism counts, including cases with nontrivial periods.
