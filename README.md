# Game Theory Suite

Steven Hou · December 18, 2026

[Read the collection](https://stevehou.com/work/game-theory/2026-12-18) · [Collected PDF](collected-papers.pdf) · [Download all sources](https://stevehou.com/work/game-theory-files/2026-12-18/game-theory-suite.zip) · [Methods and limits](method.md)

**17 papers in 8 topic repositories · v1.1** Start with Building Nim. On an odd number L ≥ 5 of empty stacks, the first player wins exactly when the token supply T is even and T ≥ L + 5. For a hands-on example, try to defeat the [6×6 Hex pairing strategy](https://stevehou.com/work/game-theory-files/2026-12-18/hex/source/play.html) or [explore the six-dot game](https://stevehou.com/work/game-theory-files/2026-12-18/sim/source/patterns/explore.html). The unrestricted Wythoff conjecture and efficient winning play on all square Hex boards remain open here.

## Papers in reading order

1. **[The five-token margin that decides Building Nim](https://stevehou.com/work/game-theory/2026-12-18/nim)** · [PDF](https://stevehou.com/work/game-theory-files/2026-12-18/nim.pdf) · [Source](https://github.com/Steve8323/building-nim/tree/main/nim)

   On an odd number L ≥ 5 of empty stacks, the first player wins Building Nim exactly when the token supply T is even and at least L + 5.

2. **[The Game of Cycles parity rule is a coin flip on large trees](https://stevehou.com/work/game-theory/2026-12-18/cycles)** · [PDF](https://stevehou.com/work/game-theory-files/2026-12-18/cycles.pdf) · [Source](https://github.com/Steve8323/game-of-cycles-and-kayles/tree/main/cycles)

   On uniform random unlabelled n-vertex trees, predicting a second-player win exactly when the non-pendant edge count is even fails with probability 1/2 + O(θ^n), θ < 1.

3. **[Swedish misère Dots-and-Boxes rows repeat every ten boxes](https://stevehou.com/work/game-theory/2026-12-18/boxes)** · [PDF](https://stevehou.com/work/game-theory-files/2026-12-18/boxes.pdf) · [Source](https://github.com/Steve8323/swedish-dots-and-boxes/tree/main/boxes)

   In a one-row Swedish misère Dots-and-Boxes game with n ≥ 22 boxes, First draws for even n, loses by one if n ends in 3 or 5, and wins by one if n ends in 1, 7 or 9.

4. **[A second forbidden shape lets the first player win on six dots](https://stevehou.com/work/game-theory/2026-12-18/sim)** · [PDF](https://stevehou.com/work/game-theory-files/2026-12-18/sim.pdf) · [Source](https://github.com/Steve8323/avoidance-games/tree/main/sim)

   On six dots, forbid triangles and three spokes plus the line joining the other two dots, and exhaustive search shows the first player wins on move 14.

5. **[End-Wythoff on any row has only finitely many exceptions](https://stevehou.com/work/game-theory/2026-12-18/end)** · [PDF](https://stevehou.com/work/game-theory-files/2026-12-18/end.pdf) · [Source](https://github.com/Steve8323/wythoff-games/tree/main/end)

   In End-Wythoff with positive integer tolerance a, record gaps rise by a from a seed in each direction, and every exception has smaller pile at most 300(L+R+1).

6. **[In 5×5 Hex, guaranteeing a six-stone path takes an extra turn](https://stevehou.com/work/game-theory/2026-12-18/hex-speed)** · [PDF](https://stevehou.com/work/game-theory-files/2026-12-18/hex-speed.pdf) · [Source](https://github.com/Steve8323/hex-strategies/tree/main/hex-speed)

   In 5×5 Hex without swap, first player Blue can force a win in 7 turns, but guaranteeing a connecting path of at most 6 stones takes 8 turns.

7. **[A finite test for eventual gap order in fixed-heap Wythoff](https://stevehou.com/work/game-theory/2026-12-18/wythoff)** · [PDF](https://stevehou.com/work/game-theory-files/2026-12-18/wythoff.pdf) · [Source](https://github.com/Steve8323/wythoff-games/tree/main/wythoff)

   For a finite reduction-closed family of fixed Wythoff heap lists, gaps eventually rise by one exactly when compatible finite windows pass a test. 3,653 lists pass.

8. **[What Banker can force against a team in baccara banque](https://stevehou.com/work/game-theory/2026-12-18/banque)** · [PDF](https://stevehou.com/work/game-theory-files/2026-12-18/banque.pdf) · [Source](https://github.com/Steve8323/baccara-banque/tree/main/banque)

   At equal stakes in six-deck baccara banque, Banker's exact security value against two cooperating Players rounds to 0.853518003855% of the combined stakes.

9. **[How far to search for a vanishing line in three-row Chomp](https://stevehou.com/work/game-theory/2026-12-18/chomp)** · [PDF](https://stevehou.com/work/game-theory-files/2026-12-18/chomp.pdf) · [Source](https://github.com/Steve8323/three-row-chomp/tree/main/chomp)

   In three-row Chomp, a search up to q = ⌊(5r+4)/3⌋ decides whether the losing positions with bottom row r ever stop.

10. **[How wide must seven-row Hex be to force a win in ten turns?](https://stevehou.com/work/game-theory/2026-12-18/hex-strips)** · [PDF](https://stevehou.com/work/game-theory-files/2026-12-18/hex-strips.pdf) · [Source](https://github.com/Steve8323/hex-strategies/tree/main/hex-strips)

   On seven-row Hex with no swap, first player Blue can force a top-to-bottom win within ten Blue turns exactly when the width is at least ten, and never within nine.

11. **[Blue sometimes needs its third turn to commit to fixed pairs in 6×6 Hex](https://stevehou.com/work/game-theory/2026-12-18/hex)** · [PDF](https://stevehou.com/work/game-theory-files/2026-12-18/hex.pdf) · [Source](https://github.com/Steve8323/hex-strategies/tree/main/hex)

   In 6×6 Hex without swap, Blue opening d3 can always announce a fixed winning list of cell pairs by its third turn, and Red can prevent any such list on turn two.

12. **[How reflection forces a win in a design avoidance game](https://stevehou.com/work/game-theory/2026-12-18/designs)** · [PDF](https://stevehou.com/work/game-theory-files/2026-12-18/designs.pdf) · [Source](https://github.com/Steve8323/avoidance-games/tree/main/designs)

   Alice wins the block avoidance game on affine d-space over the field of odd prime-power order q = 2h + 1 ≥ 5, d ≥ 2, when the blocks are all (h + 2)-subsets of lines.

13. **[A conditional deadline for skipped gaps in many-heap Wythoff](https://stevehou.com/work/game-theory/2026-12-18/wythoff-deadlines)** · [PDF](https://stevehou.com/work/game-theory-files/2026-12-18/wythoff-deadlines.pdf) · [Source](https://github.com/Steve8323/wythoff-games/tree/main/wythoff-deadlines)

   If all strict predecessors are ordered, a many-heap Wythoff list is eventually ordered when certified bound D₀ ≥ 4 and deadline B ≤ 15, or D₀ ≥ 3 and B ≤ 7.

14. **[The losing heaps sit one below every other Fibonacci number](https://stevehou.com/work/game-theory/2026-12-18/beatty)** · [PDF](https://stevehou.com/work/game-theory-files/2026-12-18/beatty.pdf) · [Source](https://github.com/Steve8323/wythoff-games/tree/main/beatty)

   With lower Wythoff removals under label A, the complement under B, and the mover choosing the next label, A loses only at 0 and B loses exactly at heaps F(2j+1)−1 for j≥0.

15. **[Rare Grundy exceptions in Wythoff-type games follow affine recurrences](https://stevehou.com/work/game-theory/2026-12-18/orbits)** · [PDF](https://stevehou.com/work/game-theory-files/2026-12-18/orbits.pdf) · [Source](https://github.com/Steve8323/wythoff-games/tree/main/orbits)

   For threshold (q−1)d+c with integers q≥2, c≥1, the columns where a row's Grundy value differs from the stone total eventually follow finitely many affine recurrences.

16. **[Counting the winning moves in Node-Kayles as a path grows](https://stevehou.com/work/game-theory/2026-12-18/kayles)** · [PDF](https://stevehou.com/work/game-theory-files/2026-12-18/kayles.pdf) · [Source](https://github.com/Steve8323/game-of-cycles-and-kayles/tree/main/kayles)

   Attach an h-vertex path to any fixed finite graph. In Node-Kayles the number of winning first moves is eventually affine in h on each residue class of a computable period.

17. **[How First forces an avoidance win on every large odd circle](https://stevehou.com/work/game-theory/2026-12-18/avoid)** · [PDF](https://stevehou.com/work/game-theory-files/2026-12-18/avoid.pdf) · [Source](https://github.com/Steve8323/avoidance-games/tree/main/avoid)

   For integer b ≥ 1 and odd n ≥ 14b + 1, First forces a win in a rotation- and reflection-invariant avoidance game on n points with all losing lines of size (n + 1)/2 − b.

## Research repositories

- [Building Nim](https://github.com/Steve8323/building-nim) — On an odd number L ≥ 5 of empty stacks, the first player wins exactly when the token supply T is even and T ≥ L + 5. The proof is computer-assisted, with two symbolic checkers and a solver.
- [Games on trees and paths](https://github.com/Steve8323/game-of-cycles-and-kayles) — The Game of Cycles parity rule fails with probability 1/2 + O(θ^n) on random unlabelled trees. Node-Kayles winning-move counts are eventually affine on residue classes as an attached path grows.
- [Swedish misère Dots-and-Boxes](https://github.com/Steve8323/swedish-dots-and-boxes) — In the closed one-row game with n ≥ 22 boxes, First draws for even n, loses by one if n ends in 3 or 5 and wins by one if n ends in 1, 7 or 9. An optimal line uses only short cuts.
- [Avoidance games](https://github.com/Steve8323/avoidance-games) — On six dots with a particular pair of forbidden shapes the first player wins on move 14. Alice and Bob each win a family of design games. First wins a symmetric game on every odd circle of at least 15 points.
- [Wythoff and subtraction games](https://github.com/Steve8323/wythoff-games) — End-Wythoff gap exceptions have smaller pile at most 300(L+R+1). Finite windows certify eventual gap order for 3,653 fixed-heap lists. Rare Grundy exceptions follow affine recurrences.
- [Hex strategies](https://github.com/Steve8323/hex-strategies) — Without swap, Blue can force a 5×5 win within seven turns. A path of at most six stones takes eight to guarantee. On 6×6, Blue can commit to fixed pairs by turn three.
- [Six-deck baccara banque](https://github.com/Steve8323/baccara-banque) — At equal stakes with six decks, Banker can guarantee an expected net that rounds to 0.853518003855% of the combined stakes against two cooperating Players. A three-way Nash equilibrium is also verified.
- [Three-row Chomp](https://github.com/Steve8323/three-row-chomp) — If (q,q,r) is a loss for the player to move, then q ≤ ⌊(5r+4)/3⌋, so a finite search decides whether the losing line with bottom row r stops. The periods of surviving rows are also bounded.

## Recreate this edition

The ZIP includes all eight topic directories alongside this index. If you cloned just the index, clone the eight repositories listed in [groups.json](groups.json) beside it. Use each project's version 1.1 or match its source files against [the source manifest](SOURCES.sha256). Run the following from the index in a fresh checkout with Python 3.12, Pandoc 3, Node 24, Chrome and pypdf 7.4.1 installed. Set CHROME_PATH to your browser executable outside macOS. Printing uses local fonts, so PDF bytes can vary by system.

```sh
python3 collect.py
npm ci --prefix typeset --ignore-scripts
python3 render.py build
node typeset/print.mjs build
python3 assemble.py build
```

The collection step creates the seventeen article directories from checked local sources. It never fetches or executes their code. The render step creates article HTML, source views and the table of contents. The final steps produce the print editions and archives. Research checks run separately using each project’s README.

## Status

These are AI-assisted research preprints with internal checks. Each paper identifies earlier work and states the scope of its contribution. Neither publication priority nor external peer review is claimed.

## Reproduction

Use Python 3.12 with assertions enabled. Some checks use a C11 or C++17 compiler with Clang or GCC extensions and Node.js 22 or later. Each paper gives its exact requirements. The commands given for each paper test the main certificates. Larger table rebuilds, optional solvers and independent comparisons are documented separately where applicable. Checks on sample inputs do not certify the infinite induction steps. Those require the proofs.

To check the files on macOS, run `shasum -a 256 -c SHA256SUMS` from this repository. On Linux use `sha256sum -c SHA256SUMS`.

## Reuse

See [LICENSE](LICENSE) for the MIT software license and CC BY 4.0 terms for the text and original data. Please cite the specific paper and revision you used.
