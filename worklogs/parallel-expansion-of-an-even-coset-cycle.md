# Parallel expansion of an even coset cycle

Use the [paired square equations](letter-choices-in-the-square-relations.md)
on $d$ contacts with permutations $R,P$. Write
$$
 W_i=x_{Ri}x_i^{-1},\qquad
 C_i=x_i x_{Pi}\cdots x_{P^{l-1}i}
$$
on a $P$-cycle of length $l$. Its squares are
$W_{Pi}=x_i^{-1}W_i x_i$, hence $W_i$ commutes with $C_i$.
If $l=2n$, put $D_i=W_i^n C_i$. The integer shift $k$ imposes
$W_i^{k-n}D_i=1$. In this note we also allow a word
$W_i^u D_i^v=1$ with integer $u,v$. A change of starting contact
just conjugates the relation. The
[primitive slope construction](primitive-rational-slopes-on-coset-cycles.md)
reduces all coprime choices to integer shifts.

## A calculation over groups

Fix an even cycle $J$ and an initial contact $o\in J$. Replace
each $i\in J$ in its $R$-row by $t\ge 1$ consecutive contacts
$(i,1),\ldots,(i,t)$ in that order. On these contacts put
$$
                     P'(i,j)=(Pi,t+1-j).
$$
Keep all other contacts and $P$ arrows unchanged. Since $|J|$ is
even there are $t$ cycles above $J$, one starting at each $(o,j)$.
In the bipartite comparison graph with rotations $R,PRP^{-1}$,
each affected edge has been replaced by $t$ consecutive parallel
edges in reverse orders at their two ends. Each extra edge adds
one two-step circuit. Thus connectivity and the plane equality
$2c(R)+c(RPRP^{-1})=d+2$ are preserved.

**Expansion rule.** Use letters $x_i$ on the original contacts.
Keep their squares and all cycle relations outside $J$. Abbreviate
$W=W_o$, $D=D_o$. The expanded presentation with cycle words
of slopes $(u_j,v_j)$ in the $W,D$ coordinates is exactly the
following replacement for the old relation on $J$:
$$
       W=A_t\cdots A_1,\qquad
       [A_j,D]=1,\qquad A_j^{u_j}D^{v_j}=1
                                 \quad (1\le j\le t).             \tag{1}
$$
Only $A_1,\ldots,A_t$ are new generators. There is no requirement
that different $A_j$ commute.

To prove the rule, write $X_{i,j}$ for the expanded letters and
identify $X_{i,1}=x_i$. Write $X_{i,t+1}=x_{Ri}$, also when the
next old contact is expanded. Set
$$
  A_{i,j}=X_{i,j+1}X_{i,j}^{-1},\qquad
  Q_{i,j}=A_{i,j}\cdots A_{i,1}=X_{i,j+1}x_i^{-1}.
$$
Thus $Q_{i,0}=1$, $Q_{i,t}=W_i$, and $A_j=A_{o,j}$.
The expanded squares say
$A_{Pi,t+1-j}=X_{i,j}^{-1}X_{i,j+1}$.
Multiplying the consecutive equalities in this order gives,
equivalently,
$$
       Q_{Pi,t-j}=X_{i,j+1}^{-1}X_{i,t+1}
                    =x_i^{-1}Q_{i,j}^{-1} W_i x_i
                              \qquad(0\le j\le t).               \tag{2}
$$
At $j=0$ this includes the old square. The old squares outside
$J$ are unchanged since incoming $R$-steps see the first
copy.

Write $Y_i=W_i x_i x_{Pi}$. Two steps of (2) give
$$
              Q_{P^2i,j}=Y_i^{-1} Q_{i,j} Y_i.
$$
The product of $Y_i$ along $o,P^2o,\ldots,P^{2n-2}o$ is $D$
by the old squares. Thus closure of (2) is exactly that $D$
commute with each $Q_{o,j}$, equivalently with every $A_j$.
For the product along the lifted cycle use
$$
        X_{i,j} X_{Pi,t+1-j}
          =Q_{i,j-1} Q_{i,j}^{-1} W_i x_i x_{Pi}
          = A_{i,j}^{-1}Y_i.
$$
The same two-step conjugation transports $A_{i,j}$, so this
product over the $n$ pairs is $A_j^{-n}D$. In particular the
lifted $D$ is exactly the original $D$ on every channel. This
proves the power equations in (1). Conversely (1) specifies the
initial $Q$ values and ensures that (2) determines all the others
consistently. Then $X_{i,j}=Q_{i,j-1}x_i$ recovers all the letters.
These substitutions are inverse over arbitrary groups.

## Indefinite forms and identical columns

Suppose the old integer shift is $n+\epsilon$ with
$\epsilon=\pm1$. Choose any $t$ signs $\sigma_j=\pm1$ with
$\sum_j\sigma_j=\epsilon$ and use the shifts $n+\sigma_j$ on
the lifted cycles in their indicated order. By (1),
$A_j=D^{-\sigma_j}$ and $W=D^{-\epsilon}$. This is exactly the old
relation, with all new variables determined. Thus every passing
system gives a passing system for **each** of these sign lists.
Similarly, a balanced list of signs replaces the single condition
$W=1$ with no equation on $C_o$.

In the [incidence matrix and determinant test](alternating-products-on-paired-coset-cycles.md#an-exact-determinant-for-arbitrary-lengths-and-integers),
the old column is replaced by $t$ identical columns. In the first
case, lift the old coordinate $a$ on that column to
$(a\epsilon\sigma_j)_j$. It sums to $a$ and its squared value for
the new signed diagonal is $\epsilon a^2$. The lift is orthogonal
to the sum-zero lattice, giving an integral orthogonal splitting
of the new kernel into the old kernel and this lattice.
In the basis $e_j-e_t$, $j<t$, its matrix is
$$
     \operatorname{diag}(\sigma_1,\ldots,\sigma_{t-1})
                          +\sigma_t\mathbf1\mathbf1^t .
$$
The determinant is $(\prod_j\sigma_j)\sum_j\sigma_j=\pm1$.
For every odd $t\ge3$ this summand has both signs, since its
orthogonal complement in the $t$ coordinates is a single line
of sign $\epsilon$.

For a starting example take $R=(0\ 1\ 2)$, $P=(0)(1\ 2)$ with
integer shifts $0,2$ respectively. The conjugate of $R$ is its
inverse. We have $x_0=1$ and $x_2 x_0=1$ by the two products,
then $x_1x_0=x_2^2$ by the square at $1$. Expanding the pair as
above gives passing systems on $1+2t$ contacts for every odd $t$,
with arbitrary signs summing to one. The centered form on the
new differences has rank $t-1$. These choices decorate the lifted
cycles and do not supply distinct conjugators $P'$ by themselves.

[Checks of the expansion and signed families](verify_parallel_coset_expansion.py)
