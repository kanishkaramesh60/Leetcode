class Solution:
    def isBalanced(self, num: str) -> bool:
        e=0
        o=0
        for i in range(len(num)):
            #if num[i].isalpha():
            #return False
            if i%2==0:
                e+=int(num[i])
            else:
                o+=int(num[i])
        #return True if e==o else False
        if e==o:
            return True
        else:
            return False