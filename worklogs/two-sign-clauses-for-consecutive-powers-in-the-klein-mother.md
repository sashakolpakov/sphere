# Two-sign clauses for consecutive powers in the Klein mother

The [consecutive powers test](all-consecutive-powers-in-the-klein-mother.md)
allows the following direct search on one permutation $q$ and
$n$ signs. At fixed $q$, all the numerical conditions on signs
are given by a **2-SAT formula**, provided the binary abelianization
vanishes. This prerequisite is independent of the signs. The full
group test still matters. At $s=2$ the all-positive choices alone
already carry the unrestricted growth problem.

## A count with one prescribed cycle

Let $T$ add one on $\mathbb Z/n$, $s\ge2$, $k=\lceil s/2\rceil$.
Write $[i,h]=x_i x_{T i}\cdots x_{T^{h-1}i}$. Take $q\in\operatorname{Sym}(n)$
and bits $e_i$ with signs $\epsilon_i=(-1)^{e_i}$. The group test is
$$
             \langle x_i\mid [i,s]=[q i,s-1]^{\epsilon_i}
                                   \ (i\in\mathbb Z/n)\rangle=1. \tag{1}
$$
For a negative sign invert the whole word. Use $2n$ names
$+i,-i$ where the sign distinguishes copies, and let $D$ exchange
the copies. Put
$$
 \begin{aligned}
        U(+i)&=+q i,& U(-T^s i)&=-T^{s-1} q i,\\
        \tau_i&=(+i,\,-T^s i),&
        U_e&=U\prod_{e_i=1}\tau_i .
 \end{aligned}
$$
The numerical test counts cycles,
$$
                      c(U_e)+c(D U_e)=n+2.                        \tag{2}
$$
Let $B_s(n)$ count the pairs $q,e$ satisfying (1),(2) in this
fixed numbering. For $n>3$ we have
$$
                   B_s(n)\le 48(2n)\,S_{16kn}.                   \tag{3}
$$
Conversely for an absolute $C$,
$$
       S_N\le C^N\max_{\substack{360N\le n<508N\\3\nmid n}}
                              B_2(n).                            \tag{4}
$$
Here $S_N$ is the count of unmarked sphere triangulations.

### Passage to the cosets

Use $\Gamma=\langle a,z,h\mid a^2=z^2=(az)^2=1\rangle$.
Put $X=(T,T^{-1})$ on the two copies, $P=U_e^{-1}$ and $R=P D$.
Given $D X D=X^{-1}$ the consecutive powers equation is
equivalent to
$$
                   R^{-1}(D X^s)=(D X^{1-s})R^{-1}.
$$
Indeed it says $D X^s P D=P X^{1-s}$.
The involution being transported exchanges $+i,-T^s i$.
The map $R^{-1}=D U_e$ takes them in order to
$-q i,+T^{s-1}q i$ for bit zero and in the other order for bit
one. This gives exactly the required intertwining. With labels,
$D X D=X^{-1}$ still determines the negative copy by inversion.
Starting at $+i$ the label on the left is $[i,s]$. Starting
the right involution at $-q i$ gives $[q i,s-1]$ and reversing
gives its inverse. The mate equation follows by involutivity.
This proves (1) is exactly the required labelled test.

The binary test below gives transitivity of $P,D$. Now (2) says
$c(P)+c(D)+c(P^{-1}D)=2n+2$. Thus $P,D$ are prefixes of a
common full cycle $F$ by the [cycle joining argument](realizing-selected-permutation-cycles-in-the-six-word-action.md#one-cyclic-order-for-every-input).
In detail, start at $P$ and right multiply the current $p$ by a
transposition within a cycle of $p^{-1}D$ between different
$p$ cycles. Such a pair exists by transitivity until $p$ is full.
Each step joins two $p$ cycles and splits a $p^{-1}D$ cycle.
The final cycle has both prefix equalities.

Use the $4k$ blocks of the consecutive powers action with
$m=2n$. Even allowing $P,D,F$ to vary, mark just the name $+0$
over block $a_1$. Indeed this block is the unique $H$ cycle
of length $2n>6$. From its marked point all block indices are
forced by the known block action and transitivity. Identify
the other blocks with the names over $a_1$ along fixed access
words in $A,H$ having identity transports. For $k>1$ this
uses only the first $k-1$ squares and the nonroot $H$ cycles,
and for $k=1$ use $A$ from the root followed by powers of $H$.
Thus all transports are readable on a single abstract set.
For $k>1$ the registered $Z$ at $a_1$ reads $X^{-1}$, and then
removing the known powers of $X$ in the last square recovers $D$.
For $k=1$ the two forward $Z$ transports are $X^{-1}D$ and
$X^{-1}D X$, again giving $X,D$. The last $A$ transports
recover $P$. Follow $X$ from $+0$ to number the positive copy
and use $D$ to number the negative copy. The images under
$P^{-1}$ now recover all bits and $q$. There are at most 48
readings of the action per unmarked output, giving (3).

For (4) use the [full cycle comparison](integral-isometries-for-the-full-cycle-in-the-braid-mother.md#why-the-full-coprime-cycle-suffices)
with $K=T$ and the braid generator $U$ there equal to $q$.
The other generator is $T q^{-1}$ and the braid word is
$q T q T^{-2}$. At $s=2$ and all bits zero the two copies
of $U_e$ have actions $q,T q T^{-2}$. Their cycle counts
are those of the two braid generators, and $c(D U_e)$ counts
the cycles of their product. The group in that comparison
shifts the starting index in $x_i x_{T i}=x_{q i}$.
This proves (4).

## The two binary spaces

For a permutation $A$ write $A^* u$ for the column with entries
$u_{A i}$. Use $\mathbb F_2$, let $S_j=I+T^*+\cdots+(T^*)^{j-1}$,
and require
$$
                  M=S_s+q^* S_{s-1}\quad\text{invertible}.       \tag{5}
$$
Otherwise (1) fails for every choice of signs. Indeed this is
its binary exponent matrix. For any $e$, a function constant
on joint orbits of $D,U_e$ has the form $f_{\pm i}=u_i$.
Summing its invariance at the two inputs $+i,-T^s i$ gives
$M(I+T^*)u=0$, so $u$ is constant. This proves transitivity.

Write $a_i=+i,b_i=-T^s i$ for the paired input names in the
rest of the proof. For either $A=U$ or $D U$, take functions $f$
on the names subject to
$$
                 f_{a_i}+f_{b_i}=f_{A a_i}+f_{A b_i}.
$$
Their states form a subspace $L_A$ with coordinates
$$
        z_i=f_{a_i}+f_{b_i},\qquad
        t_i=f_{a_i}+f_{A a_i}=f_{b_i}+f_{A b_i}.
$$
Each $L_A$ has dimension $n$. In fact dependencies on the $n$
constraints are exactly functions constant on the input pairs
and invariant under $A$, by equating coefficients of $f$.
The dimension of these dependencies is also the dimension of the
kernel of the state map. Subtracting the kernel proves the claim.

Here the two spaces are complementary and each state map has
only constants in its kernel. To prove both, suppose $f,g$ give
the same state for $U,D U$ respectively. Then $h=f+g$ takes
one value $k_i$ on each input pair, and at every name $v$
$$
                          h_v=f_{U v}+g_{D U v}.
$$
Sum this on the two preimages under $U$ of $+j,-j$. This yields
$$
 k_{q^{-1}j}+k_{q^{-1}T^{1-s}j}
                         =k_j+k_{T^{-s}j}.
$$
Equivalently $(I+(T^*)^{\mathsf T})M^{\mathsf T}k=0$.
The full cycle has a one-dimensional fixed space and
$M^{\mathsf T}\mathbf1=\mathbf1$, so $k$ is constant by (5).
The equation for $h_v$ now makes $g$ invariant under $D$.
As in the transitivity proof, the state constraint for $g$
gives $M(I+T^*)u=0$ for $u_i=g_{+i}$.
Thus $f,g$ are constant. Taking either one zero also proves
the assertion on kernels.

## Simultaneous choice of all signs

Define $C_e$ by taking in each two-coordinate space the line
spanned by $(1,e_i)$. States of $A$ in $C_e$ correspond exactly
to functions invariant under $A\prod_{e_i=1}\tau_i$. The state
kernel contributes one more dimension in each case. Hence (2)
is equivalent to
$$
              \dim(C_e\cap L_U)+\dim(C_e\cap L_{D U})=n.
$$
By complementarity this says that $C_e$ is invariant under the
projection $\Pi$ onto $L_U$ along $L_{D U}$. Compute its two-by-two
blocks once, before choosing the signs. For every $i,j$ and
$\alpha,\beta\in\{0,1\}$ test whether
$$
                 \Pi_{ij}(1,\beta)^{\mathsf T}
                           \in\mathrm{span}(1,\alpha)^{\mathsf T}.
$$
If this fails, impose the clause $(e_i\ne\alpha)\lor(e_j\ne\beta)$.
These clauses suffice by applying $\Pi$ to the $n$ individual
generators of $C_e$. They are necessary for the same reason.
Diagonal blocks can give unit clauses. The calculation uses
$O(n^3)$ binary operations to construct the projection and
$O(n^2)$ clauses. In particular the signs that meet (2) are
closed under coordinatewise majority of any three solutions.

## A sign change that gives a full pass

Take $s=2$, $n=4$, $q=T^2$. The all-positive choice has
$c(U_e)+c(DU_e)=4$. The clauses accept exactly the choices
with $e_0=e_2=1$ or $e_1=e_3=1$. Put $e_0=e_2=1$ and leave
the other two zero. The equations on $a,b,c,d$ in order are
$$
               ab=c^{-1},\quad bc=d,\quad cd=a^{-1},\quad da=b.
$$
The first two give $d=a^{-1}$, so the fourth gives $b=1$.
The third then gives $a^{-2}=a^{-1}$, killing all letters.
On the same $q$ taking every bit one still satisfies (2),
but assigning every letter a common generator of $C_3$ shows
that (1) fails.

[Checks of the binary projection, signed words and full-cycle examples](verify_klein_sign_clauses.py)
