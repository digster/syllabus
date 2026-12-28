// AI-01 M05 — Sudoku with and without MRV and propagation.
//
//   g++ -O2 -std=c++17 -o /tmp/m05 m05-sudoku.cpp && /tmp/m05 [puzzles.txt]
//
// Checks the practice's finish line: MRV + degree + AC-3 solves hard puzzles in
// hundreds to a few thousand nodes, not tens, while row-order backtracking needs
// orders of magnitude more; adding hidden singles (the cheap half of what the
// alldifferent propagator infers) brings the count down again. The built-in puzzles
// are 17-clue or otherwise hard ones in wide circulation; pass a file with one
// 81-character puzzle per line (0 or . for blanks) to use your own.
#include <algorithm>
#include <array>
#include <cstdio>
#include <fstream>
#include <string>
#include <vector>
using Domains = std::array<int, 81>;
static int peers[81][20], units[27][9];
static long long nodes;
static const long long CAP = 20'000'000;
static bool hidden;                           // also place a value that fits only one cell of a unit

static bool single(int d) { return (d & (d - 1)) == 0; }

static bool propagate(Domains& d, std::vector<int> queue) {
  while (true) {
    while (!queue.empty()) {
      const int c = queue.back(); queue.pop_back();
      for (int p : peers[c]) if (d[p] & d[c]) {
        d[p] &= ~d[c];
        if (!d[p]) return false;
        if (single(d[p])) queue.push_back(p);
      }
    }
    if (!hidden) return true;
    for (auto& unit : units) for (int v = 1; v < 512; v <<= 1) {
      int count = 0, at = -1;
      for (int c : unit) if (d[c] & v) { count++; at = c; }
      if (!count) return false;
      if (count == 1 && !single(d[at])) { d[at] = v; queue.push_back(at); }
    }
    if (queue.empty()) return true;
  }
}

static bool informed(Domains& d) {
  nodes++;
  int best = -1, fewest = 10, most = -1;
  for (int i = 0; i < 81; i++) {
    const int n = __builtin_popcount(d[i]);
    if (n < 2) continue;
    int open = 0; for (int p : peers[i]) open += !single(d[p]);
    if (n < fewest || (n == fewest && open > most)) { best = i; fewest = n; most = open; }
  }
  if (best < 0) return true;
  for (int m = d[best]; m; m &= m - 1) {
    Domains e = d; e[best] = m & -m;
    if (propagate(e, {best}) && informed(e)) return true;
  }
  return false;
}

static int naive(Domains& a, int i) {         // 1 solved, 0 dead end, -1 gave up at the cap
  while (i < 81 && a[i]) i++;
  if (i == 81) return 1;
  for (int v = 1; v <= 9; v++) {
    if (std::any_of(peers[i], peers[i] + 20, [&](int p) { return a[p] == v; })) continue;
    if (++nodes > CAP) return -1;
    a[i] = v; if (int r = naive(a, i + 1)) return r; a[i] = 0;
  }
  return 0;
}

int main(int argc, char** argv) {
  for (int i = 0; i < 81; i++) {
    int k = 0;
    for (int j = 0; j < 81; j++)
      if (j != i && (i / 9 == j / 9 || i % 9 == j % 9 || (i / 27 == j / 27 && i % 9 / 3 == j % 9 / 3))) peers[i][k++] = j;
    units[i / 9][i % 9] = units[9 + i % 9][i / 9] = i;
    units[18 + i / 27 * 3 + i % 9 / 3][i / 9 % 3 * 3 + i % 3] = i;
  }
  std::vector<std::string> puzzles;
  if (argc > 1) { std::ifstream in(argv[1]); for (std::string s; in >> s;) if (s.size() >= 81) puzzles.push_back(s); }
  else puzzles = {
    "000000000000003085001020000000507000004000100090000000500000073002010000000040009",
    "000000012000000003002300400001800005060070800000009000008500000900040500470006000",
    "020050700400100006800003000200008003040020500000600010002090000090000005704000900",
    "000000003001005600090040070000009050700000008050402000080020090003500100600000000",
    "120300004350000100004000000005400200600070000000008090003100500000009070000060008",
    "100000002090400050006000700050903000000070000000850040700000600030009080002000001",
    "000000039000001005003050800008090006070002000100400000009080050020000600400700000",
    "120300000400000300003050000004200500000080009060005070001500200000090060000007008",
    "003006080000100200000070004009008060030040001070200000300005000005000600980000050",
    "100000009006700020080000400000075030005002000060300000090000800600040001002500060",
    "009000400070300020800060007100800006000010070000056000300005001040000090002000700",
    "000090050010000030002300700004500070800000200000006400090010000080060000005400007",
    "400030000000600800000000001000050090080000600070200000000102700503000040900000000",
    "708000300000201000500000000040000026300080000000100090090600004000070500000000000",
    "307040000000000091800000000400000700000160000000250000000000380090000500020600000",
    "000000008003000400090020060000079000000061200060502070008000500010000020405000003",
    "000000010400000000020000000000050407008000300001090000300400200050100000000806000",
    "000000012000035000000600070700000300000400800100000000000120000080000040050000600",
    "100000002090400050006000700050304000000060000000058040002000600030009080700000001",
    "000001020300040500000600007002000001080090030400000800500002000090030400006700000"};
  std::vector<long long> counts[3];
  for (auto& s : puzzles) {
    Domains start, grid; std::vector<int> given;
    for (int i = 0; i < 81; i++) {
      const int x = s[i] >= '1' && s[i] <= '9' ? s[i] - '0' : 0;
      grid[i] = x; start[i] = x ? 1 << (x - 1) : 511; if (x) given.push_back(i);
    }
    for (int k = 0; k < 2; k++) {
      hidden = k; nodes = 0; Domains d = start;
      if (!propagate(d, given) || !informed(d)) { printf("unsolved: %s\n", s.c_str()); return 1; }
      counts[k].push_back(nodes);
    }
    nodes = 0; naive(grid, 0); counts[2].push_back(nodes);
  }
  const char* names[] = {"MRV + degree + AC-3", "the same with hidden singles", "row-order backtracking"};
  long long median[3];
  for (int k = 0; k < 3; k++) {
    std::sort(counts[k].begin(), counts[k].end()); median[k] = counts[k][counts[k].size() / 2];
    printf("%-30s nodes: min %lld, median %lld, max %lld%s\n", names[k], counts[k][0], median[k], counts[k].back(), counts[k].back() > CAP ? " (capped)" : "");
  }
  const bool ok = median[0] >= 100 && median[1] < median[0] / 2 && median[2] > 100 * median[0];
  puts(ok ? "PASS" : "FAIL");
  return !ok;
}
