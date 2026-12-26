class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans = []

        res = 0
        for i in range(len(bulbs)):
            if bulbs[i] in ans:
                ans.remove(bulbs[i])
            else:
                ans.append(bulbs[i])

        return sorted(ans)