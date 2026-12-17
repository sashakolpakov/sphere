// Enumerate the commuting tree packets used by the phase-five square presentation.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
constexpr int capacity = 12;
using Map = std::array<unsigned char, capacity>;

class Census {
public:
    explicit Census(int degree) : degree_(degree) {
        pairing_.fill(degree_);
    }

    void run() {
        enumerate_pairings(degree_ % 2 != 0);
        enumerate_partitions(1, 1);
        std::cerr << degree_ << " sheets, " << trees_ << " rooted trees, "
                  << involutions_.size() << " matchings per tree, "
                  << commuting_ << " commuting packets.\n";
    }

private:
    int degree_;
    Map block_{}, pairing_{};
    std::vector<Map> involutions_;
    std::uint64_t trees_ = 0, commuting_ = 0;

    void enumerate_pairings(bool fixed_point_available) {
        int i = 0;
        while (i < degree_ && pairing_[i] < degree_) {
            ++i;
        }
        if (i == degree_) {
            if (!fixed_point_available) {
                involutions_.push_back(pairing_);
            }
            return;
        }
        if (fixed_point_available) {
            pairing_[i] = i;
            enumerate_pairings(false);
            pairing_[i] = degree_;
        }
        for (int j = i + 1; j < degree_; ++j) {
            if (pairing_[j] == degree_) {
                pairing_[i] = j;
                pairing_[j] = i;
                enumerate_pairings(fixed_point_available);
                pairing_[i] = pairing_[j] = degree_;
            }
        }
    }

    bool crosses_old_block(int pos, int name) const {
        int previous = pos - 1;
        while (block_[previous] != name) {
            --previous;
        }
        for (int inside = previous + 1; inside < pos; ++inside) {
            for (int before = 0; before < previous; ++before) {
                if (block_[inside] == block_[before]) {
                    return true;
                }
            }
        }
        return false;
    }

    void enumerate_partitions(int pos, int names) {
        if (pos == degree_) {
            visit_tree(names);
            return;
        }
        for (int name = 0; name <= names; ++name) {
            if (name < names && crosses_old_block(pos, name)) {
                continue;
            }
            block_[pos] = name;
            enumerate_partitions(pos + 1, std::max(names, name + 1));
        }
    }

    static void print_map(const Map& permutation, int degree) {
        for (int i = 0; i < degree; ++i) {
            std::cout.put(static_cast<char>('A' + permutation[i]));
        }
    }

    void visit_tree(int names) {
        ++trees_;
        Map a{}, first{}, last{};
        first.fill(degree_);
        for (int i = 0; i < degree_; ++i) {
            int name = block_[i];
            if (first[name] == degree_) {
                first[name] = i;
            } else {
                a[last[name]] = i;
            }
            last[name] = i;
        }
        for (int name = 0; name < names; ++name) {
            a[last[name]] = first[name];
        }
        Map ai{}, b{}, bi{}, u{}, v{};
        for (int i = 0; i < degree_; ++i) {
            ai[a[i]] = i;
        }
        for (int i = 0; i < degree_; ++i) {
            b[i] = ai[(i + 1) % degree_];
            bi[b[i]] = i;
        }
        for (int i = 0; i < degree_; ++i) {
            u[i] = bi[ai[b[i]]];
            v[i] = ai[b[a[i]]];
        }
        for (const Map& n : involutions_) {
            bool commutes = true;
            for (int i = 0; i < degree_; ++i) {
                // One endpoint per n-orbit suffices, since n is an involution.
                if (n[i] >= i && u[n[v[n[i]]]] != n[u[n[v[i]]]]) {
                    commutes = false;
                    break;
                }
            }
            if (commutes) {
                ++commuting_;
                print_map(a, degree_);
                std::cout.put(' ');
                print_map(n, degree_);
                std::cout.put('\n');
            }
        }
    }
};
}

int main(int argc, char** argv) {
    try {
        if (argc != 2) {
            throw std::invalid_argument("specify a copy degree from 1 through 12");
        }
        std::size_t consumed = 0;
        int degree = std::stoi(argv[1], &consumed);
        if (argv[1][consumed] != '\0' || degree < 1 || degree > capacity) {
            throw std::invalid_argument("copy degree must be from 1 through 12");
        }
        std::ios::sync_with_stdio(false);
        Census(degree).run();
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
