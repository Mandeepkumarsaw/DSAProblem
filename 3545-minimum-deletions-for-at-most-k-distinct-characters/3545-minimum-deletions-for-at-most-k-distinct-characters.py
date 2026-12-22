class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = defaultdict(int)

        for ch in s:
            freq[ch] += 1 
        
        freq = sorted(freq.items(), key=lambda x: x[1], reverse=False)

        if len(freq) <= k:
                return 0

        ans = 0                
        for i in range(len(freq)-k):
            ans += freq[i][1]
        
        return ans