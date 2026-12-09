# Shared fan shortening priced by individual row and interface lengths

Use the actual geometric hypotheses and exchanges of [recursive shared-turn shortening](recursive-shortening-of-native-fan-turns.md). The starting object is a certified sphere with h protected fixed tetrahedra, r mixed rows, edge-simple bank rims, and M initial compatible bank-interface runs. Let L_i be the sector length of row i and q_R the length of run R, counting each paired interface once. Let D bound physical blue-edge multiplicity within each original row. Rows of length zero and empty certificates can be omitted.

There is a relative replacement preserving the original fixed exterior with

    O(D^2 [h + sum_i log(2+L_i) + sum_R log(2+q_R)])

tetrahedra. In particular one need not replace the actual distribution of lengths by its mean before estimating the cost.

## The same moves, with early retirement of short certificates

Use the original random physical-endpoint choices and selected two-edge turns. Follow actual matching turns across active banks, whether or not that bank match currently has a good-interval certificate. A path stack has its usual three helper tetrahedra; a closed stack shortens by its helper-free complementary join. All relative face maps and the original protected exterior remain as in the original theorem.

Retire a row when its current length is at most 2D, making its cells permanently fixed. Also retire an interface certificate as soon as its length is at most 2D. Retiring a certificate only declares its formerly good bank sectors bad; it performs no geometric move and does not stop a matching stack from crossing that actual interface.

Each original row retires once and costs at most 2D fixed tetrahedra. Each original certificate retires at most once and exposes at most 4D bank-sector occurrences. Row retirement exposes at most 4D opposite-bank occurrences in total per row. Thus the cumulative injection into the bad-sector count from all retirements is O(D(r+M)). There is no repeated charge for an old retired object.

Maintain the same single central matched subword per surviving original certificate. Its length cannot increase: the retained output blocks are wholly contained in its old interval. Each selected internal turn joins two of its sectors into one shared output sector. Deleting end blocks can only reduce the resulting length further. A row similarly loses one sector per selected turn on it. Multiplicity stays at most D by the original physical-word expansion argument.

## Individual lifetimes

An active interval of length l>2D has at least l/D-1 >= l/(2D) internal junctions using distinct physical blue edges. Each is selected with probability 1/4. Hence its expected number of contractions is at least l/(8D). This applies both to a row and to a certified matched subword. For a whole circular row one may disregard one junction for the same lower estimate.

Let X_t be one object's length at round t while active, and zero once retired. Conditional on the current state,

    E[X_(t+1)] <= (1-1/(8D)) X_t.

An active object has length greater than 2D. If its initial length is l, its probability of still being active at round t is at most

    min(1, l (1-1/(8D))^t / (2D)).

Summing this tail proves an expected active lifetime O(D log(2+l)). Dependence between the endpoint choices affecting different objects is immaterial.

Write r_t and M_t for the numbers of active original rows and retained certificates. Therefore

    E sum_t (r_t+M_t)
      = O(D [sum_i log(2+L_i) + sum_R log(2+q_R)]).

## Sum the bad-boundary recurrence before applying a length average

Let B_t count bad bank-sector occurrences. The good intervals on the active banks are the retained certificates, so there are O(M_t+r_t) complementary bad intervals. The contraction argument from the original proof gives

    E[B_(t+1) | current state]
       <= (1-1/(4D)) B_t + O(M_t+r_t) + E[R_(t+1) | current state],

where R_(t+1) accounts for retirement injections. Initially B_0<=4h, and the total R is O(D(r+M)). Summing the recurrence, with nonnegative terminal B dropped, gives

    E sum_t B_t
      = O(Dh + D E sum_t(M_t+r_t) + D^2(r+M)).

Every selected path stack ends at a bad sector or an endpoint of a retained certificate, up to a constant number of possibilities per occurrence. Thus its three helpers are charged to O(B_t+M_t+r_t). Closed stacks add no helpers. Add the initial fixed cells and the O(Dr) retired row cells, substitute the lifetime estimate, and use log(2+l)>=log 2 to absorb r+M. This proves the displayed bound. The finite expected cost also supplies a finite sequence of actual moves attaining that bound, up to an absolute constant.

This is a refinement of an existing relative-ball reconstruction, not a new sphere-recognition criterion. It still requires actual mixed rows and compatible physical facet maps. Abstract interval lengths alone do not supply them, and independent copied blue labels do not automatically share a turn.

The upper-counting agent independently audited the interval contraction inequality, one-time retirement injections, bad-bank recurrence and almost-sure finite termination against the original shared-turn proof. In particular, certificate retirement is an accounting operation, whereas row retirement fixes its actual surviving cells.
