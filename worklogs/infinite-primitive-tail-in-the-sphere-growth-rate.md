# All-size primitive reassembly raises the sphere growth rate above 10.674

For unlabelled generalized \(S^3\) triangulations by tetrahedron count,

$$
                \lim_{N\to\infty} S_N^{1/N}
                         \ \ge\ 10.67401 .
$$

The one-vertex flagged series alone has inverse radius at least \(10.46751\). The previous unrestricted lower bound was \(10.49241488\), obtained by summing all six-tetrahedron face trees with one-vertex piece sizes cut off at 250. Here the four-tetrahedron join also runs through **all** sizes inside those pieces. Rooted counts through 125 supply additional information on the collar-free spheres. The underlying census remains the existing one through size ten. [Previous certificate and face-tree series](recursive-join-floors-and-the-unrestricted-sphere-rate.md) · [Existence of the unrestricted growth rate](../sphere-growth-alternatives.md)

## A weighted lower bound on missing primitive spheres

Write \(A(z)=\sum a_nz^n\) for all flagged one-vertex spheres and \(H(t)=\sum h_nt^n\) for the ones without a visible four-tetrahedron join collar. Their [exact reassembly](exact-reassembly-from-collar-free-spheres.md) uses nonnegative series

$$
  B(t)=H(t)+18t^4B(t)^2,\qquad
  T(z)=z(1+6T(z)^4B(T(z)))^2,\qquad
  A(z)=B(T(z))(1+6T(z)^4B(T(z))).
$$

In particular, a finite \(B(t)\) requires \(72t^4H(t)\le1\). Use the polynomial \(H_0\) of known collar-free flag lower counts through size 15 from the earlier certificate. Its coefficients are exact through seven. For sizes eight through 15 the lower inventory subtracts the upper count of marked collars from a lower count of spheres. All other coefficients are set to zero. Write \(A_{125}\) for the known polynomial of all one-vertex flag floors through 125.

At \(y=93/1000\) the excess in primitive mass satisfies

$$
                       H(y)-H_0(y)>\delta,\qquad \delta=1535/10000.
$$

To prove this without identifying the individual missing primitives, let \(b_c=212937/10000\), \(s_c=1+6y^4b_c\). The certificate checks

$$
   36y^4 b_c<1,\qquad
   b_c-18y^4b_c^2>H_0(y)+\delta,\qquad
   A_{125}(y/s_c^2)>b_c s_c .
$$

If \(72y^4 H(y)>1\), including infinite \(H(y)\), the claim follows since \(1/(72y^4)\) is the maximum of \(b-18y^4b^2\). Otherwise take the smaller quadratic root \(b=B(y)\). Indeed, iteration from zero gives this root whenever the discriminant is nonnegative. At \(z=y/(1+6y^4b)^2\), \(y\) bounds the iteration for \(T(z)\), so \(A(z)\le b(1+6y^4b)\). As \(b\) increases, \(A_{125}(y/(1+6y^4b)^2)\) decreases and the latter bound increases. The last strict test forces \(b>b_c\). On the smaller-root interval \(b-18y^4b^2\) is increasing, proving the primitive excess.

Let \(c_i\) be the census upper flag count, obtained by multiplying the unflagged count by \(24i\) if \(8\le i\le10\). For \(t\ge y\), put \(r=t/y\). Since the residual coefficients \(h_i-[t^i]H_0\) are nonnegative, vanish through seven, and are at most \(c_i-[t^i]H_0\) through ten, one has

$$
 H(t)\ \ge\ H_0(t)+
 \max_{8\le j\le11}
 \left\{\delta r^j-
     \sum_{i=8}^{j-1}(c_i-[t^i]H_0)y^i(r^j-r^i)\right\}.
$$

This follows by using \(r^i\ge r^j\) for every degree \(i\ge j\), and bounding the possible deficit at the smaller degrees. For \(0\le t<y\) use \(H_0(t)\) alone. Denote these pointwise bounds by \(\underline H(t)\). The computation does not add the same excess to the all-sphere count a second time.

## Coupling the two kinds of tree at their actual sizes

Fix \(z=1/10.67401\) and suppose that it lies strictly inside the unrestricted radius. The [native core series](closed-sphere-cores-and-unrestricted-triangular-insertions.md) then has a finite value \(u=D(z)\). Its pressure dominates the native contributions of all six-tetrahedron face trees of flagged one-vertex pieces. Use the same depth-eight local decorations, profiles and two overlap corrections as in the [finite-piece certificate](recursive-join-floors-and-the-unrestricted-sphere-rate.md). Denote its positive tree arguments by \(X(u),Y(u)\), its logarithmic derivative factors by \(\alpha(u),\beta(u)\), and its other contributions by \(C(u)\). In particular \(X=zI^2D_0\) and \(Y=6z^6I^2J^{10}D_1^4D_2^2\) with the cited face and tetrahedron weights. These quantities and derivative factors increase with \(u\), as is also seen directly from their nonnegative decoration recursions.

The piece polynomial can be replaced by the entire series \(A\) in the tree formula by monotone convergence of the finite inventories. Finite \(u\) forces a finite tree solution \(w<1\) and finite \(A(X/(1-w)^2)\), since \(Y,\alpha>0\). Set

$$
   t=T(X/(1-w)^2),\qquad b=B(t),\qquad s=1+6t^4b,
   \qquad F=b s,\qquad K=F/(1-w).
$$

These variables satisfy the inequalities or equalities

$$
\begin{aligned}
 u&\ge \alpha F+\beta Y K^2+C, & w&=Y K,\\
 t&=X s^2/(1-w)^2, & b&=H(t)+18t^4b^2 .
\end{aligned}
$$

Initialize all four variables at zero. Iterate the displayed right sides, using \(\underline H(t)\) in the last one and rounding down. By induction every computed entry is a lower bound for its hypothesized finite value. For the last equation this uses \(H(t_{\rm true})\ge H(t_{\rm computed})\ge\underline H(t_{\rm computed})\). Hence it is legitimate to use the pointwise bound even without any coefficientwise interpretation of its subtractions.

The [rational verifier](verify_infinite_primitive_sphere_rate.py) reaches \(72t^4\underline H(t)>1.23\) after 443 steps, contradicting finite \(B(t_{\rm true})\). It uses downward rational rounding to \(10^{-20}\) and evaluates the monotone native weights after additionally rounding \(u\) down to \(10^{-5}\). Thus the unrestricted radius is at most \(1/10.67401\). Running the two primitive equations alone, with \(t=(1+6t^4b)^2/10.46751\), gives the stated one-vertex inverse-radius bound by the same obstruction. Neither test uses a numerical extrapolation of census coefficients.
