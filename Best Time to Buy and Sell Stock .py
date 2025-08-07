def maxProfit(prices):
    # Nếu mảng rỗng, không có lợi nhuận
    if not prices:
        return 0
    
    # Giá mua ban đầu là giá đầu tiên
    min_price = prices[0]
    max_profit = 0
    
    # Duyệt qua từng giá
    for price in prices:
        # Cập nhật giá mua thấp nhất
        min_price = min(min_price, price)
        
        # Tính lợi nhuận nếu bán tại giá hiện tại
        current_profit = price - min_price
        
        # Cập nhật lợi nhuận tối đa
        max_profit = max(max_profit, current_profit)
    
    return max_profit

# Ví dụ
prices = [7,1,5,3,6,4]
print(maxProfit(prices))  # Output: 5
