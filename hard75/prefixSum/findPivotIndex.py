from typing import List

class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        leftSum, rightSum = 0, sum(nums)

        for i, ele in enumerate(nums):
            rightSum -= ele
            
            if leftSum == rightSum:
                return i
            
            leftSum += ele
        
        return -1
    
if __name__ == "__main__":
    s = Solution()
    print(s.pivotIndex([1, 7, 3, 6, 5, 6]))  # Output: 3
    print(s.pivotIndex([1, 2, 3]))           # Output: -1
    print(s.pivotIndex([2, 1, -1]))          # Output: 0