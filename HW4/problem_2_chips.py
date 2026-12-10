# Problem 2 - poker chips in two stacks
# run: python3 problem2_chips.py RRGG GBBB   (stacks are written top first)
#
# idea: the state is (i, j) = how many chips are already gone from stack A
# and from stack B. Each turn you pick a color showing on top of a stack and
# that removes the whole run of that color from the top of each stack.
# There are only 3 colors so at most 3 moves from any state, and there are
# about n^2 states, so the whole thing is O(n^2).
import sys


def solve(a, b):
    na = len(a)
    nb = len(b)
    BIG = 10**9

    # dp[i][j] = fewest turns needed to finish when i chips are gone from A
    # and j are gone from B. fill it backwards from the empty-stacks state.
    dp = [[BIG] * (nb + 1) for _ in range(na + 1)]
    best_move = [[None] * (nb + 1) for _ in range(na + 1)]  # remembers (color, next i, next j)
    dp[na][nb] = 0

    for i in range(na, -1, -1):
        for j in range(nb, -1, -1):
            if i == na and j == nb:
                continue

            # which colors can I play right now? only the ones on top
            colors = set()
            if i < na:
                colors.add(a[i])
            if j < nb:
                colors.add(b[j])

            for c in colors:
                # skip past the whole run of color c on each stack
                ni = i
                while ni < na and a[ni] == c:
                    ni += 1
                nj = j
                while nj < nb and b[nj] == c:
                    nj += 1

                if dp[ni][nj] + 1 < dp[i][j]:
                    dp[i][j] = dp[ni][nj] + 1
                    best_move[i][j] = (c, ni, nj)

    # walk from the start following the saved moves to get the actual strategy
    moves = []
    i = 0
    j = 0
    while i != na or j != nb:
        c, i, j = best_move[i][j]
        moves.append(c)

    return dp[0][0], moves


if len(sys.argv) == 3:
    stack_a = sys.argv[1]
    stack_b = sys.argv[2]
else:
    stack_a = input("stack A (top first, like RRGG): ")
    stack_b = input("stack B (top first, like GBBB): ")

turns, moves = solve(stack_a.strip().upper(), stack_b.strip().upper())
print("min turns:", turns)
print("play in this order:", ", ".join(moves))