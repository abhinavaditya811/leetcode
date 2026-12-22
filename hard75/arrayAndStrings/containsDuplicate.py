class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for x in nums:
            if x in seen:
                return True
            seen.add(x)
        return False

if __name__ == "__main__":
    solution = Solution()
    nums = [1, 2, 3, 1]
    print(solution.containsDuplicate(nums))