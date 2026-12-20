# Positive triples with fixed letters in the universal twisted square

Use the [involutive square](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
of the flag mother. The following restriction keeps the full growth
problem. The proof is a substitution on permutation cycles, with
an inverse on the original group generators.

## One unknown bijection

Use rightmost composition on $n$ sites. Fix $Y,Z$ with
$$
   Y^2=1,\qquad \langle Y,Z\rangle\text{ transitive},\qquad
                    c(Y)+c(Z)+c(YZ)=n+2.
$$
Fix a division of the sites into two banks and mark the same number
$k$ of active sites in each. The banks need not have the same total
size. Choose a bijection between their active sets. Let $B$ swap its
matched pairs and fix every other site. Test
$$
             BYB=ZBZ^{-1},\qquad D=BZ\text{ preserves both banks}.
                                                                    \tag{1}
$$
In fact bank preservation can be tested before choosing the bijection.
At $i$ it says that $i,Zi$ are on opposite banks exactly when $Zi$ is
active.

Use one generator per matched pair. Write $a_i$ for the generator of
the pair at $i$, with $a_i=1$ at each fixed site. The group test is
triviality of the following **positive** presentation, one row per
pair, taking $i$ on the first bank:
$$
                     a_i a_{D i} a_{D B i}=1.                       \tag{2}
$$
Thus after ordering the active sites by their pairing, $D$ on the two
banks gives permutations $P,Q$ and the rows are $a_i a_{P i}a_{Q i}$.
The other positions of either permutation are fixed letters of value
one. All occurrences, including repeated letters, count.

Let $b_n$ be the maximum number of passing bijections for fixed data.
One may require $Z$ to have all cycle lengths at most 15. For an
absolute $L$ and $n\ge3$,
$$
       b_n\le 48n\, S_{6n},\qquad
       S_N\le L^N\max_{792N\le n<852N} b_n .                        \tag{3}
$$
For the second inequality one may take exactly $360N$ active sites
on each bank. Thus the inactive letters in a positive triple test let
it represent the unrestricted question. Omitting them altogether
would leave the constant quotient of order three.

## The group before changing the banks

With no bank hypothesis, take a permutation $D$ and an involution $B$.
Set $Y=DBD^{-1}$ and $Z=BD$. This is exactly the first equality in
(1), and $D^2=YDZ$. In the native square presentation write
$$
     x_i x_{D i}=x_{B D i},\qquad
     u_i=x_{D^{-1}i}=x_{B i}x_i^{-1}.
$$
It is equivalent over every group to
$$
            u_{B i}=u_i^{-1},\qquad u_i u_{D i}=u_{D B i},
             \qquad u_i=1\text{ at fixed sites of }B.              \tag{4}
$$
Indeed the second relation follows by $x_i=u_{D i}$, which also gives
the inverse substitution. One end of each pair suffices for that
relation. When all pairs join opposite banks and $D$ preserves the
banks, give the first end value $a_i$ and the other end $a_i^{-1}$.
Equation (4) then reads (2). At fixed $Y,Z$ the bijection is recovered
from $D$ by $B=D Z^{-1}$. The coefficient equality gives a common
full cycle above $Y,Z$ by the
[cycle joining argument](seven-block-lifts-of-the-twisted-square.md#the-block-action-and-its-first-returns).
The [three-block reading bound](a-twisted-square-in-the-three-block-mother-action.md)
now proves the first inequality of (3).

## Replacing a pair on one bank

First divide the $D$ cycles between the banks in any way. For a
$B$ pair $(i,j)$ with both sites on the same bank use twelve new
sites numbered $0,\ldots,9,12,13$, local to this pair. Add these
two disjoint cycles to $D$, putting the first on the old bank and
the second on the other bank:
$$
                 (0\,12\,2\,1\,13\,3),\qquad
                 (4\,6\,9\,5\,7\,8).
$$
Replace $(i,j)$ in $B$ by
$$
             (i\,8)(j\,9)(0\,4)(1\,5)(2\,6)(3\,7)
$$
and fix $12,13$. Every new pair joins the two banks.

To see the full effect, put $s=u_i,t=u_j$, and use $r,w,x,y$ for
$u_0,u_1,u_2,u_3$. Read (4) at those four new names. This gives
$$
              rx=1,\qquad wy=1,\qquad xwt=1,\qquad yrs=1.
$$
Hence $w=rs$ and $t=s^{-1}$. The equations at $i,j$ now say
$$
              s u_{D i}=r^{-1},\qquad t u_{D j}=w^{-1}.
$$
Substitution yields $u_{D j}=s u_{D i}$, the old relation. Conversely
from the old variables take $r=(s u_{D i})^{-1}$, $w=rs$, $x=r^{-1}$,
$y=w^{-1}$. This gives the unique extension even when old variables
coincide. In particular all old values stay unchanged and multiple
replacements can be performed at once. If the old bank is the second
one, this local calculation still uses $u$, with the sign conversion
to (2) performed afterwards.

## The numerical tests survive

The increments of $c(Y),c(Z),c(YZ)$ are respectively $7,1,4$.
For $Y$ count the new $B$ cycles, since they are conjugate.
To check $Z=BD$, start just before applying $B$ at $i$ or $j$.
For $YZ$ use its conjugate $BD^{-1}BD^2$ and record two phases,
phase 1 applying $B$ and then $D^{-1}$, phase 2 applying $B$ and
then $D^2$, alternating. For $Z$ let phase 0 apply $B$ and then
$D$ throughout. The table lists successive **images under $B$**
up to the first exit. Each exit uses the original phase.

| Entry | Phase 0 | Phase 1 | Phase 2 |
|---|---|---|---|
| $i$ | $8,0,12,6,j$ | $8,3,12,4,j$ | $8,2,12,5,j$ |
| $j$ | $9,1,13,7,i$ | $9,2,13,5,i$ | $9,3,13,4,i$ |

Consequently every old circuit is retained. The remaining cycle of
$Z$ is $(2\,5\,3\,4)$. The four internal cycles of $BD^{-1}BD^2$
are the fixed points $0,1,6,7$. These exhaust the new visits.
In particular each $Z$ step is expanded to at most five steps,
regardless of other replacements.

The old $Y$ edge between $D i,D j$ becomes two edges from those
ends to $4,5$, respectively. The internal $Z$ cycle joins $4,5$.
Thus old sites remain connected under $Y,Z$, and every new site
lies on one of these $Z$ paths or on the attached internal cycle.
This proves transitivity and the required cycle equality.

## Applying the substitution to the flag action

Use the [all-I insertion construction](an-involution-and-short-cycles-in-the-universal-twisted-square.md#insertion-i-throughout).
It has $30m$ old names for $m=12N$ and fewer than $5m$ inserted
names. The latter are all fixed by $B$. On old names $B$ pairs
consecutive even and odd roles. Ignoring inserted names the cycles
of $D$ project to the following four
[role circuits](universality-of-the-pure-twisted-square-in-the-flag-mother.md#a-fixed-list-of-permitted-cycle-lengths).
Put the first and third on the first bank, the rest on the second.

| Bank | Roles in order |
|---|---|
| first | $0,2,4,26,28,23,21,19,25$ |
| second | $1,6,8,10,5,3$ |
| first | $7,24,12,14,16,29,27,11,9$ |
| second | $13,18,20,22,17,15$ |

Only the pairs on roles $24,25$ and $26,27$ and $28,29$ need
replacement. There are $3m$ such pairs. The size increases by
$36m$ to between $66m$ and $71m$ with the upper endpoint excluded.
There are $15m+5(3m)=30m$ active pairs. All original $Z$ cycles
have length at most three, giving the claimed bound 15.

For the inverse, mark each new site by its local number and retain
the old sites. The cycles of $D$ and the $B$ pairs between them
identify each twelve-site set without any additional matching.
Restore the old pair between the partners of $8,9$, then remove
the marked sites and use the flag inverse. All marks have constant
alphabet. To count fixed data choose the common full cycle as the
numerical order. The two prefixes each have at most Catalan
inventory, and the bank and activity bits cost $O(n)$ more bits.
The inverse marks, coefficient choices and sum over sizes can
therefore all be absorbed in $L^N$. This proves (3).

[Checks of the six paths, noncommuting substitutions, bank counts and readback](verify_positive_triple_gadget.py)
