"""Search random sensible games for a good puzzle: win in 3 with exactly one winning first move.

Usage: python scripts/find_puzzle.py path/to/zero-four
"""
import random
import sys
import time

sys.path.insert(0, sys.argv[1])
from zero.game import Position  # noqa: E402
from zero.solver import Solver, score_to_text  # noqa: E402

random.seed(4)
solver, seen, t0 = Solver(), 0, time.time()
while time.time() - t0 < 40 and seen < 12:
    p, seq = Position(), ""
    for _ in range(random.choice([14, 16, 18])):
        wins = [c for c in p.legal_moves() if p.is_winning_move(c)]
        # never miss a win or a block, otherwise prefer the middle
        q = Position(p.opponent, p.mask, p.moves)
        blocks = [c for c in p.legal_moves() if q.is_winning_move(c)]
        if wins or len(blocks) > 1:
            break
        c = blocks[0] if blocks else random.choices(p.legal_moves(), [4 - abs(3 - c) for c in p.legal_moves()])[0]
        p, seq = p.play(c), seq + str(c + 1)
    else:
        q = Position(p.opponent, p.mask, p.moves)
        if any(p.is_winning_move(c) or q.is_winning_move(c) for c in p.legal_moves()):
            continue
        if len(p.legal_moves()) < 7:
            continue
        s = [int(x) for x in solver.move_scores(p)]
        good = [c for c in range(7) if s[c] > 0]
        if len(good) == 1 and score_to_text(max(s), p.moves) == "win in 3":
            seen += 1
            print(seq, "answer", good[0] + 1, [score_to_text(x, p.moves) for x in s])
            for row in p.to_grid():
                print("   ", " ".join(".RY"[v] for v in row))
