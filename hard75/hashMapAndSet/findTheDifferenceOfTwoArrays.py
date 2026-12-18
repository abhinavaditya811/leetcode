from typing import List

class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        s1, s2 = set(nums1), set(nums2)
        ans = [[], []]

        for i in s1:
            if i not in s2:
                ans[0].append(i)

        for i in s2:
            if i not in s1:
                ans[1].append(i)

        return ans
    
if __name__ == "__main__":
    s = Solution()
    print(s.findDifference([1, 2, 3], [2, 4, 6]))  # Output: [[1, 3], [4, 6]]
    print(s.findDifference([1, 2, 3, 3], [1, 1, 2, 2]))  # Output: [[3], []]