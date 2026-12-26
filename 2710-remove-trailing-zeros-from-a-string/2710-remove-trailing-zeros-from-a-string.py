class Solution:
    def removeTrailingZeros(self, num: str) -> str:
        while True:
            if num[-1]=='0':
                num=num[:-1]
            else:
                break
        return num