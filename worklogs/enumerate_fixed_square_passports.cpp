// Canonical simultaneous planar passports with at most q+1 cycles.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <stdexcept>
#include <vector>
using Row = std::array<int, 12>;

class Census {
    int blocks, size;
    Row c{};
    std::vector<Row> centralizer;
    std::set<std::uint64_t> classes;

    bool plane(int mate, int count) const {
        int visited = 0, faces = 0;
        for (int x=0; x<size; ++x) {
            if (visited & (1<<x)) continue;
            ++faces;
            for (int y=x; !(visited & (1<<y)); y=c[y]^mate) visited |= 1<<y;
        }
        if (faces != 2*blocks+2-count) return false;
        int reached = 1, pending = 1;
        while (pending) {
            int x = __builtin_ctz(pending);
            pending &= pending-1;
            int fresh = ((1<<(x^mate)) | (1<<c[x])) & ~reached;
            reached |= fresh;
            pending |= fresh;
        }
        return reached == (1<<size)-1;
    }

    // The smallest unused flag roots its two- or three-cycle uniquely.
    void rest(int unused, int count) {
        if (count + (__builtin_popcount(static_cast<unsigned>(unused))+2)/3 > blocks+1) return;
        if (!unused) {
            if (!plane(1, count) || !plane(3, count)) return;
            std::uint64_t best = UINT64_MAX;
            for (const Row& g: centralizer) {
                Row moved{};
                for (int x=0; x<size; ++x) moved[g[x]] = g[c[x]];
                std::uint64_t code = 0;
                for (int x=0; x<size; ++x) code = (code<<4) | moved[x];
                best = std::min(best, code);
            }
            classes.insert(best);
            return;
        }
        int x = __builtin_ctz(unused);
        int others = unused ^ (1<<x);
        for (int y=x+1; y<size; ++y) {
            if (!(others & (1<<y))) continue;
            c[x] = y;
            c[y] = x;
            int remaining = others ^ (1<<y);
            rest(remaining, count+1);
            for (int z=x+1; z<size; ++z) {
                if (!(remaining & (1<<z))) continue;
                c[y] = z;
                c[z] = x;
                rest(remaining ^ (1<<z), count+1);
            }
        }
    }

    // In first-visit order the wreath product names each new square and
    // moves its first encountered site to local position zero.
    void big_cycle(int last, int used, int visited_blocks, int length, int target) {
        if (length == target) {
            c[last] = 0;
            rest(((1<<size)-1) ^ used, 1);
            return;
        }
        for (int x=1; x<std::min(size, 4*visited_blocks+1); ++x) {
            if (used & (1<<x)) continue;
            c[last] = x;
            big_cycle(x, used | (1<<x), std::max(visited_blocks, x/4+1), length+1, target);
        }
    }

public:
    explicit Census(int q): blocks(q), size(4*q) {
        std::vector<int> order;
        for (int b=0; b<q; ++b) order.push_back(b);
        do {
            for (int offsets=0; offsets<(1<<(2*q)); ++offsets) {
                Row g{};
                for (int x=0; x<size; ++x)
                    g[x] = 4*order[x/4] + ((x%4) ^ ((offsets >> (2*(x/4))) & 3));
                centralizer.push_back(g);
            }
        } while (std::next_permutation(order.begin(), order.end()));
    }
    void run() {
        for (int e=1; e<=size; ++e)
            if ((size-e+2)/3 <= blocks) big_cycle(0, 1, 1, 1, e);
        for (auto code: classes) {
            for (int x=size-1; x>=0; --x) std::cout << char('A'+((code >> (4*x)) & 15));
            std::cout << '\n';
        }
    }
};

int main(int argc, char** argv) {
    if (argc != 2) return 1;
    int q = std::atoi(argv[1]);
    if (q<1 || q>3) throw std::invalid_argument("use one, two or three squares");
    Census(q).run();
}
