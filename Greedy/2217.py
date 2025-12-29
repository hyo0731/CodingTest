N = int(input())

weights = []

for _ in range(N):
    weights.append(int(input()))

weights.sort(reverse=True)

max_weight = 0

for i in range(N):
    weight = weights[i] * (i+1)

    if weight > max_weight:
        max_weight = weight

print(max_weight)