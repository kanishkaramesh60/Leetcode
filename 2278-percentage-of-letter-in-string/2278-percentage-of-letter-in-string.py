class Solution:
    def percentageLetter(self, s: str, letter: str) -> int:
        a=0
        for i in s:
            if i==letter:
                a+=1
        p=(a/len(s))*100
        return int(p)