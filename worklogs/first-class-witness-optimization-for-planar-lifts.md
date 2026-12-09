# First-class witnesses and the degree-only seed bound

Use the notation and raw-component orders of
[patch-potentials-and-external-bundles.md](patch-potentials-and-external-bundles.md).
Put p(r)=1/((r+1)(r+2)), M=U-K, and F=2e-W. There are exactly
F first-occurrence nonroots: all 2e local classes occur once for
the first time, and the W initial roots account for the others.
The D=M-F remaining nonroots are duplicates.

For 1<=r<=5, p(r)<=17/84-r/28, with equality at 1 and 5.
Omit each duplicate's actual score, which is at least 1/42.
Since the earlier-neighbour counts sum to L,

    E s <= W/2+17M/84-L/28-D/42
        = W/2+15M/84-L/28+F/42
        <= (30g-5e)/84+O(b).

Intersecting with e/3+O(b) gives 10g/33+O(b), at e=10g/11.
The numerical relaxation is tight there: ignoring bounded root
terms, take M=2g, F=20g/11, D=2g/11, give every first occurrence
r=1 and every duplicate r=5. Then L=30g/11=3e, and the score
is F/6=10g/33. This is not a native realizability assertion.
A better coefficient requires an extra constraint or a new order.

## An exact stronger score

Order local classes by their first raw occurrence. For a class x,
let R_x count ALL quotient-local neighbours with an earlier first
occurrence, including neighbours at other raw occurrences of x.
This class order is connected in each quotient component: a
nonroot first occurrence has an earlier raw neighbour of a
different, already present class. Later raw-component roots
cannot be first occurrences. Every quotient edge is counted at
its later endpoint, so sum R_x=L. The representative-per-triple
rule ensures all L selected raw edges are distinct quotient edges.

An active induced component first appearing at x requires all
these earlier neighbour classes to be inactive. Their global
neighbour names, x's own name and the patch vertex are distinct.
The same random relative-order calculation therefore gives

    E s <= W/2 + sum_(nonroot classes x) p(R_x).

Writing r_x for the earlier-raw-neighbour count at the first
occurrence, R_x>=r_x. The exact improvement is

    Gamma=sum_x [p(r_x)-p(R_x)] >= 0.

Each class with R_x>r_x contributes at least p(5)-p(6)=1/168,
since 1<=r_x<=5. A linear number of such classes would therefore
give a strict linear saving. The decoder does not need this
auxiliary class order as stored information.

The sum R_x=L alone does not prove that many classes improve:
one late class with many raw occurrences can absorb many earlier
neighbours. A wheel ordered around its rim before its hub is a
simple illustration. Moving the hub first fixes that example;
no uniform reordered-class estimate was proved here. This note
verifies 10/33 and records a stronger exact score, but does not
claim an unconditional coefficient below 10/33.
