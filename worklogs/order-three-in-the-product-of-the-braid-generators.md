# Order three in the product of the braid generators

Use the [braid word](matching-cycles-of-the-braid-word-in-the-free-mother.md)
$W=UVU(VUV)^{-1}$ on $n$ sites. Write $c$ for the number of
cycles, including singletons, and compose permutations rightmost
first. Put
$$
                 K=VU,\qquad T=UK.
$$
Suppose $K^3=1$, with fixed sites allowed.

**Theorem.** For passing actions in the two-table test,
$$
             c(W)=c(K),\qquad
             c(TK)+c(TK^{-1})+c(K)=n+2.                         \tag{1}
$$
The pair $((TK)^{-1},TK^{-1})$ is transitive and plane.
Consequently there are at most exponentially many such actions
up to simultaneous renaming, and at most exponentially many
passing matchings of any two fixed tables. In particular, pairing
equal cycles by a square root $T$ of $W$ under this restriction
cannot give a superexponential lower bound.

The proof only needs transitivity of $K,T$, the cycle equality
$c(U)+c(V)+c(W)=n+2$, and the integral conditions below.
It even applies to the [two cubic banks](two-cubic-banks-and-a-common-prefix-of-opposite-orders.md)
with their residual group of order three.

## An integral permutation on the cycles

For a permutation $D$ let $(D^*x)_i=x_{Di}$. Write $E$ for the
matrix whose columns are the indicators of the $K$ cycles and
$L$ for the diagonal matrix on these cycles with entries
$3/\text{length}$. On real column vectors set
$$
 A=1+T^*,\qquad N=K^*+(K^2)^*=ELE^\top-1,\qquad
 M=N-T^*=ELE^\top-A .
$$
The integral conditions for the theorem are
$$
        |\det M|\text{ odd},\qquad
              E^\top M^{-1} E L\text{ integral}.               \tag{2}
$$
Indeed, in the square presentation of the braid mother
$v_i v_{K i}=v_{U i}$, replacing $i$ by $Kj$ gives
$v_{Kj} v_{K^2j}=v_{Tj}$. Thus $M$ presents its abelianization,
so a pass gives $|\det M|=1$ and (2).

Write
$$
                  \alpha=E^\top M^{-1} E L-2.
$$
Here and below scalar matrix terms mean multiples of the identity.
For $Mx=E L a$ set $s=E^\top x$. Then $\alpha a=s-2a$.
The identities $T^*x=Nx-E L a$, $N^2=1+ELE^\top$ and
$N E=2E$ give
$$
 0=\|T^*x\|^2-\|x\|^2
  =s^\top Ls-4s^\top L a+3a^\top L a.
$$
Thus $\alpha$ is orthogonal in the positive diagonal form $L$.
It also preserves the sum of coordinates since summing the
equations for $M$ gives $\sum_i x_i=3\sum_j a_j$.
It follows from (2) that $\alpha$ is a permutation matrix
preserving the two weights. Indeed a coordinate vector of
weight one must map to a positive unit vector of weight one.
These images exhaust the weight-one axes, so orthogonality
leaves only weight-three coordinates for the remaining vectors.
The same argument on them finishes the proof.

## Comparing the odd and even cycles

Write $o(D),r(D)$ for the numbers of odd and even cycles.
Let $Z$ have one column per even cycle of $T$, with entries
alternately $1,-1$ around it, zero elsewhere. These columns
span both the left and right kernels of $A$. Set $J=Z^\top E$.
It has full row rank, since a combination of the columns of
$Z$ killed by $E^\top$ would also be killed by $M$. Also
$$
          A M^{-1} E L=E L(1+\alpha),\qquad
          J(1+\alpha)=0.                                       \tag{3}
$$
For the second equality multiply by $Z^\top$ and use that $L$
commutes with $\alpha$ and is invertible.

Use the polynomial identity
$$
 \det(A+tELE^\top)
    =\det(-M)\det\big(1-(1+t)(2+\alpha)\big).                   \tag{4}
$$
This follows by factoring out $-M$ and switching the two factors
in the smaller determinant. The lowest nonzero degree on the
left is $r(T)$. The absolute value of its coefficient is
$$
                    2^{o(T)}\det(J L J^\top).
$$
To see this, decompose into the kernel of $A$ and its orthogonal
complement. The nonzero part has absolute determinant two per
odd cycle and $l$ per even cycle of length $l$, by evaluating
the characteristic polynomial of a cycle after removing any
factor for eigenvalue $-1$. In the kernel block the first
coefficient uses $ELE^\top$ restricted to an orthonormal basis,
since both off-diagonal blocks vanish at $t=0$. Normalizing each
alternating column of $Z$ divides the determinant of $J L J^\top$
by the corresponding $l$, cancelling the even factors. Full row
rank gives strict positivity.

On the right of (4), an odd cycle of $\alpha$ contributes two
in absolute value at zero. An even cycle of length $l$ contributes
one simple zero with coefficient of absolute value $l$. Indeed
on this block the absolute polynomial up to sign is
$(1+2t)^l-(-1)^l(1+t)^l$. Therefore $r(T)=r(\alpha)$.
By (3) the rows of $J$ are integral combinations of the disjoint
alternating rows of the even $\alpha$ cycles. The change matrix
is square with nonzero integral determinant of absolute value
$d$. If $b$ even $\alpha$ cycles have weight three, this gives
$$
     \det(J L J^\top)=d^2\,3^b
                     \prod_{\text{even }D\text{ of }\alpha}|D|.
$$
All formulas include empty products and determinant one in
dimension zero. Cancelling the lengths in (4) proves
$$
                 2^{o(T)} d^2 3^b=|\det M|\,2^{o(\alpha)} .     \tag{5}
$$
In particular $o(T)\le o(\alpha)$ by (2).

## The second plane pair

The braid identities give $U=TK^{-1}$, $V=K^{-1}T^{-1}$ and
$W=T^2$. Hence $c(W)=o(T)+2r(T)$. Since $\alpha$ permutes
$c(K)$ names, the exact difference is
$$
 c(K)-c(W)=o(\alpha)-o(T)
      +\sum_{\text{odd }D\text{ of }\alpha}(|D|-1)
      +\sum_{\text{even }D\text{ of }\alpha}(|D|-2)\ \ge 0.
$$
On the other hand $(TK)^{-1}(TK^{-1})=K$. These two factors
generate a transitive action by transitivity of $K,T$. Their
cycle inequality gives $c(TK)+c(TK^{-1})+c(K)\le n+2$.
As $c(V)=c(TK)$, the assumed cycle equality forces
$c(K)\le c(W)$. This proves (1). In fact $\alpha$ is an
involution and (5) reduces to $|\det M|=d^2 3^b$.

A transitive plane pair is counted up to renaming by the
[exponential plane-pair bound](pinned-twisted-squares-with-equal-coefficients.md#counting-rooted-registrations).
The new pair recovers $K$ as its product, then $T$ and $U,V$.
For fixed tables the two automorphism groups cost at most $n^2$
in total, by the matching count. This proves the theorem.

[Checks of the integral permutation, both leading coefficients
and the recovered plane pair](verify_braid_order_three.py)
