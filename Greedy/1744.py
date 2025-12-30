N = int(input())

pos = []
neg = []
result = 0

for _ in range(N):
    num = int(input())

    if num > 0: 
        pos.append(num)
    else:
        neg.append(num)

pos.sort(reverse=True)
neg.sort()

if len(pos) % 2 == 1:
    result += pos[len(pos) - 1]
if len(neg) % 2 == 1:
    result += neg[len(neg) - 1]

for i in range(0, len(pos) - 1, 2):
    result += pos[i] * pos[i+1]

for i in range(0, len(neg) - 1, 2):
    result += neg[i] * neg[i+1]

print(result)