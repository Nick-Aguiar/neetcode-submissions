class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(char for char in s if char.isalnum()).lower()
        start = 0
        end = len(s) - 1
        if(s == ""):
            return True
        middle = (len(s) // 2) + 1
        for char in range(start, middle):
            if(s[start] != s[end]):
                return False
            start += 1
            end -= 1

        
        return True