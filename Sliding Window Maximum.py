from collections import deque

def maxSlidingWindow(nums, k):
    # Xử lý trường hợp mảng rỗng hoặc k = 0
    if not nums or k == 0:
        return []
    
    # Khai báo kết quả và deque để lưu chỉ số
    result = []
    window = deque()
    
    for i in range(len(nums)):
        # Loại bỏ các chỉ số nằm ngoài cửa sổ hiện tại
        if window and window[0] <= i - k:
            window.popleft()
        
        # Loại bỏ các phần tử nhỏ hơn phần tử hiện tại từ cuối deque
        while window and nums[window[-1]] < nums[i]:
            window.pop()
        
        # Thêm chỉ số phần tử hiện tại
        window.append(i)
        
        # Bắt đầu thêm kết quả khi cửa sổ đủ kích thước
        if i >= k - 1:
            result.append(nums[window[0]])
    
    return result

# Các test case
def test_maxSlidingWindow():
    # Test case 1: Mảng thông thường
    nums1 = [1, 3, -1, -3, 5, 3, 6, 7]
    k1 = 3
    print("Test case 1:")
    print("Mảng:", nums1)
    print("Kích thước cửa sổ:", k1)
    print("Giá trị lớn nhất của mỗi cửa sổ:")
    print(maxSlidingWindow(nums1, k1))
    print()

    # Test case 2: Mảng tăng dần
    nums2 = [1, 2, 3, 4, 5]
    k2 = 2
    print("Test case 2:")
    print("Mảng:", nums2)
    print("Kích thước cửa sổ:", k2)
    print("Giá trị lớn nhất của mỗi cửa sổ:")
    print(maxSlidingWindow(nums2, k2))
    print()

    # Test case 3: Mảng giảm dần
    nums3 = [5, 4, 3, 2, 1]
    k3 = 3
    print("Test case 3:")
    print("Mảng:", nums3)
    print("Kích thước cửa sổ:", k3)
    print("Giá trị lớn nhất của mỗi cửa sổ:")
    print(maxSlidingWindow(nums3, k3))
    print()

    # Test case 4: Mảng có phần tử trùng nhau
    nums4 = [1, 1, 1, 1, 1, 1]
    k4 = 3
    print("Test case 4:")
    print("Mảng:", nums4)
    print("Kích thước cửa sổ:", k4)
    print("Giá trị lớn nhất của mỗi cửa sổ:")
    print(maxSlidingWindow(nums4, k4))
    print()

    # Test case 5: Mảng nhỏ hơn kích thước cửa sổ
    nums5 = [1, 2]
    k5 = 3
    print("Test case 5:")
    print("Mảng:", nums5)
    print("Kích thước cửa sổ:", k5)
    print("Giá trị lớn nhất của mỗi cửa sổ:")
    print(maxSlidingWindow(nums5, k5))
    print()

# Chạy các test case
test_maxSlidingWindow()
