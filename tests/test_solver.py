import copy
import time

import pytest

from sudokusolver import solve_sudoku

README_PUZZLE = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]

README_SOLUTION = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9],
]

# Published by Arto Inkala in 2012 as one of the hardest Sudoku puzzles for humans.
INKALA_2012 = [
    [8, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 3, 6, 0, 0, 0, 0, 0],
    [0, 7, 0, 0, 9, 0, 2, 0, 0],
    [0, 5, 0, 0, 0, 7, 0, 0, 0],
    [0, 0, 0, 0, 4, 5, 7, 0, 0],
    [0, 0, 0, 1, 0, 0, 0, 3, 0],
    [0, 0, 1, 0, 0, 0, 0, 6, 8],
    [0, 0, 8, 5, 0, 0, 0, 1, 0],
    [0, 9, 0, 0, 0, 0, 4, 0, 0],
]


def is_valid_solution(grid, puzzle):
    digits = set(range(1, 10))
    rows = all(set(row) == digits for row in grid)
    cols = all({grid[r][c] for r in range(9)} == digits for c in range(9))
    boxes = all(
        {grid[r][c] for r in range(br, br + 3) for c in range(bc, bc + 3)} == digits
        for br in (0, 3, 6)
        for bc in (0, 3, 6)
    )
    keeps_givens = all(puzzle[r][c] in (0, grid[r][c]) for r in range(9) for c in range(9))
    return rows and cols and boxes and keeps_givens


def test_solves_the_readme_example_exactly():
    assert solve_sudoku(README_PUZZLE) == README_SOLUTION


def test_solves_a_famously_hard_puzzle_in_under_a_second():
    start = time.perf_counter()
    solution = solve_sudoku(INKALA_2012)
    elapsed = time.perf_counter() - start
    assert solution is not None and is_valid_solution(solution, INKALA_2012)
    assert elapsed < 1.0


def test_solves_an_empty_grid():
    empty = [[0] * 9 for _ in range(9)]
    assert is_valid_solution(solve_sudoku(empty), empty)


def test_does_not_modify_the_input():
    puzzle = copy.deepcopy(README_PUZZLE)
    solve_sudoku(puzzle)
    assert puzzle == README_PUZZLE


def test_returns_none_for_conflicting_givens():
    puzzle = [[5, 5] + [0] * 7] + [[0] * 9 for _ in range(8)]
    assert solve_sudoku(puzzle) is None


def test_returns_none_when_a_cell_has_no_candidates():
    puzzle = [[0] * 9 for _ in range(9)]
    puzzle[0] = [1, 2, 3, 4, 5, 6, 7, 8, 0]
    puzzle[1][8] = 9
    assert solve_sudoku(puzzle) is None


@pytest.mark.parametrize(
    "grid",
    [
        [[0] * 9] * 3,
        [[0] * 8 for _ in range(9)],
        [[10] + [0] * 8] + [[0] * 9 for _ in range(8)],
        [["5"] + [0] * 8] + [[0] * 9 for _ in range(8)],
    ],
)
def test_rejects_malformed_grids(grid):
    with pytest.raises(ValueError):
        solve_sudoku(grid)
