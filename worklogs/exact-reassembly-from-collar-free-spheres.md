# Exact mixed-size reassembly of one-vertex spheres

Let $h_m$ count fully flagged one-vertex spheres with **no visible four-tetrahedron join collar**, and put $H(x)=\sum_{m\ge1}h_m x^m$. Write $A(z)=\sum_{N\ge1}a_N z^N$ for all fully flagged one-vertex spheres. All series in the following equations have nonnegative coefficients and the solutions are the unique formal series with zero constant term:

$$
 B(x)=H(x)+18x^4B(x)^2,\qquad
 T=z\bigl(1+6 T^4 B(T)\bigr)^2,\qquad
 A(z)=B(T)\bigl(1+6T^4B(T)\bigr).                                      \tag{1}
$$

Consequently **any actual inventory of collar-free spheres gives a lower bound on the full count at every size** by substitution for $H$. With the entire inventory these equations are exact. Each primitive input retains its own size. For instance the combined contribution of all pairs of sizes at total size $N$ is exactly $6N\sum_{i+j=N-4}h_i h_j$. The events counted here use four extra tetrahedra per join.

## Derivation from a marked collar

Use the [opposite-bank symmetry and splitting theorem](rooting-a-sphere-inside-a-four-tetrahedron-join.md). Write $U(z,y)$ for the sum over unflagged spheres with weight $z^N y^k/|\mathrm{Aut}|$ and $k$ visible collars. It gives

$$
 U_y=144z^4\{zU_z+3(1-y)U_y\}^2,\qquad H(z)=24zU_z(z,0),\qquad A(z)=24zU_z(z,1).
$$

Set $G=24\{zU_z+3(1-y)U_y\}$. It counts flagged inputs for a join weighted by the number of collars still visible after their chosen face is opened. Thus $B(x)=G(x,0)$ counts flags having zero surviving collars. Such a flag is either on a collar-free sphere or opens an internal face of its only visible collar. At $y=0$ the displayed differential equation gives $B=H+18x^4 B^2$.

The other two equations follow from two conserved quantities on characteristics. Set $s=z^{-1/2}$, $v=(y-1)z^3$ and write $V(s,v)=U(z,y)$. Differentiation at fixed $v$ gives $V_s=-G/(12s)$, whereas $U_y=z^3 V_v$. The equation becomes $V_v=36V_s^2$. Hence $V_s$ is constant along $ds/dv=-72 V_s$. Start at $z=x,y=0$, where $s=x^{-1/2}$, $v=-x^3$ and $V_s=-\sqrt{x}\,B(x)/12$. At $y=1$ one has $v=0$, giving

$$
 z^{-1/2}=x^{-1/2}(1+6x^4B(x)),\qquad A(z)=B(x)(1+6x^4B(x)).
$$

The first relation uniquely inverts to $x=T(z)$ in (1). The calculation also applies when the series has radius zero. For a purely formal characteristic take $v=(t-1)x^3$ and $s=x^{-1/2}(1+6t x^4B(x))$ for an indeterminate $t$. The resulting $z=x+O(x^5)$ and $y=1+(t-1)(1+6t x^4B(x))^6$ permit substitution order by order, since each $z$-coefficient of $U$ is a polynomial in $y$. Along this line the difference of $V_s$ from its starting value satisfies a homogeneous linear differential equation in $t$ with zero initial condition, by differentiating $V_v=36V_s^2$. It therefore vanishes formally as well.

## Weight for any number of pieces

Let $k$ be the number of collar-free input pieces. At size $N$ their exact contribution is

$$
 \frac{6^{k-1}}{k}
 [u^{k-1}]\frac{(1-6u)(1+u)^{2N}}{(1-3u)^k}
 \ [x^{N-4(k-1)}]H(x)^k .                                               \tag{2}
$$

Only $1\le k\le (N+4)/5$ contributes. To mark the pieces, give each collar-free terminal component weight $t$. Its multiplicity in the terminal multiset is well defined by the splitting theorem. A marked collar splits that multiset into the multisets of its two inputs, so the same differential equation holds with the extra weight and with $H$ replaced by $tH$. Put $w=6T^4B(T)$. Equations (1) then give

$$
  w=\frac{6t}{1-3w}\sum_{m\ge1}h_m z^{m+4}(1+w)^{2(m+4)},\qquad
 6z^4 A(z,t)=\frac{w}{(1+w)^7}.
$$

The derivative of $w/(1+w)^7$ is $(1-6w)/(1+w)^8$. Lagrange inversion in $t$ yields (2). For $j\le k-1$ the coefficients $\binom{2N}{j}-6\binom{2N}{j-1}$ are positive because $7j<2N+1$. For a selection of unflagged terminal types take all their flag orbits in $H$ to count their assemblies exactly. Any coefficientwise lower estimate for $H$ also gives a lower estimate for $A$. The [integer coefficient calculator](count_collar_free_reassemblies.py) reconstructs the complete census through size seven from the [independently detected collar-free counts](verify_exact_one_vertex_patterns.py).

## Sharp lower witnesses at the critical radius

The one-vertex radius $R$ is given exactly by

$$
 R=\sup_{\substack{x\ge0,\ H(x)<\infty\\72x^4H(x)\le1}}
       \frac{36x}{\bigl(7-\sqrt{1-72x^4 H(x)}\bigr)^2}.                 \tag{3}
$$

Indeed $6x^4B(x)=(1-\sqrt{1-72x^4H(x)})/6$ on the smaller branch. For any eligible $x$, at $z=x/(1+6x^4B(x))^2$ the iteration defining $T$ from zero stays bounded by $x$. Thus $A(z)$ converges. Conversely, if $z>0$ and $A(z)<\infty$, evaluating the nonnegative series (1) forces $T(z)$ and $B(T(z))$ to be finite (already $B(t)\ge h_1t$, with $h_1>0$). Then $x=T(z)$ is eligible and realizes exactly $z$ in (3).

Truncating $H$ to any finite proved stock and taking the reciprocal of (3) supplies an unconditional bound from below on the full growth rate. Exhausting the primitive inventory makes these bounds increase to the true rate, including infinity. To see sharpness, keep $h_1>0$ in the truncations. All the optimizing $x$ are in one compact interval by $72h_1x^5\le1$. If the decreasing sequence of finite-stock radii has a positive limit, a subsequence of maximizers tends to $x_*>0$. For every fixed earlier truncation the defining inequality persists at $x_*$; monotone convergence gives $72x_*^4H(x_*)\le1$. Bounding the corresponding objective by the one for each earlier truncation, then taking its limit at $x_*$, shows that the full supremum attains at least the limiting value. The converse inequality follows from coefficientwise monotonicity.

In particular an unbounded sphere rate in the one-vertex stock is equivalent to unbounded roots of the collar-free counts. A finite primitive inventory, or even a primitive inventory with uniformly bounded exponential rate, gives a finite rate under these joins. The [one-vertex reduction](../sphere-reduction.md) transfers the unbounded-rate alternative to unrestricted spheres. Whether the collar-free inventory itself has unbounded roots remains open.
