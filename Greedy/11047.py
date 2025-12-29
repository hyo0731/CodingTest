N, K = map(int, input().split())

coins = []
cnt = 0

for _ in range(N):
    coins.append(int(input()))

coins.sort()

for i in range(len(coins)-1, -1, -1):
    if K == 0:
        break
    elif K // coins[i] == 0:
        continue
    else:
        cnt += K // coins[i]
        K = K % coins[i]

print(cnt)