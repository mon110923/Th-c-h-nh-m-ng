def twoSum(nums, target):
    # Tạo hash map để lưu giá trị và index
    hash_map = {}
    
    # Duyệt qua từng phần tử trong mảng
    for i, num in enumerate(nums):
        # Tính giá trị cần tìm
        complement = target - num
        
        # Kiểm tra xem complement có trong hash map không
        if complement in hash_map:
            # Trả về index của hai số thỏa mãn
            return [hash_map[complement], i]
        
        # Lưu số hiện tại và index vào hash map
        hash_map[num] = i
    
    # Nếu không tìm thấy kết quả
    return []

# Ví dụ sử dụng
nums = [2, 7, 11, 15]
target = 9
result = twoSum(nums, target)
print(result)  # Output: [0, 1]
