# A rear ball retaining a cohort edge and both source pages

Use eight distinct parameter vertices A,u,b,v,C,l,r,B. The four rear
tetrahedra of a shield are [p_i,p_{i+1},l,r], where the transverse path
is P=(A,u,b,v,C). Insert the cohort pillow between the small b-l-r
page and the large B-l-r page. The rear four tetrahedra together with
the two new tetrahedra [B,b,l,r] form a six-tetrahedron ball. This is the
support considered here; the large front sheets are outside it.

Its two pillow tetrahedra meet on Bbl and Bbr. Their blr faces attach
to the two separated small rear halves. The two-tetrahedron pillow is
a ball, and the two rear halves attach to it on separate triangular
disks. This proves the six-cell ball assertion. Its boundary is the old
rear boundary with its lr edge separated into an A-facing and a
C-facing occurrence and the two Blr lips inserted between them.
In particular there are twelve boundary triangles. Its Bb edge has
degree two. Exterior incidences such as Qb meet this support only on its
fixed boundary.

## A twelve-cell replacement

Triangulate the pentagon with boundary A,u,b,v,C,A as the three triangles
buA, bAC, bCv. The ordinary seven-cell rear consists of the two cones
from l and r on this disk, together with AClr. They form a ball with
the ordinary rear boundary: the double cone is a ball and AClr attaches
on its two adjacent boundary triangles ACl and ACr.

Subdivide its boundary edge lr at B. Only AClr contains that edge, so
replace it by AClB and ACBr. Attach ABlr along ABl and ABr, and attach
CBlr along CBl and CBr. Each is an attachment along a two-triangle
boundary disk. The result is a ten-cell ball. Its boundary consists of
exactly the twelve triangles of the six-cell source, with the same
vertex and edge identifications: the first attached tetrahedron supplies
the A-facing lr and Blr lip, and the second supplies their C-facing
counterparts. All old end-cap triangles are fixed.

The interior AC edge now has the four-cell cyclic link

    l -- B -- r -- b -- l.

Open a 0-to-2 pillow at this actual edge between the ACB and ACb faces.
It supplies a degree-two Bb edge and splits AC into two physical rails.
The ACl page uses one and the ACr page uses the other. All twelve outer
faces and their edge and corner maps are unchanged. Thus this is a
relative six-to-twelve replacement retaining a cohort edge as well as
both source pages. Its cost is six additional tetrahedra, independent
of any adjacent fine-arm lengths or exterior complexity.

The replacement retains the actual small cap [A,u,b,r] that occurs in
the previously proved outward transfer. It also fixes the exterior
boundary incidences used by the old Qr receipt and by its Bs daughter.
These are useful compatibility facts, rather than a proof of the full
outward-transfer sequence in this new chart.

## Certificate and limits

[The verifier](verify_cohort_rear_replacement.py) builds both parameter
balls, checks ball recognition, and compares the entire labelled
boundary triangulation. It distinguishes the repeated Blr faces by
their actual lr edge and checks the partition of boundary edge and
vertex occurrences. It also checks the degree-two Bb core and the two
different interior AC edges. The run gives six and twelve tetrahedra
and twelve boundary triangles on each side.

Inserting the replacement in any embedded instance of the source ball
preserves the ambient sphere and every specified exterior attachment.
To use the new source pages in the clock construction, their respective
AC rails still have to be registered with the actual global source
rail. A complementary switch at each endpoint is a possible procedure
only if its two triangles have the same actual A-endpoint and
C-endpoint perimeter edges. Such switches can split endpoint stations,
so the proxy's side must also be checked. This note does not assert
that both registrations, the outward data tag and all later native
moves have been combined. The patch has a finite face table and hence
finite local inverse choices; recovery of a complete history remains
a separate issue.

The upper-bound agent independently audited the two ball constructions,
the boundary subdivision and both two-face attachments, the two distinct
lr lips, and the resulting AC and Bb edge stars. Its independent run of
the parameter verifier produced the same six-to-twelve replacement and
full boundary agreement.

## The outward data edge and cohort core coexist at birth

[A second verifier](verify_cohort_rear_outward_birth.py) inserts this
relative ball in a native marked birth with a right-hand Qr receipt.
The six source cells are selected by their actual vertex occurrences;
the two Blr lips are attached to their respective positive and negative
front-sheet faces. In particular the printed A and C names in the whole
fixture are not assumed to designate unique true vertices.

The previously established three-to-two exchange at the small Bs
daughter, the two-to-three exchange at its actual [A,u,b,r] mate, and
the Ar pillow then add Qw. The support of these outward moves avoids
the new Bb core, and the output retains Qb. The checked output is a
742-cell sphere, starting from the 734-cell marked cohort birth. It
contains the actual three-edge path w--Q--b--B with four distinct true
vertices; the Bb edge still has degree two. These two attachments are
therefore jointly available at birth. The two AC source rails remain
distinct and neither is asserted here to be globally registered.

The constant-size face tables give the parameter argument for the joint
birth whenever the ordinary receipt and outward source hypotheses hold:
the small endcap face used by the outward move is literally present,
its exterior Bs and Ar occurrences have their old boundary maps, and
the Bb pocket lies outside those supports. Their later source custody,
binding modification and a full repeated semantic decoder are further
obligations.
