T = int(input())
result = []

for i in range(T):
    N = int(input())
    prices = list(map(int, input().split()))

    max_future = 0
    profit = 0

    for price in reversed(prices):
        if price <= max_future:
            profit += max_future - price
        else:
            max_future = price

    result.append(str(profit))

print("\n".join(result))