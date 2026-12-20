# Three columns and the centralizer equations

Use the [two turn matchings](a-single-walk-group-in-the-three-layer-action.md#the-two-matchings)
of the free mother with six returns. There is a family with four
independent noncrossing permutations and a single unknown conjugator.
Each cycle in either of two auxiliary permutations has a choice
between two group equations.

## Test

Permutations compose rightmost first, and word products are in
traversal order. On $m\ge 1$ indices modulo $m$ let $C i=i+1$.
Choose $\sigma,\tau,\rho,\lambda$ independently among the prefixes
of $C$. This means $c(r)+c(Cr^{-1})=m+1$ for each choice $r$, where
$c$ counts cycles including fixed points. Put
$$
 \alpha=\tau^{-1}\sigma,\qquad \beta=C\rho^{-1}\lambda^{-1}.
$$
The unknown permutation $p$ must satisfy
$$
             p\alpha p^{-1}=\beta,\qquad q=C^{-1}p.               \tag{1}
$$
When nonempty the search set is a coset of the centralizer of
$\alpha$. Before the group test it has size
$\prod_j j^{n_j} n_j!$ for $n_j$ cycles of length $j$ in $\alpha$.

Take letters $a_i,b_i,U_i$ and put $a_0=1$. Use the abbreviations
$$
 g_i=a_i^{-1}b_i,\qquad f_i=b_i^{-1}a_{Ci},\qquad
 Z_i=U_i g_i f_i .
$$
The first rows are
$$
 g_{p i}=U_i g_i U_i^{-1},\qquad f_{q i}=Z_i f_i Z_i^{-1}.        \tag{2}
$$
On **each** $p$-cycle either set $g_i=1$ at one site or set
the product of the $U_i$ in $p^{-1}$ order to one. On each $q$-cycle
either set $f_i=1$ at one site or set the product of the $Z_i$ in
$q^{-1}$ order to one. These are separate choices, including on
singleton cycles. Finally impose
$$
 U_i a_i^{-1}a_{\sigma i}\,
 Z_{\alpha i}^{-1} b_{q\alpha i}^{-1} b_{\rho q\alpha i}=1
                  \qquad(0\le i<m).                            \tag{3}
$$

Let $N_m$ be the number of different $p$ giving the trivial group
for some permitted data. For an absolute $K$,
$$
               N_m\le K^m\sum_{24m\le M\le 28m} S_{2M}.          \tag{4}
$$
In fact (1) is forced by binary rank in the construction before
requiring the final rows to have the short form (3).

## Two plane turn graphs

There are $6m$ edges between the two vertices of the walk model.
Arrange their names in three columns. In the central column the names
at rows $2i,2i+1$ are $a_i,b_i$. In the left column they are
$u_i,u'_i$. In the right column the names at rows $2i+1,2i+2$
are $v_i,v'_i$. Rows are modulo $2m$.

The two turn matchings $X,Y$ act on slots of each name. For clarity
we use rotations $R$ on the $X$ end and $R^{-1}$ on the $Y$ end
in the plane calculations. Reversing the whole second rotation
system preserves the cycle count and gives the common orders of the
bipartite transfer. A slot has a type in $A,B,L,R_0,d$.
Write a name followed by a type for that slot, for example $a_i A$.
In tables only, abbreviate $R_0$ by $r$. The rotations $R$ are

| Name | Order |
|---|---|
| $a_i$ | $A,r,B,d,L$ |
| $b_i$ | $B,r,d,A,L$ |
| $u_i$ | $A,r$ |
| $u'_i$ | $d,r,A$ |
| $v_i$ | $B,L$ |
| $v'_i$ | $B,L,d$ |

Each line of the next table gives one pair of $X$ and one of $Y$
for every $i$. The entries in the two columns can be read
independently.

| $X$ | $Y$ |
|---|---|
| $u_i r, a_i L$ | $u_i A,a_{pi} A$ |
| $u'_i r, b_i L$ | $u'_i A,b_{pi} A$ |
| $b_i r,v_i L$ | $b_i B,v_{qi} B$ |
| $a_{Ci} r,v'_i L$ | $a_{Ci} B,v'_{qi} B$ |
| $a_i A,b_i A$ | $a_i L,b_i L$ |
| $u_i A,u'_i A$ | $u_i r,u'_i r$ |
| $b_i B,a_{Ci} B$ | $b_i r,a_{Ci} r$ |
| $v_i B,v'_i B$ | $v_i L,v'_i L$ |
| $u'_i d,a_{Ci} d$ | $a_{Ci} d,v'_{qi} d$ |
| $v'_i d,b_{Ci} d$ | $u'_i d,b_{pi} d$ |

Both graphs are connected. The central column has a cycle through
all its names and every outer name meets it. To see the plane equality
and specify all gaps needed below, the cycles of $RX$ and $R^{-1}Y$
are listed here. A line indexed by $i$ lists one cycle for each $i$.

| $RX$ | $R^{-1}Y$ |
|---|---|
| $u_i r,a_i A,b_i L,u'_i A$ | $u_i A,a_{pi} L,b_{pi} A,u'_i r$ |
| $v_i B,v'_i L,a_{Ci} B,b_i r$ | $v'_{qi} B,a_{Ci} r,b_i B,v_{qi} L$ |
| $a_i r,v'_{C^{-1}i} d,b_i A$ | $a_{Ci} B,v'_{qi} d$ |
| $u'_i r,b_i B,a_{Ci} d$ | $u'_i A,b_{pi} d$ |

There are two further cycles per graph. Concatenate each entry
of the following table over all $i$ in the indicated order, using
the same order in both columns.

| Order | $RX$ | $R^{-1}Y$ |
|---|---|---|
| increasing | $a_i L,u_i A,u'_i d$ | $a_i A,u_{p^{-1}i} r,u'_{p^{-1}i} d,b_i r$ |
| decreasing | $v'_i B,v_i L,b_i d$ | $b_i L,a_i d,v'_{q C^{-1}i} L,v_{q C^{-1}i} B$ |

These lists follow by applying the pair table and then the indicated
rotation, using $Cq=p$. They account for all $20m$ slots. Each
graph has $6m$ vertices, $10m$ edges and $4m+2$ cycles as required.

## Eliminating the outer columns

Read a walk starting with $X$ by giving its starting name the
negative sign and the next name the positive sign. The first
four alternating squares at each index give
$$
\begin{aligned}
 U_i&=u_i^{-1}a_i=(u'_i)^{-1} b_i,&
 u_i^{-1}u'_i&=g_{pi},\\
 V_i&=v_i^{-1}b_i=(v'_i)^{-1}a_{Ci},&
 v_{qi}^{-1}v'_{qi}&=f_i.
\end{aligned}
$$
In particular $g_{pi}=U_i g_i U_i^{-1}$ and
$f_i=V_{qi} f_{qi} V_{qi}^{-1}$. The fifth square is
$$
 (u'_i)^{-1}a_{Ci}(v'_{qi})^{-1} b_{pi}
              =U_i f_i V_{qi}g_{pi}=1 .
$$
It gives $V_{qi}=f_i^{-1}g_i^{-1}U_i^{-1}=Z_i^{-1}$.
This proves (2). Conversely the four displayed definitions using
$U_i,V_i$ recover the eliminated names uniquely. The five square
families have used every slot once.

## Installing the remaining rows

Specify a new slot by the old slot immediately **after** it in the
$X$ rotation. If the specified slot is $x$, the two old slots flanking
the gap are $R^{-1}x,x$ on the $X$ end and $x,R^{-1}x$ on the $Y$
end. In the face tables the gap is therefore indexed by $x$ on
the left and $R^{-1}x$ on the right. All inserted slots occupy
distinct gaps.

For a $p$-cycle use either of the following rules.

* Pin at $i$ by taking $a_i A,b_i L$ as the two gaps and matching
  the new slots to each other at both ends.
* Take the gaps $u_i r,a_i A$ at every index of this cycle. Join
  the new slots at $u_i,a_i$ on $X$ and at $u_i,a_{pi}$ on $Y$.

For a $q$-cycle use the following rules.

* Pin at $i$ using $b_i r,a_{Ci} B$ and matching the two new
  slots at both ends.
* Use $v_i B,b_i r$ throughout the cycle. Join the slots at
  $v_i,b_i$ on $X$ and at $v_{qi},b_i$ on $Y$.

These are single turns on the first two kinds of four-slot faces
in each graph. A pin reads $g_i$ or $f_i$ up to inversion. In
the second choices the $X$ steps give $U_i$ in $p^{-1}$ order
and $V_i$ in $q$ order. Inverting the latter product gives the
stated $Z$ equation.

In the long cycles use the four gaps
$$
             a_i L,\quad u_i A,\quad v_i L,\quad b_i d
$$
for every $i$. The new slots are specified by name in the next
table. Use all the pairs shown.

| Graph | Pairs |
|---|---|
| $X$ | $u_i,a_{\sigma i}$ and $v_i,b_{\rho i}$ |
| $Y$ | $a_{\tau i},v_{qi}$ and $b_i,u_{p^{-1}\lambda i}$ |

On $X$ the long cycles restricted to these gaps read $a_i,u_i$
in increasing order and $v_i,b_i$ in decreasing order. On $Y$
they read $u_{p^{-1}i},b_i$ increasing and $a_i,v_{q C^{-1}i}$
decreasing. Thus each of the four pairings is noncrossing.
Indeed in the alternating order $E_i,F_i$ increasing, pairing
$F_i$ to $E_{r i}$ is noncrossing exactly for a prefix $r$ of
$C$, by counting the cycles on the two parities. Each new turn
splits a rotation cycle in its respective graph, preserving the
plane test.

These last walks are indexed by the cycles of
$$
                         T=p^{-1}\lambda\rho q\tau^{-1}\sigma .
$$
One step beginning at $u_i$ reads
$u_i^{-1}a_{\sigma i}v_{q\alpha i}^{-1}b_{\rho q\alpha i}$.
After elimination this is exactly the left hand side of (3).

## Why all last walks have length four

Over $\mathbb F_2$, the $3m-1$ unpinned variables in (2) face
at most $2m-c(p)-c(q)$ independent rows there. On every cycle
the rows of the corresponding equality sum to zero. The internal
choices add at most $c(p)+c(q)$ rows. The sum over **all** last
walks also vanishes, since it is
$$
                \sum_i(U_i-Z_i)=-\sum_i(g_i+f_i)=0
$$
in additive notation. Triviality requires
$3m-1\le 2m+c(T)-1$. Thus $T=1$, or exactly (1). In particular
the registration in (3) uses one row at every $i$.

The length of the bipartite system is $20m$ for the squares,
$4m$ for the last walks and at most $4m$ for the internal choices.
The transfer gives $2M$ tetrahedra at total length $M$. A finite
palette distinguishes the columns, row parities, initial slot types
and the new slots. In the $X$ chart follow the central cycle
$a_i,b_i,a_{Ci}$ from $a_0$ and use the horizontal links to
recover every outer index. The $Y$ links from $u_i$ now read
$p i$ directly. The origin costs at most $m$ choices. This and
the at most 48 readings in the transfer prove (4).

## Restrictions on the matching of cycles

Let $d=c(\alpha)$. An additive solution with $g=f=0$ and
$a=b=0$ can use arbitrary values $U_i=Z_i$ constant on each
$\alpha$-cycle. They need only sum to zero on the cycles of
$p,q$ where the product was selected. Consequently the incidence
matrix of the selected cycles against the $d$ cycles of
$\alpha$ must have column rank $d$ over every field. With both
families of products fully selected there is at least one row
dependency from the two totals. With any pin there are at most
$c(p)+c(q)-1$ rows. In either case
$$
                      d\le c(p)+c(q)-1 .
$$
In particular all pins together cannot give a pass. Many
equal-length cycles in (1) make a large coset available but also
require many cycles of the unknown permutations themselves.

## A full coset where the test is exact

For $\sigma=\tau=\rho=1$ and $\lambda=C$ both sides of the
conjugacy in (1) are the identity. All $m!$ permutations are
available. The test passes exactly when $p$ is a prefix of $C$
and precisely one cycle in the two internal families uses the pin
choice.

Indeed (3) now says $Z_i=U_i$, so $g_i f_i=1$ and all $a_i=1$.
Then (2) identifies $g_{pi}$ with $g_{qi}$. As $p=Cq$ all the
$g_i$ are a single letter commuting with the $U_i$. If no pin was
chosen, taking all $U_i=1$ leaves this letter free. Otherwise it
dies. The remaining letters are the $U_i$, with products at the
unpinned cycles of $p,q$.

The incidence graph of these two cycle sets has the $m$ letters
as its edges and is connected since $pq^{-1}=C$. Thus
$c(p)+c(q)\le m+1$, with equality precisely for a prefix.
Full rank with any pin needs equality and exactly one pin.
In that case the graph is a tree. Removing leaves toward the
omitted product kills all its letters, in any group. Hence this
choice realizes the Catalan stock, while allowing a full
symmetric centralizer before (2) and (3).

[Checks of both plane maps, the walk presentations and the full coset](verify_three_column_centralizer.py)

The checker compares the oriented face tables, traces the alternating
words, performs the free reductions and checks the binary ranks. It
uses 300 systems with independently chosen prefixes, 56 tests of the
full symmetric case and 36 aligned systems in which the conjugator
permutes and flips the pairs of a fixed-point-free involution.
