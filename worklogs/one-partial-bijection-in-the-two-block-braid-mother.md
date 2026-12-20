# One partial bijection in the two-block braid mother

Use the [two-block action](cyclic-fibre-differences-in-the-braid-mother.md#two-blocks-give-the-unrestricted-growth-test)
in $F(U,V)$ with $W=UVU(VUV)^{-1}$. The generator $U$
exchanges the two blocks by the identity on $d$ names and $V$
acts by $B,C$ on them. Use rightmost-first permutations.
Fix the two coefficients
$$
           P=C B C^{-1},\qquad Q=B C B^{-1},                    \tag{1}
$$
with $\langle P,Q\rangle$ transitive and
$c(P)+c(Q)+c(QP)=d+2$. Here $c$ counts cycles.

The following test uses **one matching** which may be much
smaller than either block. It is exact for every fixed pair
of coefficients. In particular the numerical test, the group,
and the distinction of named solutions all use that matching.

## The marked sets

On the $d$ names take the partition
$$
 O=\operatorname{supp} B\cap\operatorname{supp} C,\qquad
 X=\operatorname{supp} B\setminus O,\qquad
 Y=\operatorname{supp} C\setminus O.
$$
For $d>1$ this exhausts the names by transitivity. Mark
$$
               A=B O,\qquad D=C O.
$$
Thus $|A|=|D|=|O|$ and
$$
       \operatorname{supp} P=D\sqcup X,\qquad
       \operatorname{supp} Q=A\sqcup Y,\qquad O\subset A\cup D .
$$
In particular $R=A\cap D$ is contained in $O$.
One may simply try all marks with these properties. A named
solution gives only one set of marks.

The map $s:A\to D$ pairing $B i$ with $C i$ for $i\in O$
has forced entries
$$
        s(P_1)=P^{-1} P_1\quad(P_1\in A\setminus O),\qquad
        s^{-1}(Q_1)=Q^{-1}Q_1\quad(Q_1\in D\setminus O).         \tag{2}
$$
Indeed $P C i=C B i$ and $Q B i=B C i$, and the respective
images $B i,C i$ in (2) are fixed by the other permutation.
Reject any inconsistent prescribed matching.

For a pass the two lists in (2) must have **no common edge**.
After rejecting common edges, write $E\subset A\cap O$ and
$F\subset D\cap O$ for the still unmatched sets. They satisfy
$$
      |E|=|F|=|R|=k=|O|-|A\setminus O|-|D\setminus O|.           \tag{3}
$$
Indeed $O$ is the union of $A\cap O$ and $D\cap O$. The
only unknown is now an arbitrary bijection $E\to F$ extending
(2) to $s$.


## Numerical condition and unique recovery

For each $i\in O$ determine $b(i)\in A$ by
$$
 b(i)=
 \begin{cases}
 Q s^{-1}i&i\in D,\\
 s^{-1}P s i&i\in A .
 \end{cases}                                                   \tag{4}
$$
Require that the two expressions agree on $R$. In other words
$s Q s^{-1}i=P s i$ there. Require also that $b:O\to A$
be a bijection. The following support checks ensure that both
expressions have the asserted domains.

More explicitly, as preliminary tests on the marks impose
$$
              P(D)\cap X=A\setminus O,\qquad
              Q(A)\cap Y=D\setminus O.                           \tag{5}
$$
These follow from (1), since $P(D)=C(A)$ and $Q(A)=B(D)$.
They justify the domains in (4) for all candidate matchings.

Put $B|_O=b,\ C|_O=s b$, fixing $Y$ under $B$ and $X$ under
$C$. There is exactly one completion. For $i\in X$ put
$B i=P i$ if $P i\in X$, and otherwise set
$B i=(s b)^{-1} P i$. For $i\in Y$ put $C i=Q i$ if
$Q i\in Y$, and otherwise set $C i=b^{-1}Q i$.

To check bijectivity, $P(D)=(s b)(A\cap O)\sqcup(A\setminus O)$
by (2) and (4). Subtract this from $D\sqcup X$ to obtain
$P(X)$. The formula therefore maps $X$ bijectively onto
$(O\setminus A)\sqcup(X\setminus A)$. The other side is the
same calculation using $Q(A)=b(D\cap O)\sqcup(D\setminus O)$.
Now $P C=C B$ holds on $O$ by (2), (4), on $X$ by completion,
and on $Y$ since $C(Y)$ misses the support of $P$. Likewise
$Q B=B C$. Thus (1) holds. On $O$ a fixed point of $B$ would
force $P$ to fix its $C$ image in $D$, impossible. The
corresponding assertion holds for $C$, and the supports on
$X,Y$ are immediate from the formulas. This proves exact recovery.


## A group on exactly the matched edges

For $i\in R$ take just the relation
$$
                y_{b(i)}=y_{s^{-1}i} y_i ,                       \tag{6}
$$
with one letter $y_j$ per $j\in E$ and the convention $y_j=1$
off $E$. A match passing the numerical tests is kept exactly
when (6) presents the trivial group.

For the proof temporarily allow the two forced lists to
overlap. Use one letter per unforced pair as before. By
[the difference equations](cyclic-fibre-differences-in-the-braid-mother.md#arbitrary-number-of-blocks)
the filled stabilizer has the presentation
$$
           u_i=v_i v_{B i}^{-1},\qquad v_i=u_i u_{C i}^{-1}.
$$
Here $u_i=1$ off $\operatorname{supp} B$ and $v_i=1$ off
$\operatorname{supp} C$. The equations on $X,Y$ just define
the remaining $u_X,v_Y$ in terms of values on $O$. On $O$
they are equivalent to
$$
              v_{B i}=u_{C i}^{-1},\qquad
              v_{B i}=u_i^{-1} v_i .
$$
The first identifies exactly the matching values
$v_j=u_{s j}^{-1}=y_j$ on $A$, a forced pair giving one.
For the second equation, at $i\in R$ both values on its right
have therefore been specified. This gives (6). Elsewhere on
$O$ precisely one of $u_i,v_i$ is still free, and the equation
just solves for it. This elimination respects word order.

If the forced lists overlap in $l$ pairs there are $k+l$
unforced pairs but only $k$ rows. This gives at least $l$
independent additive characters over every field, proving
the rejection rule above. In particular a pass has exactly
$k$ letters and $k$ rows.

## Size of the remaining search

Let $M_d$ maximize the number of kept bijections $E\to F$ for
one fixed choice of $(P,Q)$ and marks satisfying the tests.
For $d>1$,
$$
    M_d\le D_{2,d}\le 12^d M_d,\qquad D_{2,d}\le48d S_{6d},
$$
where $D_{2,d}$ is the two-block maximum. There are at most
$3^d4^d$ markings and the forward and inverse maps above
are unique on named inputs. For fixed coefficients simultaneous
renaming costs at most $d$ by transitivity. Thus (6) and (4)
give a universal growth test by the inverse bound for $D_{2,d}$.
There are at most $k!$ candidates per marking, so a
superexponential sequence requires unbounded $k\log d/d$.


[Verification of forced pairs, inverse recovery and the group equations](verify_two_block_braid_overlap.py)
