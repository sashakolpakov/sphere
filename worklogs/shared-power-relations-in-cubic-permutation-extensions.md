# Shared power relations in cubic permutation extensions

Use the [index-six subgroup of the cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md),
with functions composed rightmost first. Fix block permutations $Q,Y_0,Z_0$
with $Q^2=Y_0QZ_0$. On each block take $n$ sheets. Fix the sheet
permutations $y_i,z_i$ of the coefficient arrows $Y,Z$ at block $i$.
For $K$ above $Q$ with sheet maps $W_i$, the numerical square is
$$
                    W_{Qi}W_i=y_{QZ_0i}W_{Z_0i}z_i .              \tag{1}
$$
We count solutions with trivial native group
$G_K=\langle x_s\mid x_s x_{Ks}=x_{Zs}\rangle$, where $s$ runs over
all block-sheet pairs.

## A test for a proposed parametrization

Allow $r$ variable permutations $X_1,\ldots,X_r$ and fixed permutations
generating $B\le S_n$. Include the coefficient transports in $B$.
Choose words $W_i,F_j$ in $B*F_r$ and positive integers $k_j$.
Require in the group
$$
                (B*F_r)/\langle\!\langle F_j^{k_j}:j\rangle\!\rangle
$$
that (1) hold and each $X_l$ be a word in the $W_i$ and constants.
These are formal hypotheses. Numerical injectivity on a list of solutions
alone does not give the second one. Unlike the [short parameter word
bound](short-parameter-words-in-the-universal-cubic-extension.md),
this test needs no local freedom of the permutation assignments and
places no bound on word lengths.

At any solution of the power laws giving $G_K=1$, for every prime $p$,
$$
    rn\ \le\ \sum_j\#\{C\text{ cycle of }F_j : p\nmid k_j/|C|\}.
                                                                    \tag{2}
$$
Also the matrix with entries $k_j\operatorname{exp}_{X_l}(F_j)$ has
column rank $r$ modulo every prime. Here the exponent sum counts
inverse occurrences negatively.

Indeed replace the action of $X_l$ on a sheet $u$ by
$(u,t)\mapsto(X_lu,t+v_l(u))$ over the additive group of a field,
letting the constants act with zero increments. If the lifted power
laws hold, (1) still holds. The increments of $W_i$ are then a
character of $G_K$, hence zero. Word recovery forces all $v_l=0$.
On a cycle $C$ of $F_j$ the power law imposes just $k_j/|C|$ times
the sum of the increments of $F_j$ on $C$, independently of the
starting sheet. This proves (2). Restricting to constant $v_l$ proves
the exponent-sum assertion. Over $\mathbb Q$ the same argument counts
every cycle.

For example, three independent variables with their three square
relations $X_l^2=1$ require at least three further odd powers by the
constant test modulo two. If the only further powers are cubes of
fixed-point-free permutations, at least five are needed. In (2) with
$p=2$ each square contributes at most $n/2$ and each cube $n/3$.

## Several simultaneous reversals and extra powers

Take a single variable $X$ and precisely the laws
$$
           X^2=1,\qquad (T_i X)^2=1,\qquad (U_j X)^{k_j}=1.       \tag{3}
$$
Both lists of constants may have arbitrary length. Let $\mathcal B$
be the $m$ orbits of $\langle T_i\rangle$ on the sheets. For each $j$
choose a fixed permutation $V_j$ carrying these blocks to blocks by
$\tau_j$. Fix any permutation $\tau$ on $\mathcal B$. With
$|\pi|$ the transposition length on the relevant set, put
$$
               D=\sum_j\left(|U_jV_j^{-1}|+|\tau_j\tau^{-1}|\right).
$$

**Theorem.** Under the formal hypotheses above, the number of named
$X$ giving trivial native group is at most
$$
                              C^n m^D                             \tag{4}
$$
for an absolute constant $C$. Only vanishing of rational characters
is needed. In particular this is exponential when $D=O(n/\log(2m))$.
For just one $T_i=T$ and one $U_j=U$, it suffices that $U$ send
the cycles of $T$ to cycles up to that many transpositions. This
allows arbitrary rearrangements within each cycle.

By (3), $X T_i X^{-1}=T_i^{-1}$, so $X$ induces an involution
$\sigma$ on $\mathcal B$. Let $q$ count its pairs. The rational
increments $v$ satisfying the square relations are exactly those
constant on the blocks, with values $w_{\sigma B}=-w_B$. Indeed
$v(Xu)=-v(u)=v(T_iXu)$ for every $i$. There are $q$ free values.

For a permutation $P$, write $L(P)$ for the span of the cycle-sum
functionals on the relevant increments. Replacing $P$ by a product
with one transposition adds at most one dimension modulo $L(P)$,
since it joins two cycles or splits one. Each cycle of $V_jX$
projects to a whole number of traversals of a cycle of $\tau_j\sigma$.
Hence on the space of $w$ its sum belongs to $L(\tau_j\sigma)$.
Replacing $V_jX$ by $U_jX$ and comparing $\tau_j\sigma$ with
$\tau\sigma$ therefore adds in total at most $D$ dimensions beyond
$L(\tau\sigma)$, even when the extra powers use different exponents.

Put $a=c(\tau)$, $f=c(\tau\sigma)$ and
$b=\#\operatorname{Orb}\langle\tau,\sigma\rangle$, counting fixed
points in all cycle counts. In each joint orbit the sum of its
$\tau\sigma$ cycle sums vanishes on $w$ by antisymmetry. Thus
$\dim L(\tau\sigma)\le f-b$ there, with the bound taken over all
orbits. The full increment test gives
$$
                        q-f+b\ \le\ D .                          \tag{5}
$$

For the count, take the cyclic lists of $\tau$ as vertices and the
pairs of $\sigma$ as edges. Unpaired positions remain marked in
their lists. The circuits of the rotation are the $f$ cycles of
$\tau\sigma$, including one for each isolated vertex. Choose a
spanning forest, using $a-b$ edges. Remove a dual spanning forest
of $f-b$ other edges, joining two circuits at each removal. Such
a choice is possible because contracting the first forest preserves
the face circuits and leaves one vertex per component. There the
adjacency graph of the faces is connected by walking around that
vertex. Equivalently a cut of faces supported on the first forest
would give a nonempty even subgraph of a forest. Unpaired marks
can be suppressed when making these choices and then restored.

Exactly $q-f+b$ pairs remain, and they determine one circuit per
component. Record their endpoints by a subset and their matching
in at most $2^m m^D$ ways by (5). Record the fixed positions too.
On each remaining circuit the removed ends are in a known cyclic
order, with the original positions retained as marks. Their pairing
is noncrossing, since reversing the removals splits a circuit at
every step. This costs at most $4^m$ choices in all. To lift the
resulting $\sigma$ to $X$, the image of one sheet per block suffices
by the prescribed conjugations of the $T_i$. The product of the block
sizes is at most $2^n$. This proves (4).

## Coupling three or more involutions

Impose the square laws in (3) separately on each $X_l$, using its
own $T_{li}$, block count $m_l$ and fixed reference order $\tau_l$.
Allow further power laws $F_j^{k_j}=1$ with each variable occurring
at most once per $F_j$. At an actual assignment, isolate one variable
$X_l$ at a time. Ignore words omitting it. Invert and cyclically
shift the other words as needed to write them as $U_{jl}X_l$,
where $U_{jl}$ is evaluated on the other variables and constants.
These operations preserve the lifted power identities. Compute $D_l$
as in (3)–(4) with the resulting $U_{jl}$. The approximating sheet
permutations and their block maps may depend on the assignment.

For prescribed upper bounds $D_l\le d_l$, the number of passing
assignments is at most
$$
                       C^{rn}\prod_l m_l^{d_l}.
$$
Indeed set all increments except those of $X_l$ to zero. The argument
through (5) applies with those particular effective coefficients.
The resulting encoding of $X_l$ uses only $\tau_l$, its fixed square
laws and the bound in (5). Thus it works without knowing the other
variables. Multiplication of the inventories is legitimate even for
coupled words. One can also sum over a prescribed list of possible
reference orders at the cost of its size.

When the effective coefficients act very differently on the block
set, $D_l$ can be large even if each preserves the block system exactly.
The bound then leaves open whether these distinct orders admit
many extensions.
