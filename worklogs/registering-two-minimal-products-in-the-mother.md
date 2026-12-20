# Matching the cycles of two minimal products in the mother

Keep the [imprimitive action of the free mother](three-identity-products-in-an-imprimitive-action-of-the-mother.md).
Permutations here act on the **right**. Write $|g|=d-c(g)$.
Fix a full cycle $H$ on $d$ names. Choose two shortest products
$$
       r_1\cdots r_t=H=p_1\cdots p_t,\qquad
       \sum|r_i|=\sum|p_i|=d-1 .
$$
For each $i$ register the cycles of $r_i$ against those of $p_i$ by
an independent conjugator $f_i$, so $r_i f_i=f_i p_i$.
Put $f_0=f_{t+1}=1$. Test
$$
 \sum_{i=1}^{t+1}|f_{i-1}^{-1} f_i|=2d-2,                         \tag{1}
$$
and the following presentation, with $h_o=1$ at one fixed name.
$$
 \left\langle h_u\ \middle|\
 h_u^{-1}h_{u r_i}=h_{u f_i}^{-1}h_{u r_i f_i}
                       \quad (u=1,\ldots,d,\ i=1,\ldots,t)
 \right\rangle=1 .                                                 \tag{2}
$$
In (2) one can omit one row per cycle of $r_i$. Thus the number of
rows left is exactly $d-1$.

Let $D_{t,d}$ count all passing lists including the two products,
with $H$ fixed numerically. Then
$$
                     D_{t,d}\le192t d S_{8td}.                    \tag{3}
$$
This is an exact specialization when $b_{t+1}$ is a full cycle.
In particular (1) is the only additional condition to impose on a
family already giving the trivial group in (2).

## The group calculation

Set $a_i=f_{i-1}^{-1} f_i$ and $b=(p_1,\ldots,p_t,H^{-1})$.
Then $\prod(a_i b_i)=(\prod f_i b_i f_i^{-1})=(r_1\cdots r_t) H^{-1}=1$.
Transitivity of the $a_i$ follows even from the binary test of
(2). A function constant on the $f_i$ orbits solves all the rows.

In the alternating walk starting at $s$, write
$u_i=s r_1\cdots r_i$ with $u_0=s$. At stage $i\le t$ the
contribution is $h_{u_{i-1} f_i}^{-1} h_{u_i f_i}$. There is a
single list of potentials $k_u$, $k_o=1$, such that
$$
           k_u^{-1} k_{u r_i}=h_{u f_i}^{-1} h_{u r_i f_i}.
$$
Indeed cut each $r_i$ cycle open by dropping one arrow. The resulting
edges form a tree by connectedness and the sum of lengths. The
omitted products hold by telescoping. The alternating row including
the last step becomes
$$
                  k_s^{-1} k_{sH}\, h_{sH}^{-1} h_s=1 .
$$
Since $H$ is full this says $k_s h_s^{-1}$ is constant, hence
$k=h$. This proves equivalence over arbitrary groups. Conversely
the prefixes of any alternating list ending in $b_{t+1}=H^{-1}$
recover these $f_i$, and then the $r_i$ have product $H$ and
minimal length. The only relabelling left is by powers of $H$,
giving (3).

## A factorial family passing (2) before imposing (1)

Write $r R=H$ shortest, where $r,R$ have the same cycle type.
Take the second product $R (R^{-1}rR)=H$. For every $\pi$ with
$r\pi=\pi R$, put
$$
             f_1=\pi,\qquad f_2=\sigma=\pi^{-1}R .
$$
To test (2), start with the
difference from $u$ to $ur$. Its first equality transports it
by $\pi$ onto an $R$ step. The second transports it by $\sigma$
to the difference from $uR$ to $urR$. Hence $h_{uR}h_u^{-1}$ is
constant on $r$ cycles. The graph of $r$ and $R$ cycles with one
edge per name is a tree, by $rR=H$ and minimality. Around each
$R$ cycle the product of these constants in reverse order is one.
There is one constant per $r$ cycle, against one equation per $R$
cycle. If the incidence tree has a perfect matching, these equations kill
all constants. A leaf on the equation side gives a unit and removes
its matched variable. Iterate on the smaller matched forest. In
each nonempty component an equation leaf exists by the degree sum.

For the family here take $d=2m+1$, with $r,R$ both involutions
having one fixed point and $m$ pairs. Their two matchings form one
alternating path. The constant at the fixed point of $R$ is one,
and on each $R$ pair the constants are inverses. Thus all constants
are one along the path. All $R$ differences are now one, and then
so are the $r$ differences by $\pi$. The $2^m m!$ choices all pass
the exact group test.

At (1) the count in this particular construction drops to at most
$C^d$. Indeed $(\pi,\sigma)$ are transitive by (2) and
$c(\pi)+c(\sigma)+c(\pi^{-1}\sigma)=d+2$. There are only exponentially
many such pairs up to conjugacy by the rooted plane map code. Recover
$R=\pi\sigma$ and then $r=\pi R\pi^{-1}$. Their product fixes the
numerical naming up to $d$ choices. The
[paired forest bound](paired-forest-decoding-of-relative-conjugators.md)
allows the two conjugators to vary independently.

[Verification](verify_minimal_product_registrations.py)
