T, k = map(int, input().split())
for _ in range(T):
    N = int(input())
    S = input()
    solution = -1
    ans = [1] * 3 * N

    if N % 2 != 0:
        print(solution)
    else:
        S1, S2 = S[: (3 * N) // 2], S[(3 * N) // 2 :]

        if S1 == S2:
            solution = 1
        else:
            solution = 2
            i, j = 0, (3 * N) // 2
            while i < (3 * N) // 2:
                if S[i : i + 3] == S[j : j + 3]:
                    pass
                elif S[i : i + 2] == S[j + 1 : j + 3]:
                    ans[i + 2] = 2
                    ans[j] = 2
                elif S[i + 1 : i + 3] == S[j : j + 2]:
                    ans[i] = 2
                    ans[j + 2] = 2

                i += 3
                j += 3

        print(solution)
        if solution != -1:
            print(*ans)
