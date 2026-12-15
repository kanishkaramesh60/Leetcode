class Solution:
    def replaceDigits(self, s: str) -> str:
        a=""
        b=0
        for i in range(len(s)):
            if s[i].isalpha():
                b=s[i]
                a+=s[i]
            else:
                a+=chr(ord(b)+int(s[i]))
        return a