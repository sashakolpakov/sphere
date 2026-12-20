# The inverse matrix and the dual cycles of positive triples

Here is an exact numerical test on the same $k$ names as the
[positive triple equations](two-rotations-on-the-active-letters-of-the-positive-square.md).
The test uses only the original permutations and the inverse
binary exponent matrix. With one cycle of $PQ$, each pair of
rows has a table of just sixteen cases.

Use transitive $P,Q$ on $k$ names, with rightmost composition.
Take bits $l_i,r_i$ and the equations
$$
                   a_i a_{Pi}^{l_i} a_{Qi}^{r_i}=1 .
$$
The binary exponent matrix $M$ has row
$m_i=e_i+l_i e_{Pi}+r_i e_{Qi}$. Require $M$ invertible,
as is necessary for triviality. The count to test is
$$
             c(PQ)+c(L_P L_Q)=k+2.                               \tag{1}
$$
Here on two copies of the names $E_P$ sends $i0$ to $i1$ and
$i1$ to $(Pi)0$. Swap $i1$ and $(Pi)0$ whenever $l_i=1$,
using the product $J_P$ of these disjoint swaps. Set
$L_P=J_P E_P J_P$. Use $Q,r$ in the second copy of the formula.


## Two cycle spaces

Use two ends of each edge $i$, one at the $P$ bank, one at the
$Q$ bank. Let $\alpha$ exchange the two ends and let $\rho$ act
by $P$ and $Q$ at the respective banks. The cycles of $\rho$
are vertices. The cycles of $\rho\alpha$ are the dual vertices,
one per cycle of $PQ$. Each end carries its original edge name.

For either permutation $\lambda=\rho,\rho\alpha$, let $Z_\lambda$
consist of binary vectors on the edges having even sum at each
$\lambda$ cycle, counting both ends. Given $x\in Z_\lambda$,
take prefix sums $t$ on the ends so that
$$
                 t_{\lambda h}=t_h+x_i,\quad i=i(h).
$$
Choose any starting value per cycle. The bilinear form on this
space is
$$
               I_\lambda(x,y)=\sum_{i} (t_h+t_{\alpha h}+x_i)y_i ,
                                                                  \tag{2}
$$
where either end $h$ can be used for $i$. Starting values cancel
by evenness. Write $Z=Z_\rho$, $Z^*=Z_{\rho\alpha}$ and similarly
$I,I^*$. The forms are alternating. For $x=y$, a cycle with $2d$
selected ends contributes $\binom{2d}{2}=d\bmod 2$ from the
prefixes, cancelling the selected-edge term over all cycles.

**Defect formula.** On $Z^*$ put
$$
           \Delta(x,y)= I^*(x,y)+x^\top(M^{-1}+M^{-\top})y .
$$
Then
$$
           k+2-c(PQ)-c(L_P L_Q)=\operatorname{rank}\Delta.       \tag{3}
$$
In particular at fixed $P,Q$ every passing assignment must
realize the **same** alternating form on $Z^*$.

When $PQ$ is full, read the cyclic edge names along $\rho\alpha$.
Let $H_{ij}=1$ when the two occurrences of $i$ alternate with
the two of $j$, and zero otherwise. In (2) a basis vector
toggles at its two endpoints, so $I^*$ is exactly $H$ on the
whole space. Multiplying by $M$ and $M^\top$ turns (1) into
$$
                   m_i H m_j^\top = M_{ij}+M_{ji}
                              \quad(i\ne j).                     \tag{4}
$$
For example, after specifying the $l$ bits, each disallowed pair
of $r_i,r_j$ settings gives just one two-literal clause. Thus one
can generate assignments by a 2-SAT test before checking the
determinant and the full group. No valid assignment is excluded
by applying (4) first.

## Proof by differences on directed cycles

For any connected pair $\lambda,\alpha$ of this type the radical
of $I_\lambda$ is the cut space of the dual graph on
$\lambda\alpha$ cycles. Indeed for an element of the radical
the coefficients $t_h+t_{\alpha h}+x_i$ in (2) annihilate the
cycle space and thus form a cut. Adjust the starting values on
the vertices by the corresponding bits to make all coefficients
zero. Now $t_{\lambda\alpha h}=t_h$, so $t$ is constant at dual
vertices and $x_i=t_h+t_{\alpha h}$ is the dual cut. The same
equations give the converse. The radical dimension is therefore
$c(\lambda\alpha)-1$, since both graphs are connected.

For $x\in Z^*$ integrate its prefixes $t$ around $\rho\alpha$
and set $z_i=t_h+t_{\alpha h}+x_i$. Then
$t_{\rho h}=t_h+z_i$. Thus $z\in Z$ and
$$
              I(z,w)=x^\top w\quad(w\in Z),\qquad
              I^*(x,y)=z^\top y\quad(y\in Z^*).                 \tag{5}
$$
Conversely $I(z,-)=x^\top(-)$ on $Z$ forces $x\in Z^*$ by
the radical description. Every solution $z$ has the same
values against $Z^*$ in (5), and those values determine the
solution up to the radical of $I$.

Now double each edge of the original graph using the rotations
$L_P,L_Q$. A binary cycle has the unique form $(z+t,t)$ on
copies zero and one with $z\in Z$ and $t$ arbitrary. Its form
paired with $(w+s,s)$ is
$$
     I(z,w)+t^\top M w+s^\top M z+t^\top(M+M^\top)s.             \tag{6}
$$
Before any swaps, the form on copy zero is unchanged.
A doubled pair tests the original edge value, and any two
doubled pairs have zero pairing. Indeed their two ends in
each bank are consecutive, so in a prefix computation the
only mixed contribution is from the shared edge on copy
zero. This gives (6) with $M$ the identity.
An adjacent swap of $i1$ and $(Pi)0$ then changes the result by
$$
            t_i(w_{Pi}+s_{Pi})+s_i(z_{Pi}+t_{Pi}).
$$
This follows by exchanging two neighbouring summands of the
prefixes, also across a cyclic start by moving that start first.
The swaps are disjoint. Adding these changes and their $Q$
counterparts gives exactly (6).

Put $x=M^\top t$, $y=M^\top s$, $A=M^{-1}+M^{-\top}$.
In these coordinates the last three terms are
$x^\top w+y^\top z+x^\top A y$.
A radical vector must satisfy $I(z,-)=x^\top(-)$ and $z=Ax$,
since $w$ ranges over $Z$ and $y$ is arbitrary.
By (5) these conditions are equivalent to $x\in Z^*$ and
$\Delta(x,-)=0$ on $Z^*$, with $z$ then unique.
The doubled graph is connected, so its radical dimension is
$c(L_P L_Q)-1$. The dimension of $Z^*$ is $k-c(PQ)+1$.
Equating radical dimensions proves (3).

[Checks on arbitrary masks, dual cycles and one-cycle interlacement](verify_dual_cycles_positive_triples.py)

## Signed identity

The same shortfall is the rank over **any field** in which
the ordinary exponent matrix is invertible. In particular
a pass over the full group requires determinant $\pm1$, so
the identity holds over the integers.

At a $P$ end put $\epsilon_h=1$ and at a $Q$ end put
$\epsilon_h=-1$. Replace evenness by zero signed sum and use
$t_{\lambda h}=t_h+\epsilon_h x_i$. In (2) the coefficient of
$y_i$ becomes $t_{i,+}-t_{i,-}+x_i$. The form is alternating
by summing the updates around each cycle, as the two occurrences
of $x_i$ in the sum of squares supply $2x_i^2$. In characteristic
two use the previous evenness argument. A cut is a signed
difference, so the radical proof is unchanged. For dual prefixes
take $z_i=t_{i,-}-t_{i,+}-x_i$. Now $t_{\rho h}=t_h+\epsilon_h z_i$.
Using $-z$ instead of $z$ in (5) gives both identities there.

Use doubled cycles $(z-t,t)$ and $(w-s,s)$. Before swaps, the
second end of each consecutive pair adds $(z_i-t_i)s_i$
at each bank to the prefix contribution. The two edge terms
replace $z_i w_i$ by $(z_i-t_i)(w_i-s_i)+t_i s_i$. Thus the
mixed change is $s_i z_i-t_i w_i$. At either bank interchanging
$i1$ with $j0$ changes the value by
$(z_j-t_j)s_i-t_i(w_j-s_j)$. Summing gives
$$
             I(z,w)-t^\top M w+s^\top M z+t^\top(M-M^\top)s .
$$
Consequently (3) uses
$$
                 \Delta(x,y)=I^*(x,y)+x^\top(M^{-\top}-M^{-1})y.
$$
Indeed with $x=M^\top t$ and $y=M^\top s$, the radical equations
are $I(z,-)=x^\top(-)$ and $z=(M^{-\top}-M^{-1})x$.
In the single-cycle case put $H_{ij}=I^*(e_i,e_j)$, using the
signed prefixes. Then the exact identity on every pass is
$$
                       M H M^\top=M^\top-M.                       \tag{7}
$$
This gives the integer pair checks before solving a group.
For fixed $l_i,l_j$ their forbidden settings of $r_i,r_j$
still give two-literal clauses.
