def search(nums, target):
    # Xử lý trường hợp mảng rỗng
    if not nums:
        return -1
    
    left, right = 0, len(nums) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        # Nếu tìm thấy target ngay tại mid
        if nums[mid] == target:
            return mid
        
        # Kiểm tra nửa trái của mảng có được sắp xếp không
        if nums[left] <= nums[mid]:
            # Kiểm tra target có nằm trong khoảng này không
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        
        # Nếu nửa phải của mảng được sắp xếp
        else:
            # Kiểm tra target có nằm trong khoảng này không
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    
    # Không tìm thấy target
    return -1

# Các test case
def test_search():
    # Test case 1: Mảng xoay vòng thông thường
    nums1 = [4, 5, 6, 7, 0, 1, 2]
    target1 = 0
    print("Test case 1:")
    print("Mảng:", nums1)
    print("Target:", target1)
    print("Vị trí:", search(nums1, target1))  # Kết quả: 4
    print()

    # Test case 2: Target ở đầu mảng
    nums2 = [4, 5, 6, 7, 0, 1, 2]
    target2 = 4
    print("Test case 2:")
    print("Mảng:", nums2)
    print("Target:", target2)
    print("Vị trí:", search(nums2, target2))  # Kết quả: 0
    print()

    # Test case 3: Target ở cuối mảng
    nums3 = [4, 5, 6, 7, 0, 1, 2]
    target3 = 2
    print("Test case 3:")
    print("Mảng:", nums3)
    print("Target:", target3)
    print("Vị trí:", search(nums3, target3))  # Kết quả: 6
    print()

    # Test case 4: Mảng không chứa target
    nums4 = [4, 5, 6, 7, 0, 1, 2]
    target4 = 3
    print("Test case 4:")
    print("Mảng:", nums4)
    print("Target:", target4)
    print("Vị trí:", search(nums4, target4))  # Kết quả: -1
    print()

    # Test case 5: Mảng rỗng
    nums5 = []
    target5 = 5
    print("Test case 5:")
    print("Mảng:", nums5)
    print("Target:", target5)
    print("Vị trí:", search(nums5, target5))  # Kết quả: -1
    print()

    # Test case 6: Mảng đã sắp xếp hoàn toàn
    nums6 = [1, 2, 3, 4, 5, 6, 7]
    target6 = 5
    print("Test case 6:")
    print("Mảng:", nums6)
    print("Target:", target6)
    print("Vị trí:", search(nums6, target6))  # Kết quả: 4
    print()

# Chạy các test case
test_search()
