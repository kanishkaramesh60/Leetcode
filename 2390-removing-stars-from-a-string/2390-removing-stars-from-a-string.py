class Solution:
    def removeStars(self, s: str) -> str:
        a=[]
        i=0
        while i<len(s):
            if s[i]=="*":
                a.pop()
            else:
                a.append(s[i])
            i+=1
        return "".join(a)