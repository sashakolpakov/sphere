# Increasing subsequences count the directly registered second-bank cuts

Use the [paired-letter dipole and first-bank compression](paired-block-dipoles-with-one-explicit-handlebody-bank.md).
On the E bank initially write U=u^{-1}, V=v^{-1}, Q=VU^{-1}.
The words are w(a_i)=t_i^{-1}, w(b_i)=t_i, w(0)=1.
For each chosen handle i take the triple (a_i,b_i,a_i). Its U interval
consists of the single a_i and its V interval is the entire cycle,
since V(a_i)=b_i.

For this rule the largest attainable number of generator kills equals
the length of a longest increasing subsequence of sigma. More precisely,
any chosen set of handles can be killed in any order by these triples
if and only if the indices of that set occur in increasing order in sigma.

Indeed each update on V preserves the old cycle and adds a singleton.
The U singleton interval remains available at every untreated a_i.
Consequently the first two cycle conditions hold and the relation is
always precisely t_i^{-1}, independent of processing order. Other
untreated generator words stay fixed. Only the Q-cycle test remains.

In the starting Q-circle mark the gaps following a_i and
p_i=Q^{-1}(b_i)=U(a_i). The 2g gaps are distinct since the p_i run over
0,b_1,...,b_{g-1}. The update Q'=(b_i z)Q(a_i z) cuts the circle
at these gaps, closes both resulting intervals and puts z on one
closure. The successor at every unused marked gap stays unchanged.
The next cut is therefore legal exactly when its two gaps lie on the
same current disk boundary. A whole chosen set is legal exactly when
its gap chords are noncrossing in the original circle.

Conjugating by u takes Q to the inverse of v u^{-1}, and takes
(a_i,p_i) to (b_i,a_i). Reversing the circle and suppressing 0
therefore gives the single cyclic list

    a_g, ..., a_1, b_{sigma(1)}, ..., b_{sigma(g)}.

Two selected chords cross exactly for an inversion of their two
indices. This proves the assertion. In particular this complete
prescription reaches the sphere for the identity permutation. Without
the Q-cycle test its ordered word certificate and its unit exponent
matrix are the same for all g! inputs. The general triple permits
different first two slots and a different pivot. The certified 2413
schedule in the linked note already exceeds its longest increasing
subsequence length.

## Removing an increasing subsequence from the geometric cost

Take any increasing subsequence on g-t indices, and let tau be the
standardized order on the other t indices. For the unrestricted
sphere-extension cost of these original dipoles there is a two-sided
comparison, with absolute constants,

    L_sigma is comparable to g + b(tau).

To see this, put the source list and the oppositely oriented target
list on the two halves of one boundary circle of a ball. The increasing
strands are noncrossing in that circle order. The t remaining strands
form precisely the ordered tangle for tau. Any tangle for the full
permutation gives one for tau by forgetting the other strands and
recharting its rim. In the other direction, restore all missing stations
to a product collar of a tangle ball for tau. Along the complementary
ball draw the increasing strands on one hemisphere of its rim, slightly
pushed inward except at their ends. A noncrossing chord diagram has a
linear-size disk chart. The two-bank construction puts the combined
bands on a single vertex disk; drill that disk to give one registered
tangle ball for sigma. All chart changes cost O(g+b(tau)). Apply the
[two-sided dipole comparison](hamiltonian-dipole-surfaces-as-boundaries-of-theta-neighbourhoods.md).
This is a cost claim about a sphere extension. It does not prescribe
the chronological first cuts of the extension attaining that cost.

In particular this entire class has extensions costing at most
C(g+t log(t+1)). At most binomial(g,t)^2 t! input orders have an
increasing subsequence of length at least g-t: choose the positions
and values of the exceptional entries and their mutual order. The
class contains at least t! orders by putting an arbitrary order on
the first t indices. Thus its log-count has upper bound O(g+t log(t+1));
the mere number of exceptions yields no improvement over that cost.
The refined comparison retains the *actual* cost of their order.

For a uniform random input, a specified size-k subset occurs in
increasing order with probability 1/k!, so

    Pr(maximum direct kills >= k) <= binomial(g,k)/k!
                                 <= (e^2 g/k^2)^k.

In particular for fixed c>e, the proportion of inputs admitting
ceil(c sqrt(g)) of these specific moves in sequence is exponentially
small in sqrt(g). The growing set of alternative triangular moves
remains available and is outside this count.
