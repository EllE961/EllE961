"""Write the Connect Four puzzle: one page per position, with every verdict from the perfect solver in zero-four.

Usage: python scripts/puzzle.py path/to/zero-four
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, sys.argv[1])
from zero.game import Position  # noqa: E402
from zero.solver import Solver, score_to_text  # noqa: E402

START = "43541423225255"
HOME = "https://github.com/EllE961"
PLAY = "https://github.com/EllE961/EllE961/blob/main/play"
RAW = "https://raw.githubusercontent.com/EllE961/EllE961/main/play/board"
OUT = ROOT / "play"
CELL, TOP, SIZE = 60, 46, 41
solver = Solver()
if OUT.exists():
    shutil.rmtree(OUT)
(OUT / "board").mkdir(parents=True)


def column(col, stack, fresh, line, open_):
    """One column of the board as its own picture, so that it can be its own link."""
    name = f"{col + 1}-{stack or 'empty'}{'-new' + str(fresh) if fresh else ''}{'-win' + ''.join(map(str, line)) if line else ''}{'' if open_ else '-shut'}.svg"
    f = OUT / "board" / name
    if f.exists():
        return name
    h = TOP + 6 * CELL + 12
    r = 14
    shape = f"M0 {TOP}h{CELL}V{h}H0z"
    if col == 0:
        shape = f"M{r} {TOP}H{CELL}V{h}H{r}a{r} {r} 0 0 1-{r}-{r}V{TOP + r}a{r} {r} 0 0 1 {r}-{r}z"
    if col == 6:
        shape = f"M0 {TOP}H{CELL - r}a{r} {r} 0 0 1 {r} {r}V{h - r}a{r} {r} 0 0 1-{r} {r}H0z"
    holes = "".join(f"M{CELL / 2 - 23} {TOP + 6 + CELL * i + 30}a23 23 0 1 0 46 0a23 23 0 1 0-46 0z" for i in range(6))
    discs = ""
    for i, who in enumerate(stack):
        y = TOP + 6 + (5 - i) * CELL + 30
        c, rim = ("#ff5a52", "#c8322c") if who == "R" else ("#ffc93c", "#cf9612")
        drop = ""
        if i >= len(stack) - fresh:
            late = "1.1s" if who == "Y" else ".2s"
            drop = f' class="d" style="--from:{-y - 30}px;animation-delay:{late}"'
        glow = f'<circle class="w" cx="30" cy="{y}" r="24" fill="none" stroke="#fff" stroke-width="5"/>' if i in line else ""
        discs += f'<g{drop}><circle cx="30" cy="{y}" r="26" fill="{c}"/><circle cx="30" cy="{y}" r="16" fill="none" stroke="{rim}" stroke-width="3"/></g>'
        discs += glow
    arrow = f'<g class="a" style="animation-delay:{col * .14:.2f}s"><circle cx="30" cy="20" r="13" fill="#ff5a52"/><path d="M24 17l6 6 6-6" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>' if open_ else ""
    f.write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CELL} {h}" width="{CELL}" height="{h}">
<style>.d{{animation:d .5s cubic-bezier(.5,0,.9,.6) backwards}}@keyframes d{{from{{transform:translateY(var(--from))}}}}.a{{animation:a 2.4s ease-in-out infinite}}@keyframes a{{0%,40%,100%{{transform:none}}20%{{transform:translateY(7px)}}}}.w{{animation:w 1s 1s ease-in-out infinite alternate backwards}}@keyframes w{{from{{opacity:0}}}}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<path d="{shape}" fill="#0a0f2c"/>{discs}<path fill-rule="evenodd" d="{shape}{holes}" fill="#2f55e8"/>{arrow}
</svg>
""", encoding="utf-8")
    return name


def board(p, seq, fresh="", links=None, back=HOME):
    """The seven columns in a row. `fresh` holds the last moves, which drop in."""
    line = p.winning_line() if p.last_mover_won() else []
    grid, out = p.to_grid(), []
    for c in range(7):
        stack = "".join(".RY"[v] for v in grid[::-1, c] if v)
        won = [5 - r for r, cc in line if cc == c]
        name = column(c, stack, fresh.count(str(c + 1)), won, bool(links))
        pic = f'<img src="{RAW}/{name}" width="{SIZE}" alt="Column {c + 1}">'
        out.append(f'<a href="{links[c]}">{pic}</a>' if links else f'<a href="{back}">{pic}</a>')
    return '<p align="center">' + "".join(out) + "</p>"


def page(name, title, text, picture, foot):
    (OUT / f"{name}.md").write_text(f'<h2 align="center">{title}</h2>\n\n<p align="center">{text}</p>\n\n{picture}\n\n<p align="center">{foot}</p>\n', encoding="utf-8")


def turn(seq, back):
    """Write the answer pages for every column at a position where Red is to move, and return the links."""
    p = Position.from_moves(seq)
    scores = [int(s) for s in solver.move_scores(p)]
    best, links = max(scores), []
    print(seq, [score_to_text(s, p.moves) for s in scores])
    for c in range(7):
        name = f"{seq[len(START):] or 'start'}-{c + 1}"
        links.append(f"{PLAY}/{name}.md")
        q = p.play(c)
        home = f'<a href="{HOME}">Back to the profile</a>'
        if q.last_mover_won():
            page(name, "Four in a row", "You found it. The solver agrees: this was the fastest win on the board.",
                 board(q, seq, str(c + 1)),
                 f'The answers come from <a href="https://github.com/EllE961/zero-four">zero-four</a>, a bot that taught itself this game. {home}')
            continue
        replies = [int(s) for s in solver.move_scores(q)]
        r = max(range(7), key=lambda k: (replies[k], -abs(3 - k)))
        after = q.play(r)
        moves = f"{c + 1}{r + 1}"
        if after.last_mover_won():
            page(name, "Not that one", f"Column {c + 1} lets Yellow answer in column {r + 1} and win on the spot.", board(after, seq, moves, back=back), f'<a href="{back}">Take it back</a>')
        elif scores[c] == best:
            nxt = seq + moves
            page(name, "Good move", f"Yellow had to answer in column {r + 1}. Now finish it.", board(after, nxt, moves, turn(nxt, f"{PLAY}/{name}.md")), f'You are red. {home}')
        else:
            verdict = score_to_text(scores[c], p.moves)
            n = verdict.split()[-1]
            if scores[c] == 0:
                end = "With perfect play from here, the game ends in a draw."
            elif scores[c] > 0:
                end = f"You still win, but it takes {n} moves. There is a faster way."
            else:
                end = f"With perfect play from here, Yellow wins in {n} moves, counting that one."
            page(name, "Not that one", f"After column {c + 1}, Yellow answers in column {r + 1}. {end}", board(after, seq, moves, back=back), f'<a href="{back}">Take it back</a>')
    return links


links = turn(START, HOME)
readme = (ROOT / "README.md").read_text(encoding="utf-8")
head, rest = readme.split("<!-- board -->\n")
tail = rest.split("<!-- /board -->")[1]
full = f"{head}<!-- board -->\n{board(Position.from_moves(START), START, '', links)}\n<!-- /board -->{tail}"
(ROOT / "README.md").write_text(full, encoding="utf-8", newline="\n")
print(len(list(OUT.glob("*.md"))), "pages,", len(list((OUT / "board").glob("*.svg"))), "column pictures")
