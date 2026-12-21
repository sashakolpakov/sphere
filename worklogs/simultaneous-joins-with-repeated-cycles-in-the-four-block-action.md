# Simultaneous joins with repeated cycles in the four-block action

Use the [selected-site identity](joining-the-four-block-actions-at-selected-sites.md).
Start with $m$ disjoint inputs, each with one $T$ cycle, and use the
permutations $a,P,D,T$ on their union. Thus
$$
         c=Da,\qquad P a^2=c^2T,\qquad P\le D\le T,
         \qquad L=D^{-1}T.
$$
Choose **any** permutation $\sigma$ with support $S$ such that
$i$ and $a i$ lie in the same $L$ cycle for each $i\in S$. One $L$
cycle may occur many times. Set
$$
 \begin{aligned}
    \beta&=a\sigma a^{-1},& a'&=a\sigma,& T'&=T\sigma,\\
    P'&=P\beta^{-1},& D'&=D\beta^{-1},& L'&=\beta L\sigma.
 \end{aligned}
$$
Then $D'a'=c$, $P'(a')^2=c^2T'$ and $L'=(D')^{-1}T'$.
Suppose $T'$ is full and $P'\le D'\le T'$. We will use only the
rational rank condition of the [two-square test](two-squares-on-four-blocks-in-the-flag-mother.md)
for the new action. At a pass, the only rational solutions of
$$
             x_i+x_{a'i}=x_{T'i}+x_{c T'i}\qquad(\text{all }i)     \tag{1}
$$
are constants. Indeed any solution can be shifted by its value at
the pin, and one equation can then be omitted.

Write $\nu(U)$ for the cycle count and $o(U,V)$ for the joint
orbit count. Define
$$
  r_P=\nu(P)-o(P,\beta),\qquad
  r_L=\nu(L)-o(L,\sigma),\qquad u=|\sigma|.
$$
**Theorem.** At a pass,
$$
   r_P+r_L=u+m-1,\qquad
   \nu(P)+\nu(\beta)+\nu(P\beta^{-1})=n+2o(P,\beta),             \tag{2}
$$
where $n$ is the number of sites. In particular $(P,\beta)$ is
plane on every joint orbit. Equivalently one may use the restricted
permutation of $P$ on $aS$ and transport the names back by $a$,
since unmarked sites are fixed by $\beta$.

## The forest inequality

The incidence graph of the $D$ and $L$ cycles, with one edge per
site, is a tree in each input. Indeed $D L=T$ has one cycle there
and the lengths add. Splitting the $D$ vertices into the constituent
$P$ cycles leaves a forest. In particular the edges named $a i$ for
$i\in S$ form a forest. Their ends are the $P$ cycle of $a i$ and the
$L$ cycle of $i$.

Consider the $u$-dimensional space of rational vectors $v$ supported
on $S$ with sum zero on each $\sigma$ cycle. Its images under summing
$v_i$ by the $P$ cycles of $a i$ and by the $L$ cycles of $i$ have
dimensions $r_P,r_L$ respectively. Indeed the vectors are spanned by
differences of successive sites on each $\sigma$ cycle. The images
are spanned by the corresponding vertex differences, giving the
number of vertices less the number of components. The joint map is
injective by removing leaves of the forest.

The two images have equal sums over each original input. On either
image those $m$ sums have rank $m-1$, since $T\sigma$ full implies
that $\sigma$ connects the inputs. Consequently
$$
                      r_P+r_L\ge u+m-1.                         \tag{3}
$$

## Producing solutions from the new cycles

Take any rational function $F$ constant on $L'$ cycles. Put
$$
               d_i=F_{\sigma^{-1}i}-F_i,\qquad
               e_i=F_{\beta i}-F_i.
$$
Then $F_{L i}-F_i=d_i-e_{L i}$ since
$F_{\beta L i}=F_{\sigma^{-1}i}$. The space of pairs $(d,e)$
has dimension $\nu(L')-o(L,\sigma)$. In fact the kernel consists
of functions constant on the joint orbits of $L,\sigma,\beta$.
These are the orbits of $L,\sigma$, since on every moved site
$a i$ the permutation $\beta$ goes from $a i$ to $a\sigma i$, in
the same two $L$ cycles as the ends of the $\sigma$ arrow.
Impose zero sums of $e$ on each $P$ cycle. This costs at most
$r_P$ dimensions, by the same vertex-difference argument.

Every remaining pair yields a function $f$ with
$$
        f_{D i}-f_i=e_i,\qquad f_{L i}-f_i=d_i-e_{L i}.          \tag{4}
$$
Indeed the first differences sum to zero on $D$ cycles since
$P\le D$, and the second already arise from $F$. The $D,L$ tree
in each input lets us integrate these differences, starting with
one site value and then visiting cycles meeting the assigned part
in one site. It follows that $h=f-F$ is constant on $L$ cycles,
and that
$$
              f_{T i}-f_i=d_i,\qquad f_{P i}=f_{D i}.
$$
The first equality adds the two steps in (4). For the second,
the open interval from $i$ to $P i$ in $D$ consists of whole other
$P$ cycles, with zero total $e$.

Set $x_i=f_i-f_{c i}$. Since $f_{P'i}=f_{D'i}$, the left side
of (1) minus the right side is
$$
 \begin{aligned}
 f_i-f_{T'i}+f_{a'i}-f_{D'a'i}+f_{P'(a')^2i}-f_{D'(a')^2i}
   &= f_i-f_{T'i}+f_{a'i}-f_{D'a'i}\\
   &= h_i-h_{\sigma i}+h_{a\sigma i}-h_{a i}=0 .
 \end{aligned}
$$
Here $f_{T'i}-f_i=h_{\sigma i}-h_i$ and
$f_{D'i}-f_i=h_{\beta^{-1}i}-h_i$ follow directly from (4).
The last cancellation uses the hypothesis on $L$ cycles.

If $x$ is constant then $x=0$ by summing on a $c$ cycle. In that
case $f_{c i}=f_i$ and
$$
                f_{T i}=f_{c^2T i}=f_{P a^2 i}
                       =f_{D a^2 i}=f_{a i}.
$$
Hence $d_i=-e_{a i}$. On every $L$ cycle the sum of $d-e$ is
zero by (4), and the sum of $e$ there equals the sum of $e_{a i}$
there, by the support hypothesis. Thus the sum of $d$ on each
$L$ cycle vanishes over the rationals. Also the sums of $d_i$ by
the $P$ cycles of $a i$ vanish by the imposed constraints on $e$.
Removing leaves of the marked forest gives $d=e=0$.

## Comparing the dimensions

Put $\Delta_U=|U'|-|U|$. At a pass the preceding argument gives
$$
                  r_L-\Delta_L=\nu(L')-o(L,\sigma)\le r_P.
$$
We have $\Delta_D=\Delta_P$ since the difference of $P',D'$
is conjugate to the old one. Also $\Delta_L+\Delta_D=m-1$ by
the prefix conditions. The usual cycle inequality gives
$\Delta_P=2r_P-u+2g_P$ with $g_P\ge0$ the total genus of
$(P,\beta)$ in the difference convention. Substitution yields
$$
                  r_L+r_P+2g_P\le u+m-1 .
$$
Together with (3) this proves (2). In fact if either equality in
(2) fails, the calculation produces a nonconstant solution of (1)
before imposing the pin.

[Checks](verify_repeated_L.py) test the dimension calculation and
construct the rational solutions, including on joins moving several
sites of a single cycle. For a direct count with either side separated
see [permutations of the selected sites](permuting-selected-sites-in-the-four-block-actions.md).
