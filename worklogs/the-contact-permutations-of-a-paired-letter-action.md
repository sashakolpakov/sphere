# The contact permutations of a paired-letter action

In the [paired-letter reduction](fusing-the-orbits-of-paired-letters.md)
one can prescribe a pair of permutations with only exponentially many
possibilities. The growth question then becomes a multiplicity question
at **one prescribed pair**. We use a transpose test on $m$ bits, with
no assumption about the orbits of the two returns $a,q$.

Products act rightmost first. Use $U$ on $A_i,B_i$ with $J$ the
exchange of each pair, both types present on every cycle of $U$.
Let $\alpha,\beta$ be its two first returns on the indices, $a$ the
first return of $JU$ on $A$ and $k=c(JU)-c(a)$. Set
$$
   r=\alpha\beta a^{-1},\quad D=U\alpha_A^{-1},\quad R=D r_A.
$$
A subscript $A$ extends a permutation by the identity on $B$.
Write $L_i$ for the index of the first $A$ following $B_i$ in $U$.
In $D$ each $A_j$ has its own cycle, written as the string of
$B$'s immediately preceding that $A_j$ in $U$, followed by $A_j$.
This includes the case of an empty string. In $R$ these lists are
concatenated in the order of the cycles of $r$.

## The pair is transitive

The transpose kernel of the binary matrix of
$$
 x_i=z(UA_i),\qquad y_i x_i=z(UB_i),\qquad z(A_i)=x_i,\quad z(B_i)=y_i
$$
is naturally the kernel of
$$
                         u_i+u_{\alpha i}+u_{L_i}=0 .                 \tag{1}
$$
Indeed give the two rows weights $u_{\alpha i},u_{L_i}$.
The coefficient of $y_i$ vanishes by propagation through each
string of $B$ letters. This propagation is forced once the $A$ row
weights are known. The coefficient of $x_i$ is the left side of (1).
Hence triviality of $G(U)$ implies that (1) has only the zero solution.

Put $h=[JD]_A$ where brackets denote first return. We have
$$
                 a=h\alpha,\qquad r h=\alpha\beta\alpha^{-1}.
$$
Assume $o(U,J)=1$ and (1) has zero kernel. Let $f$ be a bit constant
on each orbit of $R,J$, written as a function of the pair index.
By the concatenation description $fL=f$, $fr=f$, and the extension
of $f$ to both letters is constant along $D$. Hence $fh=f$.
It follows that $f\alpha$ is constant around each $\beta$ cycle.
Put this same constant on the corresponding $\alpha$ cycle in the
same $U$ cycle, giving a function $g$. In particular
$g_{L_i}=f_{\alpha i}$ and $g\alpha=g$. Now $u=f+g$ satisfies (1).
Thus $f=g$ and $f$ is constant along $\alpha$ as well as $D,J$.
Transitivity of $U,J$ forces a single constant. This proves
$o(R,J)=1$.

The first return of $JR$ on $A$ is $h r$ and the cycles avoiding
$A$ are exactly the $k$ cycles of $JU$ avoiding $A$. So
$$
             c(R)=c(r),\qquad c(JR)=k+c(\beta)=k+c(U).
$$
The cycle test for $E_m$ is exactly
$$
                       c(R)+c(J)+c(JR)=2m+2.                       \tag{2}
$$
Thus $R,J$ are a transitive plane pair in the permutation sense.

## The remaining equation

Prescribe a transitive pair satisfying (2), with one letter of each
type per $J$ pair and at least one $A$ on each $R$ cycle. Read
$r=[R]_A$, $D=R r_A^{-1}$ and $\omega=r[JD]_A$ directly.
The unknown permutation $\alpha$ of $m$ names must satisfy
$$
                 \alpha [D\alpha_A]_B \alpha^{-1}=\omega .         \tag{3}
$$
Require every cycle of $\alpha$ to meet the set of nonempty strings,
and $G(D\alpha_A)=1$. These conditions suffice. Indeed $U=D\alpha_A$
has both kinds of letter in every cycle and gives back $R$ by (3).
Every $U,J$ orbit is invariant under $\alpha_A,\beta_A,a_A$ and
therefore $R$, so $U,J$ are transitive. Equation (2) then supplies
the required cycle count.

Let $F_m$ be the maximum number of labelled solutions of this problem
at a single prescribed pair. Then
$$
                F_m/m\ \le\ E_m\ \le\ C^m F_m.                     \tag{4}
$$
For the lower inequality a renaming preserving $R,J$ is determined
by the image of $A_1$. For the upper inequality choose $c(R)-1$
transpositions of $J$ joining the cycles of $R$ in a tree and let
$T$ be their product. Then $RT$ is full. Both $T$ and $TJ$ are
noncrossing partial matchings in that cyclic order. Indeed right
multiplication by either splits a cycle at every step, giving
$c(R)$ and $c(RJ)=m+2-c(R)$ cycles respectively. This excludes
alternating endpoints by performing any two specified steps first.
Hence a linear string of opening, closing and unused positions for
each matching, with the letter types, suffices to recover $R,J$
up to naming. This proves (4). In particular the original lower
bound would follow from unbounded $\log(1+F_m)/m$ and an exponential
upper bound on $F_m$ would give the original exponential upper bound.

If there are $\ell$ nonempty strings, at a given pair we get at most
$\binom m\ell\ell!$ solutions even before testing the group. Specify
$\alpha$ on the first $B$ index of each string. Consecutive indices
$i,j$ of that string satisfy $\alpha j=\omega\alpha i$ by (3).
More precisely, if $b_s$ strings have length $s$, cut the cycles of
$\omega$ at the $\ell$ images just specified. The lengths of the
pieces then determine which strings can fill them. This gives
$$
                     \binom m\ell\prod_s b_s!
$$
as an upper bound. All these estimates use the whole set of contacts
at once.

[Checks](verify_paired_contacts.py)
