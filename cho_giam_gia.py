"""Gợi ý "chờ giá giảm" trên trang theo dõi giá sản phẩm Tiki."""


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def wait_days_v1(prices):
    """List: phần tử thứ i là số ngày từ ngày i tới ngày gần nhất sau đó có giá THẤP HƠN hẳn; không có thì 0."""
    result = []

    for i in range(len(prices)):
        wait = 0

        for j in range(i + 1, len(prices)):
            if prices[j] < prices[i]:
                wait = j - i
                break

        result.append(wait)

    return result


def wait_days_v2(prices):
    """Cùng kết quả với wait_days_v1, cài theo giải pháp thứ hai."""
    len_prices = len(prices)
    result = [0] * len_prices
    stack = []

    for i in range(len_prices - 1, -1 , -1):
        while stack and prices[stack[-1]] >= prices[i]:
            stack.pop()

        if stack:
            result[i] = stack[-1] - i

        stack.append(i)

    return result


def wait_message(prices, day):
    """Gợi ý cho khách đang xem sản phẩm ở ngày day (đếm từ 1), dùng giải pháp đã chọn."""
    if type(day) is not int or day < 1 or day > len(prices):
        return "Ngày không hợp lệ."

    result = wait_days_v2(prices)

    price = prices[day - 1]
    wait = result[day - 1]

    if wait == 0:
        return f"Ngày {day} ({money(price)}đ): chưa có ngày nào sau đó rẻ hơn."

    next_day = day + wait
    next_price = prices[next_day - 1]

    return f"Ngày {day} ({money(price)}đ): giá thấp hơn sau {wait} ngày (ngày {next_day}, {money(next_price)}đ)."


if __name__ == "__main__":
    history = [129000, 125000, 135000, 140000, 119000, 119000, 139000, 99000]
    print(wait_days_v2(history))
    for day in (1, 3, 5, 8, 9):
        print(wait_message(history, day))
    long = [(k * 7919) % 100003 + 50000 for k in range(200000)]
    print("200.000 ngày, ngày đầu:", wait_message(long, 1))
