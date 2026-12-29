#Solving Using DAT(Difference Array Technique)

class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        diff = [0]*(n+1)                # handle idx out of bound


        for i,v in enumerate(lights):

            if v>0:
                L = max(0,i-v)
                R = min(n-1,i+v)

                diff[L] += 1
                diff[R+1] -= 1
    
       
        Csum = 0    #Coverage
        Binstall = 0        
        
        for j in range(n):
            Csum += diff[j]

            if Csum == 0:
                Binstall += 1
                Csum += 1

                end = min(n,j+3)  #i+3 means it can covered 3 bulbs(L M R)
                diff[end] -= 1


        return Binstall        

        