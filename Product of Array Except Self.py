def productExceptSelf(nums):
    # Độ dài mảng
    n = len(nums)
    
    # Khởi tạo mảng kết quả
    result = [1] * n
    
    # Tính tích từ trái sang phải
    left_product = 1
    for i in range(n):
        result[i] = left_product
        left_product *= nums[i]
    
    # Tính tích từ phải sang trái
    right_product = 1
    for i in range(n - 1, -1, -1):
        result[i] *= right_product
        right_product *= nums[i]
    
    return result

# Ví dụ
nums = [1, 2, 3, 4]
print(productExceptSelf(nums))  # Output: [24, 12, 8, 6]
