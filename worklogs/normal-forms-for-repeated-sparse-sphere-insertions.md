# Normal forms for repeated insertions in one-vertex spheres

Fix a nonempty collection of two-pillow guest balls of one tetrahedron size $d=m+4$, closed under exchange of their two banks. Let $c$ count their placements on one directed, corner-ordered parameter face, including the six alignments. Let $A$ count all fully flagged one-vertex spheres and $A_0$ those with no such guest away from the flag. Repeated insertion into the internal faces of these balls gives an **exact description of every flagged sphere** from a unique avoiding core. At a positive radius the description gives actual bounded-depth sphere families whose rates approach the full one with an explicitly controlled loss.

## Unique descriptions

On each physical face of an avoiding core put an ordered list of framed guest balls. Each ball with $d$ tetrahedra and two unpaired triangular banks has $2d-1$ internal physical faces. Put an independent list on each of those faces, recursively. After the incoming bank has been ordered, the two-pillow inverse gives a flag on the original child. Thus all formal face occurrences of the ball can be ordered canonically. The face parametrizations transport along a list by the matching of the three rim vertices. These conventions apply also to an internal face with two occurrences in one tetrahedron. A full flag on the core determines its face conventions and survives expansion.

Writing $D$ for the series of one such list, including the empty list, its ordered-list description gives

$$
D=\frac{1}{1-c z^dD^{2d-1}},\qquad D=1+c z^dD^{2d}.
$$

There are $2n$ faces on an $n$-tetrahedron core. Consequently the description series is $A_0(zD^2)$. Two steps establish that this is a bijective count of uncoloured flagged spheres.

1. Expansion preserves the one vertex and the sphere by the relative-ball construction. Conversely, remove any genuine guest away from the root while there is one. On the restored face record, in order, the list formerly on the first exterior pairing, the removed ball with the lists from its $2d-1$ internal pairings, and the list formerly on its other exterior pairing. If a stored edge is traversed in reverse, reverse its order and transport its local charts to the other banks. The library allows precisely this reversal. The two outside face occurrences can be on one tetrahedron and the root is never removed. At termination the remaining flagged sphere avoids the library. Reading the stored charts forward undoes all removals.
2. The [exact count of marked occurrences](exact-occurrences-of-inserted-one-vertex-spheres.md) at activity $-1$ gives $A_0(x)=A(x/(1+c x^d)^2)$ as an identity of formal series. Substituting $x=zD(z)^2$ gives $A_0(zD^2)=A(z)$, since $1+c x^d=D$. Each coefficient counts a finite set. Surjectivity from the first step and equality of these cardinalities give injectivity at every size. In particular, different removal orders recover the same final description.

The number of networks at one parametrized face with exactly $k$ occurrences in this recursive description is therefore

$$
[z^{dk}]D=\frac{c^k}{(2d-1)k+1}\binom{2dk}{k}.
$$

This is Lagrange inversion for $D-1=c z^d(1+(D-1))^{2d}$. Some balls in the description only become literal occurrences after their descendants are removed.

## Recovering the full rate from bounded nesting

Let $E_0=1$ and

$$
 E_{h+1}(z)=\frac{1}{1-c z^d E_h(z)^{2d-1}} .
$$

Here $h$ bounds the number of nested levels and permits lists of arbitrary length at every level. Each $A_0(zE_h^2)$ counts an injectively constructed family by the bijection. Write $R=\operatorname{rad}A$ and suppose $R>0$. Put $p=cR^d$. The following estimates apply when $dp\le1/16$. This includes arbitrarily large sizes for a single prepared chart and its bank reverse when $R<1$.

Let $D_*$ be the smaller positive solution of $D_*=1+pD_*^{2d}$. It exists in $[1,1+2p]$ since $(1+2p)^{2d}\le e^{4dp}<2$. The face-list series converges there at $z=R$ by monotone iteration. The function $x/(1+c x^d)^2$ first meets $R$ on its increasing branch at $r_0=R D_*^2$. The derivative has positive sign there because $(2d-1)(D_*-1)<1$. The formal avoidance identity and positivity show $\operatorname{rad} A_0=r_0$. Indeed Pringsheim's theorem excludes an earlier positive singularity, and continuation through $r_0$ would continue $A$ through $R$ using the local analytic inverse.

Write $r_h^{\rm fam}$ for the radius of $A_0(zE_h^2)$. It is the unique positive solution of $r_h^{\rm fam}E_h(r_h^{\rm fam})^2=r_0$ before any pole of $E_h$. The argument is increasing up to its first positive pole and tends to infinity there (for $h=0$ it is just $z$). At $R$ the recursion on $[1,D_*]$ has Lipschitz constant

$$
 \beta=(2d-1)(D_*-1)<1 .
$$

This is the derivative of $v\mapsto(1-pv^{2d-1})^{-1}$ at its fixed point, its maximum derivative on that interval. It follows that $D_*-E_h(R)\le(D_*-1)\beta^h$. Since $E_h$ is increasing,

$$
 0\le\log\frac{r_h^{\rm fam}}R
 \le 2\log\frac{D_*}{E_h(R)}
 \le 2(D_*-1)\beta^h
 \le 4p(4dp)^h.
$$

The rates of these recoverable families can therefore be brought within any prescribed positive log-rate tolerance of the full rate using a fixed finite nesting depth. The size limit is taken *after* fixing the marker and the depth.

## What a further enrichment would have to add

There is an exact threshold in **choices per core face**. At the putative radius $R$, the list weight still missing at depth $h$ is

$$
 \Delta_h=D_*-E_h(R)\le(D_*-1)\beta^h.
$$

Suppose an independently decodable construction over the same avoiding cores has one-face series $F_h$ and realizes $A_0(zF_h(z)^2)$ coefficientwise inside the one-vertex sphere series. If $F_h(R)>E_h(R)+\Delta_h=D_*$, then by positivity some $z<R$ already has $zF_h(z)^2>r_0$. This would give a sphere subfamily of radius less than $R$, a contradiction. The argument also works with a finite subset of the proposed face choices witnessing the strict inequality. Establishing such a construction for every putative positive $R$ would prove superexponential growth. Equivalently a surplus over $E_h(R)$ greater than $(D_*-1)\beta^h$ suffices. It may tend to zero with depth.

This specifies both the small margin and the independence that a geometric construction must supply. The remaining ordinary nesting choices have total weight exactly $\Delta_h$, and produce equality when all levels are allowed. A new placement using multiple core faces must account for correlations and inverse multiplicities before it can be priced as independent choices.

### Just one alternative on pairs of faces

The same comparison works for a geometric operation on two faces at once. Let a subfamily of the avoiding cores have radius $r_{\rm sub}$. On each such flagged core of size $n$, let the flag determine at least $\lfloor\alpha n\rfloor$ disjoint pairs of physical faces, for a fixed $\alpha>0$. On a pair allow either the two ordinary depth-$h$ lists, or a further set of joint options with generating series $W_h(z)$. On all other faces retain ordinary lists. Suppose the joint assembly gives actual one-vertex spheres, with the sum of the indicated sizes, and that simultaneous choices and the core can be decoded. Then finite rate requires

$$
 \alpha\log\!\left(1+\frac{W_h(R)}{E_h(R)^2}\right)
 \le 2\log\frac{D_*}{E_h(R)}+\log\frac{r_{\rm sub}}{r_0}.
$$

Indeed the contribution of size-$n$ cores is at least their number times $[z E_h(z)^2]^n[1+W_h(z)/E_h(z)^2]^{\lfloor\alpha n\rfloor}$ at positive real $z$. Strict failure at $R$ gives exponential divergence at some $z<R$ after taking a finite witness for the strict inequality. A uniform upper bound $\exp(\kappa n+o(n))$ on inverse multiplicity, at each core size across all outputs, adds $\kappa$ to the right: at any fixed $n$ the total constructed weight divided by this factor is bounded by $A(z)$. This proof permits both the population cost of selecting cores and the ambiguity of the operation to be charged explicitly.

In particular, take cores of full avoidance rate and an exact inverse. Suppose there is even **one** new choice per permitted pair costing at most $bh+O(1)$ tetrahedra, available for arbitrarily large $h$. For $0<R<1$ its weight is at least a fixed multiple of $R^{bh}$. If $R^b>\beta$, this eventually exceeds the depth loss in the displayed test. The rate comparison uses only the fixed positive density $\alpha$ and tolerates $\exp(-o(h))$ in its place, taking the size limit separately at each $h$. For a bounded family of frames with $d\to\infty$, one has $\beta=O(dcR^d)$. Thus any uniform $b$ would suffice for large enough fixed $d$. The joint option must be distinguishable from two ordinary lists and from options at other pairs in the assembled sphere. Such a geometric option with the stated cost and inverse has yet to be constructed.
