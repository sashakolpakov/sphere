# A repeatable constant-cost arithmetic surgery alphabet

There is a sphere-certified operation at any one of q companion
components, costing a constant number of tetrahedra per firing,
independently of q. It changes ordinary integer linking numbers and
returns the same usable class of companion link. This is a new cheap
operation family for the linking-vector target, but its exact algebra
does not amplify the number of outputs superexponentially. Keeping
bounded passive records in every private surgery shell does not repair
that loss of information.

## The actual sphere operation

Let J_1,...,J_q be regularly oriented fibres of a Hopf fibration of S3,
with every pairwise linking number equal to epsilon in {+1,-1}.
Let K be a disjoint oriented knot. Reserve disjoint parametrized solid
torus neighbourhoods of the J_i, with fixed-size inner torus charts.
All initial exterior and knot geometry is charged to a setup B.

Choose any i. In preferred meridian/longitude coordinates (mu,lambda)
at J_i, fill with meridian

    alpha = mu + 2 epsilon lambda.

This is 1/(2 epsilon) surgery on an unknot. The old exterior is a solid
torus, and its meridian lambda intersects alpha once. The filled ambient
manifold is therefore S3 by the genus-one splitting criterion.

The old regular-fibre slope is, up to orientation, mu+epsilon lambda.
Its intersection number with alpha has absolute value one. Consequently
the Seifert fibration extends with no exceptional fibre. The other J_j
and the new filling core are again fibres of a Hopf fibration. Orient
the new core oppositely to its inherited core orientation. The new
pairwise linking number is -epsilon, as the following calculation also
checks. Thus every letter leaves every companion eligible for the next
letter; there is no search for a new unknot or a new sphere filling.

Write l_j=lk(K,J_j). For j other than i the surgery linking formula gives

    l'_j = l_j - (2 epsilon) l_i epsilon = l_j - 2 l_i.

The oppositely oriented new core has l'_i=-l_i. Hence the entire vector
satisfies the particularly simple rule

    l' = l - 2 l_i * 1.                       (1)

For two unselected companions their new linking is
epsilon-2 epsilon=-epsilon; the chosen orientation of the new core gives
the same sign against all the others. This is a topological Hopf-link
statement, not just an inference from a linking matrix. K is retained
outside the surgery support, but its knot type in the new sphere need
not remain unchanged or unknotted.

## Why repeated preferred fillings still cost a constant

Do not keep reusing the original outer cusp as if its meridian basis
were unchanged. After a firing retain a fresh constant-size inner
neighbourhood of the new core and leave the intervening shell in the
mesh. Its basis is the new preferred basis. The outer frontier of the
replacement is unchanged. This spends a bounded new collar per firing.

At an unselected cusp its meridian stays fixed. A firing elsewhere
changes its preferred longitude by

    lambda_new = lambda_old + 2 epsilon mu.

Since the global Hopf sign alternates at every firing, the cumulative
change since this cusp's own last firing is either zero or a single
such increment. If the current Hopf sign is epsilon and lambda_0 is
the stored preferred longitude from that last firing, then

    lambda_current = lambda_0 + 2s mu,
    s is either 0 or -epsilon.

The next required filling slope in its actual stored chart is therefore

    (1+4 epsilon s) mu + 2 epsilon lambda_0.

There are just four possibilities: coefficients (1,+/-2) or (-3,+/-2).
The new preferred longitude is lambda_0+2s mu, up to the simultaneous
orientation reversal of the new core basis. The resulting change-of-basis
matrix has determinant one and belongs to a fixed finite list. Each
relative filling, inner core chart and intervening collar consequently
has a fixed triangulated template. These templates also fix the outer
boundary maps.

Every word of m arbitrary choices from the q cusps thus has an actual
marked sphere realization with at most

    B + C m

tetrahedra, for an absolute C after choosing these finitely many charts.
The setup includes the original K and all q companion neighbourhoods.
This is genuinely independent of the logarithm of q per firing.

## Exact integer orbit

Put a=l at the start. Equation (1) preserves all differences l_j-l_k.
At time t there is one integer c_t such that

    l(t) = a + c_t * 1,
    c_(t+1) = -c_t - 2 a_(i_t),      c_0=0.

Thus

    c_m = -2 sum_(t=0)^(m-1) (-1)^(m-1-t) a_(i_t).

The apparent q choices per step reduce to signed multiplicities of the
initial coordinates. There are at most

    2^m binom(m+q-1,q-1)

such signed-multiplicity records: choose the q nonnegative occurrence
counts summing to m, then choose signs for the m occurrences. This is
exp(O(m+q)), uniformly in the sizes of the integers a_i. It remains an
upper bound after forgetting orientations or component names. This
statement concerns this operation family, not other integer-linking
realizations or sphere triangulations.

## Passive meridians and other private shell records

At each firing one may retain an old meridian, a push-off, a fixed
cabling curve, or any other fixed finite marked link pattern in that
new shell. Subsequent surgery can change its linking with K and with
other passive components, so its linking number at birth is not a
permanent record of that firing.

More strongly, these records do not recover arbitrary interleaving
between the original q cusps. Every firing and its private records lie
inside one of the ORIGINAL disjoint solid tori. A final object is
specified by the fixed exterior and one finite-alphabet collar word
inside each original torus. If the word lengths are m_1,...,m_q, there
are at most C0^m choices for their letters, including the phase-dependent
filling types and the passive patterns. The number of length allocations
is binom(m+q-1,q-1). Hence even the whole resulting marked triangulation
and link, with all passive/passive linking data, has at most

    C0^m binom(m+q-1,q-1) = exp(O(m+q))        (2)

possibilities over a fixed initial host.

For fixed local words, installations in different original solid tori
commute literally relative to their outer boundary face tables. This
does not claim that an arbitrary reordered list would satisfy the
preferred-slope/Hopf condition at every intermediate stage if its types
were recomputed. It says that the already chosen relative replacements
assemble to exactly the same final table. The global phase merely
selects letters of the finite local alphabet.

As a direct check on cross-cusp linking, a passive curve P in the final
i-th solid torus has an integer winding w_i(P) about its active core.
For P,Q in different original tori,

    lk(P,Q) = w_i(P) w_j(Q) epsilon_final,
    lk(K,P) = w_i(P) lk(K,J_i_final).

The windings are determined by the corresponding local collar words.
Same-cusp records are determined by that entire local relative link
pattern. These formulas agree with the geometric commutation argument;
they do not promote the values measured at birth to final invariants.

An extension that joins records across original cusp boundaries, lets a
firing change another cusp's actual chart, or introduces an unbounded
family of uncharged shell patterns is outside (2). Such an extension
must supply its new geometric cost. A new asymmetric closure could
potentially use additional data, but merely keeping more finite private
shell curves cannot supply the missing order.

A **fixed** asymmetric exterior closure also satisfies (2). It may
contain marked strands entering the original tori through prescribed
ports, and local letters may replace their private tangles or perform
local band sums with fixed shell curves. The result is still that same
fixed exterior wiring with q local words installed. Distinguishing the
original cusps asymmetrically does not help: (2) already counts them as
individually named. In this extension K need not avoid the tori, so the
displayed winding formulas need not apply, but the literal relative-table
commutation and counting proof still do. A closure whose cross-cusp
connections change with the firing order requires a separate paid
construction and is not included.

## Independent audit

Words independently checked the Hopf-fibration extension (intersection
one, hence no exceptional fibre), the signs in (1), and the alternating
longitude drift. Keeping a constant new layer at a selected cusp is
essential: slopes in one fixed original boundary basis can accumulate
with the word. No sphere or cost claim relies only on unimodularity of
a surgery matrix.
