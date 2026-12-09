# Aggregate contacts do not guarantee many all-favorable reports

This note audits a proposed lower-bound selection argument. It does
not bound the number of spheres. Its purpose is to avoid using a
false probabilistic implication when geometric phases change the
future contact schedule.

## The valid fixed-list argument

Suppose q reports each prescribe at most K binary values at distinct
coordinates of one fair independent bit table. Their coordinate
lists and required values are fixed independently of that table.
For each report the probability that all requirements hold is at
least 2^(-K). Thus the expected number of good reports is at least
q 2^(-K), even if different reports share coordinates or require
opposite values there. A constant fraction of the bit tables retain
a constant fraction of q when K is fixed. A fixed successful mask
can then be selected at exponential cost.

An adaptive per-report procedure has the same lower bound if, on
its all-favorable run, it terminates successfully after at most K
tests, each test uses a fresh unbiased bit conditional on all prior
information, and the required value is determined before that bit.
Following the all-favorable branch gives the product lower bound.
One must also verify the joint law used in this conditional claim;
conditioning on a valid clock family need not preserve fair bits.

## A pathwise linear-contact countermodel

Take q=2^h reports, one for each h-bit word a. Read a common fair
table (b_1,...,b_h). Report a tests a_j=b_j in order, stopping at
its FIRST mismatch. A report is good only if it passes all h
tests. At test j, exactly q/2^(j-1) reports are still present.
Consequently, for EVERY outcome of the phase table, the total
number of contacts is

    q + q/2 + ... + 2 = 2q-2,

but precisely ONE report is good. Each successful counterfactual
run has h contacts. Selecting reports with at most K observed
contacts keeps only failed reports when K<h.

The next tested bit is fresh and each required value is known
before it is read. The reports may equivalently be placed on a
binary trie, sharing the bit at each reached prefix. Thus neither
freshness, bounded average traffic, nor a pathwise linear total
repairs the implication. The contact schedule's dependence on
earlier outcomes is the issue.

## Consequence for the clock search

The [actual active-contact bound](total-contacts-of-adjacent-live-tag-fringes.md)
still correctly gives a bounded-contact submask for ONE fixed
material execution. It cannot be combined automatically with new
dirty phase choices that change that execution. To obtain an
all-readable submask by phase averaging, establish either an
independent fixed contact list, a bound on each chosen report's
all-favorable counterfactual run, or a different joint counting
argument. A post-hoc short-contact mask is insufficient.

The inverse agent identified the stopping-time problem and the
pathwise trie countermodel; root independently derived the same
countermodel and checked the fixed-list and counterfactual bounds.
