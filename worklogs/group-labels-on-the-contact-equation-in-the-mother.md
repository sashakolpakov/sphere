# Group labels on the contact equation in the mother

Use the [two prescribed contact permutations](the-contact-permutations-of-a-paired-letter-action.md)
and a solution on $m$ pairs. We give an exact group interpretation
of the missing permutation $\alpha$. This applies to arbitrary
groups of labels, in particular to the symmetric group acting inside
an imprimitive block.

Write $U^*=JU^{-1}J$. Suppose the $U$ cycles are mixed,
$o(U,J)=1$, $c(r)+k+c(U)=m+2$, and the binary abelianization of
$G(U)$ vanishes. Then
$$
   G(U)\ \cong\ G(U^*)\ \cong\
       \langle u_i\mid u_i=u_{L_i}u_{\alpha i}\rangle
     \ \cong\ \text{group of arrow labels for }
                 \alpha[D\alpha_A]_B\alpha^{-1}=\omega.             \tag{1}
$$
Here $D,\omega$ carry identity labels, $L_i$ is the next $A$ index
after $B_i$, and products of labels are in traversal order.
Permutation composition is rightmost first.

Consequently for every passing action and every $d$, replacing
each name by $d$ names and keeping the prescribed arrows bare
admits just one lift of $\alpha$ over this solution, with all
transports the identity. For $d>1$ it has $d$ separate copies.
The same holds up to a change of names in each block if the
prescribed arrows can simultaneously be made bare. This leaves
open lifts with nontrivial prescribed transports, as well as
different solutions on the original names.

## The arrow equation

Give $\alpha$ at $i$ label $x_i$. Compare the two sides of
$\alpha[D\alpha_A]_B=\omega\alpha$. The relations on the labels are
$$
              x_i=\left(\prod_{A_j\ {\rm between}\ B_i,\ B_{\beta i}}
                                x_j\right)x_{\beta i}                \tag{2}
$$
in $U$ order, including empty intervals. In particular $x_i$ is
constant within each consecutive string of $B$ letters.

Put $x_i=u_{L_i}$. This defines $u$ on each $A$ immediately after a
$B$. Fill the rest by $u_j=x_j u_{\alpha j}$ backwards through each
$A$ string. Equation (2) says precisely that the result agrees with
the prescribed value at its start. These substitutions are inverse.
In $G(U^*)$ eliminate the $A$ generators by following their arrows
to the next $B$. The remaining rows are
$$
             y_i y_{\alpha^{-1}L_i}=y_{\alpha^{-1}i}.
$$
The change $y_i=u_{\alpha i}^{-1}$ gives the middle group of (1).
These calculations have used only mixed cycles.

## Transposition in the free mother

Here is the group fact needed for the first isomorphism in (1).
Write
$$
 B(K,Z)=\langle b_i\mid b_i b_{Ki}=b_{Zi}\rangle,\qquad
 Y=K^2 Z^{-1}K^{-1},\qquad W=Y^{-1}Z .
$$
Assume $K,Z$ are jointly transitive, $c(Y)+c(Z)+c(W)=n+2$ on $n$
names, and $B(K,Z)$ has zero binary abelianization. Then
$$
                        B(K,Z)\ \cong\ B(K^{-1},Z^{-1}).             \tag{3}
$$
We spell out why the [free-mother involution](aligning-two-actions-on-the-same-return-in-the-cubic-mother.md)
works here. On $F=\langle k,z\rangle$ put $y=k^2z^{-1}k^{-1}$,
$w=y^{-1}z$. The automorphism
$$
            k\mapsto k^{-1},\qquad z\mapsto kz^{-1}k^{-1}
$$
squares to the identity, takes $y$ to $k^{-2}y^{-1}k^2$ and $w$ to
$w^{-1}$. Thus acting through this automorphism gives the pair on
the right of (3) up to conjugation by $K$. It preserves the cycle
sum and the quotient of a point stabilizer by the normal closure of
the first returns of $y,z,w$ along all access words.

For both pairs, $Y,Z$ are jointly transitive. Indeed a bit $f$
constant along them gives $b_i=f_i+f_{Ki}$ satisfying the binary
rows since $K^2=YKZ$. So $f$ is also constant along $K$. The
inverse pair has the transpose binary matrix, hence the same argument
applies to it.

To identify the stabilizer quotient, take the Schreier presentation
with arrows $k,y,z$, imposing $k^2=ykz$ at each name. Choose the
tree of names in the $y,z$ graph. Its arrow labels are set to one.
The three families of return relations force all remaining $y,z$
labels to one. Indeed make the incidence graph on the three families
of cycles, joining the two cycles using each arrow, reading
$w=y^{-1}z$ by a $z$ step and a reversed $y$ step. This graph is
connected since the two steps meet at every intermediate name.
Deleting the tree arrows leaves it connected since any cut of cycles
gives a binary circulation of arrows, and a tree supports no nonempty
circulation. It now has $n+1$ edges on $n+2$ cycles, so leaf stripping
kills every label. The remaining $k$ labels and square relations
are exactly $B(K,Z)$. This proves (3).

## Returning to the contact group

First take $o(a,q)=1$ in the [paired-letter construction](one-connected-permutation-on-paired-letters-in-the-mother.md).
Use its full successor $t$ in packets $S_i,A_i,B_i,C_i$ with
packet successor $\rho$. Put $K=t$, $Z=\widehat H$, where
$\widehat H$ fixes $S$ and acts on the remaining sites by
$$
                  \left(\prod_i(A_i\,B_i\,C_i)\right)\rho_C U.
$$
Writing $p=t^{-1}\widehat H$, the three cycle counts in (3) are
$c(p),c(\widehat H),c(t\widehat Ht^{-2}\widehat H)$ and sum to
$4m+2$ by the packet calculation. Putting $b_i=g_{t^{-1}i}^{-1}$
gives the ordinary rows $g_{p i}=g_i g_{t^{-1}i}$, hence $G(U)$
after eliminating $S,C$.

In $B(t^{-1},\widehat H^{-1})$ write $v_s$ for the generator at site
$s$. The rows at $S$ force $v_C=1$, and those at $A$ eliminate
$v_S$. Those at $B,C$ are respectively
$$
         v_{B_i}v_{A_i}=v_{U^{-1}A_i},\qquad
         v_{B_i}=v_{U^{-1}B_i}.
$$
Naming $v_{B_i},v_{A_i}$ as the $A,B$ generators gives $G(U^*)$.
This proves (1) by (3) when $o(a,q)=1$.

For the general case perform the [orbit fusions](fusing-the-orbits-of-paired-letters.md)
until that condition holds. Both groups are preserved at every step.
Indeed taking $*$ exchanges the two elementary substitutions.
Inserting $A_j$ before $B_i$ becomes inserting $B_j$ after $A_i$,
and the private cycle $(A_k\,B_j\,B_k)$ becomes
$(A_j\,B_k\,A_k)$. Thus the two presentations change only by
reversible generator eliminations. This finishes the proof.

[Checks](verify_contact_labels.py)
