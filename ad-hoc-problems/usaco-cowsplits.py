def find_squares(s):
    squares = []

    for l in range(len(s)):
        res = None
        for x in range(len(s) - l):
            if s[l : l + x + 1] == s[l + x + 1 : l + 2 * (x + 1)]:
                res = (l, s[l : l + x + 1])
        if res:
            squares.append(res)

    return squares


T, k = map(int, input().split())
for _ in range(T):
    N = int(input())
    S = input()


"""
k = 1
COWOWCWCO
-1

WCO COW WCO COW
1
1 1 1 1 1 1 1 1 1 1 1 1

COW COW OWC OWC OWC OWC
3
3 3 2 3 3 2 1 1 1 1 1 1 1 1 1 1 1 1
-> COW COW OWC OWC OWC OWC
-> COW COW
-> CO CO
-> ...
"""

"""
k = 0

COWOWCWCO
-1

WCOCOWWCOCOW
cf. above

COWCOWOWCOWCOWCOWC
-> COW COW OWC OWC OWC OWC
-> OWC OWC OWC OWC
-> ...
"""
