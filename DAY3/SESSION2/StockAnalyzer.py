def maxProfit(prices):
    # Initialize variables
    min_price = float('inf')   # Track the lowest price so far
    max_profit = 0             # Track the maximum profit

    # Traverse the price list
    for price in prices:
        # Update minimum price if current price is lower
        if price < min_price:
            min_price = price
        # Calculate profit if sold today
        profit = price - min_price
        # Update maximum profit if this profit is higher
        if profit > max_profit:
            max_profit = profit

    return max_profit


# Example 1
prices1 = [7, 1, 5, 3, 6, 4]
print("Example1 Max Profit:", maxProfit(prices1))  # Output: 5

# Example 2
prices2 = [7, 6, 4, 3, 1]
print("Example2 Max Profit:", maxProfit(prices2))  # Output: 0