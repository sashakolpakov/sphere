# One common fixed site in the double-star test

The two involutions in the [double-star test](a-double-star-of-four-element-orbits-in-the-free-mother.md)
can each be required to have exactly one fixed site, **the same site**.
This also keeps all four triples connected. The proof uses a binary
cofactor to choose sites, then preserves the full group by substitutions.

Write permutations rightmost first. On $n\ge 1$ sites take $1,a,u,v$,
where $a$ and $D=uv^{-1}$ are involutions. Write $c(h)$ for the number
of cycles of $h$. Call a pair $(g,h)$ plane if it is transitive and
$c(g)+c(h)+c(gh^{-1})=n+2$. Use the pairs
$$
 (a,u),\quad (a,v),\quad (u,v),\quad (ua,va).                    \tag{1}
$$
Use one letter per $a$ cycle, with $z_i=z_{ai}$, one letter pinned to
one, and one relator per $D$ cycle in forward order,
$$
                         \prod_i z_i z_{v^{-1}i}^{-1}.              \tag{2}
$$
Changing the pin gives isomorphic groups. To rewrite with site $b$
pinned, replace each $z_i$ by $z_i z_b^{-1}$. This preserves every
factor in (2), and the reverse change uses the old pin.

**Normalization.** Suppose all pairs (1) are plane and the binary
abelianization of the pinned presentation vanishes. There is a table on
at most $8n-1$ sites with the same pinned group, all four pairs plane,
and $a,D$ involutions with just one fixed site each, common to both.
A six-symbol marking of the output sites recovers the input up to
renaming. In particular the hypotheses hold for the passing tables at
the start of the unrestricted recovery in the double-star proof, before
the adjustment of fixed points there.

## Two elementary operations

First, after any site $l$ insert a new site in both $u$ and $v$ and
make it fixed by $a$. It is then fixed by $D$ too. In $ua,va$ it is
inserted after $al$. All four pairs remain transitive, and the only
increases of cycle counts are one each in $a,D$, giving all four
equalities. The new word identifies the fresh letter with $z_l$.
The old occurrence using the predecessor $l$ in $v$ now uses the new
letter. Substitution restores (2). We may insert a string after $l$
in the same order in $u,v$. Call these sites dummies.

Second, take $ax=x$, $Dd=d$, allowing $x=d$, and choose
$B\in\{u,v,ua,va\}$ with $x,d$ on one cycle of $B$. Add a fresh
site $p$, initially fixed by all permutations. Put
$$
 R=(x\ p),\qquad L=(d\ p),\qquad a'=aR,
 \qquad u'=L_u u R^e,\qquad v'=L_v v R^e.                         \tag{3}
$$
Use $e=1$ for $B=u,v$ and $e=0$ for $B=ua,va$. Take
$(L_u,L_v)=(L,1)$ for $B=u,ua$ and $(1,L)$ otherwise.
Then $D'=u'(v')^{-1}=DL$, since $D$ fixes $d,p$. Each involution
has one fewer fixed site than before addition of $p$.

Here $z_p=z_x$, so the right factor $R^e$ in $v'$ has no effect
on the letter at any inverse image. Every word other than the old
singleton at $d$ survives unchanged. In the order $d,p$ the replacement
word is
$$
 \begin{cases}
 z_d z_{v^{-1}d}^{-1} z_x z_x^{-1} & L_v=1,\\
 z_d z_x^{-1} z_x z_{v^{-1}d}^{-1} & L_v=L.
 \end{cases}
$$
Thus (3) preserves the presentation by free reduction, including the
case $x=d$.

To see the cycle changes, $u'a'=L_u(ua)R^{1-e}$ and likewise for $v$.
Among the four permutations $u,v,ua,va$ only $B$ becomes $LBR$.
First $BR$ inserts $p$ after $x$. Left multiplication by $L$ splits
this cycle at the incoming arrows of $p,d$. Even when $Bx=d$ the
split is valid, leaving $p$ isolated. The other permutation on the
same side ($u,ua$ or $v,va$) only inserts $p$ before $d$. On the
opposite side one permutation inserts $p$ after $x$ and one has $p$
isolated. Thus the cycle counts of $B$ and of the permutation with
untouched old cycles and isolated $p$ increase by one. These are in
opposite rows and columns of the array
$$
                 \begin{pmatrix}u&v\\ua&va\end{pmatrix}.
$$
The counts of $a,D$ stay unchanged. This gives all equalities in (1).

In each column of the array, either entry together with $a$ generates
the same action. In each row either entry together with $D$ does too.
In each row and column choose an entry other than the split one.
Its old cycles are intact, possibly with $p$ inserted. The corresponding
involution preserves all old connections and connects $p$ to an old site
($x$ or $d$). Thus all four pairs stay transitive.

## Finding the sites by a binary cofactor

Adding the first two equalities in (1) and subtracting the last two
gives $c(a)=c(D)$. Write $f$ for the number of fixed sites of each,
so $2c(a)=n+f$. In the binary matrix with rows the $D$ cycles and
columns the $a$ cycles, row $C$ is
$$
                \sum_{i\in C}(e_{[i]_a}+e_{[v^{-1}i]_a}).
$$
All row and column sums vanish. The pin and the rank hypothesis give
rank $c(a)-1$. Its left and right kernels are therefore spanned by
the all-ones vectors. Deleting any row and any column leaves a nonsingular
minor, including the empty minor for $c(a)=1$.

Conversely, the first two plane pairs, $c(a)=c(D)$ and the binary
rank condition already imply the other two plane pairs. Summing
the rows in any orbit of $u,v$ gives zero. The same holds for any
orbit of $ua,va$, since $D=(ua)(va)^{-1}$ and the matrix can use
$av^{-1}i$ instead of $v^{-1}i$. By uniqueness of the row dependence
both pairs are transitive. Their cycle inequalities each have upper
bound $n+2$, and the sum is $2n+4$ by the first two plane equalities
and $c(a)=c(D)$. Thus both are equalities.

Choose one site $o$. Delete its row and column and take a nonzero
determinant term of the minor. This matches each remaining $a$ cycle
to one $D$ cycle with a witness
$$
          j\text{ in the }a\text{ cycle},\qquad
          i\text{ in the }D\text{ cycle},\qquad
          j=i\text{ or }j=v^{-1}i.
$$
Reinstate the deleted pair with $j=i=o$, regardless of its actual
matrix entry.

Insert one dummy $p_l$ after each original site $l$. For each matched
pair $(j,i)$ insert two further distinct dummies $q,r$ after
$v^{-1}j,v^{-1}i$, respectively, using the original indices. All
dummies for the same index form one string. All following cycle
memberships refer to the extended permutations.

Use each $a$-fixed site as a source and each $D$-fixed site as a
target. For this matched pair put
$$
             x_* = \begin{cases}p_{aj}&aj\ne j,\\j&aj=j,\end{cases}
 \qquad      d_* = \begin{cases}p_{Di}&Di\ne i,\\i&Di=i.\end{cases}
$$
Assign sources and targets to common cycles as follows.

| Source | Target | Permutation | Reason on original sites |
|---|---|---|---|
| $p_j$ | $p_i$ | $v$ | $j=i$ or $vj=i$ |
| $x_*$ | $q$ | $va$ | $x_*$ lies on the old cycle of $j$, and $(va)(av^{-1}j)=j$ |
| $q$ | $r$ | $v$ | $v^{-1}j,v^{-1}i$ are in one cycle |
| $r$ | $d_*$ | $u$ | $u(v^{-1}i)=Di$ |

Every source and target occurs once. Indeed the two source slots
of an $a$ cycle use the two $p_l$ for a transposition, or $p_j,j$
for a singleton. The two target slots of a $D$ cycle work identically.
Each extra dummy $q,r$ occurs once on each side. Omit the first line
for the deleted pair. Now $p_o$ is unused on both sides.

## Splitting cycles without separating partners

Only the assignment of sources and targets **to cycles** matters.
In each cycle mark a source just after its site and a target just
before its site. In a common gap the source comes first. Each cycle
has equal numbers of the two types. Match them without crossings by
repeatedly pairing consecutive opposite types in the remaining cyclic
list. This can change the individual partners in the table above.

Apply (3) for the resulting pairs. In the selected cycle the cuts
after $x$ and before $d$ give the two cyclic intervals of remaining
marks. Indeed when $Bx\ne d$ the new arrows are
$$
           x\longmapsto d,\qquad B^{-1}d\longmapsto p,
                 \qquad p\longmapsto Bx .
$$
A further target before $Bx$ remains on the interval starting just
after the chosen source. A further source after $B^{-1}d$ remains
on the interval ending just before the chosen target. This is exactly
the source-first convention in a tied gap. When $Bx=d$ the gap has
only the two selected marks and the new singleton at $p$ has none.
These descriptions also cover both marks belonging to a single site.
No remaining matched pair is separated because the matching is
noncrossing. In every other permutation the old marks keep their
cyclic orders, even when an insertion separates a tied pair of marks.
No new site from (3) is a source or target. Induction makes every
scheduled operation legal, with no ordering constraint.

There are $h=n+2c(a)=2n+f$ dummies and $f+h-1$ operations (3).
The final size is $n+2h+f-1=5n+3f-1\le 8n-1$, and $p_o$ is the
only fixed site of each involution.

## Inverting the record

Use one symbol for originals, one for dummies, and four for the sites
added by (3) according to $B$. For each such site $p$ read $x=a'p$
and $d=D'p$ from the final table. Later operations cannot change these
partners, since they use only singleton sites of the corresponding
involution. The transpositions $R$ are disjoint from one another,
as are the transpositions $L$ from one another. In each of $u,v$ undo
all indicated left multiplications and all indicated right
multiplications. Left and right multiplications commute as operations
even if the two families use some of the same sites. Undo the $R$
factors in $a$ as well. This restores all added sites of (3) to
singletons, which are deleted. Finally erase the marked dummies from
the cycle lists of $u,v$ and restrict $a$. This needs no schedule,
matching, cofactor, or addresses.

Consequently both counting inequalities of the
[double-star test](a-double-star-of-four-element-orbits-in-the-free-mother.md)
continue to hold if the maximum counts only identifications with
$D$ fixing the unique $a$ singleton and having no other fixed sites,
and with all of (1) plane. The lower transfer applies to the subset
directly. For the upper transfer apply this normalization to the
initial $O(N)$-site table and retain its six-symbol record along with
the existing inverse marks. The constants in the upper transfer may
change.

[Checker for cofactor assignments, cyclic cuts, signed words and readback](verify_one_common_fixed_site.py)
