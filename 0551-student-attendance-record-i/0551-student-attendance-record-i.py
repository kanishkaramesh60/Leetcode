class Solution:
    def checkRecord(self, s: str) -> bool:
        a=0
        l=0
        for i in range(len(s)):
            if s[i]=='A':
                a+=1
        for i in range(len(s)-2):
            if (s[i]=='L' and s[i+1]=='L' and s[i+2]=='L'):
                l+=1
        if a>=2 or l>0:
            return False
        return True