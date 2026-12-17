// Compile with c++ -std=c++17 -O3. Each input line gives d, u, s. Output is JSON Lines.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <sstream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using Darts = std::array<int, 24>;
using Word = std::vector<int>;
using Presentation = std::vector<Word>;

class Components {
public:
    Components() {
        for (int i = 0; i < 24; ++i) parent_[i] = i;
    }
    int root(int i) {
        while (parent_[i] != i) {
            parent_[i] = parent_[parent_[i]];
            i = parent_[i];
        }
        return i;
    }
    bool join(int i, int j) {
        i = root(i);
        j = root(j);
        if (i == j) return false;
        parent_[i] = j;
        return true;
    }
private:
    Darts parent_{};
};

Word canonical_relator(const Word& reduced) {
    int first = 0, end = static_cast<int>(reduced.size());
    while (end - first >= 2 && reduced[first] == -reduced[end - 1]) {
        ++first;
        --end;
    }
    const int n = end - first;
    Word best(reduced.begin() + first, reduced.begin() + end);
    for (int direction : {-1, 1}) {
        for (int start = 0; start < n; ++start) {
            auto letter = [&](int offset) {
                return direction * reduced[first + (start + n + direction * offset) % n];
            };
            int mismatch = 0;
            while (mismatch < n && letter(mismatch) == best[mismatch]) ++mismatch;
            if (mismatch < n && letter(mismatch) < best[mismatch]) {
                for (int i = mismatch; i < n; ++i) best[i] = letter(i);
            }
        }
    }
    return best;
}

struct Bucket {
    std::uint64_t count = 0;
    Darts representative{};
};

template<class Range>
void print_ints(const Range& values, int size) {
    std::cout << '[';
    for (int i = 0; i < size; ++i) {
        if (i) std::cout << ',';
        std::cout << values[i];
    }
    std::cout << ']';
}

class Census {
public:
    Census(int d, const Darts& u, const Darts& s) : d_(d), s_(s) {
        for (int i = 0; i < d; ++i) {
            if (u[i] < 0 || u[i] >= d || s[i] < 0 || s[i] >= d)
                throw std::runtime_error("dart outside the input range");
        }
        Darts seen{};
        for (int i = 0; i < d; ++i) {
            if (s[i] == i || s[s[i]] != i) throw std::runtime_error("s is not a perfect matching");
            if (u[i] == i || u[u[u[i]]] != i) throw std::runtime_error("u does not have only 3-cycles");
            if (!seen[i]) {
                faces_.push_back({i, u[i], u[u[i]]});
                seen[i] = seen[u[i]] = seen[u[u[i]]] = 1;
            }
            components_.join(i, s[i]);
            components_.join(i, u[i]);
        }
        int vertices = 0;
        for (int i = 0; i < d; ++i) vertices += (components_.root(i) == i);
        rank_ = d / 6 - vertices + 1;
    }

    void run(int map_id) {
        pair_faces((1u << faces_.size()) - 1);
        std::uint64_t grouped = 0;
        for (const auto& [rows, bucket] : presentations_) {
            grouped += bucket.count;
            std::cout << "{\"map\":" << map_id << ",\"rank\":" << rank_ << ",\"relators\":[";
            for (std::size_t i = 0; i < rows.size(); ++i) {
                if (i) std::cout << ',';
                print_ints(rows[i], static_cast<int>(rows[i].size()));
            }
            std::cout << "],\"multiplicity\":" << bucket.count << ",\"v\":";
            print_ints(bucket.representative, d_);
            std::cout << "}\n";
        }
        if (grouped + positive_binary_rank_ != connected_)
            throw std::logic_error("connected census count did not partition");
        std::cout << "{\"map\":" << map_id << ",\"done\":true,\"enumerated\":" << enumerated_
                  << ",\"connected\":" << connected_ << ",\"positive_binary_rank\":" << positive_binary_rank_
                  << ",\"presentations\":" << presentations_.size() << "}\n" << std::flush;
    }

private:
    void pair_faces(unsigned available) {
        if (!available) {
            assign_tree();
            return;
        }
        int i = 0;
        while (!(available & (1u << i))) ++i;
        available ^= 1u << i;
        for (int j = i+1; j < static_cast<int>(faces_.size()); ++j) {
            if (!(available & (1u << j))) continue;
            pairs_.emplace_back(i, j);
            pair_faces(available ^ (1u << j));
            pairs_.pop_back();
        }
    }

    void assign_tree() {
        Components spanning = components_;
        int generators = 0, phases = 1;
        for (auto [i, j] : pairs_) {
            const int a = spanning.join(faces_[i][0], faces_[j][0]) ? 0 : ++generators;
            for (int x : faces_[i]) letter_[x] = a;
            for (int x : faces_[j]) letter_[x] = -a;
            phases *= 3;
        }
        enumerated_ += phases;
        if (generators != rank_) return;
        connected_ += phases;
        assign_phases(0);
    }

    void assign_phases(std::size_t index) {
        if (index == pairs_.size()) {
            record();
            return;
        }
        const auto [i, j] = pairs_[index];
        for (int phase = 0; phase < 3; ++phase) {
            for (int k = 0; k < 3; ++k) {
                const int x = faces_[i][k], y = faces_[j][(phase + 3-k) % 3];
                v_[x] = y;
                v_[y] = x;
            }
            assign_phases(index+1);
        }
    }

    void record() {
        std::array<unsigned, 4> basis{};
        std::array<Word, 12> raw;
        int independent = 0, circuits = 0;
        unsigned visited = 0;
        for (int start = 0; start < d_; ++start) {
            if (visited & (1u << start)) continue;
            Word& word = raw[circuits++];
            int x = start;
            unsigned parity = 0;
            do {
                const int y = v_[x], a = letter_[x];
                visited |= (1u << x) | (1u << y);
                if (a) {
                    parity ^= 1u << (std::abs(a)-1);
                    if (!word.empty() && word.back() == -a) word.pop_back();
                    else word.push_back(a);
                }
                x = s_[y];
            } while (x != start);
            for (int bit = rank_-1; bit >= 0 && parity; --bit) {
                if (!(parity & (1u << bit))) continue;
                if (basis[bit]) parity ^= basis[bit];
                else {
                    basis[bit] = parity;
                    ++independent;
                    break;
                }
            }
        }
        if (independent != rank_) {
            ++positive_binary_rank_;
            return;
        }
        Presentation rows;
        for (int i = 0; i < circuits; ++i) {
            auto canonical = canonical_relator(raw[i]);
            if (!canonical.empty()) rows.push_back(std::move(canonical));
        }
        std::sort(rows.begin(), rows.end());
        rows.erase(std::unique(rows.begin(), rows.end()), rows.end());
        auto& bucket = presentations_[std::move(rows)];
        if (bucket.count++ == 0) bucket.representative = v_;
    }

    int d_, rank_;
    Darts s_, v_{}, letter_{};
    Components components_;
    std::vector<std::array<int, 3>> faces_;
    std::vector<std::pair<int, int>> pairs_;
    std::map<Presentation, Bucket> presentations_;
    std::uint64_t enumerated_ = 0, connected_ = 0, positive_binary_rank_ = 0;
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::string line;
    int map_id = 0;
    try {
        while (std::getline(std::cin, line)) {
            std::istringstream in(line);
            in >> std::ws;
            if (in.eof()) continue;
            int d;
            if (!(in >> d) || (d != 12 && d != 24)) throw std::runtime_error("expected 12 or 24 darts");
            Darts u{}, s{};
            for (Darts* row : {&u, &s})
                for (int i = 0; i < d; ++i)
                    if (!(in >> (*row)[i])) throw std::runtime_error("missing input dart");
            in >> std::ws;
            if (!in.eof()) throw std::runtime_error("extra input after s");
            Census(d, u, s).run(map_id++);
        }
    } catch (const std::exception& error) {
        std::cerr << "input map " << map_id << ": " << error.what() << '\n';
        return 1;
    }
}
