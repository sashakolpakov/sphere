# Orbit deficits for the signed permutation

Use the [signed permutation test](one-signed-permutation-of-the-pairs-of-a-path.md)
in the flag mother on $m=2n+1$ sites. Assume only its cycle equality
$$
          2d+c(R)=m+2,\quad d=c(p^{-1}f),\quad D=p^{-3}L,
                 \quad R=fD^{-1}fD .
$$
Write $H$ for the dimension of the space of binary solutions to
the label equations. The following inequality uses the signs of
all cycles of $\bar p$ on the unordered pairs of $L$.

On each such cycle $C$ let $a$ be its length and let
$\eta=1$ when its preimage is a single $p$ cycle of length $2a$,
$\eta=0$ for two cycles of length $a$. Set
$$
    b=\gcd(a,3),\quad \delta=(a/b+\eta)\bmod 2,\qquad
    \lambda_C=\frac{(2-\eta)+b(2-\delta)-a}{2}
                      -\mathbf 1_{\eta\delta=0}.
$$
Let $g_p$ be the total rotation defect of $p,f$, and $g_D^*$
that of $D,fDf$. Then
$$
        \boxed{ H\ \ge\ g_p+\tfrac12(g_D^*+\Delta)
                         +\sum_C\lambda_C, }\qquad
        \Delta=2o(f,D)-1-o(D,fDf)\ge0.                         \tag{1}
$$
As usual $o$ counts joint orbits.

| $a$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| $\eta=0$ | 0 | 0 | 0 | $-1$ | $-2$ | 0 |
| $\eta=1$ | 0 | 0 | 1 | $-1$ | $-2$ | $-1$ |

In particular if all pair cycles have lengths in $\{1,2,3\}$,
a binary pass forces $g_p=g_D^*=\Delta=0$ and **no flipped triple**.
The same holds if one also permits positive six-cycles.

## Proof

On the $2a$ slots above $C$, $p$ contributes $2-\eta$ cycles.
The induced action of $D$ has $b$ cycles on pairs. After $a/b$
steps its action inside a pair is a flip exactly for $\delta=1$,
since $3/b$ is odd. Thus $D$ contributes $b(2-\delta)$ cycles.

Restrict the binary equations to $x$ constant on $f,D$ orbits
and $z$ constant on $f,p$ orbits. Then $x$ is invariant under
$D^{-1}fD$, and pinning at the $f$-fixed site also supplies the other
pin. The $z$ labels are automatically constant on $S=p^{-1}f$.
The equation at the $L$-fixed site costs one more dimension.
This leaves at least $o(f,D)+o(f,p)-2$ dimensions before imposing
the pair conditions.

Write $X_i=x_i+x_{Li}$ and $Z_i=z_i+z_{Li}$ on pairs. The remaining
conditions are
$$
        X_i+X_{pi}+X_{p^{-1}i}+Z_{p^{-2}i}=0.
$$
The $X$ sequence on $C$ has period dividing $b$, since $x$ is
invariant under $D$. Its three-term sum is constant for both
possible periods. The $Z$ sequence is constant too. If $\delta=1$
then $X$ vanishes identically, and if $\eta=1$ then $Z$ does.
Hence there is at most one constraint on $C$, and none if both
bits are one.

Now $f$ permutes the joint orbits of $D,fDf$, with at least one
preserved by its fixed site. Adjoining $f$ produces the orbits of
$f,D$, proving $\Delta\ge0$. By the cycle equalities for the two
rotation defects,
$$
  d=n+2o(f,p)-c(p)-2g_p,\qquad
  d=1+c(D)-o(D,fDf)+g_D^* .
$$
Eliminating $d$ gives
$$
  o(f,D)+o(f,p)-2
     = g_p+\tfrac12(g_D^*+\Delta+c(p)+c(D)-n-2).
$$
The $L$-fixed site contributes one cycle each to $p,D$. Subtract
the upper bounds on the pair constraints to get (1).

## Consequence for a mixture

Suppose at most $k$ pairs belong to cycles of lengths outside
$\{1,2,3\}$. On those cycles $\lambda_C\ge-a/2$. Thus a pass
has at most $k/2$ flipped triples. In particular if at most
$k$ pairs either have length outside that set or belong to
a flipped two-cycle, then at most $2k+6(k/2)=5k$ individual
sites lie in cycles of length at least four. The
[mixture bound](mixing-twos-and-threes-in-the-signed-path.md)
therefore gives $\exp(O(m))m^{O(k)}$ possibilities. This permits
an arbitrary number of candidate flipped triples before the
group test.

[Checks](verify_signed_orbit_deficits.py) compare (1) against the
original binary equations and check the cycle contributions.
