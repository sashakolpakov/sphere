# A perfect matching on one cyclic list with a single pin

Use rightmost-first permutations. On $n=2k$ names $0,\ldots,n-1$
fix $P=(1,\ldots,n-1)$ with $P0=0$. Choose a perfect matching $A$
with $A0=1$. Take the following tests.
$$
\begin{aligned}
 q&=o(A,P^2 A P^{-2}),\qquad c(AP)+q=k+1,\\
 G&=\langle z_i\mid z_0=1,\quad
       z_{Ai}=z_{P^{-1}i} z_i z_{Pi}\ (i\ne0)\rangle=1 .
\end{aligned}                                                        \tag{1}
$$
Here $o$ counts joint orbits. The number of passing matchings is
at most $C^n S_{120(2n+1)}$. The paired-letter actions in this
construction have strongly connected graphs on their cycles, with
the arc of an index directed from its $A$ letter to its $B$ letter.
We give a stronger necessary binary rank constraint below.

## Two layers with a pin

Write the paired letters as $\mathsf A,\mathsf B$ to distinguish them
from the matching $A$. Put
$$
 \xi=P^{-1}A P,\qquad h=\xi P,\qquad H=\xi h\xi=P\xi,\qquad
 V=h H h^{-1}.
$$
On indices $I_i,T_i$ define the $\mathsf A$-order by
$$
            \alpha I_i=T_{h\xi i},\qquad
            \alpha T_i=I_{h\xi h^{-1}i}.
$$
Insert just before $\mathsf A_{T_i}$ the two letters
$\mathsf B_{I_i},\mathsf B_{T_{h i}}$, leaving no other
$\mathsf B$ letters. Denote the result by $U$.
The first return of $\alpha$ to the $T$'s is $V$, so
$c(U)=c(h)$, and every cycle has both kinds of letter.
The directed arcs of the $T$ indices include all steps $h i\to i$
on the $V$ cycles. This gives strong connectivity by transitivity of
$V,h$. Indeed these generate $h,H$, hence $Hh=P^2$, which is full
on the nonzero names. Also $H0=P\xi0=1$.

Use the [contact permutations](the-contact-permutations-of-a-paired-letter-action.md),
writing $J$ for the exchange of paired letters, $\beta$ for the
$\mathsf B$ order, $a=[JU]_{\mathsf A}$, and $r=\alpha\beta a^{-1}$.
The $\mathsf B$ cycles of $JU$ avoiding $\mathsf A$ act by $h^{-1}$
on the $T$ indices and there are $c(h)$ of them.
Here $a\alpha^{-1}$ sends $T_i$ to $I_i$ and $I_i$ to $T_{h i}$.
Also $\beta I_i=T_{h i}$ and $\beta T_{h i}=I_{V i}$, so
$\alpha\beta\alpha^{-1}$ sends $T_i$ to $I_i$ and $I_i$ to
$T_{h\mu i}$ with
$$
              \mu=HhH^{-1}h^{-1}=P^2\xi P^{-2}\xi.
$$
Therefore $r$ acts trivially on the $I$'s and by $h\mu h^{-1}$
on the $T$'s. Since $\xi$ is conjugate to $A$ by a power of $P$,
$c(\mu)=2q$ by the alternating cycles of two perfect matchings.
The paired-letter cycle test is
$$
                  n+2q+2c(h)=2n+2,
$$
which agrees with (1) since $h=P^{-1}(AP)P$.

Take $j=\xi0$, so $h\xi j=j$. At $\mathsf B_{I_j}$ insert
$\mathsf B_e,\mathsf A_e$ in that order just before the letter,
with one fresh index. This keeps all existing cycles and directed
arcs, adding a loop. Since $\alpha I_j=T_j$ is the next
$\mathsf A$ index after this position, $\alpha\beta$ extends
fixing $e$. Indeed $\alpha$ acquires $e$ just before $T_j$
and $\beta$ just before $I_j$. In $JU$ the fresh
$\mathsf B_e$ is fixed and the new $\mathsf A_e$ enters immediately
before $\mathsf A_{I_j}$. Thus $a$ becomes $(e,I_j)a$,
$r$ becomes $r(e,I_j)$ with no change of cycle count, and the number
of cycles missing $\mathsf A$ increases by one as required.


## The ordered group equations and recovery

Use $x_l,y_l$ for the two letters at index $l$. Before the
insertion write $y_{I_i}=z_{h^{-1}i}$. The $\mathsf A$ equations
give $x_{I_i}=z_{\xi i}$ and $x_{T_i}=z_{H h^{-1}i}$.
The two $\mathsf B$ equations at the string before $T_i$ reduce to
$$
              z_{h^{-1}i}\ z_{\xi i}\ z_{H i}=z_{Hh^{-1}i}.
$$
Under $t=\xi i$ this is exactly
$z_{P^{-1}t}z_t z_{Pt}=z_{At}$ since $A=P\xi P^{-1}$.

At the insertion, $y_e=1$, $x_e=y_{I_j}$ and $x_{I_j}=1$.
Use $z_0=1$ instead of naming $y_{I_j}$, leaving the two
$\mathsf A$ substitution formulas valid since $\xi j=0$.
The old $y_{I_j}$ now occurs only in its string equation and
can be eliminated there, so only row $t=0$ disappears.
All substitutions are reversible over arbitrary groups.

Mark the new pair and the two types $I,T$ at exponential cost.
Undo the insertion. Reading the two letters before each
$\mathsf A_{T_i}$ identifies the corresponding $I_i$ and gives
$h$. Then $\alpha$ gives $\xi$, hence $P=\xi h$ and
$A=P\xi P^{-1}$. The marked $I_j$ gives the origin by $\xi j=0$
and the numerical nonzero names by $A0=1$ and the $P$ order.
This includes $n=2$. The [orbit fusion bound](fusing-the-orbits-of-paired-letters.md)
with $2n+1$ pairs proves the claim.

## The binary test forces the shape of the numerical order

Even if one starts with an arbitrary permutation $P$ fixing $0$ on
$n>1$ names and an arbitrary involution $A$, the same construction
forces the shape in (1) under binary rank and the cycle test
$$
                 2c(AP)+c(P^2 A P^{-2} A)=n+2.                \tag{2}
$$
Use binary site functions and let a permutation $W$ act on a function
by $(Wu)_i=u_{W^{-1}i}$. Put $M=I+A+P+P^{-1}$. Binary rank after
the pin requires $\ker M$ to consist only of constants, by adding
a constant to put a vector at zero on site $0$. Hence $\langle P^2,A\rangle$
is transitive, since an orbit-constant vector is killed by $M$.
Conversely, a vector satisfying the unpinned equations away from
$0$ satisfies them everywhere by the zero column sums.

Write $E=\operatorname{Fix}(A)$ and consider
$$
  F=\{(I+P)u:Pu=Au\},\qquad
  D=\{(I+P^{-2})v:v,P^{-2}v\in E\}.
$$
These lie in $E$ and sum to zero around every $P$ cycle.
They have trivial intersection. If
$(I+P)u=(I+P^{-2})v$, then
$w=u+(P^{-1}+P^{-2})v$ is $P$-constant. Since
$(I+A)u=(I+P)u$ and $(I+A)P^{-2}v=0$, the vector
$P^{-1}v+w$ is killed by $M$. This makes $v$ itself
$P$-constant, so the common value vanishes.

Let $f$ count the fixed sites of $A$ and $q=o(A,P^2 A P^{-2})$.
The graph of these two involutions consists of alternating cycles and
paths, counting isolated sites as paths. There are $f$ paths, so
$c(P^2 A P^{-2}A)=2q-f$. By transitivity, the maps defining $F,D$
each have a one-dimensional kernel on their indicated domains.
Thus
$$
            \dim F+\dim D=c(AP)+q-2=(n+f)/2-1=\dim E-1.
$$
The constraints summing to zero around $P$ have rank $c(P)-1$
on $E$ when $f=0$ and rank $c(P)$ otherwise. Indeed a dependence
is a $P$-constant coefficient function invariant also under $A$
and zero at each fixed site of $A$. It must be constant.
Since $c(P)\ge2$, this forces $f=0$ and $c(P)=2$. So $A$ is
a perfect matching and $P$ has one full cycle besides its fixed
site. Renaming starting at $A0$ gives (1).
In the resulting coordinates $F$ and $D$ are complementary
subspaces on the $k-1$ pairs other than the one through $0$.



## Equivalent tests in the two cyclic orders

Take just the $k-1$ matching chords other than the pair through $0$.
Let $C,C'$ be their binary interlacement matrices in the two orders
$P,P^2$ on the nonzero sites. Thus the diagonal is zero and two
different chords give a one when their four ends alternate.
There are exact identities
$$
  \ker C=F,\qquad \ker(I+C')=D,\qquad
  \dim\operatorname{Hom}(G,\mathbb F_2)=\operatorname{nullity}(I+C+C').
                                                               \tag{3}
$$
For this test use $G$ from (1) before requiring it trivial.
The cycle equality says $\dim F+\dim D=k-1$.
With that equality the binary pass is equivalent to
$F\oplus D=\mathbb F_2^{k-1}$. Indeed necessity was shown above.
Conversely $C$ and $I+C'$ then have disjoint images by symmetry,
so their sum has zero kernel.

Regard a vector $f$ on chords as a site vector, equal at the two
ends and zero on $0,1$. Its sum on the nonzero sites vanishes.
The $ab$ entry of $Cf$ is the sum of $f$ strictly between $a,b$
in the $P$ order, since whole chords cancel. Integrate
$f_i=u_i+u_{P^{-1}i}$ around that order, putting $u_0=u_1$.
Then this entry is $u_a+u_{P^{-1}b}$ and likewise with $a,b$
exchanged. This proves $\ker C=F$ in the convention above.
Next integrate $f_i=v_i+v_{P^2i}$ and put $v_0=v_1$.
The $ab$ entry of $(I+C')f$ is $v_a+v_b$.
This vanishes for every chord exactly when $v$ and therefore also
$v\circ P^2$ are $A$-invariant. This gives $\ker(I+C')=D$.

Finally in a binary solution $z$ of (1) the omitted equation at
$0$ is automatic, so $z_0=z_1=0$. Put $f_i=z_i+z_{Ai}$.
The equations become
$$
                         z_{P^2i}=z_i+f_{Pi}.
$$
For every chord vector $f$ this last recurrence gives a unique
candidate $z$, by the zero sum and the two prescribed zeros.
If $b=P^{2r}a$ along the nonzero sites, $z_a+z_b$ is the sum
at the odd steps $1,3,\ldots,2r-1$ from $a$ under $P$.
The sum over all steps $1,\ldots,2r-1$ is $(Cf)_{ab}$, even
if a full lap must be removed by the zero sum.
The even steps contribute $(C'f)_{ab}$.
Thus $z_i+z_{Ai}=f_i$ holds exactly when $(I+C+C')f=0$,
proving (3).


[Checks of the pin, free words, cycle counts and complementary spaces](verify_pinned_contacts.py)
