# A collision-free two-site extension with one pinned edge

For a finite cyclically ordered set with successor `t`, write

    U(t) = {d : d and t^(-1)d are full cycles}.

Products act from right to left. For odd `L >= 3`, let
`gamma=(0,1,...,L-1)`, put `Y={0,3,4,...,L-1}`, and let
`t=gamma|Y` be its first return. Thus `n=|Y|=L-2` is odd. There is an
exact bijection

    U(t) x Y  --->  {b in U(gamma) : b(0)=2}.                 (1)

There are **no further constraints** on the pinned fibre on the right.
The auxiliary reference order is the fixed order `t`, independent of
the chosen site. All statements include `n=1`, with the unique
permutation on one site.

## Construction and inverse

Given `d in U(t)` and `u in Y`, insert sites `1,2` immediately after
`0` in the reference circle, in that order. In the data circle `d`,
insert `2` immediately after `0` and `1` immediately after `u`. When
`u=0`, their order in the data circle is `2,1`. Explicitly, if `u!=0`,

    b(0)=2,  b(2)=d(0),  b(u)=1,  b(1)=d(u),
    b(v)=d(v) for every other old site v.

If `u=0`, replace the first four assignments by

    b(0)=2,  b(2)=1,  b(1)=d(0).

The resulting `b` is a full cycle, because these are insertions in
the single cycle `d`.

To verify the other full return, set `z=u` when `u!=0`, and `z=2`
when `u=0`. Put

    delta_z=(z,0,1),  beta_z=gamma delta_z.

The cyclic word of `beta_z`, starting at `0`, is

    (0,2,3,...,z,1,z+1,...,L-1).

Consequently `beta_z|Y=t`, for every `z in {2,...,L-1}`. Set
`c=d t^(-1)` on `Y`, extended by fixing `1,2`. It is full on `Y`,
since it is conjugate to `t^(-1)d`. The displayed construction is
exactly `b=c beta_z`. The permutation

    gamma^(-1)b=(gamma^(-1)c gamma) delta_z

is full: its first factor is a full cycle on
`X=gamma^(-1)Y={2,...,L-1}`, and multiplication by `(z,0,1)` inserts
the two missing sites immediately after `z` in that cycle.

Conversely, suppose `b in U(gamma)` and `b(0)=2`. Write
`a=gamma^(-1)b`, so `a(0)=1`. Since `a` is a full cycle and `L>=3`,
its predecessor `z=a^(-1)(0)` lies in `X`. Let `D=a|X`, extended
by fixing `0,1`. Directly deleting the consecutive segment `0,1`
from the cycle `a` gives

    a=D(z,0,1).

Now `c=gamma D gamma^(-1)` is full on `Y` and
`b=c beta_z`. Taking first returns on `Y` yields

    d=b|Y=c t,

so `d` and `t^(-1)d` are full. The recovered choice is `u=z` unless
`z=2`, in which case `u=0`. Equivalently, delete `2` from the data
cycle and read the predecessor of `1`. This proves surjectivity and
uniqueness in (1), rather than only an injection.

The relation with the reversed auxiliary order in
[return composition](positive-sum-over-return-cycles-for-sphere-hosts.md)
is exact: that library uses `(t^(-1),c)`, while here the library is
`(t,d)` with `d=ct`. The abstract cubic graphs
`G(id,t^(-1),c)` and `G(id,t,d)` are isomorphic after renaming each
source by `t^(-1)` and exchanging the first two colours. No variable
permutation of the auxiliary ports is needed.

## Exact count and the restricted fraction

The known full-return population is

    |U_L| = 2(L-1)!/(L+1)                 (L odd).

Thus the pinned fibre has size

    (L-2)|U_(L-2)| = 2(L-2)!/(L-1),

and occupies the exact fraction

    (L+1)/(L-1)^2                                             (2)

of `U_L`. In particular this is asymptotic to `1/L`, not a constant.
Any restricted input set `A subset U_(L-2)` has exactly
`(L-2)|A|` distinct outputs when every choice `u` is retained. These
are named actions with the fixed numerical reference circle; forgetting
that graph structure requires its separately established inverse bound.

Iterating (1), always inserting the newest sites after the root and
retaining their resulting reference order, gives exactly

    (L-2)!! = exp((1/2)L log L - O(L))

distinct named outputs at degree `L`. Each step is decoded uniquely
by deleting the two sites immediately following the root in the
reference order. This is a combinatorial family, not a cheap-host claim.

If every operation applied to a host of size at most `s` can be hosted
within a budget `T_L(s)`, then its uniform cheap fractions satisfy

    u_L(T_L(s)) >= [(L+1)/(L-1)^2] u_(L-2)(s).                (3)

The proved access-ball construction currently gives
`T_L(s)=C(s+L)`. It does not give an additive constant or sublogarithmic
increment. The remaining geometric task is precise: retain both
Hamilton circles while connecting the fixed root data edge to one
chosen data edge. An actual cumulative `o(L log L)` host bound for
all these iterated choices would make this factorial-scale family
yield the desired superexponential sphere count after the established
finite-mark inverse losses. Formula (3) by itself does not do so.

## Independent finite check

[The executable verifier](verify_pinned_edge_two_site_extension.py)
enumerates the auxiliary full cycles directly, checks both full returns,
decodes every output, and independently enumerates all pinned outputs
to check surjectivity. Through degree `L=9` the exact pinned populations
are `1,3,40,1260` at `L=3,5,7,9`. It also checks the global population
formula and (2). These tests supplement the all-size proof above.

Run `python3 worklogs/verify_pinned_edge_two_site_extension.py --max-degree 9`.
The `--output-dir` option separates concurrent runs; the default summary
is [pinned-edge-two-site-extension-verification.json](pinned-edge-two-site-extension-verification.json).

Every iterated output can also be decoded as a rooted matching. This gives a direct geometric comparison with the entire matching population. [Matching bijection and host-size estimates](rooted-matchings-as-pinned-three-return-actions.md)
