from typing import List

class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:
        element_freq = {}
        for i in range(len(arr)):
            element_freq[arr[i]] = element_freq.get(arr[i], 0) + 1

        unique_or_no = set()
        for i in element_freq:
            if element_freq[i] in unique_or_no:
                return False
            else:
                unique_or_no.add(element_freq[i])

        return True
    
if __name__ == "__main__":
    s = Solution()
    print(s.uniqueOccurrences([1, 2, 2, 1, 1, 3]))  # Output: True
    print(s.uniqueOccurrences([1, 2]))              # Output: False
    print(s.uniqueOccurrences([-3,0,1,-3,1,1,1,-3,10,0]))  # Output: True