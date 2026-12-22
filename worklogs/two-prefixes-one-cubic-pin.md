# Two cubic permutations, two prefixes and a single deleted equation

Take $k\ge1$ names with $T$ the standard full cycle. Products
of permutations act rightmost first. Write $P\le T$ for a prefix,
meaning $c(P)+c(P^{-1}T)=k+1$. Word products below have the
displayed order.

Choose $u,w,P$ and a distinguished name $o$ satisfying
$$
             u^3=w^3=1,\qquad w^{-1}u=T,\qquad uo=o,
             \qquad P\le T,\quad Q=u^{-1}Pu\le T^{-1}.           \tag{1}
$$
Singletons are allowed in either cubic permutation. Use one
letter $y_i$ per name, with the following group test.
$$
 y_o=1,\qquad y_{u i} y_{u^2 i}=y_{w P i} y_{w^2 P i}
                                      \quad(i\ne o).             \tag{2}
$$
The test asks that the presented group be trivial. It does not
ask that $P$ fix $o$.

If $L_k$ counts the named choices in (1) passing (2), then
$$
                         L_k\le 288 k\, S_{12k}.                 \tag{3}
$$
In particular any unbounded logarithmic rate for these choices
would suffice for the sphere lower bound. The construction
accounts for the pinned equation and for forgetting all names.

## From the prefixes to the mother

Use $6k$ sites $a_i^\pm,b_i^\pm,c_i^\pm$.
A large cycle on one of these families means the order
$i^+,i^-$ with $i$ running in $T$ order. Take
$$
 \lambda=T^{-1}P,\qquad H=T^{-1}u\lambda u^{-1},\qquad
 \rho=u H u^{-1}.
$$
Then
$$
        u\lambda=wP,\qquad u H u=w^2P,\qquad
        \rho=w^2Pu^{-2}=TQ.                                     \tag{4}
$$
In particular $c(\lambda)+c(P)=c(\rho)+c(Q)=k+1$.

The three permutations of the mother are $A,D,E$. First use
an auxiliary $E_0$.

* $A$ is large on $a$ and interchanges $b_i^\pm,c_i^\pm$ at
  each sign.
* $D$ is large on $c$ and interchanges $a_i^\pm,b_i^\pm$ at
  each sign.
* $E_0$ has the following cycles for every $i$
  $$
      (a_i^+\ a_i^-\ c_{T^{-1}u i}^-\ c_{u i}^+),
                 \qquad (b_i^+\ b_{H i}^-).
  $$

Every pair is transitive. In the $A,D$ incidence graph all
the paths through the small cycles join the two large cycles.
In each of the other two graphs every four-cycle meets the
large cycle and every small cycle meets a four-cycle.

The cycles of $DA^{-1}$ are the triples
$(a_i^+,b_{T^{-1}i}^-,c_i^+)$ and $(a_i^-,b_i^+,c_i^-)$.
For the other differences the following gives first returns,
with the displayed signs specifying the sets of $k$ sites.
$$
\begin{array}{c|ccc}
 &\text{fixed sites}&\text{cycles of length three per return}
                     &\text{cycles of length two per return}\\ \hline
 E_0 A^{-1}&a^-&a^+:\ P^{-1}&c^+:\ T H\\
 E_0 D^{-1}&c^+&c^-:\ Q&a^-:\ H^{-1}
\end{array}
$$
For example $a_{T i}^+$ in the first row goes through
$c_{T^{-1}u i}^-$ and $b_{H^{-1}T^{-1}u i}^+$ to
$a_{\lambda^{-1}i}^+$. The two first-return lengths in each
row and the fixed sites exhaust the $6k$ sites.
Since $TH$ is conjugate to $\lambda$ and $H$ to $\rho$, both
differences have $2k+1$ cycles. Thus all pairs are connected
plane. The three permutation cycle counts sum to $6k+2$.

## Pinning one comparison

First split $(b_o^+\ b_{H o}^-)$ into singletons, obtaining
$E'$. This preserves planarity of each affected pair. For
either $R=A,D$, the two sites lie in distinct cycles of
$E_0 R^{-1}$ by the table. Indeed in the first row $b^+$
belongs to the length-three returns and $b^-$ to the length-two
returns, with the assignments exchanged in the second row.
The split joins those two difference cycles, while the
permutation cycle count increases by one. The connectivity
argument is unchanged.

Now insert $b_o^+$ immediately before $a_o^+$ in the $E'$ cycle
containing $a_o^+$, leaving $b_{H o}^-$ fixed. This defines $E$.
It is left multiplication of $E'$ by the transposition of these
two insertion sites. We have
$$
             E' A^{-1}b_o^+=a_o^+,\qquad
             E' D^{-1}a_o^+=b_o^+ .
$$
The first equality uses $uo=o$. Thus this step splits a cycle
in each difference, restoring both plane tests and all original
cycle counts. The pair graphs stay connected. Neither move
requires any condition on $Po$.

## Full group calculation

Use the [triangle presentation](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md)
of $A,D,E$, pinning the two large cycles of $A,D$. Write
$X_i^\pm,Y_i^\pm$ for the letters at the small $A,D$ cycles
through $b_i^\pm$. Write $z_j$ for the $E$ letter on the cycle
through $a_j^+$. The $a,c$ equations give
$$
   Y_i^\pm=z_i^{-1},\qquad
   X_i^+=z_{u^{-1}i}^{-1},\qquad X_i^-=z_{u^{-1}T i}^{-1}.
$$
At a surviving two-cycle of $E$ eliminate its letter between
the $b_j^+$ and $b_{H j}^-$ equations. With $x_j=z_j^{-1}$
this gives
$$
          x_{u^{-1}j} x_j=x_{u^{-1}T H j} x_{H j}.
$$
The singleton at $b_{H o}^-$ simply defines its letter. The
new site in the cycle of $z_o$ gives $x_o^2=x_o$ since $uo=o$.
Set $y_i=x_{u^{-1}i}$, put $j=u i$ and use (4). The surviving
equations are exactly (2), with no commutations. Every
elimination was by a defining equation.

## Counting and recovery

The [six-return comparison](a-single-imprimitive-target-for-sphere-triangulations.md#counting-on-one-block-with-six-words)
uses at most $24$ vertex colourings and two choices of shore.
That count applies to every transitive action here, independently
of the generated permutation group. Thus there are at most
$48 S_{12k}$ simultaneous classes of such passing triples. Naming $A,D$ in the fixed coordinates costs at most
$6k$ choices since they generate a transitive group. From $E$
the unique five-cycle recovers $o$ from its positive $b$ site.
Remove that site and pair it with the sole singleton, recovering
$E_0$. Its four-cycles give $u$ by their positive $c$ sites,
and the two-cycles give $H$. Equations (4) and (1) recover
$P,w$. This proves (3).

## A repair with positive cycle rank

With zero-based names take
$$
 \begin{aligned}
 k&=7,\quad o=0,\quad
 u=(1\ 2\ 4)(3\ 6\ 5),\\
 w&=(0\ 5\ 1)(3\ 4\ 6),\qquad
 P=(2\ 4)(5\ 6).
 \end{aligned}
$$
Here $w=uT^{-1}$ and $Q=(1\ 2)(3\ 6)$ satisfies the other
prefix test. The incidence graph of the $u,w$ cycles is
connected, with seven edges and six vertices, hence cycle
rank two. For $P=1$ any binary flow on that graph satisfies
the unpinned relations, since the two cycle sums at every
edge agree. Such a flow also vanishes at the pin, a leaf.

With the displayed $P$, use the rows of (2) in order
$4,5,3,2,1,6$. Successive cancellations give
$$
 y_1=y_2,\quad y_6=y_4,\quad y_5=y_4,\quad y_1=y_3,\quad
 y_2=y_0,\quad y_5=y_1 .
$$
The pin kills all letters. This example shows that the two
prefixes can remove a genuine group obstruction.

[Checks of both returns, pinning, ordered group rows and inverse
recovery](verify_two_prefixes_one_cubic_pin.py) cover 446 lifts,
including 338 with $Po\ne o$. The verifier also checks the
noncommuting cancellations in the seven-name example.
