// Compile as C++17, for example with c++ -std=c++17 -O2.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <vector>

using Spokes = std::array<int, 8>;
using Turn = std::array<int, 4>;

std::vector<Spokes> matchings(int first, int stop) {
    Spokes empty;
    empty.fill(-1);
    if (first == stop) return {empty};
    auto result = matchings(first + 1, stop);
    for (int mate = first + 1; mate < stop; ++mate) {
        auto inside = matchings(first + 1, mate);
        auto outside = matchings(mate + 1, stop);
        for (auto left : inside) {
            for (const auto& right : outside) {
                std::copy(right.begin() + mate + 1, right.begin() + stop,
                          left.begin() + mate + 1);
                left[first] = mate;
                result.push_back(left);
                left[first] = -1;
                left[mate] = first;
                result.push_back(left);
                left[mate] = -1;
            }
        }
    }
    return result;
}

int opposite(int site) {
    int owner = site / 8, slot = site % 8;
    bool moving = 2 <= slot && slot <= 5;
    return 8 * (owner ^ int(moving)) + 7 - slot;
}

// A negative result denotes an external outgoing port, numbered by -1-result.
int positive_successor(int landing) {
    int slot = landing % 8, owner = landing / 8;
    if (slot == 3 || slot == 7) return -1 - owner - (slot == 7 ? 2 : 0);
    return 16 + landing + 1;
}

Turn first_returns(const Spokes& first, const Spokes& second) {
    std::array<int, 32> next;
    for (int i = 0; i < 16; ++i) {
        next[i] = opposite(i);
        next[16 + i] = positive_successor(opposite(i));
    }
    for (int owner = 0; owner < 2; ++owner) {
        const auto& spokes = owner == 0 ? first : second;
        for (int slot = 0; slot < 8; ++slot) {
            if (spokes[slot] < 0) continue;
            int source = 8 * owner + slot;
            int target = 8 * owner + spokes[slot];
            next[source] = positive_successor(target);
            next[16 + opposite(target)] = opposite(source);
        }
    }
    Turn out;
    for (int port = 0; port < 4; ++port) {
        int state = 16 + 8 * (port % 2) + 4 * (port / 2);
        int steps = 0;
        while (state >= 0) {
            ++steps;
            assert(steps <= 32);
            state = next[state];
        }
        out[port] = -1 - state;
    }
    return out;
}

int main() {
    auto all = matchings(0, 8);
    int n = int(all.size());
    assert(n == 1961);
    std::map<Spokes, int> index;
    for (int i = 0; i < n; ++i) index.emplace(all[i], i);
    assert(int(index.size()) == n);
    std::vector<std::vector<int>> deletes(n);
    std::vector<int> size(n);
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < 8; ++j) if (all[i][j] >= 0) {
            auto sub = all[i];
            sub[j] = -1;
            deletes[i].push_back(index.at(sub));
            ++size[i];
        }
    }
    std::map<Turn, int> id;
    std::vector<Turn> names;
    std::vector<int> state(n * n);
    std::array<std::vector<int>, 9> by_size;
    for (int i = 0; i < n; ++i) for (int j = 0; j < n; ++j) {
        auto p = first_returns(all[i], all[j]);
        if (!id.count(p)) {
            id[p] = int(names.size());
            names.push_back(p);
        }
        state[i * n + j] = id.at(p);
        by_size[size[i] + size[j]].push_back(i * n + j);
    }
    assert(names.size() == 10);
    // sub[index] contains precisely the turn types of all its submatchings.
    std::vector<unsigned> sub(n * n), seen(names.size());
    for (const auto& level : by_size) for (int flat : level) {
        int i = flat / n, j = flat % n;
        unsigned mask = 1u << state[flat];
        for (int x : deletes[i]) mask |= sub[x * n + j];
        for (int y : deletes[j]) mask |= sub[i * n + y];
        sub[flat] = mask;
        seen[state[flat]] |= mask;
    }
    for (const auto& [p, i] : id) {
        for (int x : p) std::cout << x;
        std::cout << "  ";
        for (const auto& [q, j] : id) if (seen[i] & (1u << j)) {
            for (int x : q) std::cout << x;
            std::cout << ' ';
        }
        std::cout << '\n';
    }
}
