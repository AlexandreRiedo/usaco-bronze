import itertools

from rich import print as rprint

for _ in range(int(input())):
    n, k, p = map(int, input().split())
    arr = sorted(map(int, input().split()), reverse=True)
    pre = list(itertools.accumulate(arr, initial=0))

    rprint(f"{arr=}\n{pre=}")

    ans = 0
    curr_p = k
    a = 0
    while a < n:
        rprint(f"{a=} {curr_p=} {ans=}")

        if curr_p > n:
            ans += sum(arr[x] for x in range(a, n))
            break

        if pre[curr_p] - pre[a] < p:
            ans += p
            a += k
            curr_p += k
        else:
            ans += arr[a]
            a += 1
            curr_p += 1

    rprint(ans, "\n")

"""
1
3 2 10
9 1 2
"""
