// c++ -std=c++20 -O3 verify_alternate_bank_partitions.cpp -o verify_partitions
// Default: census at each even size through 10. Pass 12 to include size 12.
#include <algorithm>
#include <array>
#include <bit>
#include <charconv>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string_view>
#include <vector>

namespace {
constexpr int max_columns = 12;
constexpr int max_ports = 2 * max_columns;
using Ports = std::array<int, max_ports>;
using Matching = std::vector<int>;

// Return the graph root after contracting the Q edges seen so far.
int root(Ports& parent, int i) {
    while (parent[i] != i) {
        parent[i] = parent[parent[i]];
        i = parent[i];
    }
    return i;
}

struct Instance {
    int columns;
    Ports other_port{};
    Ports variable{};

    explicit Instance(const Matching& f) : columns(static_cast<int>(f.size())) {
        int next_variable = 0;
        for (int i = 0; i < columns; ++i) {
            if (i > f[i]) continue;
            for (int lane = 0; lane < 2; ++lane) {
                const int a = 2 * i + lane, b = 2 * f[i] + lane;
                other_port[a] = b;
                other_port[b] = a;
                variable[a] = variable[b] = next_variable;
            }
            ++next_variable;
        }
    }
};

// P is a partition of the first 'length' ports, with each block in circle order.
// Restrict Q to complete exchanges on that prefix, fixing unmatched endpoints.
bool feasible_prefix(const Instance& input, const Ports& block, int length, int blocks) {
    Ports parent, restricted_q, prev, first, last;
    std::iota(parent.begin(), parent.begin() + blocks, 0);
    std::fill(first.begin(), first.begin() + blocks, -1);
    std::array<std::uint64_t, max_ports + max_columns / 2> basis{};
    int components = blocks, exchanges = 0, rank = 0;
    const int variables = input.columns / 2;

    for (int i = 0; i < length; ++i) {
        const int a = block[i], j = input.other_port[i];
        if (first[a] == -1) first[a] = i;
        else prev[i] = last[a];
        last[a] = i;
        restricted_q[i] = (j < length ? j : i);
        if (j >= i) continue;
        ++exchanges;
        const int b = block[j], x = root(parent, a), y = root(parent, b);
        if (x != y) {
            parent[x] = y;
            --components;
        }
        std::uint64_t row = (std::uint64_t{1} << input.variable[i])
                           ^ (std::uint64_t{1} << (variables + a))
                           ^ (std::uint64_t{1} << (variables + b));
        while (row) {
            const int pivot = std::countr_zero(row);
            if (basis[pivot] == 0) {
                basis[pivot] = row;
                ++rank;
                break;
            }
            row ^= basis[pivot];
        }
    }

    // Adding blocks and Q edges cannot decrease blocks - components. Each
    // unseen exchange supplies at most one more independent equation. At
    // full length this inequality is precisely the required full-rank test.
    if (variables + blocks - components > rank + input.columns - exchanges) return false;

    for (int a = 0; a < blocks; ++a) prev[first[a]] = last[a];
    std::uint32_t seen = 0;
    int faces = 0;
    for (int i = 0; i < length; ++i) {
        if (seen & (std::uint32_t{1} << i)) continue;
        ++faces;
        int j = i;
        do {
            seen |= std::uint32_t{1} << j;
            j = restricted_q[prev[j]];
        } while (j != i);
    }
    // Deleting ports gives a submap of a planar fresh map. An exchange
    // with just one endpoint in the prefix is a leaf in its bipartite map.
    return blocks - exchanges + faces == 2 * components;
}

// Read a noncrossing partition in circular order, starting at 0. Returning
// to an existing block permanently closes every open block nested after it.
bool search(const Instance& input, int length, int blocks, Ports open, int depth,
            Ports& block, std::uint64_t& nodes, std::uint64_t limit) {
    if (limit && nodes >= limit) return false;
    ++nodes;
    if (length >= 7 && !feasible_prefix(input, block, length, blocks)) return false;
    if (length == 2 * input.columns)
        return length >= 7 || feasible_prefix(input, block, length, blocks);
    for (int k = 0; k < depth; ++k) {
        block[length] = open[k];
        if (search(input, length + 1, blocks, open, k + 1, block, nodes, limit)) return true;
    }
    block[length] = blocks;
    open[depth] = blocks;
    return search(input, length + 1, blocks + 1, open, depth + 1, block, nodes, limit);
}

// Recheck transported witnesses without relying on prefix-search state.
bool verify_witness(const Matching& f, const Ports& labels) {
    const int n = 2 * static_cast<int>(f.size());
    Ports names, positions, open, block;
    names.fill(-1);
    int depth = 0, blocks = 0;
    for (int i = 0; i < n; ++i) {
        int& name = names[labels[i]];
        if (name < 0) {
            name = blocks++;
            positions[name] = depth;
            open[depth++] = name;
        } else {
            const int k = positions[name];
            if (k >= depth || open[k] != name) return false;
            depth = k + 1;
        }
        block[i] = name;
    }
    return feasible_prefix(Instance(f), block, n, blocks);
}

void enumerate_matchings(Matching& f, std::vector<Matching>& output) {
    const auto first = std::find(f.begin(), f.end(), -1);
    if (first == f.end()) {
        output.push_back(f);
        return;
    }
    const int i = static_cast<int>(first - f.begin());
    for (int j = i + 1; j < static_cast<int>(f.size()); ++j) {
        if (f[j] != -1) continue;
        f[i] = j;
        f[j] = i;
        enumerate_matchings(f, output);
        f[i] = f[j] = -1;
    }
}

void record_orbit(const Matching& f, const Ports* witness, std::set<Matching>& orbit) {
    const int b = static_cast<int>(f.size());
    for (int sign : {1, -1}) {
        for (int shift = 0; shift < b; ++shift) {
            auto image = [&](int i) { return (shift + b + sign * i) % b; };
            Matching g(b);
            Ports moved{};
            for (int i = 0; i < b; ++i) {
                g[image(i)] = image(f[i]);
                for (int lane = 0; lane < 2; ++lane) {
                    // Reflection of the doubled circle also swaps its two lanes.
                    if (witness)
                        moved[2 * image(i) + (sign == 1 ? lane : 1 - lane)] = (*witness)[2 * i + lane];
                }
            }
            if (witness && !verify_witness(g, moved))
                throw std::runtime_error("Invalid transported witness");
            orbit.insert(g);
        }
    }
}

// Bounded passes only change the order of search. If all are inconclusive
// the last pass has no limit and settles the orbit exactly.
void classify(const Matching& f, std::set<Matching>& verified, std::set<Matching>& impossible) {
    const int b = static_cast<int>(f.size());
    std::vector<Matching> orders;
    for (int sign : {1, -1}) {
        for (int shift = 0; shift < b; ++shift) {
            Matching rotated(b);
            for (int i = 0; i < b; ++i)
                rotated[(shift + b + sign * i) % b] = (shift + b + sign * f[i]) % b;
            if (std::find(orders.begin(), orders.end(), rotated) == orders.end())
                orders.push_back(rotated);
        }
    }
    auto first_return = [](const Matching& p) {
        int i = 0;
        while (i < static_cast<int>(p.size()) && p[i] > i) ++i;
        return i;
    };
    std::stable_sort(orders.begin(), orders.end(), [&](const auto& x, const auto& y) {
        return first_return(x) > first_return(y);
    });
    for (std::uint64_t limit : {20000, 1800000, 0}) {
        for (const auto& order : orders) {
            Ports witness{};
            std::uint64_t nodes = 0;
            if (search(Instance(order), 0, 0, {}, 0, witness, nodes, limit)) {
                record_orbit(order, &witness, verified);
                return;
            }
            if (!limit || nodes < limit) {
                record_orbit(order, nullptr, impossible);
                return;
            }
        }
    }
}

bool census(int b) {
    const auto start = std::chrono::steady_clock::now();
    Matching f(b, -1);
    std::vector<Matching> inputs;
    enumerate_matchings(f, inputs);
    std::set<Matching> verified, impossible;
    for (const auto& matching : inputs) {
        if (verified.contains(matching) || impossible.contains(matching)) continue;
        classify(matching, verified, impossible);
    }
    const std::chrono::duration<double> elapsed = std::chrono::steady_clock::now() - start;
    std::cout << "b=" << b << ": " << verified.size() << " of " << inputs.size()
              << " have witnesses, " << impossible.size() << " exhaustive misses in "
              << elapsed.count() << " seconds" << std::endl;
    int expected = 1;
    for (int count = 1; count < b; count += 2) expected *= count;
    return static_cast<int>(inputs.size()) == expected &&
           verified.size() + impossible.size() == inputs.size() &&
           impossible.empty();
}
} // namespace

int main(int argc, char** argv) {
    int limit = 10;
    if (argc > 1) {
        std::string_view arg = argv[1];
        auto [end, error] = std::from_chars(arg.data(), arg.data() + arg.size(), limit);
        if (argc != 2 || error != std::errc{} || end != arg.data() + arg.size() ||
            limit < 2 || limit > max_columns || limit % 2 != 0) {
            std::cerr << "Usage: verify_partitions [even maximum from 2 to 12]\n";
            return 2;
        }
    }
    for (int b = 2; b <= limit; b += 2)
        if (!census(b)) return 1;
}
