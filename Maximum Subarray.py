def maxSubArray(nums):
    # Khởi tạo max_sum bằng phần tử đầu tiên
    max_sum = current_sum = nums[0]
    
    # Duyệt từ phần tử thứ 2
    for num in nums[1:]:
        # Chọn giá trị lớn hơn giữa phần tử hiện tại 
        # và tổng của phần tử hiện tại với tổng trước đó
        current_sum = max(num, current_sum + num)
        
        # Cập nhật max_sum nếu current_sum lớn hơn
        max_sum = max(max_sum, current_sum)
    
    return max_sum
def test_maxSubArray():
    # Test case 1: Mảng tiêu biểu
    nums1 = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    print("Test case 1:")
    print("Mảng:", nums1)
    print("Kết quả:", maxSubArray(nums1))
    print()
if __name__ == "__main__":
    test_maxSubArray()