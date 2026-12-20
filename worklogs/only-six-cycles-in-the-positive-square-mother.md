# Only six-cycles in the positive square mother

A single cycle type suffices for the unknown permutation. Moreover,
the square test needs only positive products of two letters equated
to one letter. We start from the
[untwisting on six signed sites](untwisting-six-slot-returns-in-the-klein-mother.md).
The substitutions below remove its fixed points, cuts and negative
signs.

## Growth equivalence

Take $6\mid d$, fix the full order on $d$ names, and fix two
prefixes $Y,Z$ of that order with $\langle Y,Z\rangle$ transitive.
Count permutations $C$ **entirely of six-cycles** with
$$
   C^2=Y C Z,\qquad
     \left\langle x_i\ \middle|\ x_i x_{C i}=x_{Z i}
                       \quad(1\le i\le d)\right\rangle=1.       \tag{1}
$$
Write $K_d$ for the maximum count over the fixed pairs and $M_d$
for the sum. For an alternative normalization, fix a single $C$ of
that cycle type. Count $q$ **up to the centralizer of $C$** such that
$\langle C,q\rangle$ is transitive, the words in (1) with $Z=q$
present the trivial group, and
$$
          c(q)+c(q C^{-1})+c(q C q C^{-2})=d+2,                 \tag{2}
$$
where $c$ counts cycles. Call this count $J_d$. For some absolute $B$,
$$
\begin{split}
         J_d&\le M_d\le 144d\, S_{6d},\qquad
         K_d\le M_d\le 16^d K_d,\\
         S_N&\le B^N\max_{\substack{216N\le d\le240N\\6\mid d}} J_d.
\end{split}                                                       \tag{3}
$$
Thus either an exponential bound or an unbounded logarithmic rate
transfers between the original problem and any one of these three
counts. In particular the maximum count over the prefixes retains
the growth question with no factorial change of scale.

For (2) put $Z=q$, $Y=C^2 q^{-1} C^{-1}$. Then
$c(Y)=c(q C^{-1})$ and $c(Y^{-1}Z)=c(q C q C^{-2})$.
The pair $Y,Z$ must act transitively. Indeed for values $u_i$
constant on its orbits the assignment $x_i=u_i^{-1}u_{C i}$
satisfies (1), so triviality forces the orbits to be $C$-invariant.
The [cycle joining argument](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions)
now gives a common full order above $Y,Z$. Naming it gives at
least one entry in $M_d$ for every class counted by $J_d$. The
upper bound for $M_d$ follows from the
[three-block comparison](a-twisted-square-in-the-three-block-mother-action.md).
The prefix count gives $M_d\le16^d K_d$.

## Starting equations

Use the notation of the
[four-colour input](untwisting-six-slot-returns-in-the-klein-mother.md#the-four-colour-input).
In this section $a,b,c,d_0$ are the four colours, $m=12N$ is
the number of black sites, every $ac$ circuit has two black sites,
and there are $t\le m/3$ selected $bd_0$ circuits. We use the
following direct consequence of the group proof there. Start with
one triple $(x_i,y_i,z_i)$ per black site and one $(y'_j,x'_j,z'_j)$
per white site. The original equations are
$$
\begin{array}{ll}
 x'_{a i}=y_i z_i, & x_i=z'_{a i} y'_{a i},\\
 y'_{c i}=z_i x_i, & y_i=x'_{c i} z'_{c i},\\
 z'_{b i}=x_i y_i, & z_i=y'_{d_0 i}x'_{d_0 i}.
\end{array}                                                       \tag{4}
$$
In each $ac$ circuit use its one selected black $i$ and set
$x'_{a i}=1$, dropping the corresponding product. If the circuit
is on $T_{ac}$, also set $x_i=1$ and drop its product. Otherwise
impose $x_i=(z'_{a i}y'_{a i})^{-1}$. At the selected black $i$
of each circuit on $T_{bd_0}$ set $z'_{b i}=1$ and drop its product.
This system is trivial over every group. Indeed the proof of
[restoration](untwisting-six-slot-returns-in-the-klein-mother.md#restoring-the-missing-b-equations)
recovers the dropped $b$ equations before using any singleton
relations, so this last direct pin has the same effect as the
singleton used there.

We now implement *all* these changes with positive equations.
Write $C$ for the permutation of slots in the displayed triple
orders, allowing extra cycles as they are inserted. Each product
starts at a slot and uses its $C$ successor. The permutation $q$
maps each start to the target variable of its product.

## Two six-cycle substitutions

Suppose a product $u$ has target $w$. Add a new six-cycle
$(A,B,C_1,D,E,F)$ and send $u$ to $A$ instead. The table gives
the targets of the six products in order.
$$
\begin{array}{c|cccccc}
  &AB&BC_1&C_1D&DE&EF&FA\\ \hline
 \text{set }w=1      &C_1&B&w&E&F&D\\
 \text{set }w=u^{-1} &D&F&B&E&C_1&w
\end{array}                                                       \tag{5}
$$
In the first row $C_1=D=E=1$, $B=F=A^{-1}$, giving $w=1$ with
no constraint on $u$. In the second $D=1$, $B=C_1=A^{-1}$,
$F=A^{-2}$, $E=A$, so $w=A^{-1}$. These are unique extensions
without any commutativity assumption. In either case the target
list uses the original target and all the new slots once, including
the feed into $A$.

Use (5) on the two products of the first line of (4) at each
selected $ac$ site and on the selected $b$ products. There are
$2c_{ac}+t=m+t$ substitutions.

Finally expand **each original triple** $(x,y,z)$, written in
its cyclic order, to $(x,y,z,f,g,h)$. Leave the products $xy,yz$
in place. Put
$$
                  z f=h,\qquad f g=g,\qquad g h=f
$$
and send $h x$ to the former target of $z x$. This gives precisely
$f=1,\ h=z,\ g=z^{-1}$ and restores $z x$. The revised targets are
again a permutation. We now have just six-cycles, with
$$
                    d=12m+6(m+t)=18m+6t.
$$
This lies in the range in (3). The group is trivial by the exact
substitutions. Transitivity of $C,q$ is preserved since the original
triples are joined according to the connected four-colour graph.
Each replacement (5) just routes one of those links through its
new cycle, and extending an original triple keeps all memberships
and inter-cycle links.

## Cycle counts

For any stage with $k$ slots use two auxiliary permutations on
signed slots,
$$
\begin{array}{c|cc}
       &+i&-i\\ \hline
 U     &+q i&-q C^{-1} i\\
 W     &-q C^{-2} i&+q C i .
\end{array}                                                       \tag{6}
$$
The sum $c(U)+c(W)$ is exactly the left side of (2), by squaring
the sign-exchanging $W$ and counting its orbits on one sign.
Initially, before any changes to (4), let $\sigma=q C$.
It pairs $x_i$ with $x'_{a i}$, $y_i$ with $y'_{c i}$, and
sends $z_i$ to $z'_{b i}$ and $z'_{d_0 i}$ to $z_i$. Thus
$W$ applies $\sigma$ and exchanges signs, giving
$c(W)=4m+2c_{bd_0}$. The cycles of $U$ are those of
$\sigma C^{-1}$ and $\sigma C$, with lists of alternating colours
$(ab,ac,cd)$ and $(ac,bc,ad_0)$ respectively. By the $abd_0$
and $bcd_0$ equalities in the input,
$$
              c(U)+c(W)-k=2(c_{ac}+t+1).
$$

For each use of (5), delete its six slots of both signs by first
return in (6). The old $U$ is unchanged after deletion. For $W$
the new first return interchanges the two images $+w,-w$ of the
old target. The numbers of additional cycles wholly on the new
sites are
$$
\begin{array}{c|cc|cc}
 &\text{exit signs for }U&\text{exit signs for }W
 &\text{extra }U&\text{extra }W\\ \hline
 w=1      &+,-&-,+&5&0\\
 w=u^{-1} &+,-&-,+&3&2 .
\end{array}
$$
Here each entry uses starts $+A,-A$ respectively and exits to
a sign of $w$. For example the two $W$ paths for the first row are
$$
 (+A,-F,+C_1,-C_1,+E,-w),\quad
 (-A,+B,-D,+F,-E,+D,-B,+w).
$$
For the second they are $(+A,-C_1,+E,-B,+B,-w)$ and
$(-A,+F,-E,+w)$, leaving two cycles. For $U$ the internal cycles
in the first row are $(+B),(-B,-C_1),(+D,+E,+F),(-E),(-F)$.
In the second they are $(-B,-D),(-C_1,-F),(-E)$.
All these traces come from (6), so they also hold if the old
target sits on the same original cycle as its product.

Each replacement therefore costs one in the excess $c(U)+c(W)-k$
before its image transposition. At a selected $ac$ site the two
image transpositions are on the two signs of $x_i$ and the two
signs of $x'_{a i}$. Initially $W$ has the two cycles
$(+x_i,-x'_{a i})$ and $(-x_i,+x'_{a i})$. The first
transposition joins these and the second splits them. All the
selected pairs are disjoint. Each $bd_0$ tree replacement costs
at most one more for its transposition. Thus the excess is at
least two.

The final triple expansions preserve this excess exactly. If
the old targets of $xy,yz,zx$ were $u,v,w$, the first exits from
$+x,+y,+z,-x,-y,-z$, bypassing $f,g,h$, are
$$
      U:\ (+u,+v,+w,-w,-u,-v),\qquad
      W:\ (-v,-w,-u,+v,+w,+u).
$$
These agree with (6) on the old triple. For example $W$ follows
$(+x,-f,+f,-v)$ and $(-z,+g,-h,+u)$. It adds no internal
cycles while $U$ adds $(+f,+g),(-f,-h),(-g)$.

Transitivity of $Y,Z$ was proved above using only the group test
and transitivity of $C,q$. The cycle inequality gives the opposite
bound on the excess. This finishes (2).

## Recovery

Mark the type of each six-cycle and its starting slot. The
expansions of black and white triples have specified positions
for their three original slots. The target of the old third
product is the present target of $h x$. For a substitution (5)
the target that was bypassed is read at $C_1D$ or $FA$ as
appropriate. Thus one recovers the original assignments in (4),
and hence the four colour matchings on abstract black and white
sites. A constant alphabet per slot suffices, even starting
from the simultaneous conjugacy class of $C,q$. The flag inverse
therefore gives the last inequality in (3).

[Checks of the substitutions, rotations, plane pairs and marked inverse](verify_positive_six_cycles.py)
