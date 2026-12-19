# One full generator in the one-tetrahedron subgroup

Use the flag mother $\Gamma=A_4*_{C_3}S_3$. The [one-tetrahedron block stabilizer](a-universal-two-word-return-test-in-the-one-tetrahedron-sphere.md) has index twelve and is free on $a,t$. Its two return words are
$$
                         a,\qquad w=t a t^{-1} a t .
$$
Products below are in path order. On $m=306N-9$ letters prescribe $t(i)=i+1$ modulo $m$ and take **one variable permutation** $a$ with cycle inventory
$$
                2^{114N-3}\quad 3^{18N-1}\quad 4^{6N}.               \tag{1}
$$
Require $w$ to have at least $4(18N-1)$ fixed letters. Let $B_N$ count the $a$ for which the based first returns of $a,w$ normally generate the point stabilizer, modulo cyclic shift. Then
$$
                     S_N\le12 B_N,\qquad B_N\le24 S_{306N-9}.      \tag{2}
$$
In particular the superexponential lower bound is equivalent to unbounded $B_N^{1/N}$. All these passing actions have trivial maximal regular quotient, since the cycle gcds of $a,w$ are both one and imposing $a=w=1$ kills both generators. This uses the [normal closure formula](the-cyclic-quotient-for-imprimitive-periodic-extensions.md).


## Joining two cycles without changing the stabilizer quotient

Take two distinct sites $X,Y$ joined by $a:X\to Y$. Leave every other arrow external, even when both its ends are at these sites. Replace $X,Y$ by eleven sites $0,\ldots,10$. Attach the old incoming $a$ at $X$ to 0 and start the old outgoing $a$ at $Y$ from 4. Inside, the $a$ arrows are
$$
              0\to4,\quad(1\,6),\quad(2\,8),\quad
                 (5\,9),\quad(3\,7\,10).
$$
Use these two $t$ paths, with the old external ports as indicated:
$$
 \begin{array}{c|c|c}
 \text{incoming at}&\text{sites in order}&\text{outgoing from}\\\hline
 X&0,1,2,3&Y\\
 Y&4,5,6,7,8,9,10&X .
 \end{array}
$$
If $X,Y$ are in different $t$ cycles this makes one cycle. The two splices exchange outgoing ends, then subdivide the paths. All sites are used.

Here is the full word check. Use positions $0,\ldots,4$ in $w$. Write $I_X,I_Y$ for the two external $t$ arrows entering $X,Y$, and $O_X,O_Y$ for the outgoing arrows. Denote the two external $a$ ports by $A_-,A_+$. The table records a step just completed on entry and the first external step to be taken next on exit. Both the old pair and the eleven sites give this same table. The position determines direction, in particular position 2 uses $t$ backwards.


| entry | exit | entry | exit |
|---|---|---|---|
| $4,I_X$ | $0,O_X$ | $4,I_Y$ | $0,O_Y$ |
| $0,I_X$ | $2,I_Y$ | $0,I_Y$ | $1,A_+$ |
| $2,O_X$ | $4,O_Y$ | $2,O_Y$ | $3,A_+$ |
| $1,A_-$ | $2,I_X$ | $3,A_-$ | $4,O_X$ |

For $a$ itself the incoming arrow leads to the outgoing arrow. The table tracks first returns even if an external arrow leads straight back into the substituted set. Indeed following $w$ with its five positions as states makes each cycle in the state permutation precisely one first-return cycle, read from any occurrence of position zero. The boundary transitions recover the same cyclic list of external arrows including directions.

Contract the old internal $a$ arrow. In the replacement contract both internal $t$ paths and $0\to4$, a tree. Write $x_i$ for the remaining $a$ arrow out of $i$. The four internal $a$ rows and the five internal $w$ rows, in order of starting sites $2,5,6,7,9$ for the latter, are
$$
 \begin{array}{l}
 x_1x_6,\quad x_2x_8,\quad x_5x_9,\quad x_3x_7x_{10},\\
 x_3x_6,\quad x_6,\quad x_7x_9,\quad x_8x_1,\quad x_{10}x_2 .
 \end{array}
$$
All nine letters vanish successively in order $6,1,3,8,2,10,7,9,5$. The external return words then agree literally. This proves the group isomorphism even for inputs that fail normal generation.


## Forcing one cycle and recovering every original arrow

On any transitive pair with $k$ sites and $b$ cycles of $t$, contract the $t$ cycles abstractly and choose a tree of $b-1$ actual $a$ arrows between them. On the original sites these chosen arrows form disjoint directed paths, since $a$ is a permutation and a circuit cannot project into the chosen tree with distinct edges. Process each path in order from its initial to its final site. Each remaining chosen arrow still joins different current $t$ cycles, since their only changes so far are the mergers along previously processed tree edges. The result has a single $t$ cycle of length $k+9(b-1)$.

Suppose the original $a$ has no 3-cycle. Every replacement preserves the old cycle lengths and adds three transpositions and one 3-cycle. The latter therefore signal all insertions. In a directed path of insertions only site 4 of a replacement can be used again. When it is used, it becomes the left old site of the next replacement, so the $t$ arrow to site 5 now starts at 10 of that next replacement.

In each triangle the unique site $v$ with $t^3(v)=a(v)$ is 7. Indeed the third predecessor of 3 is 0, and the third predecessor of 7 is either 4 or 10 of the next replacement. These exclude 10 and 3 respectively as candidates for $v$. Thus the whole triangle is named. Whenever the third predecessor of 7 is off all triangles, this is a terminal replacement. The two $t$ paths ending at 3 and 10 recover all eleven sites. Undo their displayed attachments, preserving external port incidences even in a self-attachment. This restores the preceding replacement if any. Different terminal replacements concern disjoint sites, so they can be undone in either order. Continue to recover the original pair up to simultaneous conjugacy. No auxiliary tree or marks are supplied to the inverse.


## An exact size with full symmetric image

In fact (2) still holds if $\langle a,t\rangle=\mathfrak S_m$ is required. Use the [twelve-sheet action](two-involutive-returns-in-the-one-tetrahedron-mother.md#a-twelve-sheet-sphere-with-an-embedded-tetrahedron) with the [rank substitution](a-universal-two-word-return-test-in-the-one-tetrahedron-sphere.md#where-the-equivalent-count-sits) at 8. In the names of the [host verifier](verify_twelve_sheet_involutive_host.py) its rows are
$$
 \begin{split}
 a&=(0\,4)(1\,5)(2\,6)(3\,7)(8\,10)(9\,11),\\
 t&=(0\,8\,7\,1\,9\,6)(2\,10\,5\,3\,11\,4).
 \end{split}
$$
Use ranks $(0,2,1,3)$ on the four positions of site 8 as in the [substitution code](verify_sparse_quartic_return_family.py). There are $12N$ letters over each old site. A cycle avoiding 8 just repeats on every letter. The $a$ cycle through 8 has transport the product of rank changes 0 and 2. The $t$ cycle through 8 has transport the product of rank changes 1 and 3. In each case the changes commute and their product has no fixed chamber since the two changes modify different ranks. Thus before the joins we have
$$
                  a:2^{60N}4^{6N},\qquad t:6^{12N}12^{6N}.
$$
The $18N-1$ joins give precisely (1) on $306N-9$ sites. The internal $w$ singletons at $2,6,7,9$ avoid site 4 altogether. Hence at least these four per replacement survive.


Choose a site above host 0 and its second $t$ successor above host 7. Put the outgoing $a$ arrows at **both** sites in the tree before extending it. They lead to distinct cycles over the second host $t$ cycle. Indeed their chamber coordinates differ by the two rank changes through 8, the two $a$ arrows preserve those coordinates, and the second host cycle keeps its coordinate constant. Thus the two selected edges do form a forest.

### No intermediate blocks

Any invariant partition for the full $t$ consists of congruences modulo a divisor $p$ of $m$, since the classes are translates of the class of zero. Suppose $1<p<m$. The cycles of $a^4$ are the triangles and singleton sites. In each triangle the arrow $7\to10$ goes three steps along $t$. If $p\ne3$, it changes blocks, so every triangle projects onto three distinct blocks. Every 3-cycle on blocks then lifts to exactly $m/p$ triangles. This is impossible since
$$
        \gcd(18N-1,306N-9)=\gcd(18N-1,8)=1 .
$$

If $p=3$ then every triangle lies in one class because the points 7 and 10 agree modulo three. Undo a terminal replacement. Its sites $0,3,4,7,10$ all have the same residue $z$. Its transposition $(1\,6)$ exchanges the other two residues, so $z$ is the unique fixed residue of the action of $a$. Restoring $X,Y$ both in residue $z$ leaves the same two actions on residues, since both incoming and both outgoing $t$ ports have their original residue transitions. Inductively every chosen tree arrow has both ends in that unique fixed class on the old action. Our two initial sources were two $t$ steps apart. This contradiction proves primitivity.


### Double transitivity and a small support

For completeness we give the argument here using $3\mid m$. Write $G=\langle a,t\rangle$. Let $O$ be the orbit of $m/3$ under the stabilizer of zero. The matrix with entry one when $j-i\in O$ and zero elsewhere is $G$-invariant, by the full translation. Its cube modulo three has entries at differences $3v$ counted with multiplicity for $v\in O$, by the binomial identity on commuting translation matrices. If a nonzero difference survived, the components of the undirected support would give a nontrivial invariant partition, since all differences belong to $3\mathbb Z/m$. Thus outside $E=\{0,m/3,2m/3\}$ the set $O$ consists of whole $E$-cosets.

Now $|O\cap(O+m/3)|=|O|-1$, since just one or two points of $E$ lie in $O$. The same equality holds for every shift $y\in O$ by invariance of the matrix times its transpose. As $0\notin O$, the one point of $O$ absent from $O+y$ is $y$ itself. Every difference between distinct elements of $O$ therefore lies in $O$. Also $|O|>1$, since otherwise the original orbital graph has components of order three. It follows that $O\cup\{0\}$ is a subgroup. Its cosets are the components of that orbital graph, so primitivity makes $O$ all nonzero points. Thus $G$ is doubly transitive.


Put $r=18N-1$ and let $g\in G$ have minimum positive support size $b$. We have $b\le 3r$ by $a^4$. Fix a moved point $x$. For a uniformly random conjugate $h$ of $g$ conditioned to move $x$, double transitivity makes the probability of moving each other point $(b-1)/(m-1)$. The mean support intersection is $1+(b-1)^2/(m-1)$. Restricting to those fixing $xg$ gives some $h$ with intersection at most
$$
                         \frac{m-1+(b-1)^2}{m-b}.
$$
It cannot commute with $g$. The commutator support is at most three times the intersection, since $gh$ and $hg$ can differ only on the intersection and its two inverse images under $g,h$. Minimality implies
$$
                    0\le 4b^2-6b-(b-3)m .
$$
This convex quadratic is negative at both $4$ and $3r$, using $m=17r+8$ and $r\ge17$. Hence $b=2$ or $3$. By primitivity the supports of all conjugates connect the sites. Transpositions along a connected graph generate $\mathfrak S_m$, and [connected triples generate $A_m$](extending-one-symmetric-quotient-of-the-flag-mother.md#the-restriction-to-k-generates-the-whole-symmetric-group). Since $a$ in (1) is odd, $G=\mathfrak S_m$ in either case.


## Counting the actions

Every input from the twelve-sheet substitution is recovered from its unmarked pair and the projection onto the host action. At most twelve projections are possible by transitivity. The intrinsic inverse above restores that entire pair from an output. Naming the full $t$ leaves exactly its centralizer, the cyclic shifts. This proves the first inequality of (2). Conversely a passing action gives a sphere by the index-twelve criterion. An oriented $\Gamma$-conjugacy class of its stabilizer meets the block stabilizer in at most twelve conjugacy classes there, by writing conjugators in cosets. Allow two orientations. This proves the second inequality. With full symmetric image the cyclic shifts act freely on the possible $a$ rows since their stabilizer centralizes $\mathfrak S_m$.

Consequently the full-cycle case of [role 5](the-cyclic-quotient-for-imprimitive-periodic-extensions.md#three-explicit-lifts-over-the-six-roles) on the periodic action already has unrestricted growth. This holds even for the full symmetric action inside its fibres and with the prescribed exceptional cycles above. The [three-phase construction](three-phases-give-a-full-contour-in-the-two-word-mother.md) independently gives a smaller imprimitive encoding with the same full generator. Neither comparison estimates the proportion that normally generate.

[Checks of boundary phases, internal words, mergers, intrinsic decoding and block systems](verify_one_tetrahedron_full_generator.py).
