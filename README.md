Grid Deduction Game

A little logic puzzle I made where you hunt for hidden items on a grid. The catch is you can't just click everywhere — you get a limited number of digs, so you actually have to work out where the items are from the clues. It's my own idea, not a copy of an existing game, and it's written from scratch in Python.

The items are hidden on the grid with one rule: no two of them are ever in the same row or column. That rule is what makes it a puzzle. When you dig a cell that's empty, it tells you a number — 0, 1, or 2 — which is how many items are in that cell's row or column.

Because of the no-same-row-or-column rule, the clue is only ever:

0 — nothing in this row or this column, so you can rule out the whole cross.
1 — there's an item in the row or the column (but not both).
2 — there's one in the row and one in the column.

Put enough clues together and you can actually figure out where everything is instead of guessing. Kind of like Minesweeper or Sudoku.

Playing it

You get just a few more digs than there are items, so you can't afford to waste them. Each turn you either:

dig a cell (costs a dig — you either find an item or get a clue), or
flag a cell (free — just marks where you think an item is so you remember to dig it later)

Find all the items before you run out of digs and you win the level. Run out first and it's game over.

Levels

There are 10 levels and they get harder as you go:

Levels Grid Items Spare digs
1–3 5×5 4 +3
4–6 7×7 6 +3
7–9 9×9 8 +2
10 9×9 8 +1

Level 10 is meant to be brutal — you basically get no spare digs so you have to deduce almost perfectly. Beat all ten and you get a little "Legend" message.

Running it

You just need Python 3, no extra libraries.

bash
python3 gridhunt.py

It'll ask you for your move — dig or flag — and then a row and column. The grid starts counting from 0.
