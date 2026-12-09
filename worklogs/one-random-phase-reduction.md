# A factorial family with only one random routing phase

The [linear-chord retirement policy](linear-chord-cohort-retirement.md) now
gives a simpler direct formulation with all k native keys in one gap and no
separator writes. Its deterministic S=O(k) budget reduces the sufficient
target to E Q=o(k log^2 k). The distinct-gap construction below remains a
useful version for frozen-suffix and cohort arguments, but its initialization
is no longer necessary for the general birth-cut lemma.

Use 2k-1 right keys, numbered 0,...,2k-2, with the corresponding one-use
left owners in their fixed reference order. First query the odd keys
1,3,...,2k-3 in increasing order. Then query the k even keys in an arbitrary
permutation. The first k-1 pairings are fixed; the final k pairings give k!
different recorded matchings. No paired-interleaving restriction is needed
in this family.

## Linear initialization

Each odd query after the first lies in the right child of the native gap
just queried. Its b direction is the endpoint copy of the previous route,
which the native endpoint anchor attaches to the new far owner. Its new
source distance is exactly four: source, G+, M, G-, terminal b. Therefore
the first ordinary fan has length two and the remaining k-2 initial fans
have length six. With the dyadic rule they use zero and two internal chords,
respectively:
\[
Q_{\rm init}=6k-10,\qquad s_{\rm init}=2k-4\quad(k\ge2).
\]
The two endpoint anchors alone would also give this constant route bound.

There are k untouched singleton even-key gaps afterwards. A write at
distance d copies at most d+1 old path vertices and adds three connector
vertices. Hence each initial write increases the live edge count by at most
eight, and the initial tree for the random phase has E_0=O(k) edges.
This controls physical unit edges, including all unary corridors.

## Freeze once, then permute

Freeze this nonroot tree and apply the frozen-suffix sweep throughout the
final k writes. Use dyadic marks only in the fresh prefix. Let F(pi) be
the aggregate fresh-to-fresh edge count for final permutation pi. The
[sweep lemma](frozen-lookup-tree-sweep.md) gives
\[
Q(\pi)\le F(\pi)+O(k),\qquad
s(\pi)=O\!\left(k\log(2+F(\pi)/k)\right).
\]
The latter includes the O(k) initialization and old-suffix marks; Jensen's
inequality bounds the sum of fresh per-query logarithms. Any fixed denser
[geometric policy](strict-geometric-shortcuts.md) has the same form.

This reduction avoids summing unknown fresh costs over several levels.
All remaining randomness and all the factorial entropy live in one phase.
It does not prove that F is small.

## The sufficient expectation estimate

Write mu = E_pi F(pi) for the uniform final permutation. At least half of
the k! permutations have F <= 2mu (if mu=0, every permutation does).
The bounded-multiplicity archive theorem, with the proved four-occurrence
bound for forward routes, then gives
\[
N=O\!\left(k\log(2+\mu/k)
       +k\sqrt{(1+\mu/k)\log(2+\mu/k)}\right).
\]
Consequently the as-yet **unproved** estimate
\[
(\mu/k)\log(2+\mu/k)=o(\log^2 k)
\]
would make N=o(k log k). The record decoder loses only an exponential
factor in N and a polynomial factor in k, so k!/2 records would then give
superexponentially many uncoloured spheres. In particular,
mu=O(k log k log log k) suffices. Even
\[
\mu=o\!\left(k\log^2 k/\log\log k\right)
\]
suffices.

For this exact random phase the
[birth-cohort record lemma](random-birth-cuts-and-branch-visits.md) bounds
the expected fresh branching visits by
\[
O\!\left(k\log k\,\log(2+\mu/k)\right).
\]
Terminal and working-root visits cost O(k). This does not estimate the
remaining unary visits. The estimate concerns an online shortcut policy;
conditioning on the eventual low-cost half of the permutations is done
only after the expectation bound, not during the record argument.

## Implementation checks

[`random_phase_routing.py`](random_phase_routing.py) runs this exact online
process. It accepts a geometric denominator and optional first-visit
retirement of a fresh non-b hub born with only one child cohort. Such a hub
is unchanged before its first visit; an anchor at its child then removes
both copies permanently. At most three non-b hubs are born per write, so
these extra marks cost O(k). This removes only hubs born unary; later unary
copies of hubs born with several cohorts are a different case.

The stronger `--retire-birth-heavy` option chooses the largest child cohort
at every non-b hub's birth and retires just that cohort on its first visit.
It still pays at most one mark per hub, hence O(k). Until its first visit
the chosen child is an unchanged off-path subtree, although its parent may
have been copied. Cutting immediately before this child removes the whole
cohort from every future route through that parent token. All other cohorts
have at most half the token's birth mass. This is a local mass decrease;
birth masses need not decrease down a current path, so it is not yet a
logarithmic bound on path length.

The exact model verifies the stated initialization row counts, singleton
gaps, E_0<=8(k-1), and Q_phase<=F+E_0+3k for k=2,4,8,16,64.
Sixty complete runs at k=2,...,32, two seeds, denominators 1 and 3, and
all three retirement settings also check immutable birth suffixes and that
no later target in a retired cohort traverses its former parent token.
These checks concern the reduction and its accounting. They provide no
growth fit and no proof of the required expectation estimate.
