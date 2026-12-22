class Solution:
    def maxScore(self, s: str) -> int:
        m=0
        l=0
        r=0
        for i in s:
            if int(i)==1:
                r+=1
        for i in range(len(s)-1):
            if int(s[i])==0:
                l+=1
            else:
                r-=1
            m=max(m,l+r)
        return m