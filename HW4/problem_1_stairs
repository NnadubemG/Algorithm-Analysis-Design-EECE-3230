# Problem 1 - counting ways to climb the stairs
# run: python3 problem1_stairs.py n k   (or just run it and type the numbers in)
import sys


def count_ways(n, k):
    # ways[i] = number of ways to reach step i
    # to land on step i the last hop could have been 1..k steps,
    # so ways[i] = ways[i-1] + ways[i-2] + ... + ways[i-k]
    ways = [0] * (n + 1)
    ways[0] = 1  # one way to be at the bottom: do nothing

    # instead of re-adding k numbers every time I keep a running sum
    # of the last k entries (the "window"), makes it O(n) instead of O(n*k)
    window = 1
    for i in range(1, n + 1):
        ways[i] = window
        window += ways[i]        # new entry joins the window
        if i - k >= 0:
            window -= ways[i - k]  # oldest entry falls out
    return ways[n]


if len(sys.argv) == 3:
    n = int(sys.argv[1])
    k = int(sys.argv[2])
else:
    n = int(input("how many steps? "))
    k = int(input("max hop size? "))

print("ways to climb", n, "steps with hops of 1 to", k, "=", count_ways(n, k))