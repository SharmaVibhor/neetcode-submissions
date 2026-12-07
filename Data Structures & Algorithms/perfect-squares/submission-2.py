class Solution:
    def numSquares(self, n: int) -> int:
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        squares = [i * i for i in range(1, math.isqrt(n) + 1)]
        
        for num in range(1, n + 1):
            for sq in squares:
                if num < sq:
                    break
                dp[num] = min(dp[num], 1 + dp[num - sq])
                
        return dp[n]
        