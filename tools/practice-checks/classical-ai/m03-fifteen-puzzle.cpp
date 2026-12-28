// AI-01 M03 — the 15-puzzle under three heuristics.
//
//   g++ -O2 -fopenmp -std=c++17 -o /tmp/m03 m03-fifteen-puzzle.cpp && /tmp/m03
//
// Checks the practice's finish line: over twenty random boards, IDA* with disjoint
// 6-6-3 pattern databases expands at least ten times fewer nodes than IDA* with
// Manhattan distance. Also prints what the page used to claim and what is false: a
// single 6-tile database is weaker than Manhattan on average, whichever way its
// moves are counted. Takes about twenty seconds on
// four cores and 600 MB.
//
// Runs that pass NODE_CAP are counted at the cap, so every ratio printed is a lower bound.
#include <algorithm>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <deque>
#include <numeric>
#include <random>
#include <vector>
using std::vector;

static const long long NODE_CAP = 60'000'000;
static const int BOARDS = 20, FOUND = -1, CAPPED = -2;
static int neighbours[16][4], degree[16];

// A pattern database: exact cost of putting `tiles` home, ignoring every other tile.
// additive=true counts only moves of the pattern's own tiles, which is what lets
// databases over disjoint tile sets be summed and stay admissible.
struct PatternDB {
  vector<int> tiles; bool additive;
  vector<uint8_t> cost;                       // indexed by tile positions, then blank if not additive
  PatternDB(vector<int> t, bool add) : tiles(std::move(t)), additive(add) {
    const int k = tiles.size();
    const size_t patterns = size_t(1) << (4 * k);
    vector<uint8_t> dist(patterns * 16, 255);
    long long goal = 0;
    for (int i = 0; i < k; i++) goal |= (long long)tiles[i] << (4 * i);
    std::deque<long long> queue{goal * 16};   // the goal has the blank at square 0
    dist[goal * 16] = 0;
    while (!queue.empty()) {                  // 0-1 breadth-first search backwards from the goal
      const long long state = queue.front(); queue.pop_front();
      const int blank = state & 15; const long long pattern = state >> 4;
      for (int j = 0; j < degree[blank]; j++) {
        const int to = neighbours[blank][j];
        long long next = pattern; int step = additive ? 0 : 1;
        for (int i = 0; i < k; i++)
          if (((pattern >> (4 * i)) & 15) == to) {
            next = (pattern & ~(15ll << (4 * i))) | ((long long)blank << (4 * i)); step = 1; break;
          }
        const long long y = next * 16 + to; const int c = dist[state] + step;
        if (dist[y] > c) { dist[y] = c; if (step) queue.push_back(y); else queue.push_front(y); }
      }
    }
    if (!additive) { cost.swap(dist); return; }
    cost.assign(patterns, 255);               // the additive cost is the minimum over blank positions
    for (size_t p = 0; p < patterns; p++) cost[p] = *std::min_element(&dist[p * 16], &dist[p * 16] + 16);
  }
  int operator()(const int* where, int blank) const {
    size_t p = 0;
    for (size_t i = 0; i < tiles.size(); i++) p |= size_t(where[tiles[i]]) << (4 * i);
    return additive ? cost[p] : cost[p * 16 + blank];
  }
};

static int manhattan(const int* where) {
  int sum = 0;
  for (int t = 1; t < 16; t++) sum += abs(where[t] / 4 - t / 4) + abs(where[t] % 4 - t % 4);
  return sum;
}

template <class H> struct IDA {
  const H& h; long long nodes = 0;
  int dfs(int* board, int* where, int blank, int g, int bound, int previous) {
    const int f = g + h(where, blank);
    if (f > bound) return f;
    if (manhattan(where) == 0) return FOUND;
    if (++nodes > NODE_CAP) return CAPPED;
    int next = 1 << 20;
    for (int j = 0; j < degree[blank]; j++) {
      const int from = neighbours[blank][j];
      if (from == previous) continue;
      const int tile = board[from];
      board[blank] = tile; board[from] = 0; where[tile] = blank;
      const int r = dfs(board, where, from, g + 1, bound, blank);
      board[from] = tile; board[blank] = 0; where[tile] = from;
      if (r < 0) return r;
      next = std::min(next, r);
    }
    return next;
  }
};

template <class H> double mean_nodes(const vector<vector<int>>& boards, const H& h, const char* name) {
  double total = 0; int capped = 0;
  #pragma omp parallel for reduction(+ : total, capped) schedule(dynamic)
  for (int b = 0; b < BOARDS; b++) {
    int board[16], where[16], blank = 0;
    for (int i = 0; i < 16; i++) { board[i] = boards[b][i]; where[board[i]] = i; if (!board[i]) blank = i; }
    IDA<H> search{h}; int bound = h(where, blank), r;
    while ((r = search.dfs(board, where, blank, 0, bound, -1)) >= 0) bound = r;
    capped += r == CAPPED; total += search.nodes;
  }
  printf("%-34s mean nodes %s%.0f  (%d of %d boards hit the cap)\n", name, capped ? ">= " : "", total / BOARDS, capped, BOARDS);
  return total / BOARDS;
}

int main() {
  for (int i = 0; i < 16; i++) {
    if (i / 4 > 0) neighbours[i][degree[i]++] = i - 4;
    if (i / 4 < 3) neighbours[i][degree[i]++] = i + 4;
    if (i % 4 > 0) neighbours[i][degree[i]++] = i - 1;
    if (i % 4 < 3) neighbours[i][degree[i]++] = i + 1;
  }
  const PatternDB a({1, 2, 3, 5, 6, 7}, true), a_all({1, 2, 3, 5, 6, 7}, false), b({9, 10, 11, 13, 14, 15}, true), c({4, 8, 12}, true);
  std::mt19937 rng(7); vector<vector<int>> boards;
  while (boards.size() < 1000) {              // random boards, keeping the solvable half
    vector<int> x(16); std::iota(x.begin(), x.end(), 0); std::shuffle(x.begin(), x.end(), rng);
    int inversions = 0, blank = 0;
    for (int i = 0; i < 16; i++) { if (!x[i]) blank = i; for (int j = i + 1; j < 16; j++) inversions += x[i] && x[j] && x[i] > x[j]; }
    if ((inversions + blank / 4) % 2 == 0) boards.push_back(x);
  }
  const auto h_manhattan = [](const int* w, int) { return manhattan(w); };
  const auto h_disjoint = [&](const int* w, int k) { return a(w, k) + b(w, k) + c(w, k); };
  double mean[4] = {};
  for (auto& x : boards) {
    int where[16], blank = 0;
    for (int i = 0; i < 16; i++) { where[x[i]] = i; if (!x[i]) blank = i; }
    mean[0] += manhattan(where); mean[1] += a(where, blank); mean[2] += a_all(where, blank); mean[3] += h_disjoint(where, blank);
  }
  printf("mean h over 1,000 boards: Manhattan %.1f, one 6-tile PDB %.1f (own moves) or %.1f (all moves), disjoint 6-6-3 %.1f\n",
         mean[0] / 1000, mean[1] / 1000, mean[2] / 1000, mean[3] / 1000);
  const double slow = mean_nodes(boards, h_manhattan, "Manhattan"), fast = mean_nodes(boards, h_disjoint, "disjoint 6-6-3 PDBs");
  printf("ratio %.0fx or more\n", slow / fast);
  const bool ok = slow >= 10 * fast && mean[2] < mean[0];
  puts(ok ? "PASS" : "FAIL");
  return !ok;
}
