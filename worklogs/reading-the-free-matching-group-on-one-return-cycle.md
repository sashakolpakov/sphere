# Reading the free matching group on one return cycle

Use the [free matching and word insertions](a-free-matching-and-simultaneous-word-insertions-in-the-flag-mother.md)
in the flag mother. There is a simplification of the normal-generation
test for **all** the inserted words at once. Only the joins on one
distinguished commutator cycle can contribute letters. They read
differences in a free basis. This gives a spanning tree test with a
necessary signed count and a sufficient uniqueness condition.

## Potentials before deleting the redundant rows

Keep $B,L,S=BL^{-1},z_i$ from the matching, so $z_{Bi}=z_i^{-1}$.
Write $\ell(j)$ for the free group value of the positive letter
at site $j$. On the uncut permutations put $K=t^{-1}vtv^{-1}$.
There is a potential $w$ constant on $K$ cycles with
$$
              \ell(j)=w(vt^{-1}j)^{-1}w(vj).                 \tag{1}
$$
In fact let $D_i$ be the $K$ cycle through $a_{x_i}$ and $R_i$
the one through $Z_{u_{x_i}}$. The $D_i$ come from the $2n$
transpositions of the Nielsen return and the $R_i$ from the
$2n$ cycles of $\rho$. The two remaining cycles come from the
full circuits of that return. Give both of them value one and put
$$
                w(D_i)=z_i,\qquad
                w(R_i)=(z_{S^{-1}i}z_i)^{-1}.
$$

Here is the substitution check. Entries are the cycles containing
$vj$ for the indicated site $j$, with a star for either cycle
of value one. Set $J_i=BLB i$.
$$
\begin{array}{c|ccccccccc}
 h& a_h& b_h& d_h&g_{u_h}&g_{v_h}& X_{u_h}&X_{v_h}& Z_{u_h}&Z_{v_h}\\\hline
 x_i& *&D_{Bi}&D_{L^{-1}Bi}&R_i&R_{SBi}&D_i&*&D_{J_i}&D_i\\
 y_i&D_{Bi}&*&D_{L^{-1}i}&R_i&R_{Si}&*&D_i&D_{J_i}&*
\end{array}
$$
One obtains these entries by following $K$ to the marked $a,b,Z$
sites, or directly by checking constancy of the entries under
$v^{-1}Kv$. Along each $t$ cycle take the inverse of the preceding
value times the current one. For example along
$(a_{x_i},b_{x_i},g_{u_{x_i}})$ the resulting letters are
$z_{S^{-1}i}z_i,z_{Bi},z_{S^{-1}i}^{-1}$, using
$z_{J_i}=z_{S^{-1}i}^{-1}$. On $(d_{x_i},g_{v_{x_i}})$ the values
of the potential are $z_{L^{-1}Bi},z_{L^{-1}Bi}z_i$ so the letters
are $z_i^{-1},z_i$. The table gives (1) in the same order on all
the remaining rows.

## Reading one cycle

Give private site $e_i$ the potential $w(D_{Bi})=z_i^{-1}$.
This preserves (1) with $T,V$ after the private insertions.
The site $e_i$ has letter one, $Ve_i=e_i$ and
$VT^{-1}e_i=X_{u_{y_i}}$ on $D_{Bi}$. Only $b_{y_i}$ changes
predecessor, replacing the same potential by its copy.

On $C=T^{-1}VTV^{-1}$ only the common cycle through the
$a_{y_j}$ now has nonconstant potential. In each selected block
at $Bi$ the private site follows $g_{v_{x_{Bi}}}$, then comes
the whole circuit $D_{Bi}$ ending at $X_{u_{y_i}}$. These $n$
disjoint contiguous intervals have values $p_i=z_i^{-1}$ for
$i\in I$. Between them the value is $p_0=1$, using $0$ as an
extra index outside the transversal. In particular the $p_i$
on the intervals form a free basis.

Assign each inserted position $A_h,B_h$ the potential at the
old site it follows, including when a list has several positions.
The new site's letter is $w(A_h)^{-1}w(B_h)$ by (1).
Consequently the word on a cycle of $\lambda$, up to conjugacy,
is the ordered product over its joins of
$$
                  w(B_h)\,w(A_{\lambda h})^{-1}.             \tag{2}
$$
Under the noncrossing test every join stays on one $C$ cycle.
Only the common cycle can therefore contribute. On it read
$p_i p_j^{-1}$ for a join from region $i$ to region $j$.
This proves the reduction over the free group itself. The
other cycles still matter for the order and partition of the
joins into words.


## A spanning tree certificate

On vertices $\{0\}\cup I$ draw one directed edge $i\to j$ for each
nonconstant join of (2), coloured by its $\lambda$ cycle. Parallel
occurrences are distinct. There are $n$ colours. A necessary condition
is that the signed count of spanning trees using each colour once
be $\pm1$. Exactly one such tree suffices for the full group test.

Indeed form one row per colour by adding its signed incidence
vectors after deleting column $0$, taking departure positive.
The result is the abelianized relation matrix. Triviality requires
determinant $\pm1$. Multilinearity gives the claimed sum since
only trees yield nonzero determinants, each $\pm1$ by leaf removal.

For sufficiency fix the unique tree. Its oriented edge differences
are themselves a free basis by solving from vertex $0$. Every
other edge reads the ordered product on its tree path with the
appropriate signs. Draw an arrow from colour $i$ to colour $j$
when some nontree edge of colour $i$ uses tree edge $j$ on this
path. There is no directed cycle. In a shortest such cycle choose
one witnessing edge per arrow. Each of their paths uses only the
indicated next tree edge among those of the cycle, since another
one would shorten the cycle. This includes a possible cycle of
length one. Replacing the cycle's tree edges simultaneously by
the witnesses gives a second tree. In tree coordinates the
replacement minor is a signed permutation matrix. This contradicts
uniqueness.

Now solve the colour equations starting at sinks and deleting
each solved colour. All nontree terms of the current colour are
already one, and its tree edge occurs exactly once. Thus every
generator dies. This is the [common forest argument](common-rooted-forests-in-the-unrestricted-square-action.md)
applied to the single return cycle of the matching.

[Checker including the potentials and nonabelian word order](verify_matching_word_insertions.py)
