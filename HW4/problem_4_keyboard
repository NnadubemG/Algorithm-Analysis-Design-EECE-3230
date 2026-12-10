# Problem 4 - hunt and peck typing with two fingers on a 1D keyboard
# run: python3 problem4_keyboard.py "some text here"
#
# keyboard layout (67 keys, positions 0 to 66):
#   a-z, then 0-9, then 30 punctuation keys, then the space bar
# left finger starts on 'a', right finger starts on space.
#
# idea: every time I type a character, one of the two fingers has to be
# sitting on it. So I just track the position of both fingers, (left, right),
# and for each new character I try moving either the left or the right finger.
# I keep the cheapest total cost for every (left, right) pair I can end up in.
# There are at most 67 states per step so it's O(n) for a fixed keyboard.
import sys

# the 30 punctuation keys, in order
PUNCT = "`~!@#$%^&*()-_=+[]{};:'\",.<>/?"
KEYS = "abcdefghijklmnopqrstuvwxyz" + "0123456789" + PUNCT + " "

pos = {}
for i in range(len(KEYS)):
    pos[KEYS[i]] = i


def type_text(text):
    # states maps (left, right) -> cheapest cost so far
    states = {(pos["a"], pos[" "]): 0}
    history = []  # for each character, remember how we got to each state

    for ch in text:
        target = pos[ch]
        new_states = {}
        came_from = {}

        for (left, right), cost in states.items():
            # option 1: left finger types it
            s = (target, right)
            c = cost + abs(left - target)
            if s not in new_states or c < new_states[s]:
                new_states[s] = c
                came_from[s] = ((left, right), "L")

            # option 2: right finger types it
            s = (left, target)
            c = cost + abs(right - target)
            if s not in new_states or c < new_states[s]:
                new_states[s] = c
                came_from[s] = ((left, right), "R")

        states = new_states
        history.append(came_from)

    # pick the cheapest final state, then walk backwards to see which finger was used
    end = min(states, key=states.get)
    total = states[end]

    fingers = []
    cur = end
    for came_from in reversed(history):
        cur, f = came_from[cur]
        fingers.append(f)
    fingers.reverse()
    return total, "".join(fingers)


if len(sys.argv) > 1:
    text = " ".join(sys.argv[1:])
else:
    text = input("text to type: ")

text = text.lower()

# anything that isn't on my keyboard gets thrown out
cleaned = ""
for ch in text:
    if ch in pos:
        cleaned += ch
    else:
        print("skipping", repr(ch), "- not on the keyboard")

total, fingers = type_text(cleaned)
print("total finger movement:", total)
print("finger used for each char:", fingers)