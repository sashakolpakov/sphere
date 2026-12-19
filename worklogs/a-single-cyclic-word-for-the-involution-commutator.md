# A single cyclic word for the involution commutator in the mother group

Use the [orbit groups of the seven-block reduction](free-product-decomposition-of-the-matching-returns.md). In
$$
    F=\langle u,j\mid j^2=1\rangle
$$
fill the point stabilizer at all based first returns of $u,j,q=[juj,u]$. For the permutation action take $D=UJ$ to be the **prescribed** shift by one on $\mathbb Z/n$. All that varies is a partial matching $J$, with $U=DJ$. The third permutation is
$$
                         Q=J D^2 J D^{-2}.
$$
Write $R$ for the resulting group. We give a word test for $H_1(R;\mathbb F_2)=0$, applicable in particular to every $R=1$. The reduction uses only the group presentation, the cyclic order and binary matrices.

**Result.** For trivial $R$, retaining one word on the clock with repeated symbols suffices up to a factor $C^n$ in the count, with symbols considered up to renaming. The word just marks some components of the overlay of $J$ and its translate by two. It carries no matching order. Put $m=|J|$, the number of transpositions, and $r=m+1-\kappa(U)$ with $\kappa$ denoting cycle count. The word has $r$ nonblank symbols. If $2p$ positions have a nonblank entry at that position or two steps later, the number of inputs at these parameters is at most
$$
                C^n\min\left\{\frac{p!}{r!},\ (2r-1)!!\right\},
                \qquad r\le p\le m.                                      \tag{1}
$$
Use the value one for the empty matching. Conversely we give a way to generate all zero-binary-homology inputs from words. The condition on the remaining positions after choosing $r$ chords is free reduction in a free product of involutions.

## The two matrices on matching edges

For paper and pencil, draw one chord per transposition of $J$ on the circle of $D$. Let $M$ be the binary $m$ by $m$ matrix recording strict alternation of two chords, with zero diagonal. Make a graph with a vertex for each $U$ cycle and one edge per chord between the cycles of its endpoints. It is connected since $UJ=D$ is full. Write $A$ for its binary incidence matrix.

Then $\operatorname{im} M=\ker A$, of dimension $r$. To see this write a column vector $z$ on the chords and set $v_i$ equal to the sum of $z$ on all chord endpoints strictly before $i$, starting at zero. Write $z(i)$ for the value on the chord at $i$ or zero at a fixed site. Thus $v_{Di}=v_i+z(i)$ including at the cyclic cut. Now
$$
        (Mz)(i)=v_i+v_{Ji}+z(i)=v_i+v_{Ui}.
$$
Both sides are zero at fixed sites. Summing around any $U$ cycle gives zero, proving containment. The kernel of $M$ consists precisely of potentials constant on $U$ cycles, with $v_0=0$. In the converse direction such a potential gives $z(i)=v_{Di}+v_i$ equal at both ends of each chord and zero at fixed sites, since $D=UJ$. Thus the kernel has dimension $\kappa(U)-1$, proving equality. In particular $r$ is even.

Overlay the two matchings $J$ and $D^2 J D^{-2}$, omitting fixed sites as edges and keeping doubled edges. For each alternating circuit take the binary row on the chords counting occurrences there of the original edge and its translate. Call the matrix of these rows $C$. Paths, including isolated sites, give no rows.

In the Schreier generators $d=uj,j$, set all but one $D$ arrow to one. The $j$ returns leave just a letter for each chord, with its reverse an inverse. In binary abelianization the sum of all $u$ returns kills the last $D$ arrow, since it occurs once and each chord occurs twice. The remaining $u$ equations are precisely $A$. The two involutions in $q$ have inverse steps and trivial fixed-site labels. Their product walks each alternating circuit in two directions and backtracks on every path. Since all $D$ labels now vanish, the $q$ equations are precisely $C$. Thus
$$
        H_1(R;\mathbb F_2)=0
          \quad\Longleftrightarrow\quad
        C\text{ is injective on }\operatorname{im} M.                    \tag{2}
$$

## A certificate read from a word alone

If (2) holds, select $r$ rows of $C$ still giving injectivity on that image, and call their matrix $B$. Equivalently $B M B^\top$ is nonsingular. Indeed $BM$ has rank $r$ and $MB^\top$ spans $\operatorname{im} M$. Give each selected circuit a separate symbol at all its sites, leaving every other position blank. Use $s_i$ for this word. An original chord $i,j$ necessarily has equal ordered transitions
$$
                        (s_i,s_{i+2})=(s_j,s_{j+2}).                    \tag{3}
$$
At fixed sites the transition has two blanks.

Let $X$ be the $r$ by $n$ binary matrix with column $i$ equal to $e_{s_i}+e_{s_{i+2}}$ where $e$ denotes a unit vector and $e_{\rm blank}=0$. Let $P$ be the strictly upper triangular matrix of ones on the linear order cut at zero. Then
$$
              B M B^\top=X P X^\top+\tfrac12 X X^\top .                \tag{4}
$$

In the last term use binary entries as integers, multiply, halve and then reduce modulo two. Indeed with $E$ the chord-by-endpoint incidence matrix, $M=EPE^\top+I$ modulo two by alternation, and each column of $B$ occurs twice in $X=BE$ counting multiplicities, apart from extra zero columns. This proves (4). The same calculation works if a symbol is a union of circuits.

## Reconstructing the matching

The stacked matrix of $A$ and $B$, after dropping one redundant row of $A$, is square and nonsingular by (2). Expand its determinant in the $B$ rows. Some $r$ columns $F$ form a basis for $B$ with complementary columns forming a spanning tree for $A$.

Mark the $2r$ endpoints of $F$ by a bitmap. Their $X$ columns occur in identical pairs, each different from every other pair, because the $B$ columns selected are independent. Thus $s$ and the bitmap recover $F$ exactly. Use $F$ also for the involution on these pairs fixing all other positions. Write $J=FT$ where $T$ contains the remaining transpositions. Then $DF=UT$ is a full cycle, since multiplying $U$ by the tree edges of $T$ in any order successively joins distinct cycles. In this order $T$ is noncrossing. Indeed $DF$ must split once at every multiplication by a $T$ chord to reach $U$, so two crossing chords, taken first, are impossible.

Hence at given $s$ a bitmap of $F$, another for the remaining endpoints and a noncrossing matching in $DF$ suffice. This costs $C^n$ possibilities. Alternatively store $F$ explicitly without any symbols, giving the second bound of (1).

## The converse as a construction rule

Start with **any** cyclic word on $r$ nonblank symbols and a blank. Require even counts of every ordered transition except blank to blank. Require the word matrix on the right of (4) to be invertible. Choose a bitmap giving $r$ pairs with independent $X$ columns as above. Check (3) on the resulting $F$ and require $DF$ full. In that order read the remaining positions, omitting the $F$ endpoints and the positions designated fixed. Only blank-to-blank positions may be designated fixed. Use the **ordered transition itself** as the letter of an involution, independent for each different ordered pair, including blank to blank.

A completion exists exactly when this word freely reduces to the empty word. Indeed adjacent cancellations give a noncrossing matching of equal letters, and a noncrossing matching always admits such an elimination by taking innermost pairs. For any such completion, $U=DFT$ has exactly $1+|T|$ cycles by noncrossing, so $M$ has rank $r$. Condition (3) and the fixed-site condition imply that each nonblank symbol occupies a union of alternating circuits. Therefore the rows $B$ from (4) are sums of actual $C$ rows. Invertibility in (4) gives (2). This also covers the empty certificate $r=0$.

This rule generates precisely the inputs with zero binary homology as the word and bitmaps vary. To count trivial groups, apply the full return test on these actual matchings.

## Counting the words

Read the symbols in steps of two, along one or two cycles. Set aside transitions consisting of two blanks by a bitmap. Each remaining ordered transition $a\to b$ occurs $2m_{ab}$ times, including transitions incident to just one blank. The resulting directed counts are balanced with in- and outdegrees $2d_a$. We have $\sum_a d_a=p$. Every nonblank symbol occurs, so $r\le p$; (3) gives $p\le m$.

Specify the $d_a$ by a composition and the starting symbol on each clock cycle. This and the bitmap cost $C^n$. The ordered lists of successors of each symbol reconstruct the whole word by walking. At fixed degrees their total count is at most
$$
 \sum_{(m_{ab})}\frac{\prod_a(2d_a)!}{\prod_{a,b}(2m_{ab})!}
 \ \le\ 4^p\sum_{(m_{ab})}\frac{\prod_a d_a!^2}{\prod_{a,b}m_{ab}!}
 \ \le\ 4^p p!.
$$
The last sum counts bijections between $p$ outgoing and $p$ incoming labelled slots at the specified degrees, grouped by multiplicities. Divide the total over all degree lists by $r!$, since all nonblank symbols are used and their names are immaterial. This proves (1).

## Scope for the original count

The [fifteen-role and nine-role transfers](fifteen-roles-for-all-free-product-matching-returns.md) and the [pure pairs with full product](recoverable-mergers-and-the-pure-triple-sphere-fraction.md) make this clock universal for growth. In the nine-role direction $J$ fixes exactly $n/9$ sites, so even that restriction suffices. More elementarily, a transitive pair $a,b$ on $d$ sites with $ab$ full gives $U=a\oplus b$ and $J$ swapping the two copies on $n=2d$ sites. Then $D^2$ restricts to $ab$ on the first copy and $D$ exchanges the copies. The subgroup of even $j$ exponent is free on $u,juj$. Its action on the first copy has the original point stabilizer. The two $u$ return families give those of $a,b$, the $j$ returns are trivial, and $q$ gives their commutator up to inversion on the two copies. Thus $R$ is exactly the pure-pair group. One choice of shore recovers the input up to simultaneous conjugacy.

Consequently $\log S_N/N$ is unbounded if and only if the log count divided by $n$ is unbounded for the distinct words retained from $R=1$ inputs, with blanks allowed and nonblank symbols unlabelled. This holds even on the mirrored inputs alone. For the forward implication use the full-product pure pairs and the exponential decoder. In the reverse direction there are at most $2^n$ selections per matching, at most $n$ starting positions, and the pure-pair transfer has linear size. For the general clock the fifteen-role transfer costs at most an additional exponential factor. On the mirror, the two parity subsequences of the word are Euler tours with the **same multiset of directed transitions**, since every chord goes between them. The word count in (1) still allows superexponential growth in the middle range.

[Checks of the original word equations, binary pairing, reconstruction and generation](verify_cyclic_involution_word.py)
