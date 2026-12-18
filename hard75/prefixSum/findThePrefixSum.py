from typing import List

class Solution:
    def largestAltitude(self, gain: List[int]) -> int:
        prefixArr = [0] * (len(gain) + 1)
        prefixArr[0] = 0

        for i in range(0, len(gain)):
            prefixArr[i+1] = prefixArr[i] + gain[i]

        highestAlt = max(prefixArr)
        return highestAlt
    
if __name__ == "__main__":
    s = Solution()
    gain = [-5,1,5,0,-7]
    print(s.largestAltitude(gain))  # Output: 1