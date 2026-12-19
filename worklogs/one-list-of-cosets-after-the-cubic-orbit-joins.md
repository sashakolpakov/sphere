# One list of cosets after the cubic orbit joins

Use the [three-bijection reduction](three-matched-returns-determine-the-universal-cubic-extension.md)
and its notation for the thirty roles, the unmodified $K,Y,Z,J,W$
and their primed versions after insertion. Fix $Y',Z'$ and the
exponential record of the three intermediate permutations, fresh
names and roles. For actual lifts of the flag action just **one**
of the three bijections suffices, and its restriction to a tree
is already known. This uses the factor relations in the original
mother
$$
  \Gamma=\langle a,b,t\mid a^3=b^3=(ab)^2=t^2=(at)^2=1\rangle
          = A_4*_{C_3}S_3.
$$
The other two bijections are forced even without comparing two
binary matrices. This stronger conclusion uses the specified
substitution for both candidates. Products act rightmost first.

## Reading the factors

Number the white flags by the rank-zero matching from the black
flags. On the black numbers write $v,1,u,a$ for the four
black-to-white matchings of ranks $3,0,2,1$ in that order. Thus
$u=ab$, $v=at$ in the mother, with $u^2=v^2=1$.
The common factor $\langle a\rangle$ has $4N$ orbits of
length three. A role $r$ in a path of the substitution carries
the index of its black source, denoted by $r(k)$. For the
white connector use the white number. In this section the
letters in the following table denote **steps in traversal
order**. Put $z=Z^{-1}$ in the table.

| Start and finish | Steps | Induced permutation of $k$ |
|---|---|---|
| 7 | $Y Z Y Z$ | $v$ |
| 7 | $Z Y Z Y Z Y$ | $a$ |
| 19 | $Z Y Z Y z Y Z$ | $u$ |
| 19 | $Y z Y Z Y z$ | $a$ |

For example the first walk goes through roles $10,4,1,7$.
In the third walk they are $24,8,11,28,16,13,19$.
The table is direct substitution in $Y=CBC^{-1}, Z=BCB$.
Also
$$
 \begin{aligned}
 J(7(k))&=19(k), & W^3(7(k))&=7(ak), & W^3(19(k))&=19(a^{-1}k),\\
 W(19(k))&=8(k), & K(8(k))&=10(k), & Y(10(k))&=7(k).
 \end{aligned}
$$
Hence the correspondence of the two lists of roles $7,19$
is precisely the old reversed identification of types 6 and 7,
whose cycles have length nine. It aligns the two $a$ actions
and therefore exhibits $a,u,v$ on **one** set of black indices.
Recover $b=a^{-1}u$ and $t=a^{-1}v$ there.

## Which entries are left

The first coefficient action contains separate orbits labelled
$\mathsf A,\mathsf C,\mathsf{AB},\mathsf{CD},\mathsf{BD}$
as in the [two-tree calculation](universality-of-the-pure-twisted-square-in-the-flag-mother.md#realizing-both-trees-in-the-permutation-table).
Here $\mathsf A$ is an $A_4$ packet and $\mathsf C$ an $S_3$
packet. Each of the $4N$ common $C_3$ orbits is an incidence
between them. The chosen $\mathsf{AC}$ tree on $N+2N$
packets has $3N-1$ incidences. Each carries an insertion
at role 8. Its recovered arrow $8(k)\mapsto10(k)$ together
with the last line of the display identifies $7(k)$ with
$19(k)$, hence all three indices of that incidence. Thus a
bijection on just $N+1$ remaining orbits, with three phases per
entry, finishes the correspondence. It can be specified by an
element of $C_3\wr S_{N+1}$ in fixed lists.

To check uniqueness on all names, rebuild the two old
permutations from the recovered four matchings. Their numerical
identification on the $\mathsf A,\mathsf C$ orbits is forced
by the known names of roles 19 and 7 and propagation under
$Y,Z$. Every remaining orbit is joined to one already identified
by a recorded insertion arrow as follows.

* Role 23 goes from $\mathsf C$ to each $\mathsf{AB}$.
* Role 11 goes from $\mathsf A$ to each $\mathsf{CD}$.
* Role 5 goes from $\mathsf{CD}$ to the tree $\mathsf{BD}$
  labels. Role 26 goes from each other $\mathsf{BD}$ to
  $\mathsf A$.

In the last case propagate backwards using the rebuilt $K^{-1}$.
One identified name determines the whole coefficient orbit.
This recovers $K$ everywhere, and $K'=Ks$ for the recorded
insertion involution $s$.

In particular at fixed records and phases the triple inventory
injects into $S_{N+1}$. Counting the feasible permutations
here is equivalent up to exponential factors to the original
growth problem, by the [two inequalities for that inventory](three-matched-returns-determine-the-universal-cubic-extension.md#bounds-on-the-maximum-fibre).
The reduction explains exactly which centralizer of the common
factor is still present. The unrestricted cardinality of that
centralizer alone gives no exponential estimate.

[Checks of the words and reconstruction on renamed flags](verify_one_list_of_cosets.py)
