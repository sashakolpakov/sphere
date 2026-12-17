// Enumerate the full odd contours and test their unreduced binary braid rows.
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
constexpr int capacity = 11;
using Perm = std::array<int, capacity>;

struct Matching {
    Perm perm;
    int edges;
};

struct Counts {
    std::uint64_t full{}, forest{}, planar{};
    std::map<int, std::uint64_t> binary_ranks;
};

class Census {
public:
    explicit Census(int degree) : m(degree), sites((1U << degree) - 1) {}

    void run() {
        Perm matching{};
        enumerate_matchings(matching, sites, 0);
        enumerate_partitions(1, 1);
        for (const auto &[genus, count] : totals) {
            std::cout << m << ' ' << genus << ' ' << count.full << ' '
                      << count.forest << ' ' << count.planar;
            for (auto [rank, amount] : count.binary_ranks) {
                std::cout << ' ' << rank << '=' << amount;
            }
            std::cout << '\n';
        }
    }

private:
    const int m;
    const unsigned sites;
    Perm block{}, k{}, f{}, face{}, face_slot{};
    std::vector<Matching> matchings;
    std::vector<std::vector<int>> faces;
    std::map<int, Counts> totals;

    void enumerate_matchings(Perm &mu, unsigned available, int edges) {
        if (!available) {
            matchings.push_back({mu, edges});
            return;
        }
        const int i = std::countr_zero(available);
        available ^= 1U << i;
        mu[i] = i;
        enumerate_matchings(mu, available, edges);
        for (unsigned choices = available; choices; choices &= choices - 1) {
            const int j = std::countr_zero(choices);
            mu[i] = j;
            mu[j] = i;
            enumerate_matchings(mu, available ^ (1U << j), edges + 1);
            mu[j] = j;
        }
    }

    bool noncrossing_extension(int position, int name) const {
        int previous = position - 1;
        while (previous >= 0 && block[previous] != name) {
            --previous;
        }
        if (previous < 0) {
            return true;
        }
        unsigned before = 0, middle = 0;
        for (int i = 0; i < previous; ++i) {
            before |= 1U << block[i];
        }
        for (int i = previous + 1; i < position; ++i) {
            middle |= 1U << block[i];
        }
        return !(before & middle);
    }

    void enumerate_partitions(int position, int names) {
        if (position == m) {
            examine_partition(names);
            return;
        }
        for (int name = 0; name <= names; ++name) {
            if (noncrossing_extension(position, name)) {
                block[position] = name;
                enumerate_partitions(position + 1, names + (name == names));
            }
        }
    }

    void examine_partition(int names) {
        Perm first{}, last{};
        first.fill(-1);
        for (int i = 0; i < m; ++i) {
            const int name = block[i];
            if (first[name] == -1) {
                first[name] = i;
            } else {
                k[last[name]] = i;
            }
            last[name] = i;
        }
        for (int name = 0; name < names; ++name) {
            k[last[name]] = first[name];
        }
        for (int i = 0; i < m; ++i) {
            f[i] = k[(i + m - 1) % m];
        }
        faces.clear();
        unsigned unseen = sites;
        while (unseen) {
            const int start = std::countr_zero(unseen);
            std::vector<int> member;
            int j = start;
            do {
                face[j] = static_cast<int>(faces.size());
                face_slot[j] = static_cast<int>(member.size());
                member.push_back(j);
                unseen ^= 1U << j;
                j = f[j];
            } while (j != start);
            faces.push_back(member);
        }
        if (names + static_cast<int>(faces.size()) != m + 1) {
            throw std::logic_error("noncrossing permutation Euler count");
        }
        for (const auto &[mu, edges] : matchings) {
            const int excess = edges + 1 - static_cast<int>(faces.size());
            if (excess > 0 && excess % 2 == 0) {
                examine_matching(mu, excess / 2);
            }
        }
    }

    bool has_required_forest(const Perm &mu) const {
        Perm parent{}, legs{};
        std::iota(parent.begin(), parent.end(), 0);
        auto root = [&](int i) {
            while (parent[i] != i) {
                parent[i] = parent[parent[i]];
                i = parent[i];
            }
            return i;
        };
        for (int i = 0; i < m; ++i) {
            if (i < mu[i]) {
                const int a = root(block[i]), b = root(block[mu[i]]);
                if (a == b) {
                    return false;
                }
                parent[a] = b;
            }
        }
        for (int i = 0; i < m; ++i) {
            if (i == mu[i] && ++legs[root(block[i])] > 1) {
                return false;
            }
        }
        return true;
    }

    bool planar_chords(const Perm &nu) const {
        for (const auto &members : faces) {
            std::vector<int> stack;
            for (int site : members) {
                const int target = nu[site];
                if (face[site] != face[target]) {
                    return false;
                }
                if (face_slot[site] < face_slot[target]) {
                    stack.push_back(target);
                } else if (site != target) {
                    if (stack.empty() || stack.back() != site) {
                        return false;
                    }
                    stack.pop_back();
                }
            }
        }
        return true;
    }

    int native_binary_rank(const Perm &pi) const {
        Perm pi_inverse{};
        for (int i = 0; i < m; ++i) {
            pi_inverse[pi[i]] = i;
        }
        std::array<unsigned, capacity> pivots{};
        int independent = 0;
        for (int i = 0; i < m; ++i) {
            const int previous = pi_inverse[i];
            unsigned row = (1U << ((pi[i] + 1) % m)) ^ (1U << i) ^
                           (1U << k[previous]) ^ (1U << previous);
            while (row) {
                const int pivot = std::bit_width(row) - 1;
                if (!pivots[pivot]) {
                    pivots[pivot] = row;
                    ++independent;
                    break;
                }
                row ^= pivots[pivot];
            }
        }
        return m - independent;
    }

    void examine_matching(const Perm &mu, int genus) {
        Perm contour{}, tau{}, pi{}, nu{};
        int length = 0, j = 0;
        do {
            contour[length++] = j;
            j = mu[f[j]];
        } while (j != 0);
        if (length < m) {
            return;
        }
        Counts &count = totals[genus];
        ++count.full;
        if (!has_required_forest(mu)) {
            return;
        }
        ++count.forest;
        for (int i = 0; i < m; ++i) {
            tau[contour[i]] = contour[(i + (m + 1) / 2) % m];
        }
        for (int i = 0; i < m; ++i) {
            const int image = tau[(i + 1) % m];
            pi[i] = (image + m - 1) % m;
            nu[image] = tau[(mu[i] + 1) % m];
        }
        if (!planar_chords(nu)) {
            return;
        }
        ++count.planar;
        const int rank = native_binary_rank(pi);
        if (rank < genus + 1) {
            throw std::logic_error("native rank below the isotropic bound");
        }
        ++count.binary_ranks[rank];
    }
};
} // namespace

int main(int argc, char **argv) {
    if (argc != 2) {
        std::cerr << "Pass an odd degree from 1 through 11.\n";
        return 1;
    }
    const int degree = std::stoi(argv[1]);
    if (degree < 1 || degree > capacity || degree % 2 == 0) {
        std::cerr << "Pass an odd degree from 1 through 11.\n";
        return 1;
    }
    Census(degree).run();
}
