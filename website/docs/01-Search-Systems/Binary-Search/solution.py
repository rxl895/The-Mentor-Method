def binary_search(nums, target):
    """
    Performs a binary search on a sorted list.
    Returns index of target or -1 if not found.
    """
    left, right = 0, len(nums) - 1
    
    while left <= right:
        # Standard PhD-level midpoint calculation to avoid overflow
        mid = left + (right - left) // 2
        
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
            
    return -1

# Example for the student to test:
# arr = [1, 3, 5, 7, 9], target = 7 -> Output: 3