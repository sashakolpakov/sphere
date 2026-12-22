# Free reconnections at singleton sites in the odd window test

Use the [odd window test](odd-positive-windows-and-a-square-root-in-the-mother.md)
with rightmost-first actions. Allow $J$ to have **arbitrary odd cycles**,
including singletons. As before, $k_i$ is half the $J$ cycle length
through $i$ rounded up. Require joint transitivity of $D,J$ on $d$
sites and
$$
 cL+cM+cH=d+2,\qquad L=D^{-1}J,\quad M=DJ,\quad H=D^2.              \tag{1}
$$
Use the group on $z_i$ with $u_i=z_i z_{D^{-1}i}$ and
$$
 u_{Ji}=z_i^{-1}u_i z_i,\qquad
     z_i z_{Ji}\cdots z_{J^{2k_i-2}i}=u_i^{k_i}.                    \tag{2}
$$
In particular a singleton $i$ just imposes $z_{D^{-1}i}=1$.
Let $s$ count singletons and set
$$
                 N=\sum_i(2k_i+1)+12s .
$$
At fixed $N$, the number of simultaneous classes satisfying these
tests with trivial group is at most $48\cdot4^N S_{30N}$.

## Replacing a singleton

At a singleton $a$ insert two sites $x,y$ immediately after $a$ in
$D$, and replace the singleton by the $J$ cycle $(a\ x\ y)$.
This preserves transitivity, and $H$ has the same cycle count
since $D$ cycle parities do not change. The old $L$ site $a$ is
replaced by $y$ with the same role and $a,x$ become $L$ fixed
points. In $M$, the old step out of $a$ now goes through $y,x$
before reaching its old target. Thus (1) is preserved.

In (2) use $b$ for the letter immediately preceding $a$ in the
new $D$ order. The conjugation equations at $a,x$ give
$z_x=b$ and $z_y=z_a$, respectively. The product equation at $a$
is then $z_a b z_a=(z_a b)^2$, giving $b=1$. The remaining
conjugation holds automatically, and the old $D$ successor of $a$
uses $z_y=z_a$ as its predecessor. If $a$ was fixed by $D$ then
$b=z_y$ and the same equations simply set all three letters to one.
This proves exact preservation. Replacing every singleton gives
the stated $N$ in the odd window count. Marking the old subset in
at most $N$ bits recovers the original pair by bypassing new sites.
This proves the bound.

## Exact partial injection

Call the sites outside the singleton set active. The group depends
only on $J$ and the **partial injection** from active to active
given by $D$. Use $w_i=z_{D^{-1}i}$. Then
$$
              z_i=w_{Di},\qquad u_i=w_{Di}w_i.
$$
Every singleton $i$ just kills $w_i$. All occurrences of $D$ in
the remaining equations are through $w_{Di}$ at active $i$, which
is one whenever $Di$ is outside the partial injection. Thus any
reconnection of the resulting paths through singleton sites has
exactly the same group. Cycles entirely inside the active sites
remain unchanged.

For triples and singletons the whole presentation is
$$
 w_i=1\quad(Ji=i),\qquad
              w_{Di}=w_{J^2 i} w_{Ji}\quad(Ji\ne i).               \tag{3}
$$
Indeed at $(i\,j\,l)$, the product in (2) satisfies
$z_i z_j z_l=u_i^2=z_i w_i z_i w_i=z_i z_j w_j w_i$, hence
$z_l=w_j w_i$. Rotate to get the other two equations. Conversely
these give $u_i=w_l w_j w_i$ and its cyclic shifts, which verify
both relations in (2).

## Deleting the singleton sites before the cycle test

Suppose the active set is nonempty. Every $D$ cycle meets it by
transitivity. Delete the singletons from the cycles of $D$ to get
$D_0$ on $d_0=d-s$ sites, and denote restricted $J$ by $J_0$.
Then $D_0,J_0$ remain transitive. Write $L_0,M_0,H_0$ as in (1).
In $L$ one steps by $J$ and then backwards along $D$, continuing
backwards through all encountered singletons. The resulting first
return is $L_0$, with no entirely omitted cycle. Similarly $M$
has first return $M_0$. Thus $cL=cL_0$ and $cM=cM_0$.
The difference for the squares is just $cH-cH_0=e(D)-e(D_0)$,
where $e$ counts even cycles.

Let $o$ count joint orbits of $H_0,L_0$. Put
$$
         2g=d_0+2o-cL_0-cM_0-cH_0\ \ge 0
$$
by the cycle inequality on each orbit, since $M_0=H_0 L_0$.
For each $D$ cycle $C$ let $s_C$ be the number of deleted sites
and $a_C$ the number retained. The exact remaining condition in
(1) is
$$
 o-1=g+\frac{s+e(D_0)-e(D)}2
     =g+\sum_C\left(\left\lfloor s_C/2\right\rfloor+
                  \mathbf 1_{\{s_C\ {\rm odd},\,a_C\ {\rm even}\}}\right).
                                                                    \tag{4}
$$
In particular if all $D$ cycles are even the indicator terms vanish.
If there are no active sites, transitivity makes $D$ full, the
group is trivial and (1) holds only for $d=1,2$.

There is a stricter constraint on the right hand side of (4). Make
a graph on the $o$ orbits, with one edge per $D_0$ cycle joining
the orbits occupied by its alternating positions. These are
well-defined since $H_0=D_0^2$, and an odd cycle gives a loop.
The graph is connected because $D_0,L_0$ generate transitively.
At each site $i$ the orbits of $i$ and $J_0 i$ are the endpoints
of the edge for the $D_0$ cycle of $L_0 i$, since $J_0=D_0 L_0$.
Consequently each $J_0$ cycle traces a closed walk of odd length.
Thus
$$
                   o-1\le \min(e(D_0),cD_0-1).
$$
The first bound counts possible connecting edges, and the second
uses the impossibility of an odd closed walk in a tree. In
particular no solution with active sites can have at least two
singleton sites on *every* $D$ cycle.

[Checks of the replacements, partial equations and parity test](verify_odd_window_singletons.py).
