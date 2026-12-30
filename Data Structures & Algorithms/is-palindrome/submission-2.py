class Solution:
    def isPalindrome(self, s: str) -> bool:
        start, end = 0, len(s)-1

        while start<end:
            if s[start].isalnum()==0:
                start = start + 1
                continue
            if s[end].isalnum()==0:
                end = end - 1
                continue
            if s[start].lower()!=s[end].lower():
                return False
            elif s[start].lower()==s[end].lower():
                start = start + 1
                end = end - 1
                continue
        
        return True
