# Problem 3 - splitting suitcases between two drivers
# run: python3 problem3_suitcases.py 3 1 4 2 2   (or run it and type the weights)
#
# this is basically the partition / subset sum problem. If the total weight is
# T, I want a group of suitcases whose weight is as close to T/2 as possible
# (without going over). One driver takes that group, the other takes the rest.
# weights have to be whole numbers for this to work.
# runtime is about O(m * T)
import sys


def split(weights):
    total = sum(weights)
    half = total // 2

    can_make = [False] * (half + 1)   # can_make[s] = some group of suitcases adds up to s
    can_make[0] = True
    # added_by[s] = index of the suitcase that first let us make sum s
    added_by = [-1] * (half + 1)

    for idx in range(len(weights)):
        w = weights[idx]
        # go from big sums to small so the same suitcase isn't used twice
        for s in range(half, w - 1, -1):
            if can_make[s - w] and not can_make[s]:
                can_make[s] = True
                added_by[s] = idx

    # biggest sum we can reach that is still <= half
    best = 0
    for s in range(half + 1):
        if can_make[s]:
            best = s

    # trace back which suitcases made up that sum
    in_first = set()
    s = best
    while s > 0:
        idx = added_by[s]
        in_first.add(idx)
        s -= weights[idx]

    first = []
    second = []
    for idx in range(len(weights)):
        if idx in in_first:
            first.append(weights[idx])
        else:
            second.append(weights[idx])
    return first, second


if len(sys.argv) > 1:
    weights = [int(x) for x in sys.argv[1:]]
else:
    weights = [int(x) for x in input("suitcase weights (separated by spaces): ").split()]

d1, d2 = split(weights)
print("driver 1:", d1, "total =", sum(d1))
print("driver 2:", d2, "total =", sum(d2))
print("difference:", abs(sum(d1) - sum(d2)))