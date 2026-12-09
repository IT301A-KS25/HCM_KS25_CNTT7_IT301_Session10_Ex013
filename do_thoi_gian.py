
import timeit
from cho_giam_gia import wait_days_v1, wait_days_v2


def count_v1(prices):
    count = 0

    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            count += 1
            if prices[j] < prices[i]:
                break

    return count


def count_v2(prices):
    count = 0
    stack = []

    for i in range(len(prices) - 1, -1, -1):
        while stack:
            count += 1
            if prices[stack[-1]] >= prices[i]:
                stack.pop()
            else:
                break

        stack.append(i)

    return count


sizes = [100, 1000, 10000]

print(f"{'Kích thước':<12}{'GP1 (giây)':<15}{'GP2 (giây)':<15}{'Thao tác GP1':<18}{'Thao tác GP2'}")

for n in sizes:
    prices = [100000 + i * 1000 for i in range(n)]

    time_v1 = timeit.timeit(
        lambda: wait_days_v1(prices), number=1
    )
    time_v2 = timeit.timeit(
        lambda: wait_days_v2(prices), number=1
    )

    print(
        f"{n:<12}{time_v1:<15.6f}{time_v2:<15.6f}"
        f"{count_v1(prices):<18}{count_v2(prices)}"
    )
