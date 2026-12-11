# Problem: Find the maximum profit from one buy and one sell.
# The buy must happen before the sell.
# Time: O(n) | Space: O(1)

def max_profit(prices):
    if not prices:
        return 0

    cheapest = prices[0]
    best_profit = 0

    for price in prices[1:]:
        profit = price - cheapest

        if profit > best_profit:
            best_profit = profit

        if price < cheapest:
            cheapest = price

    return best_profit


print(max_profit([7,  1, 5, 3, 6, 4]))  # 5
print(max_profit([7, 6, 4, 3, 1]))     # 0
print(max_profit([]))                  # 0
