// Emit one representative of each oriented planar cubic map with 4N vertices
// for which every face width has even multiplicity.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>

class CandidateCensus {
    static constexpr int max_darts = 48;
    using Perm = std::array<int, max_darts>;

    int size;
    Perm across{}, forward{}, backward{};
    std::ofstream output;
    std::uint64_t planar = 0, rooted_even = 0, unrooted_even = 0;

    bool is_canonical() const {
        // Discovery numbers increase by triples in the positive cyclic order.
        // Compare each alternative rooted table with the current root's table.
        for (int root = 1; root < size; ++root) {
            Perm order{}, number;
            number.fill(-1);
            int discovered = 0;
            auto add_triangle = [&](int dart) {
                for (int i = 0; i < 3; ++i, dart = forward[dart]) {
                    number[dart] = discovered;
                    order[discovered++] = dart;
                }
            };
            add_triangle(root);
            for (int i = 0; i < size; ++i) {
                int other = across[order[i]];
                if (number[other] == -1) add_triangle(other);
                if (number[other] < across[i]) return false;
                if (number[other] > across[i]) break;
            }
        }
        return true;
    }

    void record() {
        ++planar;
        std::uint64_t seen = 0, odd_widths = 0;
        for (int start = 0; start < size; ++start) {
            if ((seen >> start) & 1) continue;
            int dart = start, width = 0;
            do {
                seen |= std::uint64_t{1} << dart;
                ++width;
                dart = backward[across[dart]];
            } while (dart != start);
            odd_widths ^= std::uint64_t{1} << width;
        }
        if (odd_widths) return;
        ++rooted_even;
        if (!is_canonical()) return;
        ++unrooted_even;
        for (int i = 0; i < size; ++i) output.put(static_cast<char>(across[i]));
    }

    void grow(int used, int start) {
        int x = start;
        while (x < used && across[x] != x) ++x;
        if (x == used) {
            if (used == size) record();
            return;
        }
        // Close along the same ribbon-boundary component, or discover a new
        // triangle. Closing on a different boundary would create positive genus.
        int y = backward[across[x]];
        while (y != x) {
            if (across[y] == y) {
                across[y] = x;
                across[x] = y;
                grow(used, x + 1);
                across[x] = x;
                across[y] = y;
            }
            y = backward[across[y]];
        }
        if (used < size) {
            across[x] = used;
            across[used] = x;
            grow(used + 3, x + 1);
            across[x] = x;
            across[used] = used;
        }
    }

public:
    CandidateCensus(int n, const char* path) : size(12 * n), output(path, std::ios::binary) {
        if (!output) throw std::runtime_error("Cannot open the candidate file");
        output.exceptions(std::ios::badbit | std::ios::failbit);
        for (int i = 0; i < size; ++i) {
            across[i] = i;
            forward[i] = i - i % 3 + (i + 1) % 3;
            backward[i] = i - i % 3 + (i + 2) % 3;
        }
    }

    void run() {
        grow(3, 0);
        output.close();
        std::cout << "rooted planar " << planar << ", rooted even-width " << rooted_even
                  << ", unrooted even-width " << unrooted_even << '\n';
    }
};

int main(int argc, char** argv) {
    if (argc != 3 || std::string(argv[1]).size() != 1 ||
        argv[1][0] < '1' || argv[1][0] > '4') {
        std::cerr << "Usage: planar_link_candidates {1|2|3|4} OUTPUT_FILE\n";
        return 1;
    }
    CandidateCensus census(argv[1][0] - '0', argv[2]);
    census.run();
}
