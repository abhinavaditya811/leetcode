class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        if len(word1) != len(word2):
            return False

        word1_dict = {}
        for i in range(len(word1)):
            word1_dict[word1[i]] = word1_dict.get(word1[i], 0) + 1

        word2_dict = {}
        for i in range(len(word2)):
            word2_dict[word2[i]] = word2_dict.get(word2[i], 0) + 1

        if set(word1_dict.keys()) != set(word2_dict.keys()):
            return False

        return sorted(word1_dict.values()) == sorted(word2_dict.values())
    
if __name__ == "__main__":
    s = Solution()
    print(s.closeStrings("abc", "bca"))  # Output: True
    print(s.closeStrings("a", "aa"))       # Output: False
    print(s.closeStrings("cabbba", "abbccc"))  # Output: True