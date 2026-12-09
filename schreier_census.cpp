// Enumerate pointed positive-flag actions of [3,3,infinity]+ on 12N flags.
// Build with c++ -O3 -std=c++17 schreier_census.cpp -o schreier_census.
// Pass N for genus-zero links, --all to retain all genera, and --emit to
// write the rooted manifold face tables (the point is the first ordered tetrahedron).
// --canonical rejects provably nonminimal roots early and computes rooted
// counts by orbit-stabilizer. --automorphisms tabulates stabilizer orders
// and the cyclic Mednykh numerator grouped by individual element order.
// --reflections also identifies classes up to simultaneous reversal of orientation.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <tuple>
#include <utility>
#include <vector>

using Perm = std::array<int, 4>;
using Count = std::uint64_t;

void add_count(Count& value, Count increment = 1) {
    if (increment > std::numeric_limits<Count>::max() - value)
        throw std::overflow_error("64-bit census count exceeded");
    value += increment;
}

struct Tetrahedron {
    std::vector<Perm> perm;
    std::vector<int> even, odd;
    std::array<int, 24> inverse{};
    int product[24][24]{};
    std::vector<int> across[4][4];
    int swap01;

    Tetrahedron() {
        Perm p{0, 1, 2, 3};
        do {
            int inversions = 0;
            for (int i = 0; i < 4; ++i)
                for (int j = 0; j < i; ++j)
                    inversions += p[j] > p[i];
            int k = static_cast<int>(perm.size());
            perm.push_back(p);
            if (inversions % 2 == 0) {
                even.push_back(k);
            } else {
                odd.push_back(k);
                for (int f = 0; f < 4; ++f)
                    across[f][p[f]].push_back(k);
            }
        } while (std::next_permutation(p.begin(), p.end()));
        auto number = [&](const Perm& q) {
            return static_cast<int>(std::lower_bound(perm.begin(), perm.end(), q) - perm.begin());
        };
        swap01 = number(Perm{1, 0, 2, 3});
        for (int i = 0; i < 24; ++i) {
            for (int j = 0; j < 24; ++j) {
                for (int x = 0; x < 4; ++x) p[x] = perm[i][perm[j][x]];
                product[i][j] = number(p);
                if (product[i][j] == 0) inverse[i] = j;
            }
        }
    }
};

// One oriented link triangle at each (tetrahedron, vertex), with three
// side darts ordered by the other face's number.
int dart(int tet, int vertex, int face) {
    return 12 * tet + 3 * vertex + face - (face > vertex);
}

struct Band {
    int x, y;
    int left = -1, right = -1;
    int old_left = 0, old_right = 0;
    bool handle = false;
};

class Links {
    std::vector<int> parent, next_boundary;
    int find(int i) const {
        while (parent[i] >= 0) i = parent[i];
        return i;
    }
public:
    int components, genus = 0;

    explicit Links(int n) : parent(4*n, -1), next_boundary(12*n), components(4*n) {
        for (int triangle = 0; triangle < 4*n; ++triangle) {
            int step = triangle % 2 ? 2 : 1;
            for (int k = 0; k < 3; ++k)
                next_boundary[3*triangle+k] = 3*triangle+(k+step)%3;
        }
    }

    Band join(int x, int y) {
        Band undo{x, y};
        int u = find(x/3), v = find(y/3);
        if (u != v) {
            if (parent[u] > parent[v]) std::swap(u, v);
            undo.left = u; undo.old_left = parent[u];
            undo.right = v; undo.old_right = parent[v];
            parent[u] += parent[v];
            parent[v] = u;
            --components;
        } else {
            int d = next_boundary[x];
            while (d != x && d != y) d = next_boundary[d];
            undo.handle = d != y;
            genus += undo.handle;
        }
        std::swap(next_boundary[x], next_boundary[y]);
        return undo;
    }

    void restore(const Band& undo) {
        std::swap(next_boundary[undo.x], next_boundary[undo.y]);
        if (undo.left >= 0) {
            parent[undo.left] = undo.old_left;
            parent[undo.right] = undo.old_right;
            ++components;
        }
        genus -= undo.handle;
    }
};

struct Counts { Count rooted = 0, unrooted = 0, mirror_fixed = 0; };

class Census {
    Tetrahedron frames;
    int n;
    bool audit, emit, canonical, report_orders, reflections;
    Links links;
    // Entry for a face is 24 * target tetrahedron + lexicographic permutation index.
    std::vector<int> faces, number, by_number, change;
    std::map<std::pair<int,int>, Counts> results;
    std::map<std::tuple<int,int,int>, Count> orders;
    std::map<std::tuple<int,int,int>, Count> cyclic_terms;
    std::vector<int> element_orders;
    Count pruned = 0, pruned_roots = 0;

    // Compare the canonical table rooted at another positive flag against faces.
    // The first visit to a new tetrahedron always uses the same odd permutation.
    int compare_root(int root, int root_frame, int prefix) {
        std::fill(number.begin(), number.end(), -1);
        number[root] = 0;
        by_number[0] = root;
        change[root] = root_frame;
        int discovered = 1;
        for (int i = 0; i < discovered; ++i) {
            int tet = by_number[i], inv = frames.inverse[change[tet]];
            for (int f = 0; f < 4; ++f) {
                if (4*i+f >= prefix) return 0;
                int entry = faces[4*tet + frames.perm[inv][f]];
                if (entry < 0) return 0;
                int other = entry / 24, p = entry % 24;
                int mapped = frames.product[p][inv];
                if (number[other] < 0) {
                    number[other] = discovered;
                    by_number[discovered++] = other;
                    change[other] = frames.product[frames.swap01][frames.inverse[mapped]];
                }
                int code = 24*number[other] + frames.product[change[other]][mapped];
                if (code != faces[4*i+f]) return code < faces[4*i+f] ? -1 : 1;
            }
        }
        return 0;
    }

    // For a complete minimal table, equally encoded roots are the images
    // of its root under automorphisms. A rooted connected map is rigid.
    int element_order() const {
        int t = 0, frame = 0, length = 0;
        do {
            frame = frames.product[change[t]][frame];
            t = number[t];
            if (++length > 12*n) throw std::logic_error("invalid automorphism");
        } while (t != 0 || frame != 0);
        return length;
    }

    int root_multiplicity(int prefix, int discovered, bool collect_elements = false) {
        int equal = 1;
        if (collect_elements) {
            element_orders.clear();
            element_orders.push_back(1);
        }
        for (int t = 0; t < discovered; ++t) {
            for (int frame : frames.even) {
                if (t == 0 && frame == 0) continue;
                int cmp = compare_root(t, frame, prefix);
                if (cmp < 0) return 0;
                if (cmp == 0) {
                    ++equal;
                    if (collect_elements) element_orders.push_back(element_order());
                }
            }
        }
        return equal;
    }

    bool has_reflection() {
        for (int t = 0; t < n; ++t)
            for (int frame : frames.odd)
                if (compare_root(t, frame, 4*n) == 0) return true;
        return false;
    }

    void complete() {
        int order = root_multiplicity(4*n, n, report_orders);
        if (canonical && order == 0) return;
        Counts& count = results[{links.components, links.genus}];
        add_count(count.rooted, canonical ? 12*n/order : 1);
        if (order != 0) {
            if ((12*n)%order) throw std::logic_error("nonintegral root orbit");
            add_count(count.unrooted);
            if (reflections && has_reflection()) add_count(count.mirror_fixed);
            if (report_orders) {
                add_count(orders[{links.components, links.genus, order}]);
                for (int length : element_orders)
                    add_count(cyclic_terms[{links.components, links.genus, length}], 12*n/order);
            }
        }
        if (emit && links.genus == 0) {
            std::cout << "faces " << n << " " << links.components;
            for (int entry : faces) std::cout << " " << entry;
            std::cout << "\n";
        }
    }

    void pair(int first, int other, int p, int discovered) {
        int t = first/4, u = other/4, f = first%4, k = 0;
        faces[first] = 24*u + p;
        faces[other] = 24*t + frames.inverse[p];
        std::array<Band, 3> undo;
        for (int v = 0; v < 4; ++v) {
            if (v == f) continue;
            const Perm& map = frames.perm[p];
            undo[k++] = links.join(dart(t, v, f), dart(u, map[v], map[f]));
            if (!audit && links.genus > 0) break;
        }
        if (audit || links.genus == 0) search(first + 1, discovered);
        else add_count(pruned);
        while (k > 0) links.restore(undo[--k]);
        faces[first] = faces[other] = -1;
    }

    void search(int first, int discovered) {
        int previous = first - 1;
        while (first < 4*discovered && faces[first] >= 0) ++first;
        if (first == 4*discovered) {
            if (discovered == n) complete();
            return;
        }
        // When a full root tetrahedron row has just become known, compare
        // its prefix with alternate roots. Before the first difference all
        // compared entries are fixed; an unpaired side ends the comparison.
        if (canonical && first >= 4 && previous/4 != first/4 &&
            root_multiplicity(first, discovered) == 0) {
            add_count(pruned_roots);
            return;
        }
        for (int other = first+1; other < 4*discovered; ++other) {
            if (faces[other] >= 0) continue;
            for (int p : frames.across[first%4][other%4])
                pair(first, other, p, discovered);
        }
        if (discovered < n) {
            int p = frames.swap01;
            pair(first, 4*discovered + frames.perm[p][first%4], p, discovered+1);
        }
    }

public:
    Census(int size, bool all, bool print, bool use_canonical, bool histograms, bool reflect)
        : n(size), audit(all), emit(print), canonical(use_canonical),
          report_orders(histograms), reflections(reflect), links(n), faces(4*n, -1),
          number(n), by_number(n), change(n) {}

    void run() {
        search(0, 1);
        std::cout << "N vertices total_link_genus rooted unrooted_oriented\n";
        Counts all;
        for (const auto& item : results) {
            auto [v, genus] = item.first;
            auto counts = item.second;
            std::cout << n << " " << v << " " << genus << " "
                      << counts.rooted << " " << counts.unrooted << "\n";
            add_count(all.rooted, counts.rooted);
            add_count(all.unrooted, counts.unrooted);
        }
        std::cout << "total " << all.rooted << " " << all.unrooted
                  << "\npruned_partial_tables " << pruned << "\n";
        if (canonical) std::cout << "pruned_root_prefixes " << pruned_roots << "\n";
        if (reflections) {
            std::cout << "N vertices total_link_genus mirror_fixed orientation_forgotten\n";
            for (const auto& [key, counts] : results) {
                auto [v, genus] = key;
                Count pairs = counts.unrooted - counts.mirror_fixed;
                if (pairs % 2) throw std::logic_error("incomplete mirror pair");
                std::cout << n << " " << v << " " << genus << " " << counts.mirror_fixed
                          << " " << counts.mirror_fixed + pairs/2 << "\n";
            }
        }
        if (report_orders) {
            std::cout << "N vertices total_link_genus automorphism_order classes\n";
            for (const auto& [key, count] : orders) {
                auto [v, genus, order] = key;
                std::cout << n << " " << v << " " << genus << " " << order
                          << " " << count << "\n";
            }
            std::cout << "N vertices total_link_genus element_order Mednykh_numerator\n";
            for (const auto& [key, numerator] : cyclic_terms) {
                auto [v, genus, length] = key;
                std::cout << n << " " << v << " " << genus << " " << length
                          << " " << numerator << "\n";
            }
        }
    }
};

int main(int argc, char** argv) {
    if (argc < 2) {
        std::cerr << "usage: schreier_census N [--all] [--emit | --canonical] "
                     "[--automorphisms] [--reflections]\n";
        return 2;
    }
    try {
        std::size_t end = 0;
        int n = std::stoi(argv[1], &end);
        if (end != std::string(argv[1]).size() || n < 1)
            throw std::invalid_argument("N must be a positive integer");
        if (n > std::numeric_limits<int>::max()/24)
            throw std::invalid_argument("N exceeds the supported flag index range");
        bool all = false, emit = false, canonical = false, histograms = false, reflections = false;
        for (int i = 2; i < argc; ++i) {
            std::string option = argv[i];
            if (option == "--all") all = true;
            else if (option == "--emit") emit = true;
            else if (option == "--canonical") canonical = true;
            else if (option == "--automorphisms") histograms = true;
            else if (option == "--reflections") reflections = true;
            else throw std::invalid_argument("unknown option " + option);
        }
        if (emit && canonical)
            throw std::invalid_argument("--emit needs all rooted tables; omit --canonical");
        Census(n, all, emit, canonical, histograms, reflections).run();
    } catch (const std::exception& e) {
        std::cerr << e.what() << "\n";
        return 2;
    }
}

