def maxProduct(nums):
    # Xử lý trường hợp mảng rỗng
    if not nums:
        return 0
    
    # Khởi tạo các biến để theo dõi max và min hiện tại
    max_so_far = nums[0]
    min_so_far = nums[0]
    result = max_so_far
    
    # Duyệt từ phần tử thứ 2
    for i in range(1, len(nums)):
        curr = nums[i]
        
        # Lưu các giá trị tạm thời để tránh ghi đè
        temp_max = max(curr, max_so_far * curr, min_so_far * curr)
        temp_min = min(curr, max_so_far * curr, min_so_far * curr)
        
        # Cập nhật max và min
        max_so_far = temp_max
        min_so_far = temp_min
        
        # Cập nhật kết quả
        result = max(result, max_so_far)
    
    return result

# Các test case
def test_maxProduct():
    # Test case 1: Mảng có cả số dương và âm
    nums1 = [2, 3, -2, 4]
    print("Test case 1:")
    print("Mảng:", nums1)
    print("Tích lớn nhất:", maxProduct(nums1))  # Kết quả: 6
    print()

    # Test case 2: Mảng chỉ có số âm
    nums2 = [-2, 0, -1]
    print("Test case 2:")
    print("Mảng:", nums2)
    print("Tích lớn nhất:", maxProduct(nums2))  # Kết quả: 0
    print()

    # Test case 3: Mảng có nhiều số âm
    nums3 = [-2, 3, -4]
    print("Test case 3:")
    print("Mảng:", nums3)
    print("Tích lớn nhất:", maxProduct(nums3))  # Kết quả: 24
    print()

    # Test case 4: Mảng rỗng
    nums4 = []
    print("Test case 4:")
    print("Mảng:", nums4)
    print("Tích lớn nhất:", maxProduct(nums4))  # Kết quả: 0
    print()

    # Test case 5: Mảng chỉ có một phần tử
    nums5 = [2]
    print("Test case 5:")
    print("Mảng:", nums5)
    print("Tích lớn nhất:", maxProduct(nums5))  # Kết quả: 2
    print()

# Chạy các test case
test_maxProduct()
