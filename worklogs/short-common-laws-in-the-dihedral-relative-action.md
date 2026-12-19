# Short common laws in the dihedral relative action

Use the [three-generator group $E$ and the dihedral coefficient subgroup $J$](a-fixed-relative-group-with-many-passing-imprimitive-actions.md). Fix one degree $d=20n+3\ge203$. On $\mathbb Z/d$ let $\delta$ shift by one and $r$ negate. On $-1,0,1$ let $h$ be the cycle in the indicated order. Partition the $s=(d-3)/2$ representatives $2,\ldots,(d-1)/2$ into fives. In each packet $h$ cycles the representatives in increasing cyclic order and acts by the reflected inverse cycle on their negatives.

A **common law** is a word in $\delta,r,h$ evaluating to the identity for every such partition in this degree. Write $\ell(w)$ for its number of $h^{\pm1}$ occurrences, expanding powers. Powers of $\delta$ cost nothing here.

**Theorem.** Let $\mathcal W$ be a finite list of common laws with $80\ell(w)^2\le s$ for each $w$. Present a group on these three generators with these relators, and take the stabilizer $L$ of 0 for **any** one of the displayed actions. Write $J_0=\langle\delta,r\rangle$ in this presentation. Then
$$
 \dim_{\mathbb Q}\operatorname{Hom}
 \left(L/\langle\!\langle L\cap J_0\rangle\!\rangle_L,\mathbb Q\right)
 \ \ge\ \frac{2(d-3)}5-3\sum_{w\in\mathcal W}\ell(w).                \tag{1}
$$
Thus a common presentation passing even one of the actions has either a word of $h$ length greater than $\sqrt{s/80}$ or total $h$ length at least $2(d-3)/15$. This holds for degree-dependent relators and permits arbitrary jumps on the dihedral orbit. It also suffices that the stock of partitions extends every prescription of at most $4\ell(w)^2$ disjoint five-element packets for each law $w$.

## A normal form at the same degree

Every common law in the length range is already trivial in
$$
                   Q_d=(C_d*C_5)\rtimes C_2,
$$
where the cyclic generators are $\delta,u$ respectively, $r$ inverts both, and $h$ is read as $u$. Indeed let $u$ act by $h$ with the exceptional three-cycle turned off. This gives a genuine $Q_d$ action for every partition. The $u$ version of a common law with $l=\ell(w)$ moves at most $3l$ sites, since each occurrence changed affects at most three starting points by bijectivity.

Write paths in traversal order. Move all $r$ letters to the beginning and reduce in the two cyclic factors. If no $u$ syllable survives, a nonidentity dihedral element moves at least $d-1>3l$ points. Otherwise the reduced path consists of an initial dihedral move, at most $l$ nonzero $u$ powers separated by nonzero translations, and a final translation that may be zero.

We can realize the reduced path with its end different from its start at **$3l+1$ distinct starts in the same action**. Across all the tests we need at most $(3l+1)l\le4l^2\le s/20$ packets. At the start of each test choose the point so that the input to the first $u$ syllable is in an unused ordinary reflection pair, outside $-1,0,1$. This also makes the starts distinct.

At each syllable its input is in a fresh pair. Suppose $j$ packets have already been assigned. Choose an output in a fresh pair on the same sign side as the input. Require at least four other unused pairs on each open arc between input and output in the cyclic order of unused representatives. This excludes at most nine candidates, including the input. When there is a next syllable, require the intervening translation to land in another unused ordinary pair, distinct from both input and output. The forbidden landing sites in old pairs, the input pair and the three special sites exclude at most $10j+5$ choices. Landing in the output pair itself excludes at most one further choice, by nonzero translation and odd $d$. At the last syllable simply avoid returning to the original start after the final translation. There are $s-5j$ candidates before exclusions, more than $10j+15$ since $j<s/20$ and $s\ge100$.

Select three fillers from the two open arcs, avoiding the next input pair. Each arc still has at least three choices. Distribute these fillers to realize the required power, using reversed order for the negative side. This makes the packet complete. The finished prescription extends to a partition. The resulting $u$ action moves more than $3l$ sites under the word, a contradiction. This proves the normal form assertion without assuming the three exceptional sites are avoided on subwords that disappeared in reduction.

## Surviving characters

Fix a partition. Give all the $\delta,r$ arrows rational label zero. In the $u$ action give the five arrows on the representative side of each packet arbitrary labels summing to zero. Give the corresponding reflected backwards arrows the same labels, so the reflected **forward** arrows have the negative labels. Keep zero on the three remaining sites. With labels added along paths and subtracted on reversal, all relations of $Q_d$ hold with label zero at every start. In particular this holds for each of the proposed laws.

Now restore the three-cycle to get $h$, leaving its three labels zero. The path of $w$ changes at at most $3\ell(w)$ starts. Each affected start requires at most one linear equation for its label to vanish. Originally there were $4s/5$ free parameters. This proves the dimension estimate on the space of assignments. The labels descend to characters on $L$ killing $L\cap J_0$. Every $h$ arrow can be completed to a loop at 0 by $\delta$ paths of label zero on both sides, so this map to characters is injective. This proves (1).

## Consequences for fixed maps of mother groups

Suppose $\Gamma$ is finitely presented and $\psi:\Gamma\to E$ is a fixed epimorphism. Fix finitely many words in $\Gamma$ whose images belong to $J$. For any of the indicated degree-$d$ actions pulled back from $E$ the point stabilizer has at least
$$
                           2(d-3)/5-O_\psi(1)
$$
independent rational characters vanishing on **all first returns of the specified words**, for sufficiently large $d$. The constant also depends on the fixed words and presentation. The same holds with all loops in the subgroup generated by the words.

To see this, express the image of each generator of $\Gamma$ as a fixed word on $\delta,r,h$. Take the following finite list of common laws.

1. Expand the defining relators of $\Gamma$.
2. Choose preimages of $\delta,r,h$. Equate the expansions of those preimages to the corresponding single letters.
3. Equate the expansion of each specified word to an expression in $\delta,r$ for its image.

All these equalities are laws across **every** degree in the stock. Apply (1) to the list, then label each generator arrow of $\Gamma$ by its expanded path sum. The first list ensures descent. The second ensures injectivity by the same loop completion argument, now along the chosen preimages. The third kills the specified paths at every start, hence kills all their returns, including any change of base path.

In particular $E$ cannot be finitely presented, by applying the assertion to its identity map with the two coefficient words and using the proved normal generation in $E$. Even a fixed finite presentation mapping onto $E$ cannot give passing pullbacks by prescribing finitely many return words in the dihedral subgroup. The [direct cubic argument](dihedral-packet-words-in-imprimitive-cubic-actions.md) also treats word substitutions that generate only a subgroup and can vary with the degree.

[Checks of the simultaneous witnesses, reflection identities and packet labels](verify_dihedral_packet_words.py)
