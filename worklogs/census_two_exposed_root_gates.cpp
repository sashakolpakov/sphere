// Exhaustive adaptive search for two noncrossing root permutations that kill
// each generator by a one-letter relation, or leave one cyclic group of
// order one. Compile with C++17 or newer.
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <utility>
#include <vector>

struct Arc {
    int from;
    int to;
};

bool crossing(Arc first, Arc second) {
    if (first.from > first.to) std::swap(first.from, first.to);
    if (second.from > second.to) std::swap(second.from, second.to);
    return (first.from < second.from && second.from < first.to && first.to < second.to)
        || (second.from < first.from && first.from < second.to && second.to < first.to);
}

struct Choice {
    int source_block;
    int midpoint;
    int direction;
    Arc first_gate;
    Arc second_gate;
};

bool compatible(const Choice& next, const std::vector<Choice>& solution) {
    for (const Choice& old : solution) {
        if (next.midpoint == old.midpoint || crossing(next.first_gate, old.first_gate)
                || crossing(next.second_gate, old.second_gate)) return false;
    }
    return true;
}

bool certificate(const std::vector<std::vector<Choice>>& choices, std::vector<bool>& assigned,
                 std::vector<Choice>& solution, int target) {
    if (static_cast<int>(solution.size()) == target) return true;
    int next = -1;
    std::vector<Choice> candidates;
    for (int i = 0; i < static_cast<int>(choices.size()); ++i) {
        if (assigned[i]) continue;
        std::vector<Choice> allowed;
        for (const Choice& c : choices[i]) {
            if (compatible(c, solution)) allowed.push_back(c);
        }
        if (allowed.empty()) return false;
        if (next < 0 || allowed.size() < candidates.size()) {
            next = i;
            candidates = std::move(allowed);
        }
    }
    assigned[next] = true;
    for (const Choice& c : candidates) {
        solution.push_back(c);
        if (certificate(choices, assigned, solution, target)) return true;
        solution.pop_back();
    }
    assigned[next] = false;
    return false;
}

bool find_certificate(const std::vector<int>& permutation, std::vector<Choice>& solution, int omitted = -1) {
    int m = static_cast<int>(permutation.size());
    std::vector<std::vector<Choice>> choices(m);
    for (int i = 0; i < m; ++i) {
        for (int direction = 0; direction < 2; ++direction) {
            int x = i;
            int y = m + permutation[i];
            if (direction) std::swap(x, y);
            for (int u = 0; u < 2*m; ++u) {
                choices[i].push_back({i, u, direction, {2*x+1, 2*u}, {2*y+1, 2*u}});
            }
        }
    }
    std::vector<bool> assigned(m);
    if (omitted >= 0) assigned[omitted] = true;
    return certificate(choices, assigned, solution, m-(omitted >= 0));
}

std::vector<Arc> additions(const std::vector<Arc>& arcs, int sites) {
    std::vector<bool> occupied(sites);
    for (Arc ab : arcs) occupied[ab.from] = occupied[ab.to] = true;
    std::vector<Arc> result = {{-1, -1}};
    for (int a = 0; a < sites; ++a) {
        for (int b = a+1; b < sites; ++b) {
            if (occupied[a] || occupied[b]) continue;
            Arc next{a,b};
            if (std::none_of(arcs.begin(), arcs.end(),
                             [next](Arc old) { return crossing(next, old); }))
                result.push_back(next);
        }
    }
    return result;
}

std::vector<int> gate(const std::vector<Arc>& arcs, Arc extra, int blocks, int exposed) {
    std::vector<int> p(3*blocks);
    std::iota(p.begin(), p.end(), 0);
    auto lift = [exposed](int slot) { return 3*(slot/2) + (slot%2)*exposed; };
    for (Arc ab : arcs) std::swap(p[lift(ab.from)], p[lift(ab.to)]);
    if (extra.from >= 0) std::swap(p[lift(extra.from)], p[lift(extra.to)]);
    return p;
}

bool cyclic_certificate(const std::vector<int>& permutation) {
    const int m = static_cast<int>(permutation.size());
    std::vector<int> rho(6*m);
    for (int i = 0; i < m; ++i) {
        for (int s = 0; s < 3; ++s) {
            const int left = 3*i+s;
            const int right = 3*(m+permutation[i])+(s ? 3-s : 0);
            rho[left] = right;
            rho[right] = left;
        }
    }
    for (int missing = 0; missing < m; ++missing) {
        std::vector<Choice> solution;
        if (!find_certificate(permutation, solution, missing)) continue;
        std::vector<Arc> first, second;
        for (const auto& item : solution) {
            first.push_back(item.first_gate);
            second.push_back(item.second_gate);
        }
        const auto ai = additions(first, 4*m);
        const auto bi = additions(second, 4*m);
        for (Arc a : ai) {
            const auto tau = gate(first, a, 2*m, 1);
            for (Arc b : bi) {
                const auto theta = gate(second, b, 2*m, 2);
                std::vector<bool> seen(6*m);
                int divisor = 0;
                for (int i = 0; i < 6*m; ++i) {
                    if (seen[i]) continue;
                    int j = i, exponent = 0;
                    do {
                        seen[j] = true;
                        exponent += (j/3 == missing) - (j/3 == m+permutation[missing]);
                        j = rho[theta[tau[j]]];
                    } while (j != i);
                    divisor = std::gcd(divisor, std::abs(exponent));
                }
                if (divisor == 1) return true;
            }
        }
    }
    return false;
}

int main(int argc, char** argv) {
    const int last = argc > 1 ? std::atoi(argv[1]) : 7;
    for (int m = 1; m <= last; ++m) {
        std::vector<int> p(m);
        std::iota(p.begin(), p.end(), 0);
        long long tested = 0;
        long long hits = 0;
        long long cyclic_hits = 0;
        do {
            std::vector<Choice> solution;
            ++tested;
            if (find_certificate(p, solution)) {
                ++hits;
            } else if (cyclic_certificate(p)) {
                ++cyclic_hits;
            } else if (tested == hits+cyclic_hits+1) {
                std::cout << "First pairing without either certificate";
                for (int x : p) std::cout << ' ' << x;
                std::cout << '\n';
            }
        } while (std::next_permutation(p.begin(), p.end()));
        std::cout << m << " blocks, " << hits << " certificates among "
                  << tested << " permutations, plus " << cyclic_hits
                  << " cyclic certificates" << std::endl;
    }
    return 0;
}
