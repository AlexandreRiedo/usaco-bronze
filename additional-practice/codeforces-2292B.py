import itertools

for _ in range(int(input())):
    n, k, p = map(int, input().split())
    arr = sorted(map(int, input().split()))
    pre = list(itertools.accumulate(arr, initial=0))

    ans = 0
    curr_p = k
    a = 0
    while a < n:
        if curr_p > n:
            ans += sum(arr[x] for x in range(a, n))
            break

        if pre[curr_p] - pre[a] <= p:
            ans += p
            a += k
            curr_p += k
        else:
            ans += arr[a]
            a += 1
            curr_p += 1
    print(ans)

"""
1
4 2 10
9 10 1 11
"""
