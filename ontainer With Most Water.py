def maxArea(height):
    # Xử lý trường hợp mảng không đủ 2 phần tử
    if len(height) < 2:
        return 0
    
    # Sử dụng kỹ thuật two-pointer
    left = 0
    right = len(height) - 1
    max_water = 0
    
    while left < right:
        # Tính chiều rộng và chiều cao của container
        width = right - left
        container_height = min(height[left], height[right])
        
        # Tính lượng nước và cập nhật max
        current_water = width * container_height
        max_water = max(max_water, current_water)
        
        # Di chuyển con trỏ có chiều cao nhỏ hơn
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    
    return max_water

# Các test case
def test_maxArea():
    # Test case 1: Mảng có nhiều container
    heights1 = [1,8,6,2,5,4,8,3,7]
    print("Test case 1:")
    print("Chiều cao:", heights1)
    print("Lượng nước tối đa:", maxArea(heights1))  # Kết quả: 49
    print()

    # Test case 2: Mảng đối xứng
    heights2 = [4,3,2,1,4]
    print("Test case 2:")
    print("Chiều cao:", heights2)
    print("Lượng nước tối đa:", maxArea(heights2))  # Kết quả: 16
    print()

    # Test case 3: Mảng có hai phần tử
    heights3 = [1,1]
    print("Test case 3:")
    print("Chiều cao:", heights3)
    print("Lượng nước tối đa:", maxArea(heights3))  # Kết quả: 1
    print()

    # Test case 4: Mảng không đủ 2 phần tử
    heights4 = [1]
    print("Test case 4:")
    print("Chiều cao:", heights4)
    print("Lượng nước tối đa:", maxArea(heights4))  # Kết quả: 0
    print()

    # Test case 5: Mảng có nhiều đỉnh cao
    heights5 = [1,8,6,2,5,4,8,25,7]
    print("Test case 5:")
    print("Chiều cao:", heights5)
    print("Lượng nước tối đa:", maxArea(heights5))  # Kết quả: 112
    print()

# Chạy các test case
test_maxArea()