# 🔢 Sudoku Solver

A fast and efficient Python-based Sudoku solver that can crack any **valid** puzzle in **under half a second**.  

---

## 💡 How To Use

Simply provide your Sudoku puzzle as a `9x9` grid, where:
- Each row is a list of integers
- Empty cells are represented by `0`

**Example input:**
```python
[
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]
```

### Solve it

```python
from sudokusolver import solve_sudoku

solution = solve_sudoku(puzzle)   # 9x9 list of ints, or None if the puzzle has no solution
```

Or run `python sudokusolver.py` to solve the built-in example and print the time taken.

A malformed grid (wrong shape, or values outside 0–9) raises `ValueError`; a well-formed puzzle that cannot be solved, such as one with conflicting givens, returns `None`.

### How it works

Each cell keeps a string of candidate digits. **Constraint propagation** removes a solved cell's digit from all 20 of its peers (row, column and box), repeating until nothing changes. When propagation stalls, the solver **searches**: it picks the unsolved cell with the fewest candidates, tries each one, and recurses, backtracking on contradictions. Choosing the most constrained cell first keeps the search tree small: the README example solves in about 1 ms, and Arto Inkala's "world's hardest Sudoku" in about 0.3 s on a laptop.

### Tests

```bash
pip install pytest
pytest -q
```

The tests check the README example against its known solution, solve Arto Inkala's 2012 "world's hardest Sudoku" (with a 1 s limit, leaving headroom for slower CI machines), and cover the empty grid, unsolvable puzzles and malformed input. CI runs them on every push.

---

## 📱 Mobile App — *Coming Soon*

We're working on a mobile application that:

- 📷 Scans **live camera footage** to detect Sudoku puzzles  
- 🔢 Recognizes digits using **custom-fine-tuned computer vision models**  
- 🧩 **Overlays** the solution directly on the screen

### 🔧 Two Possible Approaches

**1. On-Device Processing**  
- Lightweight custom CV models optimized for mobile performance. Bit difficult though, custom cv models

**2. Server-Side Processing**  
- Stream video to a server, process the puzzle, and return results — minimizing device load.

> Stay tuned for updates and beta releases!

---

## 📸 Vision for the Future

- Real-time puzzle detection from camera input  
- OCR for digit recognition  
- Augmented overlay of the solution  
- Native Android app with a clean UI

---

## 🤝 Feedback & Contributions

We’re open to:

- Feedback on features and performance  
- Ideas for the mobile version  
- Pull requests and code suggestions

Feel free to reach out or open an issue!

---
