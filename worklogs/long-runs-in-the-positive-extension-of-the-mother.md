# Long runs in the positive extension of the mother

Use the [three coefficients](three-coefficients-for-a-positive-extension-in-the-mother.md)
$A,B,\beta$ on $m$ names, transitive together and satisfying
$$
                c(A)+c(\beta)+c(BA^{-1})+c(B\beta)=2m+2.
$$
Here $c$ counts cycles and products act rightmost first.
For a permutation $P$, take **independent lengths on each cycle**
$O$ of $P$:
$$
    k_O\ge2,\qquad \ell_O=2k_O+\delta_O,\qquad \delta_O=\pm1.
$$
Use subscripts $i$ for the values on the cycle containing $i$.
Put $K i=P^{k_i}i$, $L i=P^{\ell_i}i$ and
$W_i(j)=x_i x_{Pi}\cdots x_{P^{j-1}i}$. The tests are
$$
 \begin{aligned}
       K B^{-1} K \beta&=A L,\qquad \alpha=B^{-1}K\beta,\\
       W_i(\ell_i)&=W_{\beta i}(k_{\beta i})W_{\alpha i}(k_{\alpha i}).
 \end{aligned}                                                   \tag{1}
$$
Require the second line to present the trivial group on the $x$
letters. With $h=\sum_O k_O$, the number of passing choices
up to simultaneous renaming is bounded by
$$
                      C^{m+h}\sum_{j\le15m+3h} S_{4j}.           \tag{2}
$$
For a prescribed full $B$ one can restore the names at a cost of
at most $m$. Thus even lengths comparable to an entire cycle
can be used at linear cost.

## The cycle parameters

For $R=K^{-1}B$ the numerical test is equivalent to
$$
          R^2=\beta L^{-1} A^{-1}B,\qquad \alpha=R^{-1}\beta .
$$
There is also a direct test using just $K$ and the coefficients.
Put
$$
                    D=K^{-2} A^{-1} K B^{-1} K\beta .
$$
Require $K$ to act on each $D$ cycle as a power of that cycle.
Indeed (1) says $D$ acts by $P^{\delta_O}$ there. Conversely
take either sign independently on each $D$ cycle and put
$P=D^{\delta_O}$ on it. If $K=D^j$ there, use any
$k_O\ge2$ congruent to $\delta_O j$ modulo the cycle length.
There is always such a choice at most the cycle length plus one.
Then $P^{k_O}=K$ and $P^{\ell_O}=K^2 D$ there as required.

## Three runs in a common rotation

Before elimination use the positive cyclic words
$$
             r_i=W_i(k_i)y_i,\qquad
             s_i=W_i(\ell_i)y_{\alpha i}y_{\beta i}.
$$
The $r$ words give exactly the second line of (1) on substitution
into the $s$ words. At $y$ use the cyclic order of its occurrences
in $r$, first $y$ of $s$, last $y$ of $s$. At $x_i$, with $k,\ell$
its lengths, list first the $k$ positions in the $r$ runs and then
the $\ell$ positions in the $s$ runs. Each position occurs at this
letter exactly once since lengths are constant along a cycle. Use
the cyclic order advancing by $-k$ on this concatenated list.
It is one cycle since $\gcd(k,\ell)=1$. At the other end of each
letter reverse the order.

The last two positions $r_k,s_\ell$ are consecutive in this order
and so are $r_1,s_1$. The internal turns of the runs at a given
name all go between the same two ends. Their correspondence is
translation by one on the concatenated positions, omitting the
two last positions at one end and the two first positions at the
other. They form a consecutive parallel bundle with opposite
orders. Delete all but one of these links and contract that one.
As in the [short chart](three-coefficients-for-a-positive-extension-in-the-mother.md#the-two-permutations-on-occurrences),
name the outgoing $x$ copy of $P^{-1}i$ and the incoming $x$ copy
of $i$ by $i$. The remaining ends in order are
$(r_k,s_\ell,r_1,s_1)$, with the lengths of the respective
occurrences. Name the outgoing $y$ copy of $i$ and incoming
$y$ copy of $K^{-1}i$ by $i$. The same five transports as in
the short chart result, with
$$
           A=K\alpha L^{-1},\qquad B=K\beta\alpha^{-1}.
$$
For example the $x$ run of $s_i$ ends at the outgoing $x$ copy
named $L i$ and joins the incoming $y$ copy named $K\alpha i$.
Thus the rotations are connected plane, since contractions
preserve that test and deleting a parallel link removes one
two-step circuit.

## Compression

Use the [ordered substitution](charging-the-two-signed-runs-once-per-cycle.md#A-substitution-on-the-ordered-occurrences)
on consecutive positive turns. At consecutive occurrences of two
distinct letters $xy$ forming a parallel bundle with opposite
orders, replace all the specified occurrences by $z$ and adjoin
$xyz^{-1}$ for a fresh letter. The inverse substitution recovers
the old words, and the rotations remain connected plane.

On a cycle set $a=\ell-k=k\pm1$. Split the $s$ run into lengths
$a,k$. Thus there are three families of windows with one starting
at each name of the cycle in each family. The key order of their
slots is
$$
                     (s_j,\ r_j,\ s_{a+j}) \qquad
                         1\le j\le\max(k,a),
$$
where the first entry exists for $j\le a$ and the other two
for $j\le k$. Use increasing $j$ if $a=k+1$ and decreasing $j$
if $a=k-1$. This is exactly the step $-k$ order, by direct
subtraction in the concatenated list. In particular the positions
within their respective windows occur monotonically. The three
first slots are consecutive and the three last slots are
consecutive. A move forward within a window preserves the order
among the slots that move.

For a cycle of length $n$ divide one period into blocks of length
$b=\min(k,a)$ with a possibly shorter last block. Repeat those
cuts periodically. Each window meets each visited block in a
prefix, proper suffix or whole block, treating the last as a
prefix. Distinguish repeated visits. In each block form prefixes
by appending one letter at a time, then proper suffixes by
prepending one letter at a time, as follows.

* To form the prefix through block position $j\ge2$, use the
  slots at that letter of window position at least $j$.
  On the previous prefix these correspond to all uses except
  those ending their windows. Both sets are consecutive by the
  displayed order. A new prefix inherits the order indexed by
  its last letter, with its defining occurrence outside that
  linear list.
* The remaining slots at block position $j$ have window position
  less than $j$. To prepend that letter to the suffix starting
  at $j+1$, use all of them, for $j$ decreasing to 2. They match
  precisely positions 2 through $j$ on that suffix, omitting
  initial slots and any defining occurrence. These are again
  consecutive with the required opposite orders.

The first or last one-letter piece is used directly in each
sweep. All substitutions concern distinct letters since no
block repeats a name. The sweeps use fewer than $2n$ defining
triples. A family with window length $w\le b+1$ has
$n+\lceil n/b\rceil(w-1)\le 2n+b$ pieces by counting the cuts
inside the windows with multiplicity. Across the three families
this gives at most $6n+3k$ letters, with at most $6n$ more in
defining triples and $3n$ occurrences of $y$ per $n$ starting
names. Summing gives at most $15m+3h$ occurrences.

Apply the [signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
at four tetrahedra per occurrence. Its 48 readings and
exponentially many choices of letter orientations, letter types,
word starts, directions, roles and marked defining letters suffice.
The definitions are acyclic, so expansion recovers the positive
words without a schedule. Their $r$ runs give $P$ and all $k_i$
and identify $x_i,y_i$. The $s$ words give $\ell_i,\alpha,\beta$,
hence $A,B$ as above. This proves (2).

[Rotation, compression and recovery checks](verify_positive_extension_runs.py)
