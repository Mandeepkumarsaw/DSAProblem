class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1]*26
        ans = 0
        curr = 0

        for i,ch in enumerate(s):
            idx = ord(ch) - ord('a')


            curr += i - last[idx]
            ans += curr

            last[idx] = i

        return ans



     
     
     
     
     
        # n=len(s)
        # ans=0

        # for i in range(n):
        #     temp = set()

        #     for j in range(i,n):
        #         temp.add(s[j])
        #         ans += len(temp)

        # return ans
       

  
       # n=len(s)
        # ans = 0

        # for i in range(n):
        #     for j in range(i,n):
        #         temp = set(s[i:j+1])
        #         ans += len(temp)

        
        
        # return ans      
        