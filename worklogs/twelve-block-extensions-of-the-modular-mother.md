# Twelve blocks with the whole coefficient image fixed

Use the modular mother
$$
 M=C_2*C_3=\langle b,z\rangle,\qquad
 y=bzbz^{-1}b,\qquad P=\langle y,z\rangle,\qquad w=bzbzbz^{-1}.
$$
The words $yz$ and $w$ are cyclic shifts. Use rightmost action
first. Passing means that the coset stabilizer $H$ is normally
generated **inside $H$** by its intersections with conjugates of
$\langle w\rangle$. We work with transitive actions in which $b,z$
have no fixed points, so $H$ is torsion-free.

Fix permutations $Y,Z$ on $n$ names, transitive together, with
$$
                   c(Y)+c(Z)+c(Y^{-1}Z)=n+2 .
$$
Here $c$ counts cycles. We prescribe the full action of $P$ on
$12n$ names. The extensions to $M$ over one fixed block action
correspond bijectively to the solutions of
$$
             K^2=Y K Z .                                          \tag{1}
$$
The filled stabilizer is exactly
$$
             \langle x_i\mid x_i x_{Ki}=x_{Zi}\rangle .           \tag{2}
$$
All extensions have $2n+2$ cycles of $w$.

Now take the coefficients of the
[symmetric extension theorem](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md).
In particular $n\ge10$, $\langle Y,Z\rangle=\mathfrak S_n$,
$Y$ is an even involution and $Z$ is odd with a seven-cycle.
For these coefficients the following hold simultaneously.

* The image of $P$ is already the image of $M$, of order
  $324\cdot 2^9(n!/2)^{12}$. The kernel of its action on the
  twelve blocks contains $A_n^{12}$.
* Its only nontrivial proper systems of imprimitivity have twelve
  blocks of size $n$ and four of size $3n$, one system of each size.
* Different $K$ give distinct normal cores of $H$ in $M$, hence
  distinct subgroup conjugacy classes. There is no marking factor.

For $E_n$ the maximum number of passing extensions with one such
fixed coefficient action (using the full hypotheses of the cited
theorem), and $V_r$ the [minimal-return count](one-return-in-the-modular-mother.md),
$$
 \begin{aligned}
 E_n&\le V_{2n},\qquad E_n\le 48S_{6n},\\
 S_N&\le C^N \max_{360N+4\le n\le420N+5}E_n .
 \end{aligned}                                                      \tag{3}
$$
Indeed the cited theorem gives the last two inequalities on the
same roots with the same group (2). Thus even when **both the
image group and its generating pair from $P$ are fixed**, an
exponential bound here suffices for the unrestricted question.
A divergent log count per sheet here likewise suffices.

## The homomorphism on the two generators

Take twelve blocks numbered $0,\ldots,11$. The generator $z$ cycles
the consecutive triples forward with no change of sheet. Prescribe
$y$ by the following pairs and forward transports. Reverse arrows
always take inverse transports.
$$
\begin{array}{c|cccccc}
       &0\to2&1\to5&3\to8&4\to9&6\to7&10\to11\\ \hline
 y     &1&1&1&1&Z^{-1}&Y
\end{array}
$$
The three pairs joining distinct triples form a spanning tree on
them. The two remaining nonidentity transports generate the
coefficient action on a fibre. Thus the action of $P$ is transitive.
On blocks $yz$ has cycles
$$
             (0\,5\,8\,7\,3\,9\,11\,4\,1),\quad(2),\quad(6),\quad(10).
$$
Their transports are $YZ^{-1},1,Z,Y^{-1}$ respectively. This
gives $2n+2$ returns and the plane equality on $12n$ names.

Require $b$ to induce the following six pairs. Use capital letters
for their unknown transports.
$$
\begin{array}{c|cccccc}
       &0\to3&1\to6&2\to9&4\to7&5\to11&8\to10\\ \hline
 b     &A&B&C&D&E&F
\end{array}
$$
Evaluating $bzbz^{-1}b$ on the six forward pairs of $y$, in the
order above, gives
$$
 C^{-1}EA=1,\quad E^{-1}FB=1,\quad F^{-1}CA^{-1}=1,\quad
 CB^{-1}D=1,\quad DAB^{-1}=Z^{-1},\quad ED^{-1}F^{-1}=Y .
$$
The first four give
$$
       E=F,\qquad B=1,\qquad A=F^{-1}C,\qquad D=C^{-1}.
$$
The last two say $Z=C^{-1}FC$ and $Y=FCF^{-1}$.
Set $K=FC$. Then $F=Y^{-1}K$ and $Z=K^{-1}FK$, which gives
(1). Conversely put $F=Y^{-1}K$ and $C=F^{-1}K$ and read every
transport from the formulas. These are identities in an arbitrary
group.

## Why the reduction keeps the full stabilizer test

Use the Schreier presentation with a redundant generator $y$ and
the relation $y=bzbz^{-1}b$. In particular $y^2=1$. Put labels
from an arbitrary group on the steps, multiplying in traversal
order. Pin a spanning tree in the $y,z$ graph. Killing all first
returns of $w$ is equivalent to killing those of $yz$, including
access paths. The $y,z,yz$ circuit relations force all $y,z$
labels to be one. Indeed the connected incidence graph of $y$
and $z$ cycles with one edge per name has the plane equality just
computed. Contract a spanning tree, then strip the noncrossing
remaining pairs by the face equations. This is the
[tree elimination in the cubic comparison](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md#one-unknown-permutation).

The six equations now hold with transports in the group of
permutations of the sheets with a label on each arrow. In that
group $Y,Z$ have trivial labels. The same reversible elimination
leaves a lift of $K$ with one variable $x_i$ on each arrow.
Its square reads $x_i x_{Ki}$ while $YKZ$ reads $x_{Zi}$. This
proves (2) by substitutions for arbitrary noncommuting labels.
No other return relations remain.

## The image of the coefficient subgroup

Let $T$ be the group on twelve blocks generated by the displayed
$b,z$ without transports. It is also generated by the displayed
$y,z$ on blocks. The following small calculations are reproduced
by the [finite verifier](verify_twelve_block_modular_extensions.py).

1. The two groups have order 324. The orbit of $\{2,6,10\}$
   consists of the four triples
   $$
        \{0,7,11\},\quad\{1,8,9\},\quad\{2,6,10\},\quad\{3,4,5\}.
   $$
   The stabilizer of 2 fixes its triple pointwise and is transitive
   on the other nine sites.
2. For the signed block permutations, give $z$ all positive signs.
   For $y$ the only negative pair is $6,7$. For $b$ the negative
   pairs are $0,3$ and $5,11$ and $8,10$. Both generated signed
   groups have kernels of order $2^9$ over $T$.

For the second calculation $F=K Z K^{-1}$ is odd, $C=F^{-1}YF$
is even, and the other signs follow. To check the kernel sizes,
choose one word for each element of $T$ by search starting at the
identity. Append each generator in turn and compare the signs at
the twelve sources with those for the chosen representative of
the new permutation. The binary differences span dimension nine
in both cases. These are the signs of the Schreier generators of
the kernel, since following the appended word by the inverse
representative returns to the same blocks.

The stabilizer calculation leaves only the four-triple system
on the blocks. Indeed an equivalence class containing 2 and
any site outside its triple has at least ten sites, so fills
the transitive set. A two-element class inside the triple would
partition all triples into pairs, impossible by odd size.

Let $N$ be the kernel on blocks in the image of $P$. On each
block the block stabilizer acts by $\mathfrak S_n$ since we can
read both coefficients from that block by the tree. The projection
of $N$ is normal there. The element $(yz)^9$ lies in $N$, is
trivial on block 2 and acts nontrivially on 6 and 10 by $Z^9$
and $Y^{-9}$. Here $Y$ is nonidentity by symmetric generation.
Transitivity and simplicity give $A_n$ in every projection of $N$.
Thus $[N,N]$ projects onto each $A_n$.

Equality of projection kernels on $[N,N]$ defines a $T$-invariant
equivalence on the blocks. It separates 2 from 6. Indeed take
the commutator of $(yz)^9$ with an element of $N$ whose projection
on 6 does not commute with $Z^9$, possible since the centralizer
of $A_n$ in $\mathfrak S_n$ is trivial. The preceding classification
forces all classes to be singletons. Consequently
$$
                          [N,N]=A_n^{12}.
$$
For completeness, induct on the number of factors of a subdirect
product of nonabelian simple groups with distinct projection
kernels. The kernel on the first factors projects either trivially
or onto the last one by normality. In the former case the last
factor is a quotient of the preceding direct product, hence one
of its factors by simplicity and commutation. This repeats a kernel.

Taking signs now gives the stated order of the image of $P$.
The signed upper bound for $M$ is the same and $P\le M$, so the
two images coincide. Since the independent $A_n$ factors act
primitively within blocks, a nontrivial invariant equivalence
identifies each entire block. Indeed a pair across two blocks
forces the same conclusion by moving just one end. This proves
the assertion on imprimitivity.

Finally, if two extensions had the same kernel in $M$, the two
surjections onto this common image would differ by an automorphism
fixing the image of $P$ pointwise. That is the identity. The six
transports recover $K$, proving the distinctness assertion.
