// Count connected spherical-link face matchings fixed by cyclic flag actions.
#include <algorithm>
#include <array>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using Perm = std::array<int, 4>;
using Int = unsigned __int128;
using ProfileCounts = std::vector<std::map<std::string, Int>>;
constexpr int max_tetrahedra = 10;
constexpr int max_nonorientable_tetrahedra = 8;
constexpr int max_flags = 12 * std::max(max_tetrahedra, 2 * max_nonorientable_tetrahedra);

std::string decimal(Int x) {
    std::string s;
    do {
        s.push_back(static_cast<char>('0' + x % 10));
        x /= 10;
    } while (x);
    std::reverse(s.begin(), s.end());
    return s;
}

std::string hexadecimal(const std::string& bytes) {
    const char* digits = "0123456789abcdef";
    std::string result;
    for (unsigned char value : bytes) {
        result.push_back(digits[value >> 4]);
        result.push_back(digits[value & 15]);
    }
    return result;
}

Perm compose(const Perm& p, const Perm& q) {
    return {p[q[0]], p[q[1]], p[q[2]], p[q[3]]};
}

struct Frames {
    const Perm id{0, 1, 2, 3};
    const Perm reversal{1, 0, 2, 3};
    const Perm flip_flag{0, 2, 1, 3};
    const Perm turn_face{1, 2, 0, 3};
    const Perm turn_corner{0, 2, 3, 1};
    const std::array<Perm, 6> voltage{{id, {1, 0, 3, 2}, turn_face, {2, 0, 1, 3},
                                       reversal, {1, 2, 3, 0}}};
    const std::array<int, 6> order{1, 2, 3, 3, 2, 4};
    const std::array<int, 6> centralizer{12, 4, 3, 3, 2, 2};
    std::vector<Perm> elements;
    std::array<int, 12> a{}, b{}, bi{}, edge{};
    std::array<std::array<int, 12>, 6> left{};
    std::array<std::vector<int>, 6> representatives;

    Frames() {
        Perm p = id;
        do {
            int inversions = 0;
            for (int i = 0; i < 4; ++i)
                for (int j = i+1; j < 4; ++j)
                    inversions += p[i] > p[j];
            if (inversions % 2 == 0) elements.push_back(p);
        } while (std::next_permutation(p.begin(), p.end()));
        for (int i = 0; i < 12; ++i) {
            a[i] = index(compose(elements[i], turn_face));
            b[i] = index(compose(elements[i], turn_corner));
            bi[b[i]] = i;
            const auto [lo, hi] = std::minmax(elements[i][0], elements[i][2]);
            edge[i] = lo*(7-lo)/2 + hi-lo-1;
        }
        for (int c = 0; c < static_cast<int>(voltage.size()); ++c) {
            for (int i = 0; i < 12; ++i) {
                if (c < 4) left[c][i] = index(compose(voltage[c], elements[i]));
                int least = i;
                for (const auto& q : elements)
                    if (compose(q, voltage[c]) == compose(voltage[c], q))
                        least = std::min(least, index(compose(q, elements[i])));
                if (least == i) representatives[c].push_back(i);
            }
        }
    }

    int index(const Perm& p) const {
        return static_cast<int>(std::find(elements.begin(), elements.end(), p) - elements.begin());
    }

    bool alternating_three_cycle(int c, bool reversing) const {
        return reversing && order[c] == 3;
    }

    int block_centralizer(int k, int c, bool reversing) const {
        return k * centralizer[c] / (alternating_three_cycle(c, reversing) ? 2 : 1);
    }
};

struct Type { int length, voltage, copies; };
struct Block { int type, first_flag; };
struct AddedSide { int source, target, child, old_size; };
struct EdgeMerge { int child, old_size; };

class FixedPairings {
    const Frames& frames;
    const std::vector<Type>& types;
    int degree;
    bool vertex_pointed;
    bool by_profile;
    bool reversing;
    bool cover_quotient;
    bool quotient_classes;
    int link_count;
    int face_orbits = 0;
    std::vector<Block> blocks;
    std::vector<int> a, b, bi, sigma, side, block_of, cycle_of, length, phase, parent;
    std::vector<int> edge_parent, edge_deck;
    std::vector<int> active, unseen;
    std::vector<bool> discovered;
    ProfileCounts totals;
    std::vector<unsigned> visited;
    unsigned visit_id = 0;

    unsigned fresh_visit() {
        if (++visit_id == 0) {
            std::fill(visited.begin(), visited.end(), 0);
            ++visit_id;
        }
        return visit_id;
    }

    int root(int x) const {
        while (parent[x] >= 0) x = parent[x];
        return x;
    }

    bool same_boundary(int x, int y) const {
        // Unmatched flags are fixed by side. The cycles of b^-1 side
        // trace the boundary of the thickened partial ribbon graph.
        for (int z = bi[side[x]]; z != x; z = bi[side[z]])
            if (z == y) return true;
        return false;
    }

    bool connected() {
        const unsigned mark = fresh_visit();
        std::array<int, max_flags> queue;
        int end = 1;
        visited[0] = mark;
        queue[0] = 0;
        for (int i = 0; i < end; ++i) {
            const int z = queue[i];
            for (int w : {a[z], b[z], side[z]}) {
                if (visited[w] != mark) {
                    visited[w] = mark;
                    queue[end++] = w;
                }
            }
        }
        return end == degree;
    }

    int flag_edge(int x) const {
        return 6*(x/12) + frames.edge[x % 12];
    }

    int edge_root(int e) const {
        while (edge_parent[e] >= 0) e = edge_parent[e];
        return e;
    }

    bool deck_commuting_map(int target, std::array<int, max_flags>& image) const {
        std::fill_n(image.begin(), degree, -1);
        std::array<int, max_flags> queue;
        queue[0] = 0;
        image[0] = target;
        int end = 1;
        for (int i = 0; i < end; ++i) {
            const int x = queue[i], y = image[x];
            const std::array<int, 4> neighbours{a[x], b[x], side[x], sigma[x]};
            const std::array<int, 4> images{a[y], b[y], side[y], sigma[y]};
            for (int g = 0; g < 4; ++g) {
                const int u = neighbours[g];
                if (image[u] < 0) {
                    image[u] = images[g];
                    queue[end++] = u;
                } else if (image[u] != images[g]) {
                    return false;
                }
            }
        }
        return end == degree;
    }

    int quotient_automorphism_weight() const {
        // Each possible image of one positive flag gives at most one lift.
        int weight = 0;
        std::array<int, max_flags> image;
        for (int target = 0; target < degree; ++target) {
            if (!deck_commuting_map(target, image)) continue;
            if (!vertex_pointed) {
                ++weight;
                continue;
            }
            for (int i = 0; i < degree; ++i) {
                if (parent[i] >= 0) continue;
                const int other = root(sigma[i]);
                if (i < other) {
                    const int dest = root(image[i]);
                    if (dest == i || dest == other) ++weight;
                }
            }
        }
        return weight;
    }

    std::string link_profile() const {
        std::vector<std::string> codes(degree);
        for (int flag = 0; flag < degree; ++flag) {
            std::array<int, max_flags> number;
            std::array<int, max_flags> queue;
            std::fill_n(number.begin(), degree, -1);
            queue[0] = flag;
            number[flag] = 0;
            int end = 1;
            std::string code;
            for (int i = 0; i < end; ++i) {
                int z = queue[i];
                for (int w : {b[z], side[z]}) {
                    if (number[w] == -1) {
                        number[w] = end;
                        queue[end++] = w;
                    }
                    code.push_back(static_cast<char>(number[w]));
                }
            }
            auto& best = codes[root(flag)];
            if (best.empty() || code < best) best = std::move(code);
        }
        if (cover_quotient) {
            for (int i = 0; i < degree; ++i) {
                if (parent[i] >= 0) continue;
                const int partner = root(sigma[i]);
                if (i < partner) {
                    if (codes[partner] < codes[i]) codes[i].swap(codes[partner]);
                    codes[partner].clear();
                }
            }
        }
        std::sort(codes.begin(), codes.end());
        std::string joined;
        for (const auto& code : codes) {
            if (code.empty()) continue;
            joined.push_back(static_cast<char>(code.size()/2));
            joined += code;
        }
        return joined;
    }

    void match(int x, int y, int steps, int remaining, Int weight) {
        // Each unseen tetrahedron cycle still needs a two-orbit pairing
        // to join the component being explored.
        if (remaining < 2 * static_cast<int>(blocks.size() - active.size())) return;
        std::array<AddedSide, max_flags/2> changed;
        int count = 0;
        bool good = true;
        for (int i = 0; i < steps && good; ++i) {
            int u = x, v = y;
            for (int j = 0; j < 3; ++j) {
                int ru = root(u), rv = root(v);
                if (ru == rv) {
                    if (!same_boundary(u, v)) {
                        good = false;
                        break;
                    }
                    changed[count++] = {u, v, -1, 0};
                } else {
                    if (parent[ru] > parent[rv]) std::swap(ru, rv);
                    changed[count++] = {u, v, rv, parent[rv]};
                    parent[ru] += parent[rv];
                    parent[rv] = ru;
                    --link_count;
                }
                side[u] = v;
                side[v] = u;
                u = a[u];
                v = a[a[v]];
            }
            x = sigma[x];
            y = sigma[y];
        }
        std::array<EdgeMerge, max_flags/2> edge_changes;
        int edge_count = 0;
        if (good && cover_quotient) {
            // At this point the partial pairing is equivariant. A merged
            // link component meeting its deck image will remain fixed.
            for (int i = 0; i < count; ++i) {
                const int u = changed[i].source;
                if (root(u) == root(sigma[u])) {
                    good = false;
                    break;
                }
            }
            if (good) {
                for (int i = 0; i < count; ++i) {
                    const auto& pair = changed[i];
                    // b^-1 t moves across the face preserving the edge
                    // between positions 0 and 2 of each positive flag.
                    const int e = flag_edge(pair.source);
                    int eu = edge_root(e), ev = edge_root(flag_edge(bi[pair.target]));
                    if (eu != ev) {
                        if (edge_parent[eu] > edge_parent[ev]) std::swap(eu, ev);
                        edge_changes[edge_count++] = {ev, edge_parent[ev]};
                        edge_parent[eu] += edge_parent[ev];
                        edge_parent[ev] = eu;
                    }
                    if (edge_root(e) == edge_root(edge_deck[e])) {
                        good = false;
                        break;
                    }
                }
            }
        }
        if (good) search(remaining, weight);
        while (edge_count) {
            const auto [child, size] = edge_changes[--edge_count];
            edge_parent[edge_parent[child]] -= size;
            edge_parent[child] = size;
        }
        while (count) {
            const auto [u, v, child, size] = changed[--count];
            if (child != -1) {
                parent[parent[child]] -= size;
                parent[child] = size;
                ++link_count;
            }
            side[u] = u;
            side[v] = v;
        }
    }

    bool can_pair(int x, int y) const {
        return cycle_of[x] != cycle_of[y] && length[x] == length[y] &&
               (phase[x] + phase[y]) % 3 == 0;
    }

    int advance(int flag, int steps) const {
        while (steps-- > 0) flag = sigma[flag];
        return flag;
    }

    void search(int remaining_faces, Int weight) {
        int x = -1;
        for (int j : active) {
            const Block& block = blocks[j];
            int limit = block.first_flag + 12*types[block.type].length;
            for (int i = block.first_flag; i < limit; ++i) {
                if (side[i] == i) {
                    x = i;
                    break;
                }
            }
            if (x != -1) break;
        }
        if (x == -1) {
            if (active.size() == blocks.size() && connected()) {
                int multiplicity = 1;
                if (quotient_classes) {
                    multiplicity = quotient_automorphism_weight();
                } else if (vertex_pointed) {
                    if (cover_quotient) {
                        multiplicity = link_count/2;
                    } else {
                        multiplicity = 0;
                        for (int i = 0; i < degree; ++i)
                            if (parent[i] < 0 && root(sigma[i]) == i) ++multiplicity;
                    }
                }
                if (multiplicity)
                    totals[link_count][by_profile ? link_profile() : ""] += weight * multiplicity;
            }
            return;
        }
        for (int y = 0; y < degree; ++y)
            if (discovered[block_of[y]] && side[y] == y && can_pair(x, y))
                match(x, y, length[x], remaining_faces-2, weight);

        if (!cover_quotient && length[x] % 2 == 0) {
            const int half = length[x]/2;
            int y = advance(x, half);
            for (int i = 0, z = x; i < 3; ++i, y = a[y], z = a[z])
                if (advance(y, half) == z)
                    match(x, y, half, remaining_faces-1, weight);
        }

        // Permuting undiscovered blocks and using their local centralizers
        // preserves every previous pairing and groups the target choices.
        for (int i = 0; i < static_cast<int>(types.size()); ++i) {
            int remaining = unseen[i];
            if (remaining == 0) continue;
            int j = 0;
            while (blocks[j].type != i || discovered[j]) ++j;
            int k = types[i].length;
            int c = types[i].voltage;
            discovered[j] = true;
            active.push_back(j);
            --unseen[i];
            const int positions = frames.alternating_three_cycle(c, reversing) ? 2 : 1;
            const Int multiplicity = remaining * frames.block_centralizer(k, c, reversing);
            for (int pos = 0; pos < positions; ++pos) {
                for (int r : frames.representatives[c]) {
                    const int y = blocks[j].first_flag + 12*pos + r;
                    if (can_pair(x, y))
                        match(x, y, length[x], remaining_faces-2, weight * multiplicity);
                }
            }
            ++unseen[i];
            active.pop_back();
            discovered[j] = false;
        }
    }

public:
    FixedPairings(const Frames& f, const std::vector<Type>& ts, int n, bool pointed, bool profiles,
                  bool reverse, bool quotient = false, bool ordinary = false)
        : frames(f), types(ts), degree(12*n), vertex_pointed(pointed), by_profile(profiles),
          reversing(reverse), cover_quotient(quotient), quotient_classes(ordinary), link_count(4*n),
          a(degree), b(degree), bi(degree),
          sigma(degree), side(degree), block_of(degree), cycle_of(degree, -1),
          length(degree), phase(degree), parent(degree), totals(4*n+1), visited(degree) {
        for (int i = 0, start = 0; i < static_cast<int>(types.size()); ++i) {
            auto [k, c, copies] = types[i];
            unseen.push_back(copies);
            for (int j = 0; j < copies; ++j) {
                blocks.push_back({i, start});
                for (int l = 0; l < k; ++l) {
                    int base = start + 12*l;
                    for (int r = 0; r < 12; ++r) {
                        a[base+r] = base+frames.a[r];
                        b[base+r] = base+frames.b[r];
                        bi[base+r] = base+frames.bi[r];
                        if (reversing) {
                            // The first k-1 transitions are a fixed odd involution. The final
                            // transition compensates for them to give the desired return.
                            Perm transition = l+1 < k ? frames.reversal : frames.voltage[c];
                            if (l+1 == k && k % 2 == 0)
                                transition = compose(transition, frames.reversal);
                            const Perm image = compose(compose(transition, frames.elements[r]),
                                                       frames.flip_flag);
                            sigma[base+r] = (l+1 < k ? base+12 : start) + frames.index(image);
                        } else {
                            sigma[base+r] = l+1 < k ? base+12+r : start+frames.left[c][r];
                        }
                        block_of[base+r] = static_cast<int>(blocks.size())-1;
                    }
                }
                start += 12*k;
            }
        }

        if (cover_quotient) {
            const Perm flip_around_edge{0, 3, 2, 1};
            const Perm adjust = compose(flip_around_edge, frames.flip_flag);
            std::array<int, 12> transport{};
            for (int r = 0; r < 12; ++r) {
                transport[r] = frames.index(compose(frames.elements[r], adjust));
            }
            edge_parent.assign(degree/2, -1);
            edge_deck.resize(degree/2);
            for (int i = 0; i < degree; ++i) {
                const int image = sigma[i/12*12 + transport[i % 12]];
                edge_deck[flag_edge(i)] = flag_edge(image);
            }
        }
        std::iota(side.begin(), side.end(), 0);
        for (int i = 0; i < degree; ++i) {
            int representative = std::min({i, b[i], bi[i]});
            parent[i] = (i == representative ? -3 : representative);
        }
        for (int x = 0; x < degree; ++x) {
            if (cycle_of[x] != -1) continue;
            ++face_orbits;
            std::vector<int> reps;
            int z = x;
            do {
                reps.push_back(z);
                z = sigma[z];
            } while (z != x && z != a[x] && z != a[a[x]]);
            for (int r : reps) {
                for (int i = 0; i < 3; ++i, r = a[r]) {
                    cycle_of[r] = x;
                    length[r] = static_cast<int>(reps.size());
                    const int end = advance(r, length[r]);
                    phase[r] = end == r ? 0 : (end == a[r] ? 1 : 2);
                }
            }
        }
        discovered.resize(blocks.size());
        active.push_back(0);
        discovered[0] = true;
        --unseen[0];
    }

    ProfileCounts run() {
        search(face_orbits, 1);
        return totals;
    }
};

void enumerate_types(int n, const Frames& frames, int ell,
                     const std::vector<int>& classes, std::vector<Type>& types,
                     int i, int rem, Int centralizer, Int wreath,
                     bool pointed, bool profiles, bool reversing, ProfileCounts& sum) {
    if (i == static_cast<int>(classes.size())) {
        if (rem > 0) return;
        auto counts = FixedPairings(frames, types, n, pointed, profiles, reversing).run();
        for (int v = 1; v < static_cast<int>(counts.size()); ++v)
            for (const auto& [profile, count] : counts[v])
                sum[v][profile] += (wreath / centralizer) * count;
        return;
    }
    int c = classes[i], k = ell/frames.order[c];
    Int contribution = 1;
    for (int count = 0; count*k <= rem; ++count) {
        if (count) types.push_back({k, c, count});
        enumerate_types(n, frames, ell, classes, types, i+1, rem-count*k,
                        centralizer*contribution, wreath, pointed, profiles, reversing, sum);
        if (count) types.pop_back();
        contribution *= (count+1)*frames.block_centralizer(k, c, reversing);
    }
}

void count_nonorientable(const Frames& frames, int n, bool pointed, bool profiles, bool ordinary) {
    const std::vector<Type> types{{2, 0, n}};
    const auto counts = FixedPairings(frames, types, 2*n, pointed, profiles, true, true,
                                      ordinary).run();
    // The positive centralizer is C_2 acting on each of the N pairs,
    // together with its 12 positive frames and permutation of the pairs.
    Int divisor = 1;
    for (int i = 1; i < n; ++i) divisor *= 24*i;
    if (ordinary) divisor *= 24*n;
    std::cout << "vertex_count ";
    if (ordinary) std::cout << (pointed ? "vertex_pointed_classes" : "classes");
    else std::cout << (pointed ? "rooted_vertex_pointed" : "rooted_count");
    if (profiles) std::cout << " link_profile";
    std::cout << '\n';
    for (int v = 1; v < static_cast<int>(counts.size()); ++v) {
        for (const auto& [profile, total] : counts[v]) {
            if (v % 2 || total % divisor)
                throw std::runtime_error("nonintegral orientation-cover count");
            std::cout << v/2 << ' ' << decimal(total/divisor);
            if (profiles) std::cout << ' ' << hexadecimal(profile);
            std::cout << '\n';
        }
    }
}

int main(int argc, char** argv) {
    if (argc < 2 || argc > 6) {
        std::cerr << "usage: cyclic_fixed_census tetrahedra [order] [--vertex-pointed] "
                     "[--link-profiles] [--reflections | --nonorientable-rooted | --nonorientable]\n";
        return 2;
    }
    try {
        std::size_t end = 0;
        std::string size = argv[1];
        int n = std::stoi(size, &end);
        if (end != size.size() || n < 1 || n > max_tetrahedra)
            throw std::invalid_argument("tetrahedra must be between 1 and 10");
        int only = 0;
        bool pointed = false;
        bool profiles = false;
        bool reversing = false;
        bool nonorientable = false;
        bool ordinary = false;
        for (int i = 2; i < argc; ++i) {
            std::string arg = argv[i];
            if (arg == "--vertex-pointed") pointed = true;
            else if (arg == "--link-profiles") profiles = true;
            else if (arg == "--reflections") reversing = true;
            else if (arg == "--nonorientable-rooted") nonorientable = true;
            else if (arg == "--nonorientable") ordinary = true;
            else {
                if (only) throw std::invalid_argument("give at most one cyclic order");
                only = std::stoi(arg, &end);
                if (end != arg.size() || only < 1)
                    throw std::invalid_argument("invalid cyclic order");
            }
        }
        Frames frames;
        if (nonorientable || ordinary) {
            if (only || reversing || (nonorientable && ordinary) ||
                n > max_nonorientable_tetrahedra)
                throw std::invalid_argument(
                    "select one nonorientable mode, sizes 1 to 8, and no order or reflection option");
            count_nonorientable(frames, n, pointed, profiles, ordinary);
            return 0;
        }
        Int wreath = 1;
        for (int i = 1; i <= n; ++i) wreath *= 12*i;
        std::cout << "order vertex_count "
                  << (reversing ? "reflection_numerator" : "mednykh_numerator");
        if (profiles) std::cout << " link_profile";
        std::cout << '\n';
        const int flag_count = (reversing ? 24 : 12) * n;
        for (int ell = only == 1 ? 1 : 2; ell <= flag_count; ++ell) {
            if (flag_count % ell || (only && only != ell) || (reversing && ell % 2)) continue;
            std::vector<int> classes;
            for (int c = 0; c < (reversing ? 6 : 4); ++c) {
                if (ell % frames.order[c]) continue;
                const int length = ell / frames.order[c];
                // Odd transitions impose the return parity. A shift of one tetrahedron
                // conjugates a 3-cycle to its inverse, merging their two return classes.
                if (reversing && (length % 2 != (c >= 4) || c == 3)) continue;
                classes.push_back(c);
            }
            std::vector<Type> types;
            ProfileCounts sum(4*n+1);
            enumerate_types(n, frames, ell, classes, types, 0, n, 1, wreath, pointed, profiles,
                            reversing, sum);
            const Int divisor = wreath / (12*n);
            for (int v = 1; v <= 4*n; ++v) {
                for (const auto& [profile, total] : sum[v]) {
                    if (total % divisor != 0)
                        throw std::runtime_error("nonintegral cyclic numerator");
                    std::cout << ell << ' ' << v << ' ' << decimal(total/divisor);
                    if (profiles) std::cout << ' ' << hexadecimal(profile);
                    std::cout << '\n';
                }
            }
            std::cout << std::flush;
        }
    } catch (const std::exception& e) {
        std::cerr << e.what() << "\n";
        return 2;
    }
}
