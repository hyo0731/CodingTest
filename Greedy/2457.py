N = int(input())

dates = []

for _ in range(N):
    start_m, start_d, end_m, end_d = map(int, input().split())
    dates.append((start_m, start_d, end_m, end_d))

dates.sort()

start_date = (0, 0)
end_date = (0, 0)
cnt = 0

for i in range(N):
    if dates[i][0] <= 2 or (dates[i][0] == 3 and dates[i][1] == 1):
        if (dates[i][2], dates[i][3]) > end_date:
            end_date = (dates[i][2], dates[i][3])

        if dates[i+1][0] >= 3:
            cnt += 1
            continue

    if dates[i][0] >= 3 and dates[i][1]:
        