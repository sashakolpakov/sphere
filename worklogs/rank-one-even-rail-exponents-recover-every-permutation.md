# Rank-one even-rail exponents recover every permutation

The fixed quotient sending every consecutive rank cuff to one generator
retains all n! star-target orders in the **rank-indexed even rails**. All
their exponents lie between 1 and n. One shared table of powers therefore
computes these outputs with O(n) group multiplications. This is an
algebraic realization bound; neither material table access nor a
sphere-preserving implementation of the quotient is established here.

## Exact words and the fixed quotient

Use the actual disk-cycle and rail conventions of
[the planar star product](a-planar-product-and-exact-rail-words-for-star-transitions.md).
Let p=(p_1,...,p_n) be any permutation of 1,...,n. Products of a_i below
are in increasing chronological order. Set

    U_r = product of a_i with p_i > r,
    R_j = product of a_i with i > j and p_i > p_j,
    R_(n+1) = 1,
    V_(p_j) = U_(p_j-1) R_j^-1 R_(j+1),
    b_r = U_r^-1 U_(r-1).

The b_r are the consecutive geometric cuff basis of the planar product.
In particular b_(p_j)=R_j^-1 a_j R_j. The fixed rank-one quotient

    b_r -> x, for every r,

coincides with a_i -> x for every i: sending each a_i to x sends each
displayed conjugate to x, and the b_r form a free basis. The quotient
rule on the physically indexed cuffs is independent of p.

Write

    L_j = #{i > j : p_i > p_j},       L_(n+1)=0.

The exponent on the even rail indexed by rank p_j is therefore

    V_(p_j) -> x^(v_(p_j)),
    v_(p_j) = n-p_j+1-L_j+L_(j+1).                 (1)

These are also the ordinary lengths of the positive even-rail words
read from the actual middle-disk cycles. No free cancellation or choice
of representative is needed to measure these exponents there.

## The indexed vector has an explicit inverse

The vector (v_1,...,v_n), with its rank indexing, determines p uniquely.
Summing (1) and using the empty terminal suffix gives

    sum_r v_r = n(n+1)/2-L_1 = n(n-1)/2+p_1.

Thus first recover

    p_1 = sum_r v_r - n(n-1)/2,
    L_1 = n-p_1.

Once p_j and L_j are known, recover the next remaining-rank digit by

    L_(j+1) = v_(p_j) - (n-p_j+1) + L_j.          (2)

Remove p_j from the ordered set of still-unused ranks. If j<n, then
p_(j+1) is the unique member with exactly L_(j+1) larger members of
that set. The final recurrence returns L_(n+1)=0. This reconstructs
the complete chronological order from the indexed outputs alone.

The indexing is essential. The theorem does not assert factorially many
unordered multisets of exponents, or a free material rank register.

## Range, count, and simultaneous circuit

Let E_j=#{i<j:p_i>p_j}. Since n-p_j=E_j+L_j, equation (1) becomes

    v_(p_j) = 1+E_j+L_(j+1).

For j<n, E_j<=j-1 and L_(j+1)<=n-j-1, so 1<=v_(p_j)<=n-1.
For the last event, 1<=v_(p_n)=1+E_n<=n. Hence every coordinate is
in [1,n], including the n=1 case. The inverse proves that exactly n!
distinct indexed vectors occur.

Starting with x, compute x^2,...,x^n by n-1 multiplications. Each even
rail output is a wire to one of these table entries. The odd outputs
are the source-independent powers U_r=x^(n-r); V_0=x^(n-p_1) is also
available in the same table, including its identity entry. Thus all
quotient rails have O(n) simultaneous formal group-operation cost.
Selecting and geometrically attaching those output wires is not priced
by this operation count.

There is a factorial subfamily whose images normally generate the
rank-one target: restrict to p_n=n. Then v_n=1, while the remaining
(n-1)! orders are all distinguished. This removes only the elementary
rank-one normal-generation obstruction. Without the restriction that
obstruction can occur: p=(3,1,2) gives (v_1,v_2,v_3)=(2,2,2).

Even v_n=1 does not prove that the original disjoint curves survive a
geometric pinch, that the resulting filling is a sphere, or that a
shared power table permits cheap registered access. Those are the
remaining geometric requirements. The gain proved here is the exact
factorial readout and linear formal operation count under a fixed
quotient, without the source-dependent generator identification in the
[stable-word circuit](balanced-stable-permutations-and-noncommutative-suffix-tables.md).

## Independent finite verification

[verify_rank_one_even_rail_exponents.py](verify_rank_one_even_rail_exponents.py)
constructs the second monodromy from the current star prefix, follows
the actual cycle of the middle monodromy through the anchor, and records
every traversed even and odd rail. Only after extracting those words
does it compare (1) and run the inverse (2). It imports no rail-formula
or decoder implementation. Its only dependencies are the Python standard
library. The exhaustive run through n=8 checks all 46,233 target orders,
the exponent bounds, all n! image sizes, and the (n-1)! subfamilies with
p_n=n. The all-size assertions above follow from the proof, not this run.
