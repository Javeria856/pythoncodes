class Solution(object):
    def lengthOfLastWord(self, s):
        words = s.split()
        return len(words[-1])
obj = Solution()

s = input("Enter a sentence: ")
print(obj.lengthOfLastWord(s))