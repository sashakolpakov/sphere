# Exact transposition of the two positive systems

Use permutations $X,K$ of a finite nonempty set with rightmost-first
products, reading words in traversal order. Define
$$
 \mathcal P(X,K)=
  \langle v_i\mid v_{Ki}=v_i,\quad
       v_i v_{Xi}\cdots v_{X^{d-1}i}=1
       \text{ on each }X\text{ cycle of size }d\rangle .
$$
The transpose $\mathcal P(K,X)$ uses letters $z_i$ constant on $X$
and positive words on $K$. No additional letter of the transpose
is set equal to one.

## Two plane tests

Suppose $(X,K^{-1}XK)$ and $(K,X^{-1}KX)$ are both transitive
and plane. Here $(B,C)$ is plane if the cycles of $B,C,C^{-1}B$
add to the degree plus two. Fix any site $o$. Then
$$
                   \mathcal P(X,K)\cong \mathcal P(K,X).                   \tag{1}
$$
More precisely, in every group the two kinds of assignments
correspond bijectively by means of the unique array $w$ satisfying
$$
            w_o=1,\qquad w_{Ki}=w_i z_i,\qquad
                      w_i w_{Xi}^{-1}=v_i.                               \tag{2}
$$

Here is the construction from $z$ to $v$. Integrate
$u_{Ki}=u_i z_i$ around the $K$ cycles, starting with any value
on each. Write $[i]$ for the $K$ cycle of $i$ and put
$d_i=u_i u_{Xi}^{-1}$. Give a bipartite graph one edge from
$[i]$ in a first copy to $[Xi]$ in a second copy for each $i$.
Its rotations on edge names are $K$ and $X^{-1}KX$ with the
second one inverted. The second plane test applies.

On the circuit step from $i$ through $Ki$ to
$j=X^{-1}K^{-1}XKi$ one has
$$
    d_i^{-1}d_{Ki}=u_{Xi}z_i u_{XKi}^{-1}
                    =u_{KXi}u_{KXj}^{-1},
$$
using $z_{Xi}=z_i$. Thus all circuit products are trivial. It
follows that $d_i=s_{[i]}^{-1}t_{[Xi]}$ for two lists of values.
Indeed normalize a spanning tree to identity by changes of
vertex values. The remaining edges form a tree between the
circuits, by dual connectivity and the plane count. Pruning
that tree forces all remaining labels to be identity.

Write $a_i=s_{[i]}u_i$, $b_i=t_{[i]}s_{[i]}^{-1}$. Then
$a_{Ki}=a_i z_i$ and $a_i a_{Xi}^{-1}=b_{Xi}$. Set
$\widetilde w_i=a_{X^{-1}i}=b_i a_i$. Because $b$ is constant
on $K$, we have
$$
      \widetilde w_{Ki}=\widetilde w_i z_i,\qquad
      \widetilde w_i\widetilde w_{Xi}^{-1}=b_i .
$$
Left multiply the array by $\widetilde w_o^{-1}$ and conjugate $b$
by the same constant to obtain $w,v$ in (2). The $X$ products on
$v$ telescope.

For uniqueness at fixed $z$ let $h_i=w'_i w_i^{-1}$. Then $h$
is invariant under $K$ and $v'_i=h_i v_i h_{Xi}^{-1}$. Comparing
this equation at $i,Ki$ gives $h_{XKi}=h_{Xi}$. Thus $h$ is
invariant under $XKX^{-1}$ as well. The pair $(K,XKX^{-1})$ is
transitive by conjugating the second transitive pair. Hence $h$
is constant and equals one by the normalization. Interchanging
$X$ and $K$ and inverting $w$ interchanges the two equations
of (2). This proves the other direction and uniqueness at fixed
$v$. All constructions use only multiplication and inversion
with a choice of tree and origins. Applying the correspondence
to the generators in the two presented groups gives inverse
homomorphisms.

## The tree test

For the [tree test](one-bijection-in-the-cubic-involution-mother.md)
put $K=L_fP$. The direct presentation is precisely its test (3),
since $K$ has the vertex lists with $s_e$ inserted just before
$f(e)$, and the $X$ singleton kills the root. The first plane
test follows by conjugating $(X,KXK^{-1})$. For the second,
suppose a scalar function $h$ is invariant under $K,X^{-1}KX$.
Then $h_i-h_{X^{-1}i}$ is $K$-invariant and its sums around
the $X$ cycles vanish. Triviality of the direct presentation
forces $h_i=h_{X^{-1}i}$. By transitivity of $(X,K)$ the function
is constant. This proves the second transitivity, and plane
equality follows from $c(K)=c(X)$ and equality of the cycle counts
of the two commutators. The argument for transitivity only needs
the direct additive test over one field.

Consequently, in a pass, put an arbitrary group letter $z_e$
on each edge and $z_o$ at the extra symbol. At each vertex read
its cyclic list using $z_e$ at either end of edge $e$, inserting
$z_e$ also just before $f(e)$ for every edge. Impose all the
resulting positive words. The letters, including $z_o$, must
all be one.

[Verification](verify_tree_transpose.py) checks the construction
in both directions over a noncommuting group, including nontrivial
assignments and a case with both systems trivial.
