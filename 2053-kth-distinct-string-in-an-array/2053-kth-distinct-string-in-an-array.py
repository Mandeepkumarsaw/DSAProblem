class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        temp = Counter(arr)

        for el,cnt in temp.items():
            if cnt==1:
                k-=1

                if k==0:
                  return el
        
        return ""
    

        