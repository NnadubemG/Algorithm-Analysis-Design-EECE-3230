# Problem 5 - maximum sum contiguous subarray (Theta(n))
# run: python3 problem5_max_subarray.py 31 -41 59 26 -53 58 97 -93 -23 84
#
# idea: go left to right and keep the best sum of a subarray that ENDS at the
# current element. If that running sum ever drops to 0 or below, it's not
# helping anymore so I throw it away and start fresh at the next element.
# The answer is the biggest running sum I ever see. Empty subarray is allowed
# so the answer is never below 0.
import sys


def max_subarray(nums):
    best = 0
    best_start = 0
    best_end = 0      # not included, so (0, 0) means empty
    running = 0
    start = 0

    for i in range(len(nums)):
        if running <= 0:
            running = 0
            start = i   # start a new subarray here
        running += nums[i]

        if running > best:
            best = running
            best_start = start
            best_end = i + 1

    return best, best_start, best_end


if len(sys.argv) > 1:
    nums = [float(x) for x in sys.argv[1:]]
else:
    nums = [float(x) for x in input("numbers (separated by spaces): ").split()]

best, s, e = max_subarray(nums)
print("max sum:", best)
if e > s:
    print("subarray:", nums[s:e], "(indices", s, "to", e - 1, ")")
else:
    print("subarray: empty")