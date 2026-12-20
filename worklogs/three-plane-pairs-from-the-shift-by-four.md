# Three plane pairs from the shift by four

Use the [fixed noncrossing involution test](one-fixed-noncrossing-involution-and-one-free-matching-in-the-mother.md)
in the mother $F(t,p,q)$. Permutations act rightmost first.
Write $c(A)$ for the cycle count and $o(A,B)$ for the joint orbit count.
A plane pair on $d$ sites satisfies
$$
              c(A)+c(B)+c(A^{-1}B)=d+2o(A,B).
$$
The left side never exceeds the right side by the permutation Euler
inequality. For a matching $D$ on $2n$ sites in full order $U$,
noncrossing is equivalent to $c(UD)=n+1$.

Fix two noncrossing perfect matchings $F,G$ on these sites.
Vary a perfect matching $D$ freely and use $x_{Dt}=x_t^{-1}$,
one generator per pair. Impose

* the word of the $x_t$ around every cycle of $UD$,
* for $E=F,G$, the word of the $x_t$ starting at an arbitrary site
  in each $\langle E,D\rangle$ orbit and successively applying $ED$
  until return.

The other half of an alternating orbit gives the inverse word up to
cyclic shift. Write $M_n$ for the number of $D$ giving the trivial
group at fixed $U,F,G$. Then
$$
                          M_n\le 96 S_{64n+4}.                    \tag{1}
$$
Even full binary rank alone forces $UF,UG,UD$ to be pairwise plane
and $D$ to exchange the two parities of the order $U$.

## Four residues

Use $8n$ positions in groups of four, with the groups listed in
**reverse** $U$ order. The unknown matching $\lambda$ acts in
the four residues by $F,D,G,F$, respectively. For the fixed
noncrossing involution $J$ use
$$
           T_i\longleftrightarrow B_{i+4}\qquad(1\le i\le 8n-4).
$$
Pair the last four top slots consecutively in two pairs and the
first four bottom slots likewise. In the prescribed contour the
through pairs are nested and each cap is adjacent.

Temporarily continue the shift cyclically instead of using the caps.
In a residue with matching $E$, starting at top site $t$, the first
step reads its letter and lands at bottom site $Et$. The turn takes
it to top site $UEt$ since the groups are reversed. Thus the
relations before capping are the cycle words of $UE$. For each
residue one turn wraps. Replacing the wrapping turns by the caps
joins the affected circuits in residues 1 and 2 and likewise in
3 and 4. In each joined word the two old words occur consecutively,
up to cyclic starts and possibly reversal with inversion.

In a noncrossing residue the words **other than** the affected one
already kill all its letters. Indeed the $UE$ cycles are vertices of
a connected graph with edges $\{t,Et\}$, connected since $UE,E$
generate $U$. It has $n+1$ vertices and $n$ edges. Delete leaves
toward the affected vertex, killing the one remaining letter at
each leaf. Thus after eliminating the three noncrossing residues
the joined word of 1 and 2 restores the one missing $UD$ relation.

In the second system, consecutive residues compare their matchings.
Starting on the residue 2 side of a gap to a neighbouring residue
with matching $E$, the two matching steps read $x_t$ and the unit,
then return to the same side at $EDt$. All these comparison circuits
are closed. The exceptional path lies at the gap from residue 4 to
residue 1, which has no surviving letters. This proves the asserted
presentation. Reading residue 2 recovers $D$, so the fixed-matching
bound at $4n$ pairs gives (1).

## What the binary rows force

Use the $n$-dimensional space over $\mathbb F_2$ on the pairs of
$D$, viewing a vector as a function on sites constant on each pair.
Let $B$ be the span of the $UD$ rows and $V_E$ the span of the
comparison rows with $E$. Then
$$
 \dim B=c(UD)-1= n-2h,\qquad \dim V_E=o(E,D).
$$
Indeed $V_E$ consists of the functions constant on the joint
orbits. For $B$, take functions $a$ constant on $UD$ and form
$z_t=a_t+a_{Ut}$. These give the row combinations because
$a_{Ut}=a_{Dt}$. The kernel consists of constants. The integer
$h=(n+1-c(UD))/2$ is nonnegative by the cycle inequality and parity.

For noncrossing $E$, **all** $E$-constant functions arise by
the same difference formula from functions constant on $UE$,
by the dimension $c(UE)-1=n$. Two primitives of the same function
differ by a constant. Hence
$$
 \dim(B\cap V_E)=o(UE,UD)-1,\qquad
 \dim((V_E+B)/B)=o(E,D)-o(UE,UD)+1\le h.                        \tag{2}
$$
The inequality is exactly Euler for $UE,UD$, since
$c(ED)=2o(E,D)$. To attain full rank the two images modulo $B$
must therefore be complementary of dimension $h$ each. Both pairs
are plane. Applying (2) with $D=G,E=F$ gives the third plane pair
already from noncrossing.

The all-ones function belongs to both comparison spaces, so
complementarity puts it in $B$. Its primitive alternates along
$U$ and is constant on $UD$. Thus $D$ exchanges parities.

## Two arbitrary prefixes

Write $U=(O_1,E_1,\ldots,O_n,E_n)$ and $S=(1,\ldots,n)$.
All three matchings exchange parities. Write
$$
       D O_i=E_{p i},\qquad F O_i=E_{f i},\qquad G O_i=E_{g i}.
$$
Thus $A=f^{-1}, C=g^{-1}$ are arbitrary prefixes of $S$,
meaning $c(A)+c(S A^{-1})=n+1$ and likewise for $C$.
With letters $x_{O_i}$ the exact positive cycle lists are
$$
                     W(p),\quad W(Sp),\quad W(Ap),\quad W(Cp).
$$
Indeed $UD$ acts by $Sp$ on odd sites and $p^{-1}$ on even
sites, where the letters are inverses. Inverting the even words
gives $W(p)$. The other lists start on odd sites in the two
comparison systems. The
[complementary prefix case](all-four-positive-systems-in-one-alternating-leaf-commutator.md)
uses $C=S A^{-1}$. Here $A,C$ can be fixed independently, recovering the
[existing four-list criterion](four-positive-lists-and-their-transpose-in-the-mother.md)
from a single specified choice of $J$. The
[cyclic relabelling reduction](exact-clock-orbits-of-the-three-involution-mother.md)
shows why even the complementary subclass suffices for the
unrestricted growth question.

[Checks of the capped shift, the group words and the binary dimensions](verify_shift_four_plane_pairs.py)
