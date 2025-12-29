N = int(input())

line = list(map(int, input().split()))
line.sort()

result = 0

for i in range(N+1):
    for j in range(i):
        result += line[j]

print(result)