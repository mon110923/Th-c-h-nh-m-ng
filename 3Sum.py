def threeSum(nums):
    # Xử lý trường hợp mảng không đủ 3 phần tử
    if len(nums) < 3:
        return []
    
    # Sắp xếp mảng để dễ dàng xử lý
    nums.sort()
    result = []
    
    # Duyệt qua mảng, cố định một số và tìm hai số còn lại
    for i in range(len(nums) - 2):
        # Bỏ qua các số trùng để tránh kết quả trùng lặp
        if i > 0 and nums[i] == nums[i-1]:
            continue
        
        # Sử dụng two-pointer technique
        left = i + 1
        right = len(nums) - 1
        
        while left < right:
            current_sum = nums[i] + nums[left] + nums[right]
            
            # Nếu tìm thấy bộ ba thỏa mãn
            if current_sum == 0:
                result.append([nums[i], nums[left], nums[right]])
                
                # Bỏ qua các số trùng để tránh kết quả trùng lặp
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                
                # Di chuyển con trỏ
                left += 1
                right -= 1
            
            # Nếu tổng nhỏ hơn 0, tăng left để tăng tổng
            elif current_sum < 0:
                left += 1
            
            # Nếu tổng lớn hơn 0, giảm right để giảm tổng
            else:
                right -= 1
    
    return result

# Các test case
def test_threeSum():
    # Test case 1: Mảng có nhiều bộ ba thỏa mãn
    nums1 = [-1, 0, 1, 2, -1, -4]
    print("Test case 1:")
    print("Mảng:", nums1)
    print("Các bộ ba có tổng bằng 0:")
    print(threeSum(nums1))
    print()

    # Test case 2: Mảng không có bộ ba nào thỏa mãn
    nums2 = [1, 2, 3, 4, 5]
    print("Test case 2:")
    print("Mảng:", nums2)
    print("Các bộ ba có tổng bằng 0:")
    print(threeSum(nums2))
    print()

    # Test case 3: Mảng chỉ chứa số 0
    nums3 = [0, 0, 0, 0]
    print("Test case 3:")
    print("Mảng:", nums3)
    print("Các bộ ba có tổng bằng 0:")
    print(threeSum(nums3))
    print()

    # Test case 4: Mảng không đủ 3 phần tử
    nums4 = [1, 2]
    print("Test case 4:")
    print("Mảng:", nums4)
    print("Các bộ ba có tổng bằng 0:")
    print(threeSum(nums4))
    print()

    # Test case 5: Mảng có nhiều số âm và dương
    nums5 = [-2, 0, 1, 1, 2]
    print("Test case 5:")
    print("Mảng:", nums5)
    print("Các bộ ba có tổng bằng 0:")
    print(threeSum(nums5))
    print()

# Chạy các test case
test_threeSum()
