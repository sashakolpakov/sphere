# Two relative registrations suffice by a five-slot lift

Use right actions. The [three-factor reduction](three-registrations-for-the-unrestricted-mother.md)
can be compressed further. In the notation of
[the two shortest products](registering-two-minimal-products-in-the-mother.md)
it suffices to use $t=2$. In fact each of the two registrations passes
its own positive test. The degree here is at most $7500d_0$ for the
original $d_0$-slot positive input of the four-registration proof.

## Input and compatibility

On $d$ names start with pairs $(p,\pi),(b_1,s_1),(b_2,s_2)$. Write
$g_j=s_j b_j s_j^{-1}$, and require
$$
          p b_1 b_2=(\pi p\pi^{-1})g_1g_2.                     \tag{1}
$$
In each pair $(a,f)$ assume $|a|=|f|$ and $W(f;a)=1$, where
$|a|=d-c(a)$ and $W(f;a)$ has one generator per $a$-cycle and one
positive word per $f$-cycle. Require
$$
       |p|+|b_1|+|b_2|=d-1
$$
and transitivity of both $\langle p,b_1,b_2\rangle$ and
$\langle\pi,s_1,s_2\rangle$. In addition put $J=\langle\pi,s_1\rangle$.
We need
$$
         i g_1^{-1}\in iJ \qquad\text{whenever }i s_2\ne i.       \tag{2}
$$
This suffices for transitivity of
$\langle\pi,s_1,g_1s_2g_1^{-1}\rangle$: the $s_2$ joins on the
$J$-orbits have unchanged endpoints when conjugated by $g_1$.

To check (2) for the three-factor construction, use its names $M$ for
the marker and reversal operations and $U_1,U_2$ for the suffix steps.
There $g_1=g_U g_M$, with $g_U$ the conjugate of the first permutation
of $U_1$ by the second. Each transposition of $g_U$ exchanges $X_i$
with $X_b$ of a suffix triple $(X_i,Y_i,X_b)$. They are in the same
$J$-orbit since $X_i,Y_i$ belong to the same $\pi$-class and $Y_i,X_b$
are joined in $s_1$. Thus $g_U$ preserves every $J$-orbit.

The support of $s_2$ consists of suffix helpers and surviving positions
in the final reflections. All helpers used by $U_2$ are fixed by
$g_M$. On the active positions every survivor is fixed by $g_M$ except
possibly the survivor $i$ of a regular marker. For that block
$i g_M^{-1}=z_i$ since the first slot is sent to the survivor.
The local registration joins $z_i$ to $i$ modulo the $\pi$-classes
via $w_i$. These joins persist in $s_1$. This proves (2).

## Permutations of five slots

Use slots $0,\ldots,4$ with a copy of the $d$ names in each.
A label listed at slot $j$ is the transport of names on the outgoing
arrow of the indicated permutation. All unlisted labels are the identity.
Define
$$
\begin{array}{c|c|c}
        &\text{slot permutation}&\text{outgoing labels}\\ \hline
 P^{-1} &(2\ 3\ 4)       &2:p^{-1}\\
 \Pi    &(0\ 4)(1\ 3)    &2:\pi\\
 B_0    &(0\ 1\ 2)       &3:b_1,\quad 4:b_2\\
 S_0    &(1\ 4)(2\ 3)    &2:s_1,\quad 1:s_2
\end{array}
$$
On these same slots define $L$ fixing the slots, with respective
transports
$$
     (L_0,L_1,L_2,L_3,L_4)
       =(\pi^{-1}p b_1 b_2,\ p\pi^{-1}g_1,\ 1,\ p,\ p b_1).
$$
Put $B=L B_0 L^{-1}$ and $S=L S_0 L^{-1}$.

Both $P^{-1}\Pi P\Pi^{-1}$ and $B_0 S_0 B_0^{-1} S_0^{-1}$ advance
the slot by one. Their transports in slot order are respectively
$$
           u=(1,p\pi^{-1},p^{-1},1,\pi),\qquad
           v=(g_2^{-1},g_1^{-1},1,b_1,b_2).
$$
We have $L_i v_i=u_i L_{i+1}$ with cyclic subscripts. At slot zero
this is exactly (1), and at the four other slots it follows by
cancellation. Consequently
$$
 P^{-1}\Pi P\Pi^{-1}=B S B^{-1} S^{-1},
 \qquad
                  P B=(\Pi P\Pi^{-1})(S B S^{-1}).               \tag{3}
$$

## Both joins

First consider the orbits of $P,B$. The $P$ moves identify slots
$2,3,4$ at equal names and impose $p$-invariance. In the $B_0$
coordinates a name in slot $j$ is multiplied on the right by $L_j$.
The $B_0$ triples connect every site of slots $0,1$ to slot $2$.
At slots $3,4$ the additional moves on names are
$$
                p b_1 p^{-1},\qquad
                (p b_1)b_2(p b_1)^{-1}.
$$
Together with $p$ these generate $\langle p,b_1,b_2\rangle$. Thus
$P,B$ are transitive together.

For $\Pi,S$ start in slot $2$, where $\Pi$ acts by $\pi$ and the
first $S$ return acts by $s_1$. The inverse $S$ step goes from $2$
to $3$ by $L_2L_3^{-1}=p^{-1}$. From $3$ the $\Pi$ step goes to $1$
unchanged. Converting at slot $1$ to $S_0$ coordinates therefore uses
$p^{-1}L_1=\pi^{-1}g_1$. The first $S_0$ return there is $s_2$.
Thus at slot $2$ we have the additional move
$$
                 (\pi^{-1}g_1)s_2(\pi^{-1}g_1)^{-1}.
$$
This gives transitivity by (2). The slot steps also reach $4$ and $0$.

The lengths are
$$
  |P|=|\Pi|=2d+|p|,\qquad
  |B|=|S|=2d+|b_1|+|b_2|.
$$
Their sums on each of the two joins equal $5d-1$. Expanding each
product into this many transpositions gives a connected graph and hence
a tree. In particular $H=PB$ is full. This proves minimality in (3).
The two registrations $\Pi,S$ have variation $10d-2$ including the
identity endpoints by the usual transposition argument in the
four-registration proof.

## Positive tests and recovery

For $W(\Pi;P)$ the $\Pi$ doublets from slots $0,1$ eliminate their
private singleton letters. The remaining letters are the $p$-cycles
read in slot $2$ and the remaining relators there give $W(\pi;p)$.
For $W(S;B)$ use the $B_0,S_0$ coordinates. The $S_0$ singletons at
slot $0$ kill all letters from $B_0$ triples. The words alternating
slots $2,3$ then give $W(s_1;b_1)$, and those on $1,4$ give
$W(s_2;b_2)$. Hence both positive presentations are trivial.

In the target group test, each pair $(a,f)$ now requires the differences
$h_u h_{u f}^{-1}$ to be constant on the $f a f^{-1}$ cycles. These
values satisfy the positive words on $f$-cycles, giving $W(f;a)$
after renaming. Triviality of the two positive presentations forces
invariance under $\Pi,S$, hence constancy. The base pin gives the
trivial group.

Name the sites in order along $H$. Mark the sites in slot $2$.
First returns of $P,\Pi$ there recover the three-factor construction's
$p,\pi$ up to simultaneous conjugacy. Those two permutations alone
with its three masks recover the original input. Thus the additional
readback costs at most $2^{5d}$ choices, and this two-factor chart
retains the full comparison with the unrestricted problem.

[Five-slot permutation and word checks](verify_positive_to_two.py)

## Uniform cycle lengths

One local replacement in the three-factor construction gives the universal
two-factor comparison with every cycle length bounded. The degree bound
$7500d_0$ is unchanged. Replace *every ordinary pair*, those using the
common label at the closing, by the following insertions in its gap
$0,1$, with $1p=0$:
$$
 I(1)=(2,3),\quad I(2)=(4,5),\quad J(3)=(6,7),\quad J(5)=(8,9).
$$
The consecutive new slots and their classes are
$$
\begin{array}{c|rrrrr|rrr}
 &7&3&6&9&5&8&4&2\\ \hline
 p&X&T&T&Y&U&U&U&T\\
 \pi&D&K&D&E&L&E&H&H
\end{array}
$$
where $H$ is the class of the gap end and the others are fresh in
each row. Insert children between $5,8$, since $8p=5$. The gap end
still goes to $2$ by $\pi$, so use the same sibling insertions at $2$.

Number the two segments independently from zero and use respectively
$$
     b=(0\ 3\ 4),\quad s=(0\ 1)(2\ 4),
       \qquad
     b=(0\ 2),\quad s=(0\ 1).
$$
In each segment the commutator is the forward cycle and the survivor
is the first slot. Each positive group is trivial, starting with the
singleton of $s$. The $p$ joins merge $X,Y,U,T$ and the other joins
give $D=K=L$ and $E=H$. The survivors are $7,8$ with the required
ordinary orientation. The conjugate $g_M$ fixes both survivors, so the
combination with suffixes and compatibility (2) are unchanged.

Here is the cycle-length accounting for the universal input.
The initial lengths on both sides are at most three. Parity insertion
leaves $p$ lengths at most three and multiplies the maximum $\pi$
length by at most three. Subdivision retains these bounds. Markers
double the old $\pi$ lengths and have new $p$ lengths at most three.
Each ordinary or reversed gadget inherits its $\pi$ class only at
the gap end, adding at most two sites to this class. Every child
gap starts instead with a **fresh doublet** in the physical $\pi$,
as does every next sibling gap. A gap doublet is used for a single
insertion of a pair gadget. Thus the new classes have length at most
four and $\pi$ has maximum length at most eighteen. The new $p$
classes in either gadget have length at most three before sibling
insertion. Only the class containing $2$ can gain one site by that
insertion. No child touches the parent's $p$ classes.

The first update pair has lengths at most three in both permutations:
the only cycles of $s_M$ that can acquire a suffix site are doublets
at a root, each gaining just one site. The second pair consists of
involutions. Hence before the lift the bounds in order
$(p,\pi,b_1,s_1,b_2,s_2)$ are $(4,18,3,3,2,2)$. Reading the five-slot
transports gives the final bounds
$$
                   (P,\Pi,B,S)\quad (12,18,3,6).
$$
