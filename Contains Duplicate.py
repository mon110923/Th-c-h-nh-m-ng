def containsDuplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False

# Các test case
def test_containsDuplicate():
    # Test case 1: Mảng có phần tử trùng lặp
    nums1 = [1, 2, 3, 1]
    print("Test case 1:")
    print("Mảng:", nums1)
    print("Có phần tử trùng lặp:", containsDuplicate(nums1))  # True
    print()

    # Test case 2: Mảng không có phần tử trùng lặp
    nums2 = [1, 2, 3, 4]
    print("Test case 2:")
    print("Mảng:", nums2)
    print("Có phần tử trùng lặp:", containsDuplicate(nums2))  # False
    print()

    # Test case 3: Mảng có nhiều phần tử trùng lặp
    nums3 = [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]
    print("Test case 3:")
    print("Mảng:", nums3)
    print("Có phần tử trùng lặp:", containsDuplicate(nums3))  # True
    print()

    # Test case 4: Mảng rỗng
    nums4 = []
    print("Test case 4:")
    print("Mảng:", nums4)
    print("Có phần tử trùng lặp:", containsDuplicate(nums4))  # False
    print()

# Chạy các test case
test_containsDuplicate()
