class Solution:
    def replaceDigits(self, s: str) -> str:
        a=""
        for i in range(len(s)):
            if s[i].isalpha():
                a+=s[i]
            else:
                a+=chr(ord(s[i-1])+int(s[i]))
        return a