# Five steps per disclosure in the ordinary cubic list

Use the [ordinary list criterion](one-ordinary-permutation-and-cyclic-products-in-the-mother.md)
with rightmost-first products, numerical successor $t$, $H=tp$,
and require
$$
 c(p)+c(H)+c(tH t^{-2}H)=n+2,\qquad
        u_i+u_{ti}=u_{Hi}\quad(i=1,\ldots,n)
$$
with only the zero binary solution. All upper bounds here apply to
this relaxation. Write
$$
                I=\{i:Hi=i\},\qquad J=\{i:Hi=ti\}.
$$
The sets are disjoint since $n\ge3$.

**Bound.** For any given $n,r$ the number of lists is at most
$$
                    C^n\lfloor r/5\rfloor!                         \tag{1}
$$
where $r$ is the following number. In the binary equations erase all
rows of $I,J$ and their pivot columns $tI,J$ respectively. In what
remains, repeatedly erase any one-visit row and its column, or any
one-visit column and its row. Stop at will and count the rows still
having three visits. The bound holds even when the sequence giving
$r$ can be chosen separately for each list.

In particular the unrestricted bound takes $r=n$. If $I$ is nonempty
one may take
$$
                     r=\sum_U (|U|-2)_+,
$$
over maximal cyclic runs $U$ outside $I$. The same holds using runs
outside $J$ when $J$ is nonempty. One can use **both** types together,
as below. In these statements one may use any upper bound for $r$
at the price of changing $C$.

## The two known permutations and all the ports

As in the [run calculation](erasing-the-order-of-runs-in-the-ordinary-cubic-list.md),
supply the two permutations
$$
               Y=H t^{-1},\qquad Z=t^{-1}Ht
$$
up to simultaneous naming. Their counts and the count of $YZ$ give
$n+2$. A binary function $f$ constant on the joint orbits gives
$u_i=f(i)+f(t^{-1}i)$ satisfying the equations. So the pair is
transitive. The record therefore costs $O(n)$ bits by the connected
plane rotation code, using for instance the cyclic port order
$Y$ out, $Y$ in, $Z$ out, $Z$ in at every site.

Work in this anonymous numbering. Use two poles per site, one tail
and one head. The missing steps are
$$
                  e_i:\ \text{tail at }t^{-1}i
                     \longrightarrow \text{head at }i.
$$
Each pole has ports numbered 0, 1, 2. Crossing a step preserves port
number. Give the following turns, entirely known from the record.

* Head 0 at $a$ to tail 1 at $a$.
* Head 1 at $a$ to head 2 at $Ya$.
* Tail 0 at $a$ to tail 2 at $Za$.

Each port occurs once. Starting with a forward crossing of $e_i$ at
port 0, alternate turns and crossings. One crosses $e_{ti}$ forward
at port 1 and $e_{Hi}$ backward at port 2, returning to the start
because $Y(ti)=Hi$ and $Z(t^{-1}i)=t^{-1}Hi$. Thus the unoriented
circuits are exactly the given rows, traversed once each with signs
$+,+,-$. Neither the circuits nor their triples of indices have
been supplied. Once the steps are recovered we have $t$ and $H=Yt$.
The choice of origin costs at most $n$.

## Removals

Give $I,J$ as bitmaps. The known steps are determined directly.
For $i\in I$, $e_{ti}$ goes from $i$ to $Y^{-1}i$.
For $i\in J$, $e_i$ goes from $Z^{-1}i$ to $i$.
These are precisely the pivot columns of those rows since the other
two visits cancel. The pivot columns are distinct by independence.
The remaining matrix is square and invertible. Every remaining row
has three distinct visits before erasing any columns, so one visit
in a row or column is an ordinary pivot. Every further removal
retains a square invertible matrix.

For decoding, a one-visit row supplies its step in forward order,
and a one-visit column can be deferred to reverse order. Indeed a
deferred step has no visits in rows remaining after its removal.
To record such a pivot choose one pole of its step and mark the
port of its occurrence in the pivot row. Starting there, follow
the turn and, at each of the other two visits, cross the step and
take the next turn. This names the opposite pole. The two other
steps are known at that stage, either in the forward or in the
reverse procedure. These instructions have constant cost per step
and require no schedule. Whenever a required step is still missing,
wait. Evaluation in any order gives the true pair whenever it
succeeds, and the proof order guarantees completion. Use separate
marks for the two procedures.

Before the reverse procedure, recover the surviving steps as in the
next section. Mark the ports belonging to the surviving rows on
the original poles. Restrict to these ports, then shorten through
known steps, passing directly through the next turn after each known
crossing. This is possible because no deferred step occurs there
and both ports of each surviving crossing are marked. Each shortened
turn has at most three original turns. Surviving poles are recognized
by marks and the known steps. Their active port numbers correspond
exactly across the unknown pairs.

## From a binary forest to the fifth bound

Mark the arity of each shortened circuit at each surviving port.
On the unknown steps make a graph for the proof, adding a ground
vertex. A two-visit row gives an edge on its two variables, and
a one-visit row an edge to ground. The graph is a forest by binary
row independence, including the absence of parallel edges. Its
components away from ground have one binary parameter each. Their
number is exactly $r$ since the matrix is square.

Here are the details of recovering those components without their
mate information. Keep just the turns marked as binary on the
physical poles. Above each variable tree these give two trees, one
copy on each side. Indeed across a binary row there is one turn
out of each pole of either step to a pole of the other step,
and the two turns correspond by the hidden pairing. Lifting the
edges of a tree thus gives two disjoint copies. A singleton row
gives the mate directly by a turn. From a known pair one propagates
through all binary edges by matching equal port numbers. This
recovers every grounded variable. Shorten through them, keeping
the marks of the original forest.

For each ungrounded component mark paired roots on its two copies.
Order each copy by tree traversal in increasing original port order
at every pole, and list the remaining ternary ports in this order,
breaking ties by their own numbers. The two lists match by ordinal.
Use each list as one aggregate pole. Only turns from the $r$
originally ternary rows remain between these poles, shortened past
grounded variables. They still visit at most three parameters each,
counting repetitions. Their binary matrix is nonsingular, since
assigning a common value to each ungrounded tree and zero to ground
annihilates the forest and is injective on the parameters. In
particular every aggregate pole has a port. Its mate recovers the
entire original pairing of the two trees by their rooted orders.

Apply [the fifth bound for supplied turns and full column rank](a-fifth-from-preserving-a-high-degree-in-the-flag-mother.md)
to this known graph on $2r$ poles. Port orders are supplied and
the desired crossings identify equal ordinals. There are at most
$6r$ ports. This gives at most $C_0^r r^{r/5}$ choices, with one
choice at $r=0$. All extra marks cost $O(n)$ bits, so (1) follows
by the elementary factorial estimate.

## Both kinds of boundary

Every maximal run outside $I$ is preceded by a site of $I$. Its
first site has its step known. For its last site $j$ the column
$e_{tj}$ occurs only in row $j$ after the initial erasures, since
$tj\in I$ and $H^{-1}(tj)=tj$. This column is still available,
and $j\notin J$ by injectivity of $H$. Thus we can defer row $j$.
Only interior sites of the run can still give three visits.

Dually, in a run outside $J$ the last site has its **next** step
known. For its first site $i$ we have $t^{-1}i\in J$. The column
$e_i$ occurs only in row $i$ after the initial erasures since
$H^{-1}i=t^{-1}i$. It too is available and $i\notin I$. Defer row
$i$. Again only interior sites can still give three visits.
The two sets of deferred rows cannot overlap. Otherwise one row
would contain two distinct private columns in an invertible
matrix. Thus all the indicated deferrals are simultaneous, with
further reductions possible whenever a surviving row or column
has one visit.

## A single pole per site for involutions

More generally, fix $Y,Z$ and count involutions $X$, including fixed
sites, for which
$$
         Q=XZ,\qquad Y=QXQ^{-1}
$$
and the square equations $x_i x_{Qi}=x_{Zi}$ have only the trivial
binary solution. There is no restriction here on the cycles of $Q$
or $Z$. For $k$ transpositions of $X$ the bound is
$$
                           C^n\lfloor k/5\rfloor! .                \tag{2}
$$
In particular this applies to the [two coefficient pairs in the
modular mother](two-coefficient-actions-and-a-mixed-relation-in-the-modular-mother.md)
with $n=6r$ and $k=n/2$, giving $C^n\lfloor n/10\rfloor!$ for
the count $V_r$. It also applies to the [eighteen-block
fibre](eighteen-fixed-blocks-and-one-symmetric-fibre-in-the-modular-mother.md)
with $k=(n-1)/2$. For an involutive ordinary list use $X=p$, $Q=t$
and the $Y,Z$ of the first section. Then $H=QZQ^{-1}$, so
$u_i=x_{Q^{-1}i}$ in the square equations gives exactly the
ordinary rows. The anonymous coefficient and origin costs are
absorbed by $C^n$.

Put $s_i=x_{Q^{-1}i}$. The group equations are
$s_i s_{Qi}=s_{QXi}$. The two equations at a pair say precisely
that $s_{Xi}=s_i^{-1}$ and
$$
                         s_i s_{Zi}^{-1}s_{ZXi}=1.               \tag{3}
$$
Indeed $s_{Qi}=s_{XZi}$ and $s_{QXi}=s_{XZXi}$. At a fixed point
$s_i=1$ suffices. All substitutions are reversible over groups.
Thus (3), taken once per pair, is a ternary list of full binary
rank on the $k$ pair variables.

Use the sites themselves as poles. Give each site three ports,
$O,N,M$, for the outgoing $Z$ arrow, incoming $Z$ arrow and $Y$
matching respectively. Pair $O$ at $i$ to $N$ at $Zi$ by a turn,
and pair the $M$ ports on each transposition of $Y$. Cross between
$i$ and $Xi$ by keeping $O$ and swapping $N,M$. Read $s_i$ on
a crossing from $Xi$ to $i$. With no fixed points, a circuit
starting with $s_i$ at $O$ follows
$$
 Xi\ \xrightarrow{s_i}\ i\ \xrightarrow{Z}\ Zi
 \ \xrightarrow{s_{Zi}^{-1}}\ XZi\ \xrightarrow{Y}\ XZXi
 \ \xrightarrow{s_{ZXi}}\ ZXi\ \xrightarrow{Z^{-1}}\ Xi .
$$
This uses $Y(XZi)=XZXi$. Replacing $i$ by $Xi$ merely reverses
the circuit. The circuits use all $O$ crossings, and every
$N$ and $M$ port exactly once since $Z$ and $XZ$ are permutations.

For fixed sites, give a bitmap of $U=\operatorname{Fix}(X)$.
Delete the $O$ port at each $i\in U$, the $N$ port at $Zi$, and the
$M$ port at each site of $\operatorname{Fix}(Y)=XZU$. These are
exactly the ports unused by the displayed circuits for nonfixed
pairs. The deleted turns consist of whole $Z$ arrows and the
unpaired $M$ ports. At a fixed $X$ site both $N,M$ survive or
both disappear since $X$ fixes the site. In the former case
splice their turns through each other, shortening the circuits
past the identity there. On the remaining sites the port swap
still identifies the surviving subsets exactly. If necessary
record their local alignments by a constant number of bits per
pole. This gives a known turn graph on $2k$ poles, with at most
$6k$ ports. The fifth bound applies as before, proving (2).

[Checks of the turns, arbitrary pivot order, aggregate circuits,
readback and involutions with fixed sites](verify_ordinary_turns.py).
