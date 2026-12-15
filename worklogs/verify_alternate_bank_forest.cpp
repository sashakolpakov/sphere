// Compile with c++ -O3 -std=c++17. Run with no arguments to check all five sizes.
#include <algorithm>
#include <array>
#include <iostream>
#include <numeric>
#include <vector>

namespace {

constexpr int max_sites = 10;
constexpr int max_ports = 2 * max_sites;
using Matching = std::vector<int>;
using Catalog = std::array<std::vector<Matching>, max_sites + 1>;

// In a noncrossing perfect matching the partner of the first port separates
// two even intervals. The table is indexed by the number of pairs.
Catalog noncrossing_matchings() {
    Catalog catalog;
    catalog[0].push_back({});
    for (int pairs = 1; pairs <= max_sites; ++pairs) {
        const int ports = 2 * pairs;
        for (int mate = 1; mate < ports; mate += 2) {
            for (const auto& inside : catalog[(mate - 1) / 2]) {
                for (const auto& outside : catalog[(ports - mate - 1) / 2]) {
                    Matching matching(ports);
                    matching[0] = mate;
                    matching[mate] = 0;
                    for (int i = 1; i < mate; ++i)
                        matching[i] = 1 + inside[i - 1];
                    for (int i = mate + 1; i < ports; ++i)
                        matching[i] = mate + 1 + outside[i - mate - 1];
                    catalog[pairs].push_back(matching);
                }
            }
        }
    }
    return catalog;
}

void enumerate_matchings(Matching& partner, std::vector<Matching>& output) {
    auto first = std::find(partner.begin(), partner.end(), -1);
    if (first == partner.end()) {
        output.push_back(partner);
        return;
    }
    const int i = static_cast<int>(first - partner.begin());
    for (int j = i + 1; j < static_cast<int>(partner.size()); ++j) {
        if (partner[j] != -1) continue;
        partner[i] = j;
        partner[j] = i;
        enumerate_matchings(partner, output);
        partner[i] = partner[j] = -1;
    }
}

int root(std::array<int, max_ports + 1>& parent, int i) {
    while (parent[i] != i) {
        parent[i] = parent[parent[i]];
        i = parent[i];
    }
    return i;
}

struct SelectedPorts {
    Matching across_pair;
    // One pair of endpoints per transposition. An omitted port is -1.
    std::vector<std::array<int, 2>> endpoints;
};

SelectedPorts select_ports(const Matching& partner, const std::vector<int>& first_sites,
                           int selection) {
    std::vector<int> masks(partner.size());
    for (int i : first_sites) {
        // The two matched sites retain lane 0, lane 1, or both lanes.
        masks[i] = masks[partner[i]] = 1 + selection % 3;
        selection /= 3;
    }
    std::array<int, max_ports> index;
    index.fill(-1);
    int count = 0;
    for (int i = 0; i < static_cast<int>(partner.size()); ++i)
        for (int lane = 0; lane < 2; ++lane)
            if (masks[i] & (1 << lane))
                index[2 * i + lane] = count++;

    SelectedPorts ports;
    ports.across_pair.resize(count);
    for (int i : first_sites) {
        ports.endpoints.push_back({index[2 * i], index[2 * i + 1]});
        for (int lane = 0; lane < 2; ++lane) {
            int a = index[2 * i + lane], b = index[2 * partner[i] + lane];
            if (a < 0) continue;
            ports.across_pair[a] = b;
            ports.across_pair[b] = a;
        }
    }
    return ports;
}

bool gives_forest(const SelectedPorts& ports, const Matching& noncrossing) {
    std::array<int, max_ports> component{};
    int count = 0;
    for (int i = 0; i < static_cast<int>(noncrossing.size()); ++i) {
        if (component[i] != 0) continue;
        ++count;
        int p = i;
        do {
            int q = ports.across_pair[p];
            component[p] = component[q] = count;
            p = noncrossing[q];
        } while (p != i);
    }

    // Contract each alternating circuit, reserve vertex 0 for every omitted
    // endpoint, and add one edge per site pair. Loops and parallel edges count.
    if (count < static_cast<int>(ports.endpoints.size())) return false;
    std::array<int, max_ports + 1> parent;
    std::iota(parent.begin(), parent.begin() + count + 1, 0);
    for (const auto& edge : ports.endpoints) {
        int a = root(parent, edge[0] < 0 ? 0 : component[edge[0]]);
        int b = root(parent, edge[1] < 0 ? 0 : component[edge[1]]);
        if (a == b) return false;
        parent[a] = b;
    }
    return true;
}

bool admits_forest(const Matching& partner, const Catalog& catalog) {
    std::vector<int> first_sites;
    int choices = 1;
    for (int i = 0; i < static_cast<int>(partner.size()); ++i) {
        if (i < partner[i]) {
            first_sites.push_back(i);
            choices *= 3;
        }
    }
    for (int selection = 0; selection < choices; ++selection) {
        auto ports = select_ports(partner, first_sites, selection);
        for (const auto& matching : catalog[ports.across_pair.size() / 2])
            if (gives_forest(ports, matching)) return true;
    }
    return false;
}

} // namespace

int main() {
    const auto catalog = noncrossing_matchings();
    constexpr int expected_pass[] = {1, 3, 15, 95, 673};
    int expected_total = 1;
    for (int sites = 2; sites <= max_sites; sites += 2) {
        Matching partner(sites, -1);
        std::vector<Matching> matchings;
        enumerate_matchings(partner, matchings);
        int passes = 0;
        for (const auto& matching : matchings)
            if (admits_forest(matching, catalog)) ++passes;
        expected_total *= sites - 1;
        std::cout << "b=" << sites << ": " << passes << " of " << matchings.size() << std::endl;
        if (passes != expected_pass[sites / 2 - 1] ||
            static_cast<int>(matchings.size()) != expected_total) {
            std::cerr << "Census disagrees with the expected counts.\n";
            return 1;
        }
    }
}
