class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = {'a', 'e', 'i', 'o', 'u'}
        
        current_vowels = 0
        for i in range(k):
            if s[i] in vowels:
                current_vowels += 1
        
        max_vowels = current_vowels
        
        for i in range(k, len(s)):
            if s[i] in vowels: # if the incoming character is a vowel add it
                current_vowels += 1
            if s[i - k] in vowels:  # if the outgoing character is a vowel remove it
                current_vowels -= 1
            
            if current_vowels > max_vowels:
                max_vowels = current_vowels
                
        return max_vowels
    
if __name__ == "__main__":
    s = Solution()
    print(s.maxVowels("abciiidef", 3))  # Output: 3
    print(s.maxVowels("aeiou", 2))      # Output: 2
    print(s.maxVowels("leetcode", 3))   # Output: 2
    print(s.maxVowels("rhythms", 4))    # Output: 0
    print(s.maxVowels("tryhard", 4))    # Output: 1