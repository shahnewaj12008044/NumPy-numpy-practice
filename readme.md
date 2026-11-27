# NumPy Practice and Problem Solving

NumPy from basics to advanced — theory notes and problem solving,
written while learning. Everything here runs with plain Python 3 and
NumPy only.

Install NumPy first if you do not have it:

```bash
pip install numpy
```

## How it is organised

### `theory/`
Short files, one topic each. Read them in order.

| File | Topic |
| --- | --- |
| `01-arrays.py` | Creating arrays: array, zeros, ones, arange, linspace, full, eye |
| `02-indexing-slicing.py` | Indexing, negative index, slicing rows and columns |
| `03-reshaping-resizing.py` | reshape, flatten, ravel, transpose |
| `04-data-types-astype.py` | dtype, astype, type conversion |
| `05-arithmetic-broadcasting.py` | Element-wise arithmetic, broadcasting |
| `06-aggregation.py` | sum, mean, min, max, std, axis, cumsum |
| `07-boolean-masking-where.py` | Boolean masks, where, filtering |
| `08-sorting-searching.py` | sort, argsort, argmax, argmin, searchsorted |
| `09-random-numbers.py` | seed, rand, randint, choice, randn, shuffle |
| `10-linear-algebra.py` | dot, matmul, transpose, det, inv, solve |
| `11-file-input-output.py` | savetxt, loadtxt, save, load, savez |
| `12-broadcasting-vectorization.py` | Broadcasting rules, vectorized code vs loops |

### `problem-solving/`
Problems with solutions. Each file has the problem at the top —
try it yourself first, then check the solution.

- `easy/` — array creation, element-wise operations, slicing, mean/sum, reshape
- `medium/` — masking/filtering, matrix multiplication, 2D statistics, random simulation, file load and analyze
- `hard/` — vectorized code without loops, broadcasting puzzle, linear-system solve, small data analysis

## How to run

```bash
python3 theory/01-arrays.py
python3 problem-solving/easy/01-array-creation.py
```

Change the test values at the top of a file and run it again to see
how the output changes.
