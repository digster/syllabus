// AI-01 M07 — how much deeper alpha-beta searches Connect Four than plain minimax.
//
//   g++ -O2 -std=c++17 -o /tmp/m07 m07-connect-four.cpp && /tmp/m07
//
// Checks the practice's finish line: with the same node budget, alpha-beta with
// iterative deepening, centre-first ordering and a transposition table completes at
// least four more plies than plain minimax. Budgets stand in for one second in a
// slow language (50,000 nodes) and a fast one (5 million).
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <random>
#include <unordered_map>
#include <vector>
using Board = uint64_t;                       // 7 columns of 7 bits; the top bit of each stays empty
struct Position { Board mine = 0, all = 0; int moves = 0; };
static const int ORDER[7] = {3, 2, 4, 1, 5, 0, 6};
static bool won(Board b) {
  for (int s : {1, 6, 7, 8}) { Board m = b & (b >> s); if (m & (m >> (2 * s))) return true; }
  return false;
}
static bool legal(const Position& p, int c) { return !(p.all >> (c * 7 + 5) & 1); }
static Position play(const Position& p, int c) {
  const Board all = p.all | (p.all + (Board(1) << (c * 7)));
  return {p.mine ^ p.all, all, p.moves + 1};  // `mine` always belongs to the side to move
}
static int evaluate(const Position& p) {      // discs in the centre columns, a cheap stand-in for a real evaluation
  const Board centre = Board(63) << 21 | Board(63) << 14 | Board(63) << 28;
  return __builtin_popcountll(p.mine & centre) - __builtin_popcountll((p.mine ^ p.all) & centre);
}
static long long nodes, budget;
struct Entry { int depth, value, bound; };
static std::unordered_map<uint64_t, Entry> table;

static int minimax(const Position& p, int depth) {
  if (++nodes > budget) return 0;
  if (won(p.mine ^ p.all)) return -1000 + p.moves;
  if (p.moves == 42) return 0;
  if (!depth) return evaluate(p);
  int best = -9999;
  for (int c : ORDER) if (legal(p, c)) best = std::max(best, -minimax(play(p, c), depth - 1));
  return best;
}
static int alphabeta(const Position& p, int depth, int alpha, int beta) {
  if (++nodes > budget) return 0;
  if (won(p.mine ^ p.all)) return -1000 + p.moves;
  if (p.moves == 42) return 0;
  if (!depth) return evaluate(p);
  const uint64_t key = p.mine + p.all;
  const auto hit = table.find(key);
  if (hit != table.end() && hit->second.depth == depth) {
    const Entry& e = hit->second;
    if (e.bound == 0 || (e.bound > 0 && e.value >= beta) || (e.bound < 0 && e.value <= alpha)) return e.value;
  }
  const int alpha0 = alpha; int best = -9999;
  for (int c : ORDER) if (legal(p, c)) {
    best = std::max(best, -alphabeta(play(p, c), depth - 1, -beta, -alpha));
    alpha = std::max(alpha, best);
    if (alpha >= beta) break;
  }
  if (nodes <= budget) table[key] = {depth, best, best <= alpha0 ? -1 : best >= beta ? 1 : 0};
  return best;
}
int main() {
  std::mt19937 rng(1); std::vector<Position> positions{Position{}};
  while (positions.size() < 20) {             // the empty board, then random openings nobody has won yet
    Position p; const int plies = 2 + rng() % 9;
    for (int i = 0; i < plies && !won(p.mine ^ p.all); i++) { int c; do c = rng() % 7; while (!legal(p, c)); p = play(p, c); }
    if (!won(p.mine ^ p.all)) positions.push_back(p);
  }
  bool ok = true;
  for (long long b : {50'000ll, 5'000'000ll}) {
    budget = b; std::vector<int> gain; double sum[2] = {};
    for (auto& p : positions) {
      int depth[2] = {};
      for (int ab = 0; ab < 2; ab++) {
        nodes = 0; table.clear();
        for (int d = 1; d <= 42 - p.moves; d++) { ab ? alphabeta(p, d, -9999, 9999) : minimax(p, d); if (nodes > budget) break; depth[ab] = d; }
        sum[ab] += depth[ab];
      }
      gain.push_back(depth[1] - depth[0]);
    }
    std::sort(gain.begin(), gain.end());
    printf("%lld nodes: minimax %.1f plies, alpha-beta %.1f, gain min %d median %d\n", b, sum[0] / positions.size(), sum[1] / positions.size(), gain[0], gain[gain.size() / 2]);
    ok &= gain[gain.size() / 2] >= 4;
  }
  puts(ok ? "PASS" : "FAIL");
  return !ok;
}
