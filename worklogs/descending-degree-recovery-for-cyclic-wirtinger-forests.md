# Descending-degree recovery for cyclic Wirtinger dependencies

Take a one-vertex signed occurrence array with B corners and a spherical link embedding, with opposite pole registrations as in the [signed triangular estimate](signed-pole-pairings-for-triangular-free-presentations.md). All generators occur. Suppose some of the native cyclic rows can be indexed by the edges of a spanning forest on the generators, having g components. The row for endpoints x,y has a literal cyclic representative

$$
        (u x^{\epsilon} u^{-1})(v y^{\delta} v^{-1}),\qquad
                 \epsilon,\delta\in\{+1,-1\}.
$$

Either conjugator may contain any of the generators, including x or y. They may vary independently with the edge. Extra native rows are arbitrary. The distinguished target letter in each parenthesis is a single occurrence. An empty conjugator is allowed; the inverse letters surrounding a nonempty one must occur literally in the selected representative.

The number of unlabelled arrays in this class is at most

$$
                          2^{O(B)}(2g-1)!! .
$$

Fixed finite flag marks and a numerical origin are included in the exponential. This includes ordinary tree Wirtinger rows with completely cyclic dependencies among their conjugating letters. It also applies after replacing each basis generator by an arbitrary basis conjugate in an equality forest, whenever the rows have the displayed spelling in the native planar chart. It makes no assumption on whether the conjugating substitution defines an automorphism. It bounds the entire pole pairing, so it also bounds any output determined by the finite marked array. A triangulation carrying other data than this array requires those data to be accounted for separately.

## The marked projection

Encode the rooted planar link componentwise in O(B) bits. Mark a cyclic orientation on each witness row by orienting its turns. On each end of a marked turn indicate whether that occurrence is the target of its parenthesis. Mark the two between-parenthesis turns in each witness. All marks are bits on the link. Choose one seed generator in each forest component, marking its two poles and pairing the 2g marks in at most (2g−1)!! ways. Specify each seed registration with at most twice the pole degree choices. The sum of these alignment costs is O(B).

Whenever a pair of poles and their aligned occurrences are known, call the generator installed. Project by following each oriented link turn and crossing every installed occurrence met on that row until the next surviving pole. Each resulting strand retains the original turn ends at its terminals, and one can count how many marked boundaries it traversed. This is precisely deletion of installed letters from each cyclic row without free reduction. It is computed using just the already installed registrations. In particular the number of darts at each surviving pole is at most its original degree. An old row with no remaining symbol retires.

A projected strand between two target occurrences that crosses exactly one marked boundary belongs to a projected two-letter row with both surviving targets naked. Indeed the suffix of the first conjugator and prefix of the other have both disappeared, so their reversed partners have disappeared as well. Conversely a row between two naked surviving targets gives two such strands, one at each of their signed poles. Put these strands into a visible graph on the remaining poles. Over the corresponding subforest this is a two-sheeted cover, one incident strand at each sign for each incident forest edge. In particular either pole of a generator sees the full connected component of its surviving naked-target forest on its sheet. The verification uses the marked ends and crossings alone.

At any surviving target occurrence whose projected row is outside this subforest there are two possibilities.

* The target is the only remaining letter. Its projected turn directly joins its opposite poles.
* The two projected turns adjacent to the target have their other ends at the very same signed pole. If its own projected conjugator is nonempty, this is the pole of the last surviving letter of that conjugator. Otherwise the target is naked and the opposite projected conjugator is nonempty. Its first surviving letter supplies the common pole, even when the opposite target was installed earlier.

The second claim follows because the two neighbour letters of the target along the cyclic word have opposite signs and are inverse occurrences. The turn exiting one and the turn entering the other use the same pole. From either marked occurrence end at the target, the decoder therefore knows at which neighbour to look for the other strand. Singleton rows can be recognized by the two target ends and their two crossed boundaries.

## Installing a maximum-degree generator at its own expense

Choose a remaining pole of maximum original degree D, resolving ties by the planar index. In its visible component find a pole y carrying a witness target end in a row outside the naked subforest, resolving the choice canonically. Such a terminal exists. The original witness forest has an installed seed in every component, so a surviving connected set of naked targets must meet an original forest edge going outside that set. If the other generator is uninstalled, a projected row with two naked targets would already be an edge of this subforest. Both signed poles of its endpoint in the component carry one turn incident to the distinguished target, hence the visible sheet detects the terminal.

At a singleton install y using its strand. In the other case, identify the second strand by its local index among the darts at the common neighbouring pole. There are at most D choices. Its far end gives the opposite pole of y; the two original corner ends mark a common letter occurrence across this pole pair. That aligned occurrence fixes the cyclic registration up to the possible reflection. The decoder needs at most one further bit for the convention.

Propagate this installation along the recorded two-letter rows in the visible component, using the projection before this pass. Given one known endpoint pairing of such a row, cross its aligned occurrence to find the complementary strand. Its two other ends give both poles and an aligned letter occurrence of the adjacent generator. Thus the pass installs the initially chosen maximum-degree generator, and may install many more. Parallel identifications already known agree because every selected strand is a true projected turn.

Charge the unique local index of this pass to its maximum-degree generator. Over all passes the sum of log₂(2+D) is O(B), because that charged generator never returns and the sum of the original degrees over generators is B. Reflection choices also cost O(B). This recovers every pairing, after which the full cyclic words, including all unselected rows, follow by alternately traversing turns and registered crossings. The only factorial cost was the seed pairing. In particular, this forest presentation mechanism with g=O(B/log(2+B)) has exponential inventory even for the unrestricted dependencies just described.
