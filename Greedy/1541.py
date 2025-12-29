expression = list(input().split('-'))

first = sum(map(int, expression[0].split('+')))
temp = expression[1:]

second = 0

for item in temp:
    second += sum(map(int, item.split('+')))

print(first-second)