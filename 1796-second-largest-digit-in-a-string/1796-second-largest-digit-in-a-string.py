class Solution:
    def secondHighest(self, s: str) -> int:
        count = 0
        for i in range(9,-1,-1):
            if str(i) in s:
                count+=1

                if count == 2:
                    return i
        return -1            
        