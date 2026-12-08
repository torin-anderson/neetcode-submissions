class Solution:
    def isPalindrome(self, s: str) -> bool:
        a,b = 0, len(s)-1
        while a < b:
            while a < b and not (ord('A') <= ord(s[a]) <= ord('Z') or ord('a') <= ord(s[a]) <= ord('z') or ord('0') <= ord(s[a]) <= ord('9')):
                a += 1
            while a < b and not (ord('A') <= ord(s[b]) <= ord('Z') or ord('a') <= ord(s[b]) <= ord('z') or ord('0') <= ord(s[b]) <= ord('9')):
                b -= 1
            if s[a].lower() != s[b].lower():
                return False
        
            a += 1
            b -= 1
        return True