# Rotating selected cosets and the cubic quotient

Work in the [four-block action](two-squares-on-four-blocks-in-the-flag-mother.md)
of $\Gamma=A_4*_{C_3}S_3$. As in the
[simultaneous join](simultaneous-joins-with-repeated-cycles-in-the-four-block-action.md),
start with $m$ inputs on $d$ names in total. Write $c=Da$,
$L=D^{-1}T$. Suppose the nonempty set $S$ of $n$ selected sites is
$a$-invariant and $a$ preserves each $L$ cycle on the selected sites.
Let $\alpha=a|_S$ and let $\lambda,\mu$ be the first returns on
$S$ of $L,F=a^{-1}P a$ respectively.

For any $\sigma$ permuting $S$ and extended by the identity, set
$$
 \beta=a\sigma a^{-1},\qquad
 a'=a\sigma,\quad T'=T\sigma,\quad P'=P\beta^{-1},\quad
 D'=D\beta^{-1},\quad L'=\beta L\sigma .
$$
Require $T'$ full and $P'\le D'\le T'$. At a ternary pass the
only solutions of
$$
             x_i+x_{a'i}=x_{T'i}+x_{cT'i}\qquad(\text{all }i)
$$
over $\mathbb F_3$ are constant. This is necessary for the
group test since a constant can be subtracted at the pin.

We prove two restrictions on the permutation action.

* On every $\lambda$ cycle, $\alpha$ is a rotation. On any such
  cycle meeting the support of $\mu$, $\alpha^2=\lambda$.
* Suppose $\mu=1$ and $\alpha^3=\lambda$. At a ternary pass
  the permutation $b=\alpha\sigma$ has exactly one cycle per
  orbit of $\langle\lambda,\sigma\rangle$. For any fixed finite
  list of input types, the number of outputs up to names is
  $\exp(O(d))$. Arbitrarily many selected $L$ cycles can occur
  in each input.

## Comparing the two orders

Take one connected component of the incidence of $\mu,\lambda$.
The first returns of $T,aTa^{-1}$ to its sites are respectively
$$
               \alpha\mu\alpha^{-1}\lambda,\qquad\lambda\mu
$$
with all permutations restricted to this component. Indeed the
[second order](a-free-group-automorphism-from-the-four-block-action.md#the-second-full-cycle)
is $aTa^{-1}=L K F$ with additive lengths, whereas $T=D L$,
$P\le D$. The selected component is a tree by the incidence
of $KF,L$. The $\alpha$ action permutes within the $\lambda$
cycles, so the incidence of $\alpha\mu\alpha^{-1},\lambda$
gives the same tree with permuted edges. The $D$ cycles cannot
identify two of its $P$ vertices, as this would create a cycle
in the incidence tree of $D,L$. Thus on these sites the first
return of $D$ equals that of $P$, using the cyclic order from
$P\le D$. The identical argument gives the first return of
$KF$ equal to $\mu$. Removing the branches outside the component
as in the [three-site argument](joins-at-arbitrary-fixed-cosets-of-the-four-block-action.md#two-orders-on-three-cosets)
proves the two formulas.

Since $\alpha$ conjugates the first order to the second,
$$
             \mu(\alpha^{-1}\lambda\alpha^{-1})\mu^{-1}
                       =\alpha^{-2}\lambda .
$$
Both the permutation in parentheses and its conjugate preserve
the $\lambda$ cycles individually. If two distinct sites lie on
the same $\lambda$ cycle and their $\mu$ images also lie on a
common $\lambda$ cycle, then $\mu$ fixes both. Otherwise the
incidence forest would have parallel edges or a four-cycle.
Consequently every site moved by the permutation in parentheses
is fixed by $\mu$. The conjugation has no effect. Hence $\alpha$
commutes with $\lambda$ and acts by rotations. On any $\lambda$
cycle with a site moved by $\mu$, $\alpha^{-2}\lambda$ fixes
that site and therefore the entire cycle.

## A quotient over any group

Assign values $f_i$ on $S$ in any group. Allow a common right
factor separately on every $\lambda$ cycle. With this freedom
the values extend to all sites with
$$
               f_{D i}=f_i,\qquad f_{L i}=f_i\quad(i\notin S),
$$
where the first equality holds everywhere. Indeed prescribe the
differences $f_i f_{\lambda i}^{-1}$ on the selected steps of $L$
and identity on the rest. The product around each cycle is one.
The $D,L$ incidence trees give the extension by starting at one
site in each input and visiting successive cycles.

Set $x_i=f_i f_{c i}^{-1}$. The switched equations at the old
indices are $x_{\sigma^{-1}i}x_{a i}=x_{T i}x_{cT i}$. Since
$f_{P i}=f_i$ and $c^2T=P a^2$, the right side is
$f_{L i}f_{a^2 i}^{-1}$. The equations off $S$ hold, and on $S$
we need just
$$
          f_{\sigma^{-1} i} f_{\alpha\sigma^{-1} i}^{-1}
                         = f_{\lambda i} f_{\alpha i}^{-1}.
$$
Both sides are unchanged by the right factors. This also satisfies
a pin at any unselected fixed point of $a$.

If $\lambda=\alpha^k$ with $k\ge2$, write $z_i=f_i f_{\alpha i}^{-1}$
on $S$. The test becomes
$$
             z_{\sigma^{-1}i}z_{\alpha i}\cdots z_{\alpha^{k-1}i}=1.
                                                                  \tag{1}
$$
One must also have ordered product one on each $\alpha$ cycle.
These products suffice to recover $f$ by successive substitution.
Thus for an unselected fixed pin the group on the $z$ with these
relations is a quotient of the switched presentation, since the
images of the selected $x_i$ are precisely the $z_i$.

Over $\mathbb F_p$ for $p\mid k$ we can relax the product requirement.
Each $\alpha$ cycle coincides as a set with one $\lambda$ cycle
and has size prime to $k$. For a solution $z$ of (1) suppose the
means on all the selected cycles of each input coincide.
Subtract that mean per input, then integrate the zero-sum
values as above. Add the input means back to the $x$ on all sites.
This solves the switched equations with $x|_S=z$. Indeed at an old
index the change from the unswitched equation is
$z_{\sigma^{-1}i}-z_i$. The unswitched difference on $S$ is
$f_i-f_{\lambda i}=\sum_{j=0}^{k-1}z_{\alpha^j i}$, since $k=0$
in the field. It is zero off $S$. This proves the assertion
without assuming that $\sigma$ preserves any input.

## The cubic count

Assume $\mu=1$ and $\alpha^3=\lambda$. Write $\nu$ for cycle
count, $\ell=\nu(\lambda)$, $Y=\alpha b^{-1}$ and
$X=\lambda\sigma=\alpha^2 b=Y b Y b^2$. Then the first returns
of $P',L'$ on $S$ are $Y,b\alpha b$, respectively. Their
product is $X$. The old first returns were $1,\lambda$.
Since the difference of $P',D'$ is conjugate to the old one,
the prefix conditions imply
$$
       \nu(Y)+\nu(Y^{-1}X)=n+\ell-m+1 .
$$
Let $w=o(Y,b)=o(\lambda,\sigma)$. The graph joining these
orbits to the $m$ inputs by the $\ell$ cycles of $\lambda$
is connected since $T\sigma$ is full. Thus $w\le\ell-m+1$.
In fact equality follows from the
[rank calculation](simultaneous-joins-with-repeated-cycles-in-the-four-block-action.md)
since $r_P=|\sigma|$ and $r_L=\ell-w$. That calculation works
over any field of odd characteristic. In its constant-output
step, if $f_i-f_{c i}=t$, then
$f_{T i}-2t=f_{P a^2 i}=f_{D a^2 i}=f_{a i}-t$.
Thus $d_i=-e_{a i}$ there exactly as over the rationals.
The only subsequent division needed is by two.

The second first return $b\alpha b=bYb^2$ is conjugate to $Yb^3$.
Let $v=o(Y,b^3)$ and let $e$ count the cycles of $b$ of length
divisible by three. The cycle inequality gives
$$
                 2v\ge \nu(b)+2e+w .
$$
Now take labels constant on each of the $v$ orbits. At index
$\sigma i$ the summands of (1) for $k=3$ are the labels at
$i,b i,Yb^2 i$. They sum to zero automatically on a $b$ cycle
of length prime to three, and cost at most one constraint per
remaining cycle. Thus (1) has nullity at least $v-e$. Equalizing
the means costs at most $\ell-m=w-1$ more constraints. By the
lifting argument a ternary pass requires $v-e\le w$. Together,
$$
                 w\le\nu(b)\le2(v-e)-w\le w .
$$
This proves the single-cycle assertion on every joint orbit.

In particular $v=w+e$ and there is cycle equality for $Y,b^{-3}$.
On any orbit of $Y,b$ the permutation $b$ is full, so $b^3$ has
either one cycle or three there. Encode each transitive pair $Y,b^{-3}$ using
[cycle equality](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions)
in linear bits. Within one orbit of $Y,b$ this gives at most
three such descriptions, and the interleaving and offsets
recovering $b$ cost linear bits as well. Recover $\alpha=Y b$,
$\lambda=\alpha^3$ and $\sigma=\alpha^{-1}b$. Finally the graph
on the $w$ orbits and the inputs is a tree. As in the
[fixed-coset count](joins-at-arbitrary-fixed-cosets-of-the-four-block-action.md#counting-the-simultaneous-classes),
match slots by recording parent slots and one offset per
$\lambda$ cycle. The sum of all costs is $O(d)$ bits.

## A nontrivial rotation

Take the successor $T$ on nine sites with $P=1$ and the image lists
$$
 a=(0,5,4,6,8,7,2,1,3),\qquad D=(1,2,0,3,4,6,5,8,7).
$$
On the five selections $2,3,4,6,8$, $\lambda$ advances by one
and $\alpha$ advances by two. Thus $\alpha^3=\lambda$. One may
also select the singleton $0$ in some inputs. The count includes
arbitrary permutations across these cycles, with no restriction
to matchings. [Checks](verify_rotating_cosets.py) compare the
first returns, the lifted equations as free words, and the rank
and orbit inequalities modulo three.

## Exchanging the two readings

The exponential bound also holds when $\mu=1$ and
$\alpha^3=\lambda^2$. Here is an involution on the selected
data. Put
$$
 \lambda_*=\lambda^{-1},\qquad
 \alpha_*=\lambda^{-1}\alpha,\qquad \sigma_*=\sigma^{-1}.
$$
Since $\alpha$ acts by rotations, $\alpha_*^3=\lambda_*$.
For any group label $f$ put $g_i=f_{\lambda i}$. Then the two
readings $x_i=f_i f_{\alpha i}^{-1}$,
$y_i=f_{\lambda i} f_{\alpha i}^{-1}$ exchange places exactly.
Indeed
$$
           g_i g_{\alpha_*i}^{-1}=y_i,\qquad
           g_{\lambda_* i} g_{\alpha_* i}^{-1}=x_i.
$$
So $x_{\sigma^{-1}i}=y_i$ becomes
$y_{\sigma_*^{-1}i}=x_i$. Adding the same input mean to
both sides in each local pair also commutes with this exchange.
In particular solutions of the starred three-step equations
with common means on each input lift to the original equations.
The lifting map is injective on selected data since $y$ is
a permutation of the original selected values $x$.

For the cycle calculation set $X=\lambda\sigma$,
$Y=\alpha\sigma^{-1}\alpha^{-1}$ without assuming the cubic
identity. The first returns of $P',L'$ are $Y,Y^{-1}X$.
We have
$$
                X_*=\lambda^{-1}X^{-1}\lambda,\qquad
                Y_*=\lambda^{-1}Y^{-1}\lambda.
$$
Thus $\nu(Y)+\nu(Y^{-1}X)$ is unchanged, as are the orbits
of $\lambda,\sigma$ and the original incidence tree of the
inputs with those orbits. This is all the cubic count uses
besides the ternary lifting. It gives one cycle of
$b_*=\lambda^{-1}\alpha\sigma^{-1}$ per orbit and an
exponential count. Applying the exchange again recovers the
original data.

For example on thirteen sites with successor $T$ take
$$
\begin{aligned}
 a&=(9,1,4,0,11,12,5,3,6,2,8,7,10),\\
 P&=(0,2,1,3,4,5,6,8,7,9,10,11,12),\\
 D&=(5,2,3,4,1,0,6,8,7,10,9,12,11).
\end{aligned}
$$
On $5,6,8,10,12$ in this order $\lambda$ advances one step
and $\alpha=\lambda^{-1}$. This satisfies the second cubic
condition, with site $1$ available as a pin.
