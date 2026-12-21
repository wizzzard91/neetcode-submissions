class Solution:
    def countBits(self, n: int) -> List[int]:
        dp = [0]*(n+1) # потому что решение будет занимать n+1 ячеек
        offset = 1 # для чего нужен оффсет - увидим потом
        
        for i in range(1, n+1): # начнем с 1, потому что 0 уже заполнен
            if offset * 2 == i:
                offset = i
            dp[i] = 1 + dp[i - offset]
        return dp