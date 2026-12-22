# Three shifted copies on a fixed pair of coefficient rotations

Use rightmost-first permutations and multiply labels in traversal order.
For permutations $K,P$ on $n$ sites put $R=PKP^{-1}$. Require
$$
 o(K,R)=1,\qquad cK+cR+c(KR)=n+2,\qquad cP=cK .
$$
Write $c$ for cycle count and $o$ on a pair for the joint orbit count.
The group test here uses one slope $r_C$ per $P$ cycle $C$. For a slot $v$
put
$$
 b_v=a_{Kv}a_v^{-1},\qquad b_{Pv}=a_v^{-1} b_v a_v,\qquad
 \left(\prod_{j=0}^{|C|-1} a_{P^jv}\right)b_v^{r_C}=1
 \quad(v\in C).                                                   \tag{1}
$$
The transport equation makes the last equation independent of the choice
of starting slot. In the notation of
[cycle-length powers](variable-powers-in-the-two-coefficient-mother.md),
using $r_C=-1$ throughout would give that earlier system. Here use
$r_C\in\{0,|C|/2,|C|\}$, always integral.

The following construction takes every contracted passing four-colour
table on $m$ sites to (1) on $6(m+1)$ slots. The group (1) is trivial.
The pair $K,R$ is fixed up to naming at each size. The table can be
recovered with at most exponential ambiguity. The quotient of (1) with
all $b_v=1$ is the positive presentation on $K$ cycles, so this theorem
also supplies a necessary source of examples for its less restrictive
group test. We use the [independent exponent transfer](independent-exponents-in-the-free-mother-return-test.md), writing $b_v$ here for its auxiliary letter $c_v$.

## The input and three permissible omissions

Use the [four matching dictionary before the common insertion](one-common-insertion-in-the-four-returns-of-the-free-mother.md#the-four-matchings-and-the-two-omissions).
The permutations $p,y$ exchange shores on $m$ sites, with
$$
        D=p^{-1}y,\qquad H=py,\qquad cp+cy+cD+cH=m+4 .
$$
Each pure $p$ or $y$ cycle is one return. A $D$ step is $y$ forward
then $p$ backward and an $H$ step is $y$ forward then $p$ forward.
Labels on directed $p,y$ arrows with identity products on all these
cycles have identity product on every closed walk. This is the input
passing hypothesis. The same holds for arrow bijections with composition
in traversal order.

One $y$ cycle and two $H$ cycles on opposite shores may all be omitted.
Indeed in the four-colour graph their types are $23,12,03$ in suitable
order. Restore $12$ using the other returns of $012$, restore $03$
using $013$ and restore $23$ using $023$. This uses the one-return
redundancy in each connected three-colour chart, proved in the cited
dictionary. The graph obtained by dropping any one colour is connected
by contraction of the input table.

Choose $\sigma\le D^{-1}$ in transposition length with
$|\sigma|=cp-1$ and $S=p\sigma^{-1}$ full. Indeed take a shortest
transposition expression for $D^{-1}$. Its links connect each $D$
cycle. Retain the links of a spanning tree between the $p$ cycles in
their given order, possible by transitivity. Their product is a prefix
in the length order by subword deletion, and applying the inverses
merges $p$ cycles throughout. Put $\tau=\sigma D$. Thus
$$
    S\sigma=p,\quad S\tau=y,\quad \sigma^{-1}\tau=D,\quad
                      c\sigma+c\tau=m+cD .
$$
The $\sigma,\tau$ incidence graph is a forest with components the
$D$ cycles. The two permutations preserve each $D$ cycle and generate
a group containing $D$, so this follows from the edge and vertex counts.

## The coefficients and the slopes

Take two copies $i^+,i^-$ of each old site and add $o,j$. Let $B$
exchange the signs and swap $o,j$. Choose any old $s$ and put
$t=S^{-1}s$. Use the same $S$ on both signs except for
$$
       A:t^+\to o\to s^-,\qquad t^-\to j\to s^+ .
$$
This defines a full $A$ commuting with $B=A^{m+1}$. Put
$$
 U=(\sigma,\tau)(o\ j),\qquad \pi=A U,\qquad
                  P=(\pi,U,B\pi)
$$
on three layers $0,1,2$. Use vertical $K$ triples
$(0,i)\to(1,i)\to(2,i)\to(0,i)$ for all signed sites $i$ and
for $j$, with three fixed slots over $o$.

On layer 0 this inserts $o$ before $s^+$ on $p$, and $j$ before $s^-$
on $y$. On layer 2 start before insertion with the alternating
permutation $B(p,y)$. Its cycles project every two steps on the minus
bank to $H$. The two cycles through $s^+,s^-$ correspond to opposite
starting shores, as the minus sites there include $ps$ and $s$.
Inserting $o,j$ interchanges the continuations at those two cuts,
giving a single joined cycle containing both new sites. Namely the old
predecessors $p^{-1}s$ on plus and $y^{-1}s$ on minus now lead
respectively through $j$ to $s^+$ and through $o$ to $s^-$.
Thus
$$
 cP=(cp+cy)+(c\sigma+c\tau+1)+(cH-1)=2m+4=cK .
$$
On layers 0 and 2 use $r_C=|C|/2$ for cycles avoiding $o,j$, all of
which are even. Use zero on the other cycles of these layers. On
layer 1 use $r_C=|C|$ for the $\sigma$ cycles and zero elsewhere.

For clarity put $d=2m+2$. The triples of $R$ are
$$
        (0,A i)\to(1,i)\to(2,B A i)\to(0,A i)
               \qquad (i\ne j)
$$
and the omitted triple gives three fixed slots. Thus the coefficients
depend only on $d$. They are connected. Within each sign the links
for $i\ne t$ between $i$ and $S i$ connect all old vertical triples
of that sign. The triple at $o$ connects the signs via $s^+,s^-$ and
the triple at $t^-$ connects $j$ to the old sites. Each fixed slot
above $o$ lies on one of the triples at $o,t^+,t^-$.

To count $KR$, denote a function constant on its cycles by $h_{l,i}$.
Write $U_i=h_{2,i^+}$ and $V_i=h_{2,i^-}$ for old sites. Hereafter
$U_i$ with a subscript denotes a group element, distinct from the
permutation $U$. The exact identifications are
$$
\begin{array}{c|ccc}
 &h_0&h_1&h_2\\\hline
 i^+ &W_i& V_i &U_i\\
 i^- &Z_i& U_i &V_i\\
 o & X &Y &X\\
 j &V_t& X &X
\end{array}
\quad
\begin{cases}
 X=U_t,\quad Y=V_s,\\
 (W_i,Z_i)=(U_{S^{-1}i},V_{S^{-1}i}) & i\ne s,\\
 (W_s,Z_s)=(Y,Y).
\end{cases}                                                       \tag{2}
$$
Indeed applying $K$ after each arrow of the displayed $R$ triples
gives one triangle for each ordinary value of $U_i,V_i$ other than
$U_t,V_s$, and a six-cycle for each of those two exceptions.
In particular $c(KR)=2m=d-2$, the required plane equality.

## The values at the seam

Work in any group satisfying (1). There are $h$ as in (2) with
$$
 b_v=h_{Kv}h_v^{-1},\qquad
        a_v=h_v x_{[v]_K}.                                       \tag{3}
$$
Indeed the reverse $K$ products of $b_v$ are identity by definition.
The positive $R$ products are identity by $a_{K v}=a_v b_{P v}$.
This gives the first equality by the plane pair potential argument
in [the face-value reduction](variable-powers-in-the-two-coefficient-mother.md#a-further-reduction-when-face-values-agree).
The second follows directly.

At each of the three fixed slots over $o$ the value $b$ is identity.
Transport on the joined layer-2 cycle forces $b_{2,j}=1$, hence
$V_t=X=U_t$. It also forces $b_{2,s^+}=1$, hence $U_s=Y=V_s$.
In particular all four values $U_s,V_s,W_s,Z_s$ coincide. By (2),
$$
       W_{S i} Z_{S i}^{-1}=U_i V_i^{-1}\quad\text{for every }i .
                                                                    \tag{4}
$$
The individual equalities $W_{S i}=U_i$, $Z_{S i}=V_i$ hold off
$i=t$. The two common seam values $X,Y$ need not yet agree.

Use the abbreviations
$$
 \begin{array}{c|ccc}
        &d_i &g_i &l_i\\\hline
    +   &U_i V_i^{-1}& W_i V_i^{-1} & W_i U_i^{-1}\\
    -   &V_i U_i^{-1}& Z_i U_i^{-1} & Z_i V_i^{-1}
 \end{array}
$$
with superscripts $+,-$ below, and write $d_i=d_i^+$ without a
superscript. Set $\alpha_i=a_{1,i^+}$ and $\beta_i=a_{1,i^-}$.
For either sign write $a$ for its layer-1 letter. At that sign the
three $a$ letters and three $b$ letters, in layer order, are
$$
        (g a,a,d^\pm a),\qquad (g^{-1},d^\pm,l) .                 \tag{5}
$$
Direct transport gives
$$
 \begin{aligned}
 d_{\sigma i}&=\alpha_i^{-1}d_i\alpha_i,
 &d_{\tau i}&=\beta_i^{-1}d_i\beta_i,\\
 g^+_{pi}&=\alpha_i^{-1}g^+_i\alpha_i,
 &g^-_{yi}&=\beta_i^{-1}g^-_i\beta_i .                            \tag{6}
 \end{aligned}
$$
For the steps entering $s$ in the second line, the inserted $o,j$
both have layer-0 value $b=1$, as do $s^+,s^-$, so the same formulas
apply.

## Bijections on the label group

Put the following bijections on the original $p,y$ arrows.
$$
 \begin{aligned}
  F_{p,i}(x)&=\alpha_i^{-1}V_i x^{-1}\alpha_i W_{pi},\\
  F_{y,i}(x)&=\beta_i^{-1}U_i x^{-1}\beta_i Z_{yi}.
 \end{aligned}                                                     \tag{7}
$$
They take the three entries below to the indicated images, in order.
$$
 \begin{array}{c|c|c}
 p & (U_i,V_i,W_i) & (Z_{pi},W_{pi},V_{pi})\\
 y & (U_i,V_i,Z_i) & (Z_{yi},W_{yi},U_{yi})
 \end{array}                                                      \tag{8}
$$
Indeed for $p$ the middle image follows immediately. The first
uses $\alpha_i^{-1}d_i^{-1}\alpha_i W_{pi}=Z_{pi}$ by (4),(6).
The third uses $\alpha_i^{-1}(g_i^+)^{-1}\alpha_i W_{pi}=V_{pi}$.
The other line follows by exchanging signs.

Here is the calculation of the four sets of returns of the bijections.
For a single step in moving coordinates suppose that
$$
        z'=a^{-1}z^{-1}a\,l',\qquad l'=a^{-1}l a .
$$
For an even circuit of length $h$ and ordered product $A_0$ of the
step letters $a$, the composite is conjugation by $A_0 l^{h/2}$
in the convention $z\mapsto (A_0 l^{h/2})^{-1} z (A_0 l^{h/2})$.
This follows by pairing adjacent steps, which contribute one copy
of the transported $l$ per pair.

* On a $p$ cycle use $z=x V_i^{-1}$, $a=\alpha_i$, $l=g_i^+$.
  Equations (6),(7) give precisely this step. Off the cycle through
  $s$, (1) on layer 0 gives
  $l^h A_0=l^{h/2}$ by (5), so $A_0 l^{h/2}=1$. The $y$ calculation
  uses $z=x U_i^{-1}$, $a=\beta_i$, $l=g_i^-$.
* On a mixed $H$ cycle alternate the minus bank, moving by $y$,
  with the plus bank, moving by $p$. At plus use $z=x U_i^{-1}$
  and at minus use $z=x V_i^{-1}$. The letters $a$ are now those
  of layer 2, the $l$ values are $l^\pm_i$. For example at plus
  the output coordinate at minus is
  $$
  \alpha_i^{-1}d_i^{-1}z^{-1}\alpha_i g_{pi}^+
                  =(d_i\alpha_i)^{-1}z^{-1}(d_i\alpha_i) l^-_{pi}
  $$
  by (4),(6). On every unjoined cycle the $l$ values transport by
  these same letters by (1),(5). Thus (1) on layer 2 gives exactly
  $A_0 l^{h/2}=1$, where $h$ counts the individual arrows.
* For a $D$ step from $i$ to $k=D i$ use $z=x V_i^{-1}$ and
  $\eta_i=\beta_i\alpha_k^{-1}$. Direct composition gives
  $$
  F_{p,k}^{-1}(F_{y,i}(x))V_k^{-1}
                  =\eta_i^{-1} d_i z d_i^{-1} \eta_i ,
       \qquad d_k=\eta_i^{-1} d_i \eta_i .
  $$
  Indeed $F_{p,k}^{-1}(w)=\alpha_k W_{yi} w^{-1}\alpha_k^{-1} V_k$
  and $W_{yi}Z_{yi}^{-1}=\beta_i^{-1}d_i\beta_i$.

  On a $D$ cycle of length $h$ starting at $i$ one has
  $\prod\eta=d_i^h$. To see this, restrict to its $\sigma,\tau$
  tree, viewing $\alpha,\beta$ as labels of the two permutations.
  Change coordinates, fixed at $i$, to make the spanning tree
  obtained by dropping one arrow per cycle have identity labels.
  This is a tree since the incidence graph is a tree. All $d$
  values now agree by (6). The remaining $\tau$ arrows have label
  one and the remaining $\sigma$ arrows have labels $d_i^{-|C|}$
  on their respective cycles by (1). The $D$ walk traverses each
  $\tau$ arrow forwards and each $\sigma$ arrow backwards once.
  This proves the claim. Hence the ordered product of
  $d_i^{-1}\eta_i$ along this circuit is identity.

The $p$ cycle at $s$ has composite fixing $Y$ by (8), following
$V,W$ alternately around its even number of steps. Postcompose
each of the two bijections on arrows entering $s$ with the inverse
of this composite, taking $s$ as the starting site. This preserves
(8) because all four entries at $s$ equal $Y$. It makes the missing
$p$ return identity. The changes cancel on $D$ steps and affect only
the three remaining exceptional returns, the $y$ cycle at $s$ and
the two joined $H$ cycles. The input omission result now gives
identity composite on every closed walk.

Transport the four entries at each site back along any walk to $s$,
using these modified bijections. The result is independent of the
walk. Complete the two partial bijections of entry names in (8) by
the same permutation $(U\,Z)(V\,W)$. Since the input is bipartite,
interchanging names by this permutation on the second shore makes
all retained names agree across each arrow. For each name only one
of the four colours was omitted, as the missing source name is
$Z$ for $p$ and $W$ for $y$, with their respective partners on the
second shore. Thus each name is connected to $s$ by retained
arrows. All four transported entries equal $Y$. Therefore the four
original entries at every site are equal to one another, which
forces all $b_v=1$ by (2),(3),(5).

## The remaining positive presentation

The $a$ letters are now constant on $K$ cycles. The three letters
at $o$ occur once each and separately. Eliminating them omits their
three $P$ cycle words. The letter at $j$ is then present only on
the $y$ cycle passing $s$, so omit that word as well. There remain
two letters $x_i^+,x_i^-$ per old site and the words

* all $\sigma$ products on plus and $\tau$ products on minus,
* all $p$ products on plus and $y$ products on minus except for
  the two cycles at $s$,
* all alternating $H$ products except for the joined cycles.

By the incidence forest the first line says exactly
$$
        x_i^+=z_i^{-1}z_{\sigma i},\qquad
        x_i^-=z_i^{-1}z_{\tau i}
$$
for some $z_i$. Indeed each individual cycle gives potentials up to
a common left multiplier, and the multipliers can be chosen to
agree at shared sites along the forest. Put $d'_i=z_{S^{-1}i} z_i^{-1}$.
Cyclically moving the first factor to the end of a remaining word
shows that it is equivalent to the original return with both $p,y$
arrows at $i$ labelled $d'_i$. For instance $z_{\sigma i}$ is
$z_{S^{-1}pi}$. The $D$ steps have identity products on cycles
because their labels are $d'_i(d'_{D i})^{-1}$.

The product of the $d'$ letters around $S$ telescopes to identity.
Since $S=p\sigma^{-1}$ joins different $p$ cycles at every
transposition of a shortest expression, this restores the missing
$p$ product. Indeed a join concatenates the two words with suitable
starting positions. All products with no missing ancestor are identity,
and each join with such a word preserves the condition of being
identity for the other one. Apply the same three omissions as before.
Consequently there are potentials $f_i$ with
$d'_i=f_i^{-1}f_{pi}=f_i^{-1}f_{yi}$. Thus $f$ is constant on
$y p^{-1}$ cycles. In particular $f_{S i}=f_{S\sigma i}=f_{S\tau i}$
since $yp^{-1}=S\tau\sigma^{-1}S^{-1}$ and the cycles of
$\tau\sigma^{-1}$ are the full $\sigma,\tau$ components. The equality
$z_{S^{-1}i}z_i^{-1}=f_i^{-1} f_{S i}$ gives
$f_i z_{S^{-1} i}=f_{S i} z_i$. By fullness, $f_{S i}z_i$ is a
single constant. This makes $z$ constant on the forest components,
so all remaining letters are identity. The eliminated letters are
then also identity. This proves the full group assertion.

## A converse using only the positive quotient

For this converse assume the original $p,y$ are transitive together,
exchange the two shores, and have total cycle count $m+4$ in the
four systems. Take $\sigma,\tau,S$ as in the construction, including
$|\sigma|=c(p)-1$. Do not assume any normal generation. Then the
following three conditions are equivalent.

1. Every closed walk is killed by the four return systems of $p,y$.
2. The independent exponent presentation (1) is trivial.
3. The positive presentation on the $K$ cycles alone is trivial.

The forward implication is the calculation above, since a pass at
this total cycle count is contracted by the four matching dictionary.
Killing the $b_v$ gives the second implication. For the last one
start with arbitrary group labels $a_i,e_i$ on the $p,y$ arrows
satisfying all four systems. Solve
$$
               l_{D i}=l_i e_i a_{D i}^{-1}
$$
on each $D$ cycle, possible by its return. After changing each
arrow label from $g:i\to j$ to $l_i g l_j^{-1}$, the two arrows
arriving at any $j$ have the same label $d_j$. The products of
$d$ on all $p$ cycles are identity. Hence so is its product on
$S$, by joining cycles with the $c(p)-1$ transpositions of
$\sigma^{-1}$.

Solve $z_{S^{-1}i}z_i^{-1}=d_i$ successively around $S$. Change
labels once more by $g\mapsto z_i^{-1}g z_j$. They become
$$
         x_i^+=z_i^{-1}z_{\sigma i},\qquad
         x_i^-=z_i^{-1}z_{\tau i}.
$$
They still satisfy the pure and alternating products, and their
$\sigma,\tau$ products telescope. Thus they satisfy all remaining
positive words after the eliminations at $o,j$. Every elimination
there dropped a letter occurring just once, so this assignment
extends to the positive presentation. Condition 3 makes it
identity. All original closed walks therefore had identity labels.
This proves condition 1, for instance by using the based return
quotient itself as the label group.

## Counting

The base $A,B$ and the cuts $o,j$ can be chosen once in the displayed
order at each $m$ by naming the old sites in $S$ order starting at
$s$. With layer and bank marks the middle layer of $P$ recovers
$\sigma,\tau$, and hence $p,y$ from $S$. Even $A$ can be recovered
by comparing the first and middle layers, if directed triples of $K$
are used for identifying layers and the three exceptional slots are
marked individually. The input shore is one more binary mark. This
gives at most exponential ambiguity in unnamed data. In fact the
permutation centralizer of the fixed transitive $K,R$ has size at
most $6(m+1)$, so for the fixed labelled construction only a linear
renaming factor is needed.

Consequently, if $L_m$ counts successful choices of $U$ in this chart
with the specified slopes, the [contracted four-colour comparison](one-common-insertion-in-the-four-returns-of-the-free-mother.md)
gives $S_N\le C^N\sum_{d=1}^{12N}L_{2d}$ for an absolute $C$.
For the reverse inequality we can enlarge $L_m$ considerably.
Fix $A,B,o,j$ as above, and solve for **one** permutation $U$ on
$d=2m+2$ names with $Uo=j$. Allow arbitrary mixing of the two
banks and put $P=(AU,U,BAU)$ as before. The same fixed $K,R$
still work, since deleting the vertical triple at $o$ deletes
the conjugate triple indexed by $j$. Let $J_m$ count the $U$
with $c(P)=d+2$ for which some choice of whole, half or zero
exponents per cycle passes (1). The [independent exponent
transfer](independent-exponents-in-the-free-mother-return-test.md)
at $n=3d$ gives
$$
  L_m\le J_m\le 48 n C_0^n\sum_{w=0}^n S_{4(13n+w)} .
$$
Indeed choose one successful set of exponents per $U$. Simultaneous
renaming must centralize the transitive $K,R$, hence costs at most
$n$. The same upper comparison with $S_N$ holds with $J_{2d}$ in
place of $L_{2d}$ in the preceding sum. Thus $\log(1+J_m)/m$
unbounded on even $m$ is equivalent to $\log S_N/N$ unbounded.
The positive quotient suffices on the restricted inputs of the
converse. No such sufficiency is assumed after enlarging to $J_m$.

[Checks](verify_positive_puncture.py)
