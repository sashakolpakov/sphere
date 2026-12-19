# Counting visible return actions throughout a cubic tower

Let $\Lambda=S_3*_{C_2}S_3$ be the cubic mother with
$P=\langle r,s\rangle=C_3*C_2$ and $p=rs$. Use right cosets and
read group words from left to right. Call an actual subgroup $D$
admissible at size $g$ if its index is $6g$, the restrictions to
both amalgam factors are free, $P$ is transitive on
$D\backslash\Lambda$, $p$ has $g+2$ cycles there, and the based
first returns of $p$ normally generate $D$. This is the transitive
plane sector of the [cubic subgroup criterion](../cubic-peripheral-amalgam.md).

Fix an admissible starting subgroup $D_0$. Allow any family of descending
chains of actual subgroups from $D_0$, including every initial segment
of every allowed chain. All stages are admissible and every relative index
is at least two. The allowed next steps may depend on the entire prefix.
Count **distinct endpoints** of size $n$ by $T(n)$.

For a prefix $\mathcal D$ ending at $D$ of size $g$, put $L=D\cap P$.
Fix an entire transitive action $\nu:L\to S_q$ on a *rooted* fibre,
using name 1 for the root. Define $E(\mathcal D,q,\nu)$ to be the number
of homomorphisms $\rho:D\to S_q$ such that $\rho|_L=\nu$ literally
and the actual stabilizer of 1 is an allowed next subgroup at this
prefix. In particular it must pass full normal generation in $\Lambda$.

**Tower criterion.** The normalized logarithms of $T(n)$ are unbounded
if and only if
$$
        \sup_{\mathcal D,\ q\ge2,\ \nu}
         \frac{\log\max(1,E(\mathcal D,q,\nu))}{gq}=\infty .
$$
At an unbounded sequence of these individual steps, $q$ must grow
without bound. The statement also holds if the endpoints are counted
up to conjugacy in $\Lambda$.

The general reduction of the unrestricted sphere problem to one stage
over one fixed index-six subgroup is already stronger in its choice of
base. It even prescribes the symmetric image and distinguishes normal
cores. The contribution here is the uniform count over a **prescribed
family of towers**. An unbounded rate in that family must occur at an
allowed single step, even if the direct jump from its starting subgroup
to its endpoint is forbidden. The estimate allows every return cycle
profile and sums over all degree sequences. The existing two-full-return
theorem gives a sharper uniqueness statement in its special fibre
profile. [Fixed symmetric extension theorem](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md)
· [Two full returns](two-full-returns-in-imprimitive-actions-of-the-cubic-mother.md)

## The based restriction

The $P$-action identifies $L\backslash P$ with the $6g$ base flags.
Its trivalent rotation graph has $2g$ vertices (the $r$-orbits),
$3g$ edges (the $s$-pairs), and $g+2$ facial circuits (the $p$-orbits).
The stabilizer $L$ is the free group of based walks of this graph,
of rank $g+1$. We fix coherent based representatives
$w_1,\ldots,w_{g+2}$ of the facial returns **in $L$**. They generate
$L$, with the single relation $w_1\cdots w_{g+2}=1$.
For example contract a primal spanning tree. Its complementary edges
form a tree in the dual by plane equality. Splice the facial boundary
walks along the dual tree, choosing their initial paths and order in
this process. The resulting product is the boundary of the contracted
primal tree and freely cancels. Each dual leaf eliminates a different
non-tree edge, so any one omitted return leaves a free basis.
The choice is made once for the given base. Thus the tuple
$\tau_j=\nu(w_j)$ specifies the homomorphism on the whole actual
subgroup $L$. Recording just cycle types, or choosing separate
conjugations on the fibre for these images, would lose information.
On all $6gq$ flags the prescribed $P$-set over the based quotient
$L\backslash P$ is the action induced from this $L$-set. Choosing
one $P$-path to each base flag identifies its fibre with the root
fibre. Changing those paths changes coordinates by the fixed $L$-action.
The unknown extension in $E$ is defined on $D$, acting on $q$ names.
Inducing it from $D$ to $\Lambda$ gives the full action on the flags.

For $U\le D$ of relative index $q$, transitivity of $P$ on
$U\backslash\Lambda$ implies that $L$ is transitive on the fibre
$U\backslash D$ because a $P$-word reaching a point in that fibre from its
root lies in $D$. In each rooted isomorphism class of restrictions
choose one representative $\nu$. The number of allowed actual next
subgroups with this rooted restriction is **exactly**
$E(\mathcal D,q,\nu)$. Indeed a rooted identification of the two
transitive $L$-sets, when it exists, is unique. Transporting the
$D$-action through it gives $\rho$. Taking the stabilizer of 1
recovers $U$. If one starts with an unrooted restriction, choosing the
root gives at most $q$ rooted types. In particular the step count does
not divide by $q!$.

## A uniform bound on all visible tuples

Each $p$-cycle downstairs lifts to $c(\tau_j)$ cycles upstairs. From
the two admissible sizes,
$$
              \sum_{j=1}^{g+2}\bigl(q-c(\tau_j)\bigr)
                     =q(g+2)-(gq+2)=2q-2 .
$$
For an absolute $C$ the number of possible rooted restrictions is at most
$$
                    q\,C^q (g+2)^{2q-2}.                         \tag{1}
$$

To see this, use one black vertex per sheet, one white vertex per
cycle of each $\tau_j$, and an edge for every membership of a sheet
in a cycle. Use the branch indices in order at each sheet and the
permutation order at each cycle. The two rotations on the incidences
advance the branch index and apply that branch permutation. Their
product makes $q$ circuits since one full circuit through the branch
indices acts by $\tau_1\cdots\tau_{g+2}=1$. The graph is connected
by transitivity. Its counts of vertices, edges and circuits give
Euler quantity $q+\sum_j c(\tau_j)-q(g+2)+q=2$.
Delete all white leaves for fixed sheets of individual branches.
Every sheet remains for $q>1$ by transitivity. At most $2q-2$ white
vertices survive, since a nontrivial cycle of length $d$ costs $d-1$.
The remaining graph has at most $4q-4$ edges since $d\le2(d-1)$.

Connected plane rotation graphs with $e$ edges cost $C_0^e$ choices
up to renaming. One elementary code stores an ordered rooted spanning
tree, the positions of the remaining ends in its corners, and a
noncrossing pairing of the ends in contour order. All three counts are
exponential in $e$. The two vertex types also cost an exponential factor.
Give each surviving white vertex its branch index in $\{1,\ldots,g+2\}$.
Its cyclically ordered neighbours then specify the full nontrivial
cycle. Each unmentioned sheet is fixed by that branch. Finally specify
the root sheet. This proves (1), independently of the base words, cycle
lengths and the sizes of the relative permutation images.

## Summing along a chain and forgetting intermediate stages

Write $g_{i+1}=q_i g_i$ for its sizes. If the individual supremum is
$M<\infty$, the number of possible next actual subgroups for any
prefix and prescribed $q_i$ is at most
$$
          q_i C^{q_i}(g_i+2)^{2q_i-2}\exp(Mg_{i+1})
                    \le \exp((M+C_1)g_{i+1}) .
$$
Here $C_1$ is absolute, using $\log(g+2)=O(g)$ for $g\ge1$.
The sum of the successive output sizes is at most $2n$ at final size
$n$. Consequently any one size sequence costs at most
$\exp(2(M+C_1)n)$, even if extensions depend on the preceding steps.
There are at most $n^{1+\lfloor\log_2 n\rfloor}$ size sequences,
since sizes at least double. This bounds chains and hence distinct
endpoints exponentially.

Conversely each of the $E$ subgroups at one allowed step is a distinct
endpoint at size $n=gq$. A $\Lambda$-conjugacy class of such actual
subgroups has at most $[\Lambda:U]=6gq$ members. Thus that step alone
supplies at least $E/(6gq)$ endpoint conjugacy classes. Unbounded rates
among those classes transfer to the unmarked sphere count by the
[cubic subgroup criterion](../cubic-peripheral-amalgam.md). Finally $D$
is free of rank $g+1$ by its amalgam Schreier graph, so
$E\le(q!)^{g+1}$. Bounded relative index cannot produce the unbounded
single-step rate.

If the starting subgroup is itself allowed to vary at superexponential
cost, one must count those initial choices separately. The transitivity
and plane conditions used above are also substantive. The broader
condition of free factor restrictions and normal return generation
alone admits several $P$-orbits.
