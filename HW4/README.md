# EECE.3230 Homework 4 - Dynamic Programming

Everything is in Python 3 and there are no extra packages or build steps.
Each program takes its input from the command line, or asks for it if you
just run it with no arguments.

| # | file | example |
|---|------|---------|
| 1 | `problem1_stairs.py` | `python3 problem1_stairs.py 3 2` (gives 3) |
| 2 | `problem2_chips.py` | `python3 problem2_chips.py RRGG GBBB` (3 turns: R, G, B) |
| 3 | `problem3_suitcases.py` | `python3 problem3_suitcases.py 3 1 4 2 2` |
| 4 | `problem4_keyboard.py` | `python3 problem4_keyboard.py abababab` |
| 5 | `problem5_max_subarray.py` | `python3 problem5_max_subarray.py 31 -41 59 26 -53 58 97 -93 -23 84` (gives 187) |

## Notes on each one
1. `ways[i]` is the sum of the previous k entries. I keep a running sum so it's O(n).
2. State is how many chips have been removed from each stack. O(n^2) states, at most 3 moves from each. Stacks are typed in top first.
3. Subset sum on the weights (they need to be integers), aiming for half of the total. It prints what each driver carries.
4. Keys are a-z, 0-9, 30 punctuation characters, then space (67 total). The punctuation order is defined at the top of the file. Input gets lowercased and characters not on the keyboard are skipped.
5. Running-sum approach, empty subarray allowed so the answer is 0 if everything is negative.

## Sources
- Skiena, *The Algorithm Design Manual* 
- Kadane's algorithm, https://en.wikipedia.org/wiki/Maximum_subarray_problem