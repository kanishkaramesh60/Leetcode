class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        a=0
        s=s.split()
        c=0
        for i in range(len(s)):
            if s[i].isdigit():
                if int(s[i])>a:
                    c+=1
                    a=int(s[i])
                else:
                    return False
        return True