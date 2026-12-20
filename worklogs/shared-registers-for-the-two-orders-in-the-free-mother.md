# Shared registers for the two orders in the free mother

The [crossing interval powers](crossing-interval-powers-and-a-cyclic-quotient.md)
allow arbitrary words on $h$ positions, including independent permutations
of the positions in successive blocks. The **same** $h$ initial registers
serve every block. The price includes the changes at the registers as
well as the changes along the word.

## The free group test

Take $h,k\ge1$ and any word $t_1,\ldots,t_k$ on $1,\ldots,h$.
Use a free group on the following basis, and set $I_1=1$.
$$
 b_1,\ldots,b_h,\quad I_2,\ldots,I_h,\quad
 a_1,\ldots,a_k,\quad u_1,\ldots,u_k .
$$
The lengths in the test can be taken in **any common free basis**.
For a list $x$ write
$$
             d(x)=|x_1|+\sum_{i>1}|x_{i-1}^{-1}x_i|.
$$

Initialize $C_0=1$, and then $C_s=I_s b_s I_s^{-1} C_{s-1}$ for
$1\le s\le h$. Also initialize $W_s=1$ for $0\le s\le h$.
Read the word in its given order. At letter $i$ use $t=t_i$ and set
$$
             v_i=C_t u_i,\qquad A_i=u_i a_i u_i^{-1}.
$$
Carry out the updates
$$
 \begin{array}{ll}
 C_s\ \gets\ C_t A_i C_t^{-1} C_s A_i^{-1}&(s>t),\\
 W_s\ \gets\ v_i a_i v_i^{-1} W_s &(s\ge t).
 \end{array}                                                       \tag{1}
$$
All other entries stay fixed. At the end put $O_s=W_{s-1}I_s$ for
$1\le s\le h$. The price is
$$
        L=\sum_s|b_s|+\sum_i |a_i|
                  +d(I)+d(O)+d(u)+d(v).                          \tag{2}
$$
In particular the last list on the register side is given by
$$
       O_s=\left(\prod_{\substack{i\text{ decreasing}\\t_i<s}}
                       v_i a_i v_i^{-1}\right) I_s .              \tag{3}
$$

At fixed $h,k$ the number of different words achieving $L\le L_0$
is at most
$$
        \sum_{M\le C(h+k+L_0)} 48(2M)(2M-1)\, S_{4M}              \tag{4}
$$
for an absolute constant $C$. For $k=rh$, each successive block
of $h$ letters can be an arbitrary permutation. The basis can
depend on the entire word.

There is a stronger restriction in this **fixed matching** case.
The number of such words is at most $2^{O(h+k+L_0)}$. Indeed
the matching below, including the private pairs, and hence both
orders of symbols in the
[free subgroup test](free-subgroup-coordinates-for-the-two-orders-of-the-mother.md)
are fixed before specifying the word. The reading that proves
(4) uses total length $O(h+k+L_0)$. Record the symbol lengths
by a composition with zeros and the two noncrossing matchings
of slots by parentheses. This costs $O(h+k+L_0)$ bits. Those
data give the kernel by the free subgroup test, and the kernel
recovers the word as shown below. Thus a superexponential lower
bound via this representation would need to vary the matching.

## Centering at each chosen position

Start a step with $D_s=v_i^{-1}C_s u_i$, so $D_t=1$.
The first update in (1) conjugates $D_s$ by $a_i$ for $s>t$,
leaving the other $D_s$ unchanged. Write $D'_s$ for the result.
For $i<k$ set
$$
          r_i=u_i^{-1}u_{i+1},\qquad l_i=v_i^{-1}v_{i+1}.
$$
Moving to $t'=t_{i+1}$ then requires
$$
      D'_{t'}=l_i r_i^{-1},\qquad
      D^{\rm next}_s=l_i^{-1}D'_s r_i .                           \tag{5}
$$
These equations follow by substituting at $t'$ in $v_{i+1}=C_{t'}u_{i+1}$.
Thus one can instead take $u_1$ and the $r_i$ as basis elements
in place of the $u_i$. The $l_i$ are then determined. The motion
cost on this side is $|u_1|+|v_1|+\sum_{i<k}(|r_i|+|l_i|)$.

For example, on a move to the right one can arrange $r_i=a_i e_i$,
where $e_i$ is a fresh basis letter replacing $r_i$.
Then $l_i=a_i D_{t'} e_i$. The new registers on the right have
the form $e_i^{-1}D_{t'}^{-1} D_s e_i$, independent of the new
$a_i$ when the old $D$'s are expressed in these coordinates.
On the left they have the form
$e_i^{-1}D_{t'}^{-1}a_i^{-1}D_s a_i e_i$.
Dropping the independent $e_i$ here would lose a free generator.
The separate price (3) still applies.

## A fixed matching with two nested families

Use $q=h+k$ intervals and order their endpoints by the list
$$
        M_1,\ldots,M_h,\ G_1,\ldots,G_k,\quad
        m_h,\ldots,m_1,\ g_k,\ldots,g_1 .
$$
Match each capital with its lower case. The two families are
separately nested and every two intervals of opposite types cross.
Process $M_1$ through $M_h$ in order. Immediately after $M_s$,
process the guests $G_i$ with $t_i=s$ in increasing $i$.
Use power $-1$ at every step.

For the moment omit the fullness test. Use free letters
$c_1,\ldots,c_{2q}$ at the endpoints. Let $p_j=c_1\cdots c_j$
with $p_0=1$. Just before processing an interval from positions
$e$ to $f$, write $z$ for the current prefix through $e-1$
and $\nu z$ for the current prefix through $f$. A prefix includes
a closing at its final position and excludes an opening at the next.
The inserted opening is
$$
                    (\ z^{-1}\nu z\ )^{-1}.
$$
It multiplies the current prefixes at $e,\ldots,f-1$ on the left
by $\nu^{-1}$, with no change elsewhere. Thus to obtain an
**original** endpoint prefix from its current value, multiply on
the left by the $\nu$'s of earlier intervals covering that gap in
increasing time order.

Name the master multipliers $\mu_s$ and the guest multipliers $\nu_i$,
with respective current left endpoints $z^M_s,z_i$.
These multipliers and endpoints, omitting $z^M_1=1$ and including
the spare original prefix $p_q$, form a free basis. Indeed the
original endpoint prefixes account for all gaps except $q$.
The rule for undoing earlier updates recovers them from these
coordinates. Conversely processing the intervals from the original
prefixes recovers all the displayed coordinates, even on formal
independent inputs to the inverse.

## Reading in guest order

For each time $s$ let $Y_s$ be the product in increasing guest index
of the $\nu_i$ with $t_i=s$ seen so far in **guest** order.
The $Y_s$ start at one. Define
$$
 P_s=\prod_{j=1}^s Y_j,\qquad Q_s=\prod_{j=1}^s(\mu_j Y_j),
 \qquad C_s=Q_s P_s^{-1}.
$$
At the moment just before guest $i$ in this reading, its original
left and right prefixes are
$$
           p_{h+i-1}= Q_t z_i,\qquad
           p_{2q-i+1}=P_t\nu_i z_i,\qquad t=t_i .              \tag{6}
$$
In fact the only guest intervals covering either endpoint are the
outer ones, with smaller guest index. Among them the earlier ones in
processing order have $t_j\le t$. Their multipliers are interspersed
with those of the first $t$ masters on the left endpoint and occur
alone on the right. This proves the order of both products.

Set $u_i=P_t z_i$ and $a_i=z_i^{-1}\nu_i z_i$. Then $A_i=P_t\nu_i P_t^{-1}$.
Equation (6) gives $v_i$ and $u_i a_i$ respectively, and the actual
insertion is $a_i^{-1}$. Replacing $Y_t$ by $Y_t\nu_i$ multiplies all
$P_s$ for $s\ge t$ on the left by $A_i$, and all such $Q_s$ on the
left by $v_i a_i v_i^{-1}$. This gives (1), including the fact that
$C_t$ is unchanged. It also gives $Q_s^{\rm final}=W_s C_s^{\rm initial}$.

For a master $s$ the original endpoints are
$$
 \begin{split}
        p_{s-1}&=C_{s-1}^{\rm initial} z_s^M=I_s,\\
        p_{q+h-s+1}&=Q_{s-1}^{\rm final}\mu_s z_s^M=O_s b_s,
 \end{split}
$$
where $b_s=(z_s^M)^{-1}\mu_s z_s^M$.
Only earlier masters cover the left endpoint. Earlier masters and
all guests processed before $M_s$ cover the right one. The initial
recursion for $C$ follows since $C_s^{\rm initial}=\mu_1\cdots\mu_s$.
The actual opening is $b_s^{-1}$. All changes of coordinates are
invertible successively. On the masters use the known initial
prefix to obtain $z_s^M$ and then $\mu_s$. On the guests use
the known $P_t$ to obtain $z_i$ and then $\nu_i$.

## Accounting for every change

The original prefixes $p_0,\ldots,p_{2q}$ are therefore exactly
$$
  (I_s)_{s=1}^h,\quad
  (v_i)_{i=1}^k,\quad p_q,\quad
  (O_s b_s)_{s=h}^1,\quad (u_i a_i)_{i=k}^1.                    \tag{7}
$$
The sum of lengths of the $c_j$ is the sum of lengths of consecutive
differences in this list. Removing the right factors $b_s,a_i$
changes it by at most $2\sum_s|b_s|+2\sum_i|a_i|$. Take $p_q$
as a separate free letter of length one. After removing the right
factors, the walk cost is bounded above by twice the sum of the
four list costs in (2), plus two. This follows by connecting each
list to one at both ends. Conversely every list's internal cost and
the distance of its first position to one are bounded by the walk
cost since $I_1=1$. Hence (2) and the interval price agree up to
absolute factors, with an additive constant, in any coordinates
that keep the spare letter separate. This suffices for (4).

## Enforcing a full return

Add a private interval at every original opening. Replace its site
$c_j$ for $1\le j\le q$ by three sites carrying $\ell_j,c'_j,r_j$
in that order, paired privately at $\ell_j,r_j$, using $c'_j$ as
the original opening. Introduce the $\ell_j,r_j$ as fresh basis
letters and arrange
$$
             c'_j r_j \ell_{j+1}=c_j,\qquad \ell_{q+1}=1.
$$
All original closing sites are unchanged. This is an invertible
change of basis. Each original interval sees exactly its old
product because its opening starts at $c'_j$ and all subsequent
openings in its range are included. Thus the old steps are
unchanged. Process the private intervals last. Each reads
$\ell_j$, the single old opening power, $c'_j$, and $r_j$ in that
order. Their combined extra price is linear in $q$ and the old
price.

The binary crossing matrix has the new block form
$\left(\begin{smallmatrix}X&1\\1&0\end{smallmatrix}\right)$
with identity off-diagonal blocks, since a private interval crosses
just its designated old interval. It is invertible, so the return
$T\beta$ is full by the
[crossing matrix calculation](two-block-orders-and-a-noncrossing-matching.md#arranging-the-two-orders).
There are now $2q$ pairs. By the
[recovery of relative times](crossing-interval-powers-and-a-cyclic-quotient.md#counting-the-signs-and-the-relative-times-of-crossing-pairs)
the kernel recovered in the free subgroup test gives the relative
order of every crossing pair. In particular $G_i$ follows exactly
the first $t_i$ masters. This recovers the entire word and proves
(4).

## Changing the order of the closing positions

There is a one-sided version in which the matching itself carries
the unknown order. Let $i_1,\ldots,i_k$ be any permutation, and set
$w(i_p)=p$. Use $k$ free basis elements $A_1,\ldots,A_k$.
Choose **arbitrary** words $u_i$ in them with $u_1=1$. Set
$$
 v_i=\left(\prod_{\substack{j<i\\ w(j)>w(i)}}^{\text{increasing }j}
                      A_j^{-1}\right) u_i,\qquad
 a_i=u_i^{-1}A_i u_i .
$$
Equivalently start $C_s=1$ for all positions. At step $i$ take
$v_i=C_{w(i)}u_i$ and replace $C_s$ by $C_s A_i^{-1}$ just for
$s<w(i)$. Use the price
$$
       L'=\sum_i |a_i|+d(u_1,\ldots,u_k)+d(v_{i_1},\ldots,v_{i_k}).
$$
The number of permutations with $L'\le L_0$ is bounded as in
(4), now with $h=0$. A word on $h$ positions can specify the
order by sorting occurrences first by their letter and then by
input position. For independent permutations in successive blocks
of $h$ letters this recovers every entry, since the number of
occurrences of each letter is known.

Indeed use $k$ opening positions in input order and close them
in order $i_k,\ldots,i_1$. Process the intervals in opening order.
Just before opening $i$, all earlier intervals cover the left
endpoint, and precisely those with $w(j)<w(i)$ cover the right.
Using the same undoing rule as in (6), put
$$
       P=\prod_{j<i}\nu_j,\qquad
       Q_s=\prod_{\substack{j<i\\w(j)\le s}}\nu_j .
$$
Choose $A_i=P\nu_i P^{-1}$ and, temporarily, $u_i=Pz_i$ with
independent $z_i$ except for $z_1=1$. Then
$C_s=Q_s P^{-1}$ follows by induction, since $P$ acquires
$\nu_i$ on the right at every step while $Q_s$ acquires it only
if $w(i)\le s$. The endpoint prefixes are $u_i,v_i a_i$
and the opening insertion is $a_i^{-1}$. These coordinates
are invertible exactly as before. To use the prescribed words
$u_i$ instead, take $u_i e_i$ in those coordinates with fresh
basis letters $e_i$ for $i>1$. This substitution is invertible
because the $A_i$ are kept. Each $v_i$ acquires the same right
factor, and $a_i$ is conjugated by $e_i$. This adds only $O(k)$
to the price. Include the spare prefix and the private pairs as
before. The matching reads the entire permutation.

### A basis from later larger positions

One explicit choice with $u_i=1$ uses $n(j)$, the first position
after $j$ with $w(n(j))>w(j)$. If absent use a terminal with value
one. In fresh coordinates $x_j$ take
$$
                    A_j^{-1}=x_j^{-1} x_{n(j)} .
$$
This is invertible by descending $j$. For $1\le p<k$ read the
ranks $w(j)>p+1$ strictly between positions $i_p$ and $i_{p+1}$
in increasing position order. Write $f_p$ for the number of strict
descents in this list. Then $L'=O(k+\sum_p f_p)$.

In fact $v_{i_p}^{-1}v_{i_{p+1}}$ consists of the product of
$A_j^{-1}$ on this list if $i_p<i_{p+1}$. In the other direction
it is the inverse of that product with $A_{i_{p+1}}^{-1}$
prepended inside the inverse. Both statements follow by deleting
the common prefix. Each increasing run telescopes to at most two
letters since consecutive positions $j,j'$ of a run satisfy
$n(j)=j'$. The initial $v_{i_1}$ costs at most $2k$. The estimate
alone gives no family of the required size.

[Direct checks of both orders, register updates, prefixes and insertions](verify_shared_coset_registers.py)
