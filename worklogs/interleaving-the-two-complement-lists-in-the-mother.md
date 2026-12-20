# Interleaving the two lists of the six-return mother

Use rightmost-first products and forward cyclic words. Write
$|X|=m-c(X)$ and $X\le Y$ when $|X|+|X^{-1}Y|=|Y|$ on $m$ slots.
Let $S$ be the successor of $0,\ldots,m-1$ cyclically. Take
$$
 P,P'\le S,\qquad D\le P^{-1}S,\qquad D'\le(P')^{-1}S .
$$
For a registration $\lambda P'=P\lambda$, give each $P$ cycle one
generator $s_i=s_{Pi}$. Test triviality of
$$
 W(\lambda;s)=W(\lambda D'D^{-1};s)=1,                           \tag{1}
$$
where $W$ reads all cycle products. This is the conjugator case of
[two independent complements](two-independent-complements-in-the-six-return-mother.md).
For a **one-list** test omit the second list. Call a registration
passing if the group is trivial.

## Doubling and its inverse

On $2m$ slots put $e_i=2i$, $o_i=2i+1$, and let $\widetilde S$ be
the successor. Set
$$
 \widetilde P e_i=o_{D^{-1}i},\qquad
 \widetilde P o_i=e_{PDi},                                       \tag{2}
$$
and likewise for the primed data. The square on even slots is $P$,
so each cycle doubles. The two restrictions of
$\widetilde P^{-1}\widetilde S$ are $D,D^{-1}P^{-1}S$. Hence
$$
 |\widetilde P|+|\widetilde P^{-1}\widetilde S|
   =m+|P|+|D|+|D^{-1}P^{-1}S|\ge2m-1 .
$$
Equality holds exactly for the two indicated prefix conditions on
$P,D$, by the triangle inequality. Conversely every oriented
noncrossing partition into even-sized cycles alternates parity on
each cycle. Indeed the open arc between consecutive slots of a cycle
is a union of entire other cycles. Thus it has the form (2), uniquely
with $P=\widetilde P^2|_e$ and $D=(\widetilde P^{-1}\widetilde S)|_e$,
identifying $e_i$ with $i$. This includes all partitions into
$2d$-blocks when the undoubled cycles have size $d$.

Lift the registration by
$$
 \widetilde\lambda e_i=e_{\lambda i},\qquad
 \widetilde\lambda o_i=o_{D^{-1}\lambda D'i}.                     \tag{3}
$$
These are exactly the parity-preserving registrations. Indeed
conjugacy on even slots forces the odd formula, and conjugacy of the
squares on even slots is precisely $\lambda P'=P\lambda$. Give
$e_i$ the letter $s_i$ and $o_i$ the letter $s_{Di}$. These are
exactly the generators for cycles of $\widetilde P$. Reading the
even cycles of $\widetilde\lambda$ gives the first list in (1).
Renaming $o_i$ by $Di$ gives the second list. The entire one-list
presentation agrees, including cyclic orders and multiplicities.

A passing one-list registration here always preserves parity. More
generally suppose both partitions advance slot residues modulo $a$
by one. Then $\rho(\lambda i)-\rho(i)$, for $\rho(i)=i\bmod a$,
is constant along each $P'$ cycle. Assign this difference to the
generator of the $P$ cycle containing $\lambda i$. Each cyclic word
for $\lambda$ has sum zero in $\mathbb Z/a$ by telescoping, so a
nonzero difference rules out a pass. The argument works for (1)
as well when $D,D'$ preserve residues. At the slot
$\lambda D'D^{-1}i$ the assigned value is
$\rho(\lambda D'D^{-1}i)-\rho(i)$, again telescoping around the
cycle. For uniform $d$-blocks take $a=d$. The same open-arc argument
gives advancement by one. Each complement preserves residues, since
it is a prefix of a residue-preserving permutation and a prefix only
splits cycles. The latter follows by reversing a shortest
transposition factorization.

Consequently (2) and (3) give a bijection of passes between the
one-list $2d$-block problem and the two-list $d$-block problem.
The data correspond independently of the registration. Even in
mixed sizes the inverse applies whenever all doubled cycles are even.

## Two matchings already contain the unrestricted problem

Fix two oriented noncrossing triple partitions $X,X'$ on $3k$ slots,
and use the one-list test on $\sigma X'=X\sigma$. Double just the
slots $3i$ by putting an additional slot immediately after each, in
the same block, in both partitions. This replaces the three residues
in order by $0,0^+,1,2$ and gives two oriented noncrossing partitions
into quadruples. Every triple has one occurrence of each old residue.
Every passing $\sigma$ preserves the old residues, so extends by
mapping the added copies just as their originals. It conjugates the
new partitions and retains every old word while duplicating exactly
the words on residue zero. Conversely every passing registration of
these quadruples preserves residues modulo four, hence maps copies
as their originals by conjugacy. Deleting the copies restores a
passing triple registration. Thus the stocks agree exactly.

Apply the inverse of (2) and (3) to these quadruples. This gives
two fixed noncrossing perfect matchings $P,P'$ on $2k$ slots and
fixed complements $D,D'$. Each passing triple registration is
recovered from its image $\lambda$ via (3) followed by deletion.
Let $b_k$ be the maximum number passing (1) for any such matching
pair and independent complements on $2k$ slots. Equation (2) of
[two independent complements](two-independent-complements-in-the-six-return-mother.md)
at $m=2k$ gives
$$
              b_k\le 288k\, S_{12k}.                              \tag{4}
$$
One can also transfer directly at $m=4k$ using the doubled
partitions and both complements equal to one, repeating the same
one-list test. This gives $b_k\le576k\,S_{24k}$.

For the converse use the reduced-table argument in
[unique continuation](unique-continuation-on-reachable-lists-in-the-mother.md#the-point-stabilizer).
Up to an exponential factor it suffices to count fourth matchings
on fixed connected plane three-matching anchors with $k\le12N$
sites per sign. For each anchor
[two noncrossing triple partitions](two-noncrossing-triple-partitions.md)
injects these successes into the one-list test with fixed $X$.
The other triple partition $X'$ ranges over at most
$\binom{3k}{k}/(2k+1)$ choices. Applying the injection above for
each fixed pair and absorbing this exponential factor gives
$$
              S_N\le C^N\max_{1\le k\le12N} b_k .                 \tag{5}
$$
Thus unbounded $\log b_k/k$ suffices and is necessary. In particular
only two residues are needed in (1). The second list incorporates
the additional choices in the four-residue problem.

[Checks of the inverse, ordered words and duplicate-slot injection](verify_residue_complements.py)
