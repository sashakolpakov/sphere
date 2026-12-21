# Integer isometries with deletions in the flag mother

Use the [one-mask equations](pairing-the-closed-cycles-in-the-one-mask-mother.md)
on $n$ sites with any permutations $T,Q$ and any set $E$ of
deleted arrivals. Their abelianization has row
$$
                x_{Qj}+x_{Q^2j}+[Tj\notin E]x_{Tj}.
$$
No cycle equality is required in this note. Assume the matrix
is unimodular, as required for the full group test. We extend
the [orthogonality calculation for triples](oriented-triple-registrations-in-the-positive-klein-cube.md)
to deletions and to arbitrary $Q$. The indefinite version is
related to the [isometry for the braid equations](integral-isometries-for-the-full-cycle-in-the-braid-mother.md).

## Including all missing arrows

Use the pullback $q x=(x_{Qj})_j$, and write
$$
   (S x)_j=[Tj\notin E]x_{Tj},\quad
   (F v)_j=[Tj\in E]v_{T_0j},\qquad
   A=I+q+q^{-1},\quad M=q+q^2+S .
$$
Here $T_0$ closes each path of the retained arrows separately.
Thus $v$ is indexed by $E$, and the equation at the end of
a path uses the value at its start. Use zero extension elsewhere.
Given integer inputs $u,v$, solve
$$
                  Mx=q^2 A u+Fv .
$$
Then the following is an integral isometry of the form $A\oplus I_E$
after quotienting by its radical:
$$
        (u,v)\longmapsto ((I+q)u-x,\ -x|_E).                      \tag{1}
$$
In particular the construction records all deleted positions
individually, including those on the same original cycle.

Indeed set $w=x-qu$. Then $Sx-Fv=x-qAw$.
On the left the squared norm is
$\|x\|^2-\|x|_E\|^2+\|v\|^2$. On the right, subtracting
$\|x\|^2$ leaves
$$
        w^\top A w-2u^\top A w
         =(u-w)^\top A(u-w)-u^\top A u
$$
because $A^2-(q+q^{-1})A=A$. This proves preservation of the
form. The kernel of $A$ is taken into itself on the first
summand with $x=0$. On the free quotient an integral isometry
has determinant $\pm1$ by taking determinants of the Gram identity.

For a triple the quotient has one coordinate, the sum, of norm one.
For a six-cycle its form is integrally equivalent to
$\operatorname{diag}(1,1,1,-1)$. Indeed the radical consists of
three-periodic vectors whose three entries sum to zero. The first
four consecutive unit vectors give a basis of the quotient, since
the two relations solve for the last two. Their Gram matrix has
diagonal one, adjacent entries one and zeros elsewhere. An
orthogonal basis is
$$
 e_1,\quad e_3,\quad e_4-e_2+e_1,\quad e_2-e_1-e_3 .
$$
Thus in the [unrestricted six-cycle reduction](one-mask-and-six-cycles-in-the-universal-positive-square.md)
the signature is exactly $(3p+|E|,p)$ for $p$ six-cycles.

## For triples the isometry fixes every deleted coordinate

Suppose $Q$ consists of $p$ triples. Let $B$ be the site by
triple indicator matrix, so $A=BB^\top$. Write $z=B^\top u$,
$s=B^\top x$. Equation (1) on the quotient becomes
$$
              (z,v)\mapsto (2z-s,-x|_E),\qquad
              (I-S)x=B(s-z)-Fv.                                  \tag{2}
$$
It is a signed permutation. Sum the second identity along each
intact cycle and each directed path after removing the arrows into
$E$. Write $N$ for the intact cycle by triple occurrence matrix,
$H$ for the path by triple occurrence matrix, with each path
indexed by its start in $E$. We have
$$
                  N(s-z)=0,\qquad x|_E=H(s-z)-v.                \tag{3}
$$

Use $z=0$ and $v$ a unit vector. If $s$ is nonzero, it must
be a signed unit vector and $x|_E=0$. But a column of $N$
vanishing while the corresponding column of $H$ is a unit
vector contradicts the column sum three of the stacked matrix.
So $s=0$ and the output is exactly $(0,v)$.

For $v=0$ we now have $x|_E=0$. By (3), $s-z$ sums to zero.
Hence $z\mapsto 2z-s$ preserves the sum and is an ordinary
permutation $O$. Its fixed space is exactly $\operatorname{im} N^\top$.
Indeed $s=z$ forces $x=Sx$, which means constants on intact cycles
and zero on paths. Conversely every such $x$ solves the system with
$z=B^\top x$ and $v=0$. The rows of $N$ are independent because a
dependence gives a nonzero such $x$ with $Mx=0$.

There are consequently $a$ cycles of $O$ for $a$ intact cycles
of $T$. Two columns of $N$ coincide exactly when their triples
are in the same $O$ cycle, as its fixed space separates different
cycles. The corresponding columns of $H$ coincide too, by
$H(O-I)=0$. Taking one column of $N$ per class gives a square
unimodular matrix. Indeed each integral cycle indicator of $O$
used for $z$ in (2) gives integral constants on the intact cycles,
taking $N^\top$ to that indicator. This gives an integral inverse
after restriction to representatives.
