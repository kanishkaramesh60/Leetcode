class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        a=0
        s=s.split()
        for i in range(len(s)):
            if s[i].isdigit():
                if int(s[i])>a:
                    a=int(s[i])
                else:
                    return False
        return True