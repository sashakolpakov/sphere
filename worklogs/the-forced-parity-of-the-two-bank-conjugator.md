# The bank exchange forces a parity and gives the full four lists

Use the two-bank test with $Tq$ involutory and notation (1)–(3)
of [the bank-exchange reduction](the-two-banks-with-an-involutory-final-return.md). In
particular, $P$ is a full cycle on $2m$ sites, $W=VU$,
$F=U^{-1}EU$, $W F=P^{-1}$, and $B=W^{-1}U$.
Colour the sites alternately around $P$.

**If the binary abelianization of $J$ vanishes, both $U$ and $V$
preserve the colours individually.** This removes a choice of
sign at each pair of the conjugator. It also gives an exact
equivalence with the four positive lists at a full square,
including their unrestricted sphere lower bound.

## A left kernel determined by the second orbit partition

Work first over a field on which the relation matrix of $J$
has full generator rank. The proof of (1) uses only that rank,
so its conclusions apply here. Regard (3) as an $m$ by
$m+1-o$ matrix by pinning as there and choosing one orientation
for each $F$ pair. Its rank is $m+1-o$ by (3), so its left
kernel has dimension $o-1$.

Take any function $h$ on the $o$ joint orbits of
$U,F B F$. There are $o$ since conjugation by $U$ sends
$F B F$ to $E V^{-1} E$. Define $s_i=h(i)-h(Fi)$, so
$s_{F i}=-s_i$. Then $s$, restricted to the chosen
representatives, belongs to the left kernel. Indeed, pairing it
with the rows of (3), up to an overall sign, gives
$$
                    \sum_i s_i(z_{[i]}-z_{[Ui]}).
$$
The terms in $h(i)$ cancel since $h$ is constant on $U$
cycles. Those in $h(Fi)$ cancel because $h\circ F$ is
constant on $B$ cycles and $[Bi]=[Ui]$. The kernel of
$h\mapsto s$ is exactly the constants. A function also
invariant under $F$ is constant under $B$ and $U$, thus
under $W$ and $WF=P^{-1}$. The displayed description
therefore accounts for the entire left kernel.

In characteristic two the all-ones vector on pairs always lies
in that left kernel, since summing the equations in (3) uses
all $2m$ sites on each side. Thus $h(Fi)=1+h(i)$ for some
$h$ over $\mathbb F_2$. Since $h\circ F$ is constant under
$B$, so is $h$ itself. It is therefore invariant under $W$
and alternates under $P$. This is exactly the claimed colouring
and proves the assertion for $U$ and $V=WU^{-1}$.

## Reading the four lists

Let $D$ be the numerical cycle on $m$ sites. Number the two
colours $a_i,b_i$ with $P a_i=b_i$, $P b_i=a_{D i}$.
Each noncrossing perfect matching on $P$ exchanges the colours,
since the inside of every chord contains an even number of
sites. Thus write
$$
             F a_i=b_{f i},\qquad E a_i=b_{g i}.
$$
The two prefix conditions are precisely
$$
           c(f)+c(Df)=c(g)+c(Dg)=m+1 .
$$
Indeed $P^{-1}F$ restricts to $f$ and $D^{-1}f^{-1}$,
and the same calculation holds for $E$. Set
$$
                  R_0=f^{-1},\qquad T_0=Dg .
$$
These range independently over all prefixes of $D$.

After naming $U a_i=a_{X i}$, the conjugation $UF=EU$
forces $U b_i=b_{g X f^{-1}i}$. Use one letter per
$F$ pair, with $a_i,b_{f i}$ assigned the same letter.
The two lists of (2) on the $a$ sites are $\mathcal W(X)$
and $\mathcal W(f^{-1}X)$. On the $b$ sites, with the
indices transported across $F$, they are
$\mathcal W(f^{-1}g X)$ and $\mathcal W(D g X)$,
respectively. Thus the exact presentation is
$$
  \mathcal W(X),\quad\mathcal W(R_0 X),\quad
  \mathcal W(T_0 X),\quad
  \mathcal W(R_0 D^{-1} T_0 X).
$$
This is the [four-list test at one full square](the-cubic-mother-at-six-tetrahedra-per-sheet.md#one-full-square-and-two-independent-prefixes).
Conversely, any two prefixes and arbitrary $X$ define $F,E,U$
as above, then $V=P^{-1}U^{-1}E$. The proof of (2) applies
without a rank hypothesis and gives the same group. Hence for
fixed numerical $P$, counting all named $E,U$ with trivial
$J$ gives exactly the unrestricted four-list count $L_m$,
without an additional multiplicity factor. At fixed $E$, just
$T_0$ is fixed. For $E a_i=b_i$ one has $T_0=D$ and the
fourth list repeats the second.

[Checks of the left kernel and the four-list correspondence](verify_bank_parity.py)
compare the kernel over two fields through $m=3$. All 4,863
four-list inputs through $m=4$ are expanded and read back,
including a direct comparison with the original cycle rows
over the binary field through $m=3$.

## Two first returns in the unrestricted count

Write $R=R_0$, $T=T_0$ and $Y=R D^{-1} T X$. For a permutation $Z$
write $a(Z)$ for its number of nonsingleton cycles and
$J(Z,S)$ for its first return to $S$. Even for the binary rank
test, the following two lists and at most $m$ bits recover $X$
at fixed $D,R,T$.
$$
 J(X,\operatorname{supp} R),\qquad
 J(Y,\operatorname{supp}(R D^{-1})).
$$
Indeed on the $a$ sites $W$ acts by $f=R^{-1}$. Transport the
$b$ indices across $F$ as above. There $W$ acts by
$f^{-1}D^{-1}=R D^{-1}$ and $U$ acts by $Y$. Hence these are
precisely the two restrictions of the first return off the leaves.
In the [leaf reconstruction](recovering-the-conjugator-from-first-returns-off-the-leaves.md)
one bit orders each output pair. At binary nullity zero the final
square root has no cycles, so every pair is recovered. The case
$m=1$ is immediate.

The number of $X$ passing the binary test at the fixed data is
therefore bounded by
$$
   K^m\min\left\{
    a(R)!\,a(R D^{-1})!,\
    a(T)!\,a(T D^{-1})!
   \right\}.                                                     \tag{4}
$$
For the first product use the plane-pair recording on the two
colours separately at the last step of the leaf reconstruction.
For the second invert all four word permutations and conjugate
them simultaneously by $X$. This preserves rank and gives the
same test with
$$
        (D,R,T,X)\longmapsto(D^{-1},T^{-1},R^{-1},X^{-1})
$$
after exchanging the middle two lists. In particular the fourth
permutation becomes $T^{-1} D R^{-1} X^{-1}$.
Since $T^{-1}D$ and $T D^{-1}$ have the same cycle lengths,
this proves (4).
