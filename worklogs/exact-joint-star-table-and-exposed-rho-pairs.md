# Exact joint-star table and exposed rho pairs

Let m be even and T a fixed-point-free involution of the cyclic index set.
Use eight slot types S_i,X_i,Y_i,barS_i,barX_i,barY_i,Z_i,W_i. The first six
types are the original two shores; Z_i is the first-bank auxiliary and W_i
the joint-cut auxiliary.

Start with U having consecutive packets (s_i,x_i,y_i) in cyclic index
order, and V having cycles (s_i,y_T(i),x_T(i)). Use native u=U^{-1},v=V^{-1}.
Perform the automatic first-bank cuts (y_i,y_i,x_i), then ALL joint cuts

    (y_i,x_T(i),s_i)

in transported second-shore names. The complete native permutation rows
are the following disjoint cycles, for every i modulo m:

    A: (S_i,barS_i), (X_i,barX_i,W_i), (Y_i,Z_i,barY_i);
    B: (S_i,barX_T(i)), (X_i,barY_(T(i)-1)),
       (Y_i,Z_i,barS_i,W_T(i));
    D: (X_i,Z_i,barS_i), (Y_i,barX_i),
       (S_i,barY_(i-1),W_i).

The fourth row is the identity. Indeed, the first-bank insertion puts
Z_i after Y_i in A,B and after X_i in D. The joint insertion puts W_i
after barX_i in A, after barS_T(i) in B and after barY_(i-1) in D.
Thus this is a full physical face table, not a true-name quotient.

Cancel the proper colour-0 dipole at barY_0 by deleting that slot from all
three rows. Its A cycle becomes (Y_0,Z_0); its B cycle becomes the singleton
X_T(1); its D cycle becomes (S_1,W_1). The remaining visible local A-edge
pairs have black endpoints barY_i,Z_i, for i != 0. Their switch changes only

    (Y_i,Z_i,barY_i) --> (Y_i,Z_i), (barY_i).

There are no rho_3 pairs in the unmodified full tables in the checked
fixtures. After the one dipole cancellation, every displayed remaining
pair is rho_3; this persists after any subset of these switches. The exact
component graph is the cyclic index graph with the deleted/switched edges
i->i+1 removed, together with matching T. Routing's independent structural
proof establishes both assertions by tracing the bicoloured cycles and
the connected local station blocks; see the independent
[all-size proof](rho-three-switches-are-rim-deletions-in-the-closed-star.md).

The source inverse is a separate issue. Outside its A three-cycle,
barY_i belongs only to the successor station i+1: its D cycle is attached
there and its B partner is X_T(i+1). Once its A cycle is split, no displayed
row associates that slot with its FORMER origin i. Thus B,D recover the
matching between station blocks but do not automatically recover the
deleted cyclic arrangement of those blocks. Finite type marks by
themselves do not establish an inverse for this construction.

## Native checks and index conventions

The companion [verifier](probe_joint_star_rho_switches.py) constructs the
source, performs all native cuts with cofacial assertions, finds rho pairs
using actual bicoloured-cycle signatures and finds proper 1-dipoles using
actual complementary components. Its native indices are

    S_i=i, X_i=m+2i, Y_i=m+2i+1,
    barS_i=3m+i, barX_i=4m+2i, barY_i=4m+2i+1,
    Z_i=6m+i, W_i=7m+i.

After deleting barY_0=4m+1, every larger index is decreased by one. Before
that renumbering, the exposed A pair is (4m+2i+1,6m+i).

Four matching fixtures on 2,4,6,8 sentinels give valid closed orientable
tables with H1 rank m/2. One dipole cancellation followed by m/2 connected
local switches gives actual spheres, each simplified to one tetrahedron
and recognized by Regina. On a six-sentinel fixture, all 32 subsets of the
five available switches were checked: all remaining local pairs stay
rho_3, and coloured component count and H1 rank equal the component count
and cycle rank of the cyclic-edge-plus-matching graph.

These are checks of the local mechanism. They do not assert factorially
many different output spheres; the lost cyclic-order links must be priced
or recovered separately.
