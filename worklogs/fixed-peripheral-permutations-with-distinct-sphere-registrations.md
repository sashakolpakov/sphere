# Independent sphere registrations over the same peripheral permutations

For every \(d\ge8\) there is one numbered pair \(C,E\) on the forward
\(d\)-cycle \(u\) for which at least \(2^{\lfloor d/8\rfloor}\) distinct
registrations \(y\) produce \(S^3\) on the rank-two Johansson base. All
have the same restricted action of the subgroup \(H\). After forgetting
the cover and sheet names they give at least
\(2^{\lfloor d/8\rfloor}/(576d)\) distinct generalized sphere
triangulations on \(24d\) tetrahedra. The growth here comes entirely
from the extension of the fixed restricted action.

## Two sphere registrations in one fibre

Permutations act on the left. The tables are zero-based images. Put
\(x=uy^{-1}\), \(z=u^{-1}yu\), \(C=yzy^{-1}\), \(E=z^{-1}yz\).
Then \(H=\langle u,C,E\rangle\). The degree-eight data are

| Permutation | Image tuple |
| --- | --- |
| \(C\) | \((0,7,6,2,3,4,5,1)\) |
| \(E\) | \((7,0,1,2,6,5,4,3)\) |
| \(y_0\) | \((6,3,5,4,2,1,0,7)\) |
| \(y_1\) | \((6,4,3,5,2,1,0,7)\) |

Direct substitution gives the displayed \(C,E\) for either \(y\).
Both satisfy \(c(C)+c(Cu)=c(E)+c(Eu)=9\), so the normalized cover is
a sphere. The extreme links are copies of those of the base.
[Rank-two lift criterion](branched-lifts-of-the-four-proper-johansson-sphere-bases.md#the-rank-two-base)

For the filled group, write \(g_s\) for the label of the \(y\)-step
out of \(s\), using powers of \(u\) for the paths to and from the base
sheet. All steps in \(u,C,E\) have trivial label. The identities
\(y(uE)=(uC)y\) and \(yCy=CyE\) therefore imply
\[
           g_{uE(s)}=g_s,\qquad
           g_s\,g_{C(y(s))}=g_{E(s)}.
\]
All \(u\)-steps already have trivial label and \(u,y\) generate the
ambient free group, so killing the remaining \(g_s\) is sufficient.

The \(uE\)-cycles in order are \((0),(1),(2),(3),(4,7),(5,6)\).
Denote their six step labels by \(A,B,J,D,L,F\), respectively. For
both registrations the eight relators include
\[
                     AF=L,\qquad LF=F,\qquad LB=D .
\]
They give \(L=1,\ B=D\). For \(y_0\) the additional relations
\(JL=B,\ D^2=J,\ BJ=A\) give \(J=B=D=1\), then \(A=F=1\).
For \(y_1\) use \(DL=J,\ J^2=B,\ BD=A\) to reach the same conclusion.
Both full fillings are spheres.

## Concatenating choices and retaining the peripheral data

Rotate this block to start at sheet 7, fixed by both choices of \(y\).
More generally, concatenate cyclically numbered blocks, each with a
registration fixing its first site. Let \(y\) restrict to the chosen
\(y_i\) on each block, and let \(u\) run consecutively around the entire
list. On the last sheet of a block, \(u\) advances into the fixed first
site of the next block, and \(u^{-1}yu\) returns to that last sheet.
On any other site the value of \(u^{-1}yu\) is also the same as that of
\(u_i^{-1}y_i u_i\) because the image under \(y_i\) of an interior site cannot
be the fixed first site. Hence \(z,C,E\) all act blockwise, with the
prescribed local peripheral tables.

Let \(u_0\) be the product of the separate local cycles and \(\tau\)
the cycle on the first sites in block order. Then \(u=\tau u_0\).
The cycles of \(uE\) are those of \(u_0E\) with the cycles containing
the first sites joined into one. The same holds for \(uC\), and
\(c(uC)=c(Cu)\). Thus \(c(C)+c(Cu)=d+1\) follows from the local sphere
equalities by subtracting one cycle per join. The subgroup is
transitive since it contains \(u\).

At every individual sheet the relator \(g_sg_{C(y(s))}=g_{E(s)}\)
still lies wholly within its original block. The equality of labels
on global \(uE\)-cycles retains every local label equality and also
identifies the distinguished labels of all blocks. Consequently the
same local proof kills each \(g_s\). A fixed singleton padding block
contributes the relator \(g^2=g\) and also has trivial group. This
proves the construction for \(\lfloor d/8\rfloor\) binary blocks and
\(d\bmod8\) singletons.

The resulting \(C\) is nonidentity and fixes a sheet, so it does not
commute with \(u\). Thus the restricted monodromy is noncyclic. The
numbered registrations are pairwise different. The centralizer of
\(u\) has order \(d\), and the target tetrahedron and corner bijection
of one source tetrahedron determine the full map to the fixed base,
giving the stated unmarked divisor.
[Cover-map recovery](noncyclic-sphere-lifts-from-disjoint-partial-matchings.md#forgetting-the-names-and-the-map)

Both degree-eight inputs were recognized from the actual 192-tetrahedron
face tables. The verifier also checks the two degree-nine padded inputs
and all four independent double blocks on 432 tetrahedra. The binary
choices give exponential ambiguity within a fixed fibre. The proof
uses a fixed number of choices per eight sheets.
[Verifier](verify_johansson_fixed_peripheral_fibres.py)
