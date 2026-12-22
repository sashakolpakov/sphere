# A matrix count for group equations by independent translations

Here is a self-contained matrix calculation for the
[positive cube fibre argument](cyclic-quotients-and-subnormal-stabilizers-in-the-positive-cube.md).
It gives the unitary case of the classical word count also used in
[the native word map](native-word-map-degree-and-common-tree-blocks.md).
The point of this proof is to reduce the calculation to independent
Haar matrices, row and column operations and scalar roots.

Use $b$ words in $b$ unitary matrix variables of size $r$. Allow
arbitrary constant unitary matrices between the letters. Write
$M$ for the integer matrix of exponent sums, with rows indexed by
words. If $\det M\ne0$, every prescribed list of target matrices
is attained. If the solutions are all nonsingular, the absolute
value of their signed count is
$$
                              |\det M|^r .                       \tag{1}
$$
Signs are those of the **real** Jacobian on skew-Hermitian
variations. We use (1) only when the solutions have independently
been proved nonsingular, or to show existence.

## Translation of a target

Write $G=U(r)^b$, $F:G\to G$ for the list of words and $d=br^2$.
Use normalized Haar integration. Identify infinitesimal variations
at $g$ with skew-Hermitian tuples by multiplying on the left by
$g^{-1}$. Use one real orthonormal basis $e_i$ for these tuples
with the trace inner product. Left and right multiplications are
isometries, so Haar density in these coordinates is the same at
all points. The derivative $D_i$ takes $g$ along $g\exp(s e_i)$.
Haar invariance gives $\int D_i h=0$.

For a smoothly varying $F=F_t$ put
$$
 A_i=F^{-1}D_i F,\quad B=F^{-1}\partial_t F,\quad J=\det[A_1,\ldots,A_d],
 \qquad J_i=\det[A_1,\ldots,B,\ldots,A_d]
$$
with $B$ at $i$. For any smooth test function $\phi$,
$$
         \partial_t(\phi(F)J)=\sum_i D_i(\phi(F)J_i).            \tag{2}
$$

For terms differentiating $\phi$ this is Cramer's identity
$\sum_i J_i A_i=J B$. For the other terms use
$$
 \partial_t A_i=D_i B+[A_i,B],\qquad
 D_i A_j-D_j A_i=\sum_k c_{ij}^k A_k-[A_i,A_j],
$$
from the product rule, where $[e_i,e_j]=\sum_k c_{ij}^k e_k$.
All terms with $D_i B$ match. The sum of the $[A_i,B]$ terms
is zero by the trace of the commutator operator, which is
skew-adjoint. For terms on the right differentiating column
$j\ne i$, pair $(i,j)$ with $(j,i)$ by interchanging the two
columns. This leaves the displayed difference with $B$ at $i$.
The $c_{ij}^k$ terms vanish by repeated columns for $k\ne i,j$
and by invariance of the trace inner product for $k=i,j$.
For the remaining target brackets take the $A_i$ independent
and use linearity in $B$. At $B=A_h$ only pairs involving $h$
can contribute. With $h$ placed first their sum is minus $J$
times the trace of $[A_h,\cdot]$, again zero. Polynomial
continuity gives the identity without independence.

Thus $\int\phi(F)J$ is unchanged by varying any of the constants,
since every unitary matrix is an exponential. In particular we
may left translate the target and average these translates, giving
$$
                     \int\phi(F)J=I(F)\int\phi,\qquad
                     I(F)=\int J .
$$
If $I(F)\ne0$, compactness and a test function supported in any
missed open set prove surjectivity. At an all-nonsingular fibre,
the inverse function theorem and compactness give finitely many
inverse branches over a common neighbourhood with no other
preimages. Change variables with a test function there to get
the signed count $I(F)$. The same integral identity and the chain
rule give $I(F\circ H)=I(F)I(H)$.

## Reordering individual occurrences

Give each occurrence in each word its own independent uniform
unitary constant just after it. This averaging preserves $I$ by
(2). Fix the variables. A positive occurrence acts on its input
variation by conjugation by the inverse of its suffix, including
the new constant. A negative occurrence adds a minus sign and
precomposes the conjugation with conjugation by the variable.
Read occurrences from last to first. Conditionally on all later
constants the conjugating matrix is Haar, by the fresh constant
at this occurrence. Thus the whole Jacobian has blocks which
are sums of **independent** signed conjugations, one for every
occurrence of the corresponding variable in the corresponding
word.

In particular the expectation of the determinant is unchanged by
any permutation of occurrences within each row. Since this
expectation averaged over the variables equals $I$, we can reorder
letters for the calculation of $I$. Remove the constants and
cancel opposite occurrences in pairs. Thus $I$ depends only on
the exponent matrix. This reordering concerns the signed integral
alone.

## Integer elimination

Exchanging two variables, inverting a variable or multiplying
one by another are globally invertible variable changes with
smooth inverses, hence have $|I|=1$. The same changes of output
words implement elementary row operations. Composition and the
preceding paragraph therefore reduce $|I|$ by ordinary integer
row and column operations to the case of positive diagonal
entries $m_i$.

For the map $X\mapsto X^m$, prescribe a diagonal unitary with
distinct entries. Every root commutes with the target, so is
diagonal, and there are $m^r$ choices. The derivative on the
diagonal angles multiplies by $m$. On each off-diagonal complex
coordinate it acts by a geometric sum of powers of a ratio of
eigenvalues. The sum is nonzero since the $m$-th powers are
distinct, and its real determinant is positive. Thus every root
has positive sign. Multiplying over the diagonal entries gives
(1).
