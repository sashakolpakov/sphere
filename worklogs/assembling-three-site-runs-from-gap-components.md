# Assembling three-site runs from gap components

The [ordinary cubic list](erasing-the-order-of-runs-in-the-ordinary-cubic-list.md)
can be restricted to runs of length three. This note removes the global
ordering and pairing choices in that restriction, at an exponential cost.
The input left to count consists of connected graphs with two kinds of
gaps and a local equality from the
[flow bound](flows-on-the-gaps-of-three-site-runs-in-the-mother.md).
There is no assumption of planarity for those input graphs.

## Packet and gap permutations

Use \(m\) packets \(S_i,A_i,B_i,C_i\), with packet successor \(h\) a full
cycle. Let \(t\) be the full site successor, taking \(C_i\) to \(S_{hi}\).
Write \(\widehat H\) for a permutation fixing the \(S\)'s and acting by
\(H\) on the remaining \(3m\) sites. The ordinary test requires
\[
 c(t^{-1}\widehat H)+m+c(H)+c(t\widehat Ht^{-2}\widehat H)=4m+2
 \quad\text{and}\quad
 u_i+u_{ti}=u_{\widehat H i}\ \Longrightarrow\ u=0
 \quad\text{over }\mathbb F_2.                                  \tag{1}
\]
Only the binary relaxation of the group condition is needed. Extra fixed
sites of \(H\) are harmless. Permutations act right to left.

On the active symbols put
\[
 L=\prod_i(A_i\,B_i\,C_i),\qquad J=\prod_i(A_i\,B_i),\qquad
 r=L^{-1}H.
\]
Write \(\rho\) for the first return of \(r\) to the \(C\)'s on their
packet indices, \(g\) for the number of \(r\)-cycles missing \(C\), and
\[
 U=\rho_C^{-1}r,\qquad R=h^{-1}\rho.
\]
Here and below a subscript such as \(C\) means to act just on that
family, using packet indices. There is one cycle of \(U\) beginning at
each \(C_i\), followed by the word of \(A,B\) symbols up to the next
\(C\) in \(r\). Call this a marked gap. The \(g\) other cycles of \(U\)
are internal cyclic gaps. A marked gap can be empty after its marker.

The binary condition rules out an internal gap using just one letter
type. To see this, the row at \(S_i\) forces \(u_{A_i}=0\). Write
\(x_i=u_{B_i},\ y_i=u_{C_i}\). The row at \(C_i\) determines the
private variable \(u_{S_{hi}}\). The remaining square system is
\[
 x_i=z(rA_i),\qquad y_i+x_i=z(rB_i),\qquad
 z(A_i)=x_i,\quad z(B_i)=y_i,\quad z(C_i)=0.
\]
An all-\(A\) cycle gives a row dependence by summing its first equations.
An all-\(B\) cycle gives a null vector by setting just its \(y\)'s to one.

The gap graph \(\Gamma\) has these \(m+g\) gaps as vertices. Its \(m\)
edges pair \(A_i\) with \(B_i\). Keep the order and letter types in
each gap and distinguish marked gaps from internal gaps. Forget the
association of \(C_i\) with the edge indexed by \(i\), as well as the
packet order and \(\rho\). The components are the joint orbits of
\(U,J\). Write \(K=o(U,J)\).

## The two return counts

For \(U_A,U_B\) take the first returns of \(U\) to \(A,C\) and \(B,C\)
respectively, fixing the omitted letters. Put
\[
 V=U_AU_B,\qquad Z_i=U_B^{-1}C_i,\qquad
 G=L^{-1}\rho_C V R_Z.
\]
In a marked gap \(V\) puts all the \(B\)'s first and then all the
\(A\)'s, preserving each internal order. In an internal gap it gives
the two separate cycles. The site \(Z_i\) is the last \(B\) of its gap,
or \(C_i\) if there is no \(B\). Then
\[
 c(t^{-1}\widehat H)=g+c(R),\qquad
 c(t\widehat Ht^{-2}\widehat H)=c(G).                              \tag{2}
\]

For the first identity suppress the \(S\)'s. The permutation follows
\(r\), replacing an output \(C_i\) by \(C_{h^{-1}i}\). Thus the return
on \(C\) is \(R\) and the internal cycles contribute \(g\).

For the second identity use
\(t^{-1}(t^2\widehat Ht^{-2})\widehat H\). Keep the active letters
in two copies, the original at their own sites and a primed copy at
the translates by \(t^2\). Each uses the permutation \(H\) on its
own names. Read the sites backwards around \(t\), taking an original
letter before a primed one at a tie. The desired circuit count is
obtained by applying the appropriate copy of \(H\), then taking the
next letter in this reading order. Indeed at a tied site the original
operation is immediately followed by the translated one, and a skip
of sites without an operation follows \(t^{-1}\). No circuit avoids
all letters.

The backward order consists of blocks
\[
 C'_i,\ B'_i,\ C_i,\ A'_i,\ B_i,\ A_i
\]
with next block indexed by \(h^{-1}i\). For clarity the following
table gives the next letter by the output of \(r\), since \(H=Lr\).

| Output of the copy of \(r\) | Next letter |
| --- | --- |
| \(A_i\) | \(A_i\) |
| \(B_i\) | \(A'_i\) |
| \(C_i\) | \(C'_{h^{-1}i}\) |
| \(A'_i\) | \(C_i\) |
| \(B'_i\) | \(B'_i\) |
| \(C'_i\) | \(B_i\) |

Keep just \(A'_i,B_i,C_i\), identifying \(A'_i\) with \(A_i\)
after taking the first return. No circuit is lost, since a circuit
on omitted sites would require an all-\(A\) or all-\(B\) internal
cycle. From an original retained site the table skips original
\(A\)'s, taking the next \(B_j\) to \(A'_j\). At the end of the
\(B\)-part of gap \(i\), it instead jumps via \(C'_{Ri}\) to the
translated \(A\)-part of gap \(Ri\). In the translated copy it skips
\(B\)'s, taking the next \(A'_j\) to \(C_j\), or a closing
\(C'_j\) to \(B_j\). This is precisely \(L^{-1}\rho_C V R_Z\),
including the separate returns on internal gaps.

## Removing the packet names

Denote first return to \(A,C\) by square brackets. Define
\[
 \begin{aligned}
 P&=[H], & k&=c(H)-c(P),\\
 Q''&=U^{-1}J U_A J U_B J, & Q'&=[Q''],\qquad j=c(Q'),\\
 F&=[J R_Z J], & u&=o(P,Q',F).
 \end{aligned}
\]
In particular \(F\) acts by \(R\) on the \(J Z_i\)'s. The permutation
\(Q''\) is intrinsic to \(\Gamma\), as is \(Q'\). The identities are
\[
 c(Q'')=j+k,\qquad c(G)=c(P Q' F),\qquad c(F)=m+c(R).             \tag{3}
\]

Indeed \(J G J=L\rho_C (J U_A J)(J U_B J)J R_Z J\). The last two
parenthesized or conjugated factors \(J U_B J\) and \(J R_Z J\)
fix the \(B\)'s, so they pass to the right of the first return.
For \(D=\prod_i(A_i\,C_i)\), the first return of
\(L\rho_C J U_A J\) is \(\rho_A D U_A\) on \(A,C\). From \(A_i\)
one first steps to \(B_i\) and then uses the \(A_i\)-arrow of \(U_A\).
From \(C_i\) one uses its \(U_A\)-arrow immediately. Outputs \(A_l,C_l\)
of that arrow become \(C_l,A_{\rho l}\) respectively. In particular
there is no \(B\)-only circuit in \(JGJ\). Thus
\[
 [JGJ]=N F,\qquad N=\rho_A D U_A J U_B J
\]
where \(N\) can also be regarded as fixing the \(B\)'s. On all sites
\(H^{-1}N=Q''\) by \(L^{-1}\rho_A=\rho_C L^{-1}\) and \(L^{-1}D=J\).
Consequently \(Q'=P^{-1}N\) on \(A,C\). The cycles of \(Q''\)
missing \(A,C\) are exactly the reversed cycles of \(H\) supported on
\(B\), giving (3).

## The incidence tree

By the [local flow inequality](flows-on-the-gaps-of-three-site-runs-in-the-mother.md),
\[
 j+k\le 2K-g.                                                     \tag{4}
\]
The permutation Euler inequality for the triple \(P,Q',F\) on \(2m\)
sites, using (1)–(3), reads
\[
 4m+2+j-k-g=c(P)+c(Q')+c(F)+c(PQ'F)\le4m+2u.                     \tag{5}
\]
Build a bipartite graph of the \(K\) gap components and the \(u\)
joint orbits of that triple. A cycle of \(Q'\) gives one edge between
its two containing nodes. The \(B\)-only cycles counted by \(k\) do
not give edges.

This incidence graph is connected. For a direct check, the computation
of \(P\) from a site of \(A,C\) first follows \(U\). Each time the
output is \(A_j\) it continues from \(B_j\), within the same gap
component. An output \(B_j\) ends the computation at \(C_j\), and an
output \(C_i\) ends it at \(A_{\rho i}\). Each exit is used once.
Indeed these paths are just the first returns for \(H\), and their
discarded cycles have no exits. It follows that the incidence
components identify the edge of label \(j\) with the marker \(C_j\),
and identify \(C_i\) with the edge of label \(\rho i\). The action of
\(F\) also identifies the markers under \(R\), since \(JZ_i\) lies
in the gap component of \(C_i\). Hence the equivalence includes the
full cycle \(h=\rho R^{-1}\), and all nodes are reached.

There are \(j\) edges. Combining connectivity with (4) and (5) gives
\[
 j+1\ \ge\ K+u\ \ge\
 \frac{j+k+g}{2}+\frac{2+j-k-g}{2}=j+1 .
\]
The graph is a tree. Both inequalities are equalities, including the
local flow bound on **each** gap component and the Euler inequality on
each joint orbit of the triple.

## Coding the assemblies

A transitive triple attaining Euler equality has an exponential
description count in its number of sites. One direct code uses a
rotation system with a vertex for every cycle of each permutation, and
a vertex for every site. Join a site to its three cycle vertices.
The rotations there are the corresponding permutations, and the
common cyclic order at sites reads the factors of \(P Q' F\) from
right to left. The circuits are counted by \(c(P Q' F)\) on the
orbit. Euler equality gives a plane rotation. A rooted spanning tree,
the positions of the other half-edges in its contour, and a noncrossing
matching of those half-edges give a linear bit description, including
the vertex types.

Root the incidence tree and supply the node descriptions in traversal
order. A gap node needs just its intrinsic graph up to renaming, with
the prescribed orders and marks. At each node the available attachment
positions are exactly the \(Q'\)-cycles. Choose a canonical representative
of the node data, mark its parent position if present, and order the
child slots by any deterministic order of the other cycles. Each
identification of cycles of length \(l\) costs at most \(l\) choices,
since it commutes with the successor on the cycle. All phases and tree
information take \(O(m)\) bits.

This identifies \(P,Q',F\) with the abstract \(A,C\)-sites of the
gap inputs. The first-return paths just used in the connectivity proof
recover the missing associations. At an exit \(B_j\), the output of
\(P\) specifies its marker \(C_j\). At an exit \(C_i\), the output
specifies the edge of label \(\rho i\). Thus the packet associations
and \(\rho\) are recovered, even when some gaps are empty. The restriction
of \(F\) to the known \(J Z_i\)'s recovers \(R\), hence \(h\). This
recovers \(H\), the numerical list after choosing an origin, and all
packet roles. A run of consecutive fixed separators, if needed, may
instead be handled by the original order bound.

In particular, if \(D_s\) counts the possible connected intrinsic
components of \(s\) symbols, including the marker of each marked gap,
the full count at packet size \(m\) is bounded by
\[
 \exp(O(m))
 \sum_{\substack{s_1+\cdots+s_b=3m\\ s_i\ge1}}
 \prod_{i=1}^{b} D_{s_i}.
\]
The order of the components in this sum matters. A bound exponential
in \(s\) on the connected local data would therefore give the
exponential bound for the ordinary list.

## Replacing every marker by a private pair

The bound above can count just **internal** components, at the cost of
one extra edge per marker. This substitution preserves the full local
group. For this assertion write the local equations multiplicatively
as \(x_i=z(rA_i)\) and \(y_i x_i=z(rB_i)\) with \(z(C_i)=1\).
At a marked gap, a step to its end means a step to a symbol of value
one, so these equations can use \(U\) in place of \(r\).

For each marker \(C_i\) introduce a distinct new edge \(d_i\), and
make the substitution inside its cyclic word
\[
                          C_i\longmapsto B_{d_i}\,A_{d_i}.
\]
Call the new all-internal rotation \(W\). Write \(J_*\) for the
involution swapping the two letters of every edge, including the new
edges. At the new pair the equations are
\[
 y_{d_i}x_{d_i}=x_{d_i},\qquad
 x_{d_i}=z(W A_{d_i}).
\]
The first gives \(y_{d_i}=1\), and the second determines \(x_{d_i}\).
All old occurrences stepping to the marker now step to \(B_{d_i}\),
so no old equation changes after these eliminations. For an empty
marked gap, \(W A_{d_i}=B_{d_i}\), and both new variables are one.
The argument is reversible and works over arbitrary groups.

Here are the circuit details. Identify each old \(C_i\) with the new
\(A_{d_i}\), keeping the old \(A\)'s. On this enlarged set of
\(A\)'s let \(\alpha,\beta\) be first returns of \(W\) to each
letter type, identifying the \(B\)-indices with the \(A\)-indices.
Let \(a\) be the first return of \(J_* W\) to the \(A\)'s. Then
\[
 \alpha\beta=U_A J U_B J\big|_{A,C},\qquad
 a=[J U],\qquad a^{-1}\alpha\beta=Q'.                             \tag{6}
\]
Indeed deleting all \(B\)'s leaves the old \(U_A\) order, and
deleting all \(A\)'s leaves the old \(U_B\) order. For the return of
\(J_*W\), the old arrows of \(JU\) on the identified sites and the
old \(B\)'s are unchanged. An arrival at \(B_{d_i}\) under \(W\)
goes to \(A_{d_i}\) under \(J_*W\), and each \(B_{d_i}\) is itself
a fixed point of \(J_*W\). This proves the second identity and adds
one hidden cycle per marker. Finally \(Q''=(J U)^{-1}U_A J U_B J\)
and its right factor fixes the old \(B\)'s, proving the third identity.

For a connected component with \(e\) edges, \(v\) gaps and \(b\)
markers, the new counts are \(e+b\) edges, \(v\) gaps, and \(b\)
additional hidden circuits. The total circuit count therefore equals
\(e+b-v+2\) precisely when it formerly equaled \(e-v+2\).
Connectivity is unchanged, since the new edges are loops at their
respective gaps. In particular an isolated empty marked gap gives the
single cyclic word \((B_d\,A_d)\), with one visible circuit and one
hidden circuit. Mark the private edges by one bit per edge. Replacing
each marked consecutive pair by a marker recovers the original component
up to renaming. Thus passing to all-internal components costs only an
exponential factor in the counts and a linear increase in size.

[Checks of the returns, the incidence tree and reconstruction](verify_gap_assembly.py)
