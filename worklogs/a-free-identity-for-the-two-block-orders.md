# A free identity for the two block orders

In the [two block test](two-block-orders-and-a-noncrossing-matching.md)
one can discard the matching from the search. The price is the total
length of the **freely reduced** words. Even the condition excluding
closed circuits follows from a single free identity.

Number the second list in increasing order. Let $\pi$ be the
**reverse** of the first list and $F=F(x_1,\ldots,x_m)$. Choose
nonempty freely reduced words $W_i$ satisfying
$$
               W_{\pi_1}\cdots W_{\pi_m}
                   =\prod_{i=1}^m x_i W_i x_i^{-1}
                       \qquad\text{in }F.                       \tag{1}
$$
Require that the $W_i$ normally generate $F$. A solution with
$N=\sum |W_i|$ gives a passing two-block input of exactly that total
length, recovering $\pi$ and all the words. In particular if
$B_{m,N}$ counts such solutions and $r=N+2m+3(m\bmod 2)$, then
$$
             B_{m,N} \le 48(4r) C^r S_{16r+4}
$$
for an absolute $C$. The same transfer with bound
$2^{O(rd)} S_{(16r+4)d}$ works if the quotient by the normal closure
has finite order $d$.

Conversely every passing two-block input gives such a solution
of no greater length. At original length $N$, the number of inputs
over a given solution is at most exponential in $N$. Indeed the
two orders are recovered, leaving a composition of $N$ and a
noncrossing matching on $2N+2m$ positions. Thus unbounded normalized
logarithmic growth in the two tests is equivalent.

## A subgroup lemma

Let $x_1,\ldots,x_m$ be part of a free basis, and allow $W_i$
to use other basis letters as well. If (1) holds, **all $W_i$
lie in the subgroup on the $x_i$**. This holds without any
normal generation hypothesis.

Write $K=\langle x_i,W_i:1\le i\le m\rangle$ and
$V=K_{\rm ab}\otimes\mathbb Q$. The group $K$ is free with
$x_1,\ldots,x_m$ part of a basis. Indeed in the Schreier graph of
right cosets of $K$ the $x_i$ give loops at the base coset.
Choosing a tree, the non-tree edges give the usual free basis
by reading based loops, retaining each of those loops.

Denote the vectors of $x_i,W_i$ by $a_i,b_i$. On
$V\oplus\bigwedge^2 V$ use the multiplication
$$
            (a,u)(b,v)=(a+b,u+v+\tfrac12 a\wedge b).
$$
Map each free basis element of $K$ to its vector with second
coordinate zero. Apply this homomorphism to (1). The second
coordinates of the $W_i$ cancel. Conjugation adds $a_i\wedge b_i$,
and reversing the order of $i<j$ changes the second coordinate
by $-b_i\wedge b_j$. Hence
$$
       \sum_i a_i\wedge b_i+
          \sum_{i<j,\ \pi^{-1}i>\pi^{-1}j} b_i\wedge b_j=0.    \tag{2}
$$
Let $T$ have columns $a_1,\ldots,a_m,b_1,\ldots,b_m$ in a basis
of $V$. Equation (2) says $TJT^\top=0$, with
$J=\left(\begin{smallmatrix}0&I\\-I&D\end{smallmatrix}\right)$
for a skew matrix $D$. The form is nonsingular, so the row space
is contained in its own orthogonal complement and has dimension
at most $m$. The columns span $V$, proving $\mathrm{rank}(K)\le m$.
The prescribed $x_i$ therefore constitute the entire basis.

## From the words to the paths

At block $i$ write $W_i^{-1}$ on its first-list positions
and $x_i W_i x_i^{-1}$ on its second-list positions. The external
letters of the latter are on $L_i,R_i$. Positions $E_{i,t}$ and
$I_{i,t}$ have inverse letters because of the reverse internal
order. The entire list freely reduces to the identity by (1).
Pair the positions of each cancellation. This gives a noncrossing
matching with inverse letters on partners.

In the alternating graph every internal step preserves the
unsigned name, reversing the sign at each edge. Each path from
$L_j$ therefore ends at $R_j$. There can be no closed circuit.
Otherwise replace all letters on that circuit by a fresh $z$
and its inverse, keeping signs. Both pairings still give inverse
letters, and the ends $L_j,R_j$ are unchanged. Thus (1) still
holds with the new words. The changed words are freely reduced
because sending $z$ to the old name gives the original reduced
words letter for letter. Some word now contains $z$, contrary
to the subgroup lemma.

Full rational rank of the exponent vectors, which follows for
any finite quotient here, ensures that every name occurs. Hence
every path uses a registered pair. On a path from $L_j$, the entry
to each registered pair is negative and the exit positive. Thus
$E\to I$ puts $x_j$ at $I$, and $I\to E$ puts $x_j^{-1}$ there.
These are precisely the given words in the two-block test.

Conversely label any passing paths in this way, using inverse
letters at the $E$ positions and $x_j,x_j^{-1}$ at $L_j,R_j$.
The matching pairs inverse letters, so noncrossing implies (1).
Free reduction of the individual words preserves (1) and their
normal closure. None can become empty by rational rank.

## Free generation and a proper subgroup

Full rational exponent rank also implies that the $W_i$ freely
generate their subgroup. For a direct proof use the formal
expansion $x_i\mapsto 1+X_i$ in noncommuting variables. A
nonempty reduced word with syllables $x_{j_s}^{n_s}$ has nonzero
coefficient $\prod_s n_s$ on $X_{j_1}\cdots X_{j_k}$, since
adjacent syllables use different letters. Replacing $x_i$ by
$W_i$ substitutes the series for $W_i$ minus one for $X_i$.
This preserves nonvanishing of the lowest nonconstant homogeneous
part by the invertible linear substitution on that part.

When $f(x_i)=W_i$ is an automorphism, (1) is equivalently the
factorization
$$
            x_{\pi_1}\cdots x_{\pi_m}
                 =\prod_i f^{-1}(x_i) x_i f^{-1}(x_i)^{-1}.
$$
There are also solutions for which the $W_i$ generate a proper
subgroup. Take two letters $a,b$, $c=a^{-1}b$, and $\pi=1$.
The words $a^p c^q,c^{-q} b^s$ satisfy (1) for all integers
$p,q,s$, using $c^q a^{-1}b c^{-q}=c$. With $(p,q,s)=(2,1,3)$
they are $ab,b^{-1}ab^3$. The first relation gives $a=b^{-1}$
and the second then gives $b=1$. Yet in the action
$a=(0\ 1\ 2)$, $b=(0\ 2\ 3\ 1)$, applying letters from left
to right, both words fix zero and $a$ does not.

One way to solve (1) with free bases for arbitrary $\pi$ is to
insert indices in increasing order. At insertion $i$ let $B$ be
the product after its position among the previous indices in
$\pi$ order. Choose $W_i=(B x_i)^{\pm1}$ and freely reduce.
The step is exactly $W_i B=B x_i W_i x_i^{-1}$ and the substitution
is triangular. This supplies examples for the matching inverse.
The lengths need a separate bound to yield a growth result.

[Checks of products, signs, paths, skew identity and proper subgroup](verify_two_block_free_identity.py)
