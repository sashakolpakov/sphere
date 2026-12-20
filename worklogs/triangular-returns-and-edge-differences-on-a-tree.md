# Triangular returns and edge differences on a tree in the three-site mother

Use the [independent two-permutation test](an-independent-permutation-in-the-three-site-return-test.md).
All permutations compose rightmost first. On $g$ indices choose
$C,W$ with
$$
                     c(C)+c(W)=g+1,\qquad X=CW\text{ full}.
$$
Thus the graph joining their cycles by the common indices is a
tree. Use any prefix $\sigma$ of $X$ in transposition length,
equivalently $c(\sigma)+c(X^{-1}\sigma)=g+1$. Choose any
permutation $K$ and put
$$
        p=\sigma K^{-1},\qquad q=C K\sigma^{-1},\qquad
        v=K^{-1} W K.
$$
The two numerical tests are
$$
       \langle p,q,v\rangle\text{ transitive},\qquad
                      c(q)+c(vp)=g+1 .                             \tag{1}
$$

**Test.** Give the two sides of the tree variables $a_i=a_{Ci}$
and $d_i=d_{Wi}$, setting $a_0=1$. Impose
$$
                       a_{\sigma i}=a_i d_{K i}a_{K i} .             \tag{2}
$$
A pass means this group is trivial. No further conditions are
needed. For $g\ge3$ at fixed $C,W,\sigma$ the number of passing
$K$ is at most $48g S_{6g}$. Thus an unbounded logarithmic rate
for these choices suffices for the sphere lower bound.

Equivalently the $g$ products $z_i=d_i a_i$ are a free basis
before (2). This follows by propagating along the tree starting
at $a_0=1$. The new value at $K i$ in the substitution
$$
                           z_{K i}\longmapsto a_i^{-1}a_{\sigma i}
$$
is therefore an explicit word in this basis. If some iterate
takes every basis element to one, the equations pass over
all groups. A direct way to apply (2) is to start with all
$C$-identifications. Whenever $a_{\sigma i}=a_i$ is known,
kill $z_{K i}$. Whenever $z_j=z_l=1$ with $j,l$ on a common
$W$ cycle, identify $a_j=a_l$. If all $a_i$ merge this way
the group is trivial. There is no need for this sufficient
procedure to succeed when testing (2) directly.

## The two permutations and the triangles

To keep $C$ for the tree write $C_0=\prod_i(U_i\,V_i\,Y_i)$
for the role permutation. Use
$$
    D U_i=V_{p i},\qquad D V_i=U_{q i},\qquad D Y_i=Y_{v i}.
$$
The orbits of $C_0,D$ collapse to the orbits in (1). The
cycles of $D$ count $c(qp)+c(v)=g+1$ and those of $DC_0$
count $c(q)+c(vp)$. Thus (1) is precisely the coefficient
condition. With $\tau=X^{-1}$ take
$$
    F U_i=U_{\tau i},\qquad F V_i=Y_{\sigma^{-1}i},\qquad
                         F Y_i=V_{\sigma i}.
$$
The pair $\sigma,\tau$ is transitive with
$c(\sigma)+c(\tau)+c(\sigma\tau)=g+2$. By the potential
elimination of the linked test, take variables $a_i$ on the
original indices with $a_0=1$. A step of $DF$ reads
$a_i^{-1}a_j$ if the $F$ part goes from index $i$ to index $j$.

The identity $q\sigma v\sigma^{-1}p=X$ puts every $DF$ cycle
in the form
$$
          U_{Xj}\longrightarrow V_{p j}
             \longrightarrow Y_{v K^{-1}j}
             \longrightarrow U_{Xj}.
$$
Its equation in forward order is
$$
               a_{Xj}^{-1}a_j a_{p j}^{-1} a_{K^{-1}j}
                       a_{K^{-1}W j}^{-1}a_{p W j}=1 .             \tag{3}
$$
Define $e_j=a_{K^{-1}j}^{-1}a_{p j}$ and $d_j=e_j a_j^{-1}$.
Equation (3) reads $a_{CW j}=a_j e_j^{-1}e_{W j}$, or
$$
                  d_{W^{-1} i}^{-1} d_i=a_{Ci}a_i^{-1}
                         \quad (i=Wj).                            \tag{4}
$$
The common values multiply to one on each $W$ cycle in forward
order and each $C$ cycle in reverse order. As their incidence
graph is the tree, removing leaves forces all common values
to one. This is valid after any word substitutions and
without commuting any two factors. Conversely constancy of
$a$ on $C$ cycles and $d$ on $W$ cycles implies (4). The
definition of $d$ at $K i$ is exactly (2), proving the test by
reversible substitutions.

The original four matchings of the mother are
$1,D^{-1},C_0,F$ on the two shores. After the at most 48
colour and shore choices, the unique cycle of $F$ longer
than two distinguishes the $U$ sites for $g\ge3$. The other
sites follow using $C_0$, recovering $D,F$ in role notation
up to common renaming of the indices. In particular $\sigma$
and $p$ recover $K$. At the fixed full cycle $X=\tau^{-1}$
the remaining renaming costs at most $g$, as claimed.

## Specializations

* If $\sigma$ preserves every $C$ cycle, (2) kills all the
  free generators $z_i$ directly.
* When $p=1$, start instead from any tree $q,v$ and choose
  $\sigma$ with $X=q\sigma v\sigma^{-1}$ full and $\sigma$
  a prefix of $X$. Then $K=\sigma$, $C=q$, $W=\sigma v\sigma^{-1}$.
  The equations give $d_{\sigma i}=a_i^{-1}$, making $a$
  constant on $v$ cycles. The initial tree gives a pass.
* For $C=1$, $W=X$, put $B=K\sigma K^{-2}$. Then
  $c(q)=c(B)$ since $B$ is conjugate to $q^{-1}$, and
  $c(vp)=c(XB)$. Condition (1) is just $B^{-1}\le X$,
  since $v$ is full. Equation (2) reads
  $z_{\sigma i}=z_i z_{K i}$ and $K^2=B^{-1} K \sigma$.
  Thus both coefficients of this cubic equation are
  noncrossing in the same full order.

## Separating the numerical and the word tests

Take $C'\le C$ and $U\le W$ in transposition length, and
$\sigma=C'U$. Indeed, writing $|s|=g-c(s)$, one has
$$
    |\sigma|+|\sigma^{-1} X|
    \le |C'|+|U|+|U^{-1}(C'^{-1} C) U|+|U^{-1}W|
    =|X|.
$$
The reverse inequality is automatic. Parametrize $K=A^{-1}U$
with $A$ arbitrary. This gives
$$
   p=C'A,\qquad q=C A^{-1}C'^{-1},\qquad
   v=U^{-1} A W A^{-1} U .
$$
The cycle equality in (1) becomes
$$
      c(C'^{-1}C A^{-1})+c(C'A v)=g+1.
$$
Here $C'$ preserves the $C$ cycles and $U$ preserves the
$W$ cycles. Thus the **entire group**, on the free edge
variables before imposing relations, is
$$
                   z_{A^{-1}U i}=z_i^{-1}z_{U i}.                 \tag{5}
$$
This formula is independent of $C,C'$ and of how the $U$
cycles are grouped in $W$. In particular it splits by the joint
orbits of $A,U$. For instance when $U=W$ and the support $T$
of $A$ satisfies $T\cap W^{-1}T=\varnothing$, the group vanishes.
For $j\notin T$ use $i=W^{-1}j$ in (5) to kill $z_i$.
This kills every variable on $T$ as well. Now $j\in T$ has
$z_j=z_{A^{-1}j}=1$ so the same equation kills the remaining
variable at $W^{-1}j$.

[Checks of the substitutions, the rank comparison and tree propagation](verify_triangular_tree_returns.py)
