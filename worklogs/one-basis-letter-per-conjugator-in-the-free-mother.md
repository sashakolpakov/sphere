# One basis letter per conjugator in the free mother

In the [two-product identity](free-subgroup-coordinates-for-the-two-orders-of-the-mother.md)
for the six returns of $F(t,p,q)$ it suffices to use distinct
basis letters for the nonempty conjugators. The relators can
all have cyclic length at most three. This restriction still
captures the **unrestricted** growth question.

## A sum over one permutation

In the free group $F_m$ with its given basis, choose words $J_i$
and $H_i$ for $1\le i\le m$. Each $H_i$ is empty or a positive
basis letter. A nonempty $H_i$ occurs as a conjugator only once.
Take a permutation $\pi$ written as a list. Require the following
two group conditions and one free word identity.
$$
 \begin{split}
  \langle J_i,H_i:1\le i\le m\rangle&=F_m,\qquad
  F_m/\langle\!\langle J_i:1\le i\le m\rangle\!\rangle=1,\\
  J_1\cdots J_m&=\prod_{i\text{ in }\pi}
                                   H_i J_i H_i^{-1}.             \tag{1}
 \end{split}
$$
Distinguish ordinary and normal generation as indicated.
The length requirements are as follows.

* If $H_i=1$, then $|J_i|\le3$.
* Otherwise $J_i=b_i^{-1}a_i b_i$ with $|a_i|\le3$ and $b_i$
  empty or a single basis letter.

One can also require that the nonempty $b_i$ are distinct, the
letters $b_i,H_i$ are disjoint, and the $a_i$ use none of them.
Here $b_i,a_i$ refer only to positions with nonempty $H_i$.

Let $T_m$ count just the permutations admitting such data.
For an absolute $K$,
$$
  S_N\le K^N\sum_{1\le m\le12(N+1)} T_m,\qquad
  T_m\le\sum_{8m+2\le M\le20m+3}48M S_{2M}.                     \tag{2}
$$
Thus the lower target is unbounded $\log(1+T_m)/m$. With the
length bound relaxed to $|J_i|\le10$ on the empty conjugators,
one can use just $m=3(N+1)-1$ on the left, and $M\le30m+3$
on the right.

For the right inequality, relabel in $\pi$ order and apply
the two-product identity. The permutation recovered is the
inverse ordering. The consecutive differences of the conjugators,
including the last step to one, cost at most $2m$. The closing
word has length at most $1+\sum |J_i|$ by telescoping. Hence
$M\le 8m+2+2m+1+2\sum |J_i|$. The count there retains the
permutation even on forgetting every free group coordinate.

## Turning the steps of the walk into ordinary factors

Use the [unrestricted walk reduction](one-walk-in-a-free-group-for-the-unrestricted-mother.md)
at $n=N+1$. There are $n$ pairs of visits $s_i,t_i$ at
$2n$ times, and words in $F_n$ as follows.
$$
  X_1=1,\quad B_j=X_j^{-1}X_{j+1},\quad
  C_i=X_{s_i} a_i X_{s_i}^{-1},\quad D_i=X_{t_i}X_{s_i}^{-1}.
$$
Here $|a_i|\le3$, $|B_j|\le6$. The $C_i,D_i$ generate $F_n$
and the $a_i$ normally generate it. The product of the $C_i$
in source order equals that of $D_i C_i D_i^{-1}$ in target
order. Assume the first visit is a source, interchanging the two
whole lists if needed. The change replaces $C_i,D_i$ by
$D_i C_i D_i^{-1},D_i^{-1}$ and uses just one bit to reverse.

Introduce $n$ new free letters $h_i$ and $n-1$ new free letters
$b_i$, setting $b_i=1$ at the first source. Put
$$
            k_{s_i}=b_i,\qquad k_{t_i}=b_i h_i^{-1}.
$$
The $2n-1$ values $k_j$ other than $k_1=1$ form a basis on the
new letters. In particular $k_{t_i}^{-1}k_{s_i}=h_i$.

Use one factor $J=b_i^{-1}a_i b_i$ at source $s_i$ and its
conjugate by $h_i$ at target $t_i$. In **both** lists put the
same factor
$$
                     d_j=k_j^{-1} B_j k_{j+1}
$$
in the gap from $j$ to $j+1$. Its conjugator is empty. This gives
$m=3n-1$ factors per list in $F_{3n-1}$. Their products are the
original two products times the same final $X_{2n} k_{2n}$ on
the right. Indeed the product of gap factors alone up to the
arrival at visit $j$ is $E_j=X_j k_j$. Thus each extra factor
at that visit is conjugated by $E_j$ in the full product,
giving $C_i$ on the first side and $D_i C_i D_i^{-1}$ on the
second.

For generation the $E_j$ are all available, and
$$
      E_{s_i} J E_{s_i}^{-1}=C_i,\qquad
      E_{t_i} h_i E_{s_i}^{-1}=D_i.
$$
These generate the original group, hence all $X_j$ are known
and so are all $k_j$. For normal generation, killing the
$d_j$ forces $k_j=X_j^{-1}$, and killing the other $J$ kills
the $a_i$, hence $F_n$ and then every new generator. This proves
both assertions in (1). The length of $d_j$ is at most ten. It is nonzero since
$k_j,k_{j+1}$ are distinct and use only new letters.

## Shortening and recovery

Whenever $|d_j|>3$, write its reduced word as $u v$ with
$|u|=2$. Introduce a new free letter $c$ and in both lists
replace this factor by
$$
                          u c,\qquad c^{-1}v .
$$
Their product recovers $d_j$ and then $u$ is in the generated
group, so one recovers $c$. Killing both factors imposes $d_j=1$
and determines $c$. Both the rank and the number of factors
increase by one. Repeat on the suffix. Each gap requires at
most $|d_j|$ added factors, and
$$
      \sum |d_j|\le 2\sum |k_j|+\sum |B_j|\le9n .
$$
This proves $m\le12n$. All active conjugators retain the stated
form.

Given just the permutation of the factors, mark the active factors
on the first side and the ends of the runs representing each old
gap. Their corresponding positions on the other side are known.
Collapse each marked run. There are now $2n-1$ ordered gap factors
in both lists. In the $2n$ positions between or outside them,
each visit appears on exactly one side. Read the pairing from
the active factors and undo the possible interchange of sides.
The markings cost $O(m)$ bits. Applying the bound for $S_N$ in
the walk reduction proves (2).

The [verifier](verify_one_letter_conjugators.py) checks the two
free products, generation formulas, shortening and the recovery
from a marked permutation.
