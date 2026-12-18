# Linearly many product cycles survive both the group and the numerical tests

In the [split cubic test](commutators-splitting-the-cubic-return-into-many-cycles.md) of the flag mother $\Gamma=A_4*_{C_3}S_3$ there are passing inputs on $7m$ names in which $T=Q^{-1}P$ has
$$
                  \text{one }3m\text{-cycle},\qquad
                   m\text{ triples},\qquad m\text{ fixed points}.
$$
This holds in particular for every $m=4r+3$ with $r\ge0$. We give a substitution for **any** passing input on $m$ names of the [fixed-origin test](return-to-the-cubic-equation-at-a-fixed-residue.md). The point-stabilizer quotient is unchanged. All products act on the right.

## Transports

Write the starting data as $a,q,J,I$ with $a^3=q^3=1$, $0a=0$, $\ell=q^{-1}a$ the numerical successor and $I=q^{-1}J^{-1}q$. Both $I,J$ are prefixes of $\ell$. The input word test uses
$$
                x_{ja}x_{ja^2}=x_{jJ^{-1}q}x_{jJ^{-1}q^2},             \tag{1}
$$
shortening the left side at zero to $x_0$. Use seven residues in the order $7j+i$ with full successor $L$. Use the following residue permutations and copy transports, with every unlisted transport trivial.

| Permutation | On residues | Copy transports |
|---|---|---|
| $b$ | $(0\,1\,2\,3\,5)$ | |
| $f$ | $(0\,1)(2\,6)(3\,4)$ | |
| $d$ | $(0\,6)(4\,5)$ | $J$ at 6 |
| $h$ | $(0\,2)(5\,6)$ | $I$ at 2 |
| $Q$ | $(0\,1\,6)(2\,5\,3)$ | $q$ everywhere |
| $P$ | $(1\,5\,3)(2\,4\,6)$ | $a$ at 0 and $q$ elsewhere |

Set $c=(bd)^{-1}L$ and $g=(fh)^{-1}L$. The first fixes all residues with transport $J^{-1}\ell$ at 6 alone. The second transposes 3 and 5 with its sole copy change $I^{-1}\ell$ at 0. Thus the total lengths in the two factorizations are
$$
  6m+|J|+|J^{-1}\ell|=6m+|I|+|I^{-1}\ell|=7m-1 .
$$
For $u=b^{-1}fb$ the permutation $H=u h u^{-1}$ induces $(0\,1)(3\,4)$ with transport $I$ at 1 alone. Thus $dQ=QH^{-1}$ by $Jq=qI^{-1}$. The permutation $T=u f^{-1} L$ has residues $(0\,2\,1)(3)(4\,6\,5)$ with the sole change $\ell$ at 1, which proves the asserted cycle counts. We have $P=QT$ since $0Q$ on residues is 1 and $q\ell=a$. The cube and fixed-origin conditions follow immediately.

## The normal generators

For each row at residue $i$ write only the residues of the two letters on either side. At every $i\ne0$ starting in copy $j$, both first letters have copy $jq$ and both second letters have copy $jq^2$.
$$
\begin{array}{c|cccccc}
 i&1&2&3&4&5&6\\ \hline
 \text{left}&53&46&15&62&31&24\\
 \text{right}&60&53&25&32&44&16
\end{array}
$$
Rows 3 and 4 identify $1=2$ and $6=3$ copy by copy. Row 6 gives $4=6$ and row 5 gives $1=4$. Row 2 gives $5=4$ and row 1 gives $0=3$. These shorthand equalities identify the corresponding letters in every copy, using only free cancellation. The only remaining rows have residue 0. Their left letters have copies $ja,ja^2$ and the right ones have copies $jJ^{-1}q,jJ^{-1}q^2$. This is exactly (1) with the same single shortened product.

## The other numerical return

Here are reproducible word details of the double substitution. In the table of the split cubic test expand $\widehat U\widehat D\widehat V\widehat D^{-1}$ around its seven-residue cycle, use $L=B^{-1}P$ and cancel cyclically. With lower-case letters denoting the corresponding permutations $Q,P,b,f,d,h$ in the present table and upper-case letters denoting their inverses, the resulting word up to cyclic rotation is

    qBfbhqBfbFbQBFbqBfBFbQpqBfbhqdPHBFbQp

For this line only, the first two symbols in the alphabet are written as lower-case q and p for the seven-residue permutations, distinct from the starting action on $m$ copies.

Reading this word on the present table has residue cycle $(0\,4\,2\,1\,6\,5\,3)$. In **numerical residue order** the copy words, with the starting notation restored, reduce to
$$
      q I q^{-1},\quad 1,\quad 1,\quad
      q J a^{-1} I^{-1} q^{-1} a,\quad 1,\quad 1,\quad q a q I.
$$
The return in cycle order is therefore
$$
                 q I a q I q J a^{-1} I^{-1} q^{-1} a .
$$
This is a cyclic rotation after cancellation of $U D V D^{-1}$ in the starting test, with $U=\ell^{-1}I$, $V=\ell^{-1}J$, $D=a^{-1}U a$. Hence fullness is equivalent. The construction recovers the starting data directly from the transports.

## Passing inputs at arbitrarily large size

Use $m=4r+3$. Write
$$
              A_i=4i,\quad B_i=4i+1,\quad C_i=4i+2,
              \quad D_i=4i+3
$$
for $0\le i\le r$, omitting $D_r$. Use the disjoint cycles
$$
 q=\prod_{i=0}^r (A_i\, C_i\, B_i),\qquad
 a=\prod_{i<r}(C_i\, D_i\, A_{i+1}),\qquad
 J=\prod_{i=0}^r (A_i\, B_i)\prod_{i<r}(C_i\, D_i).
$$
Thus $I$ pairs $C_i,A_i$ and $B_i,D_i$ when both sites exist. By direct multiplication, $\ell=q^{-1}a$ is the concatenation in cycle order of
$$
       (A_i,B_i,D_i)_{i=0}^{r-1},\quad A_r,B_r,\quad
          C_r,C_{r-1},\ldots,C_0 .
$$

Both matchings are noncrossing in this order. Name the sites along $\ell$ starting at $A_0$. The second return $U D V D^{-1}$ is also full. Its cycle, in the original names, reads
$$
       A_0,\quad (B_i,C_i,D_i)_{i=0}^{r-1},\quad B_r,C_r,\quad
             A_r,A_{r-1},\ldots,A_1 .
$$
This follows by applying the displayed permutations to each of the four types, with the final descending list empty for $r=0$.

Use the site name for its letter in (1). The shortened row gives $C_0=1$. The $B_i$ rows give $B_i=C_i$. For $i<r$, rows $C_i,D_i,A_{i+1}$ respectively give
$$
 A_{i+1}=D_i,\qquad A_{i+1} C_i=B_i A_i,\qquad
 C_i D_i=A_{i+1} C_{i+1}.
$$
Induction gives all $C_i=B_i=1$ and all $D_i,A_i$ equal. The last $C_r$ row reads $C_r^2=B_r A_r$, killing the common letter.

The number of cycles is consequently unbounded even after every check. The substitution ties the actions on the short cycles to the same $q$ on copies. Counting independent registrations of those cycles would require a further argument.

[Symbolic clock check, word reduction and direct lifts](verify_many_cubic_cycles.py)
